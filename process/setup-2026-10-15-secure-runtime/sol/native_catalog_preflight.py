"""Read-only Codex 0.162.1 app-server preflight; never prints raw responses."""

import json
import os
from pathlib import Path
import queue
import re
import subprocess
import tempfile
import threading


CLI = Path(__file__).resolve().parents[3] / ".chamber-runtime/codex-current/node_modules/.bin/codex.cmd"
CATALOG = Path(__file__).with_name("native-text-catalog.json")
names = ("PATH", "PATHEXT", "SYSTEMROOT", "WINDIR", "COMSPEC", "USERPROFILE",
         "HOME", "APPDATA", "LOCALAPPDATA", "TEMP", "TMP")
env = {name: os.environ[name] for name in names if name in os.environ}
codex_home = Path(__file__).resolve().parents[3] / ".chamber-runtime/codex-oauth-home"
codex_home.mkdir(parents=True, exist_ok=True)
env["CODEX_HOME"] = str(codex_home)
args = [str(CLI), "app-server", "-c", f'model_catalog_json="{CATALOG.as_posix()}"',
        "-c", 'model_provider="openai"',
        "-c", 'web_search="disabled"', "-c", "project_doc_max_bytes=0",
        "-c", "skills.include_instructions=false",
        "-c", "skills.include_environment_context=false",
        "-c", "skills.include_apps_instructions=false",
        "-c", "skills.include_collaboration_mode_instructions=false",
        "-c", "skills.include_permissions_instructions=false",
        "-c", "cloud.skills.enabled=false",
        "-c", "orchestrator.mcp.enabled=false",
        "-c", "tools.update_plan.enabled=false", "-c", "tools.experimental_request_user_input.enabled=false",
        "--disable", "shell_tool",
        "--disable", "view_image", "--disable", "multi_agent", "--disable", "hooks",
        "--disable", "plugins", "--disable", "apps", "--disable", "memories",
        "--disable", "skill_search", "--enable", "skip_host_skill_discovery",
        "--disable", "image_generation", "--disable", "browser_use",
        "--disable", "computer_use", "--disable", "code_mode",
        "--disable", "code_mode_only", "--disable", "code_mode_host",
        "--disable", "deferred_executor", "--disable", "stable_environment_tools",
        "--disable", "tool_search", "--disable", "tool_suggest",
        "--disable", "workspace_dependencies", "--disable", "request_permissions_tool",
        "--disable", "send_message_to_user_async", "--disable", "sleep_tool",
        "--disable", "current_time_reminder", "--disable", "token_budget",
        "--disable", "auth_elicitation", "--disable", "standalone_web_search"]
process = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, text=True, env=env)
incoming = queue.Queue()
errors = []
threading.Thread(target=lambda: [incoming.put(line) for line in process.stdout],
                 daemon=True).start()
threading.Thread(target=lambda: [errors.append(line) for line in process.stderr],
                 daemon=True).start()


def call(identifier, method, params):
    process.stdin.write(json.dumps({"id": identifier, "method": method, "params": params}) + "\n")
    process.stdin.flush()
    while True:
        line = incoming.get(timeout=20)
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(message, dict) and message.get("id") == identifier:
            return message


try:
    responses = {1: call(1, "initialize", {"clientInfo": {"name": "chamber-native-preflight", "version": "0.1"}, "capabilities": {"experimentalApi": True}})}
    process.stdin.write(json.dumps({"method": "initialized", "params": {}}) + "\n")
    process.stdin.flush()
    responses[2] = call(2, "account/read", {})
    responses[3] = call(3, "model/list", {"limit": 100})
    responses[4] = call(4, "config/read", {})
    with tempfile.TemporaryDirectory(prefix="chamber-codex-") as cwd:
        responses[5] = call(5, "thread/start", {"model": "gpt-6-sol", "modelProvider": "openai",
                                                 "ephemeral": True, "environments": [],
                                                 "dynamicTools": [], "cwd": cwd,
                                                 "baseInstructions": "Synthetic text-only gateway; no tools.",
                                                 "developerInstructions": "Return only requested text."})
