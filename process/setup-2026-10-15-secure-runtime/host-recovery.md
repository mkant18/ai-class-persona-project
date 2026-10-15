# Isolation host recovery — 2026-10-15

Base: a868c7e31cc555b50f920f5022a46f73e3be297d, origin/main fetched and equal. Unrelated .skillopt-sleep/ preserved. Native Windows control initialized through @oai/sky; list_apps/list_windows worked. One initial call used a nonexistent get_app_state method; corrected to documented list_apps. No UI input was made through that invalid method.

Initial Docker CLI 29.6.2 desktop-linux failed: dockerDesktopLinuxEngine named pipe absent. WSL2 Ubuntu running, docker-desktop stopped. Codex 0.146.0 reported ChatGPT sign-in. Supported docker desktop start reached a startup failure at LocalAppData/Docker/run/dockerInference. UI launch initially exposed no targetable window; no click was claimed.

Observed exact failure: `starting services: initializing Inference manager: listening on unix://C:/Users/micha/AppData/Local/Docker/run/dockerInference: remove C:/Users/micha/AppData/Local/Docker/run/dockerInference: The file cannot be accessed by the system. (listener: The filename, directory name, or volume label syntax is incorrect.)`

Supported `docker desktop stop --timeout 20` did not return promptly. `docker desktop stop --force --timeout 15` succeeded. Moving the individual socket failed with the same inaccessible-file error. Renaming its parent run directory succeeded; restart then failed at LocalAppData/docker-secrets-engine/engine.sock with the same error. Renaming only that parent led back to the inference error. No reset, unregister, recursive deletion, installer, security change, credential move or global approval change occurred.

Recovery: stopped outstanding task-owned Docker startup CLI processes after checking their executable paths under C:/Program Files/Docker; Docker Desktop had no remaining backend. Renamed BOTH transient directories before ONE new startup. Existing directories were retained as `Docker/run.chamber-quarantine-20261015`, `Docker/run.chamber-quarantine-20261015-b`, `docker-secrets-engine.chamber-quarantine-20261015` and `docker-secrets-engine.chamber-quarantine-20261015-b`. These contain transient socket endpoints, not credential stores. Fresh original directories were created. `docker desktop start --timeout 45` returned exit 0, Starting Docker Desktop.

Current observation at 15:06 America/New_York: Docker Desktop 4.85.0 (235549), engine 29.6.2, Linux amd64, kernel 6.18.33.2-microsoft-standard-WSL2, containerd2.2.5, runc1.3.6. Native UI state showed Engine running. Existing buzz-relay/minio/postgres/redis containers automatically restarted; preserved. Existing image inventory preserved.

Actual test command:

```powershell
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --user 65534:65534 --memory 128m --cpus 1 --pids-limit 16 python:3.11-slim-bookworm python -I -c 'import os; print("CHAMBER_LINUX_WORKLOAD_OK", os.getuid())'
```

Observed exit 0, exact stdout `CHAMBER_LINUX_WORKLOAD_OK 65534`. This proves a Linux container workload launched, not the full chamber boundary.

Recovery/rollback: leave working engine running because unrelated containers use it. Quarantined socket directories are retained for inspection; do not restore stale sockets into a running engine. No persistent Docker setting was changed. If startup error recurs, stop Desktop through supported CLI, confirm backend absent, quarantine both exact transient directories together with fresh unique sibling names, and start once. Do not reset Docker or WSL. An update is a separate operation; no update was installed. Docker issue 460 records this failure class and a maintainer reports a fix in 4.92+, but this machine's recovery is established by the actual workload above.

Sources: https://docs.docker.com/desktop/features/desktop-cli/ ; https://github.com/docker/desktop-feedback/issues/460 ; https://docs.docker.com/engine/containers/run/ . Read 2026-10-15. Bug reports are leads, not evidence that this machine passed.

Sanitization: source Docker logs and UI include unrelated sessions, analytics IDs and private paths; not copied to the project archive. Only task-relevant error text, versions and observed outcomes retained. No auth files, tokens or raw credential responses captured.