except queue.Empty:
    stderr = "".join(errors).lower()
    safe_error = re.sub(r"[A-Za-z0-9_.+-]+@[A-Za-z0-9.-]+", "[email]", stderr)
    safe_error = re.sub(r"[A-Za-z]:\\[^\s]+", "[path]", safe_error)
    safe_error = re.sub(r"[A-Za-z0-9_\-.]{30,}", "[redacted]", safe_error)
    print(json.dumps({"failure": "response_timeout", "processExit": process.poll(),
                      "safeError": safe_error[:300]}))
    raise SystemExit(2)
finally:
    process.terminate()
    process.wait(timeout=5)
account = responses.get(2, {}).get("result", {}).get("account") or {}
models = responses.get(3, {}).get("result", {}).get("data") or []
config = responses.get(4, {}).get("result", {}).get("config") or {}
thread_result = responses.get(5, {}).get("result") or {}
feature_names = ("shell_tool", "view_image", "multi_agent", "hooks", "plugins", "apps",
                 "memories", "skill_search", "skip_host_skill_discovery", "image_generation",
                 "browser_use", "computer_use", "code_mode", "tool_search", "tool_suggest",
                 "workspace_dependencies", "request_permissions_tool", "send_message_to_user_async",
                 "sleep_tool", "current_time_reminder", "token_budget", "auth_elicitation",
                 "standalone_web_search", "code_mode_only", "code_mode_host",
                 "deferred_executor", "stable_environment_tools")
print(json.dumps({"responseIds": sorted(responses),
                  "errors": {key: value.get("error", {}).get("code")
                             for key, value in responses.items() if "error" in value},
                  "authType": account.get("type"),
                  "pinnedModelPresent": any(model.get("model") == "gpt-6-sol" for model in models),
                  "modelCount": len(models),
                  "modelListResultKeys": sorted((responses.get(3, {}).get("result") or {}).keys()),
                  "catalogConfigured": str(config.get("model_catalog_json", "")).replace("\\", "/") == CATALOG.as_posix(),
                  "catalogModelSlug": json.loads(CATALOG.read_text())["models"][0]["slug"],
                  "catalogToolMode": json.loads(CATALOG.read_text())["models"][0]["tool_mode"],
                  "catalogExperimentalToolCount": len(json.loads(CATALOG.read_text())["models"][0]["experimental_supported_tools"]),
                  "catalogShellType": json.loads(CATALOG.read_text())["models"][0]["shell_type"],
                  "configModelProvider": config.get("model_provider"),
                  "webSearchDisabled": config.get("web_search") == "disabled",
                  "projectDocMaxBytes": config.get("project_doc_max_bytes"),
                  "toolsConfigKeys": sorted((config.get("tools") or {}).keys()),
                  "updatePlanConfiguredFalse": (config.get("tools") or {}).get("update_plan", {}).get("enabled") is False,
                  "requestUserInputConfiguredFalse": (config.get("tools") or {}).get("experimental_request_user_input", {}).get("enabled") is False,
                  "featureStates": {name: (config.get("features") or {}).get(name)
                                    for name in feature_names},
                  "mcpServerEnabled": {name: server.get("enabled", True)
                                       for name, server in (config.get("mcp_servers") or {}).items()},
                  "chatgptBaseUrlPinned": config.get("chatgpt_base_url") == "https://chatgpt.com/backend-api/",
                  "chatgptBaseUrlOverridePresent": config.get("chatgpt_base_url") is not None,
                  "openaiBaseUrlOverridePresent": config.get("openai_base_url") is not None,
                  "developerInstructionsPresent": bool(config.get("developer_instructions")),
                  "instructionsPresent": bool(config.get("instructions")),
                  "threadStarted": bool(thread_result.get("thread", {}).get("id")),
                  "threadErrorCategories": [word for word in ("invalid", "environment", "ephemeral", "dynamic", "model", "config", "auth", "unsupported", "requires", "permission", "input", "feature", "experimental") if word in (responses.get(5, {}).get("error", {}).get("message") or "").lower()],
                  "threadSafeError": re.sub(r"[A-Za-z0-9_\-.]{30,}", "[redacted]", re.sub(r"[A-Za-z]:\\[^\s]+", "[path]", re.sub(r"[A-Za-z0-9_.+-]+@[A-Za-z0-9.-]+", "[email]", responses.get(5, {}).get("error", {}).get("message") or "")))[:300],
                  "threadResultKeys": sorted(thread_result.keys()),
                  "threadModel": thread_result.get("model"),
                  "threadInstructionSources": thread_result.get("instructionSources")}))
