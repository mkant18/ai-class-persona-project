"""Loopback-only synthetic viewer. Never imports or mutates the chamber broker."""
import argparse
import json
import threading
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

try:
    from .store import Store
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from prototype.store import Store

WEB = Path(__file__).parent / "web"


def make_server(directory, port=8765, reticle=False):
    store = Store(directory)
    lock = threading.RLock()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass  # No artifact identifiers, source text or review content in access logs.

        def respond(self, status, data, mime="application/json; charset=utf-8"):
            body = json.dumps(data, ensure_ascii=False).encode() if mime.startswith("application/json") else data
            self.send_response(status)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            connect = "'self' ws://127.0.0.1:4400 ws://localhost:4400" if reticle else "'self'"
            self.send_header("Content-Security-Policy", f"default-src 'self'; script-src 'self'; style-src 'self'; connect-src {connect}; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(body)

        def valid_host(self):
            return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}"

        def do_GET(self):
            if not self.valid_host():
                return self.respond(403, {"error": "Loopback host required"})
            url = urlsplit(self.path)
            query = parse_qs(url.query)
            audience = query.get("audience", ["michael"])[0]
            variant = query.get("variant", ["standard"])[0]
            try:
                if url.path == "/reticle-dev.js":
                    script = b""
                    if reticle:
                        script = b"const s=document.createElement('script');s.src='/reticle-sdk.js';s.onload=()=>{ReticleSdk.registerStore('chamber',()=>window.chamberSnapshot?.()||{status:'UI initializing'});ReticleSdk.reticle.connect({url:'ws://127.0.0.1:4400',present:false,session:'synthetic-chamber-prototype',projectId:'chamber-visualization',root:'M:/Coding_Projects/ai_ap_outcomes_visualization',captureNetworkBodies:true,overlay:false});ReticleSdk.reticle.describe({stores:['chamber'],flows:[{name:'synthetic review',steps:['Trigger synthetic phases','Inspect J5','Correct and reload']}]});};document.head.append(s);"
                    return self.respond(200, script, "text/javascript; charset=utf-8")
                if url.path == "/reticle-sdk.js" and reticle:
                    sdk = Path("C:/Users/micha/.codex/tools/reel10/node_modules/@reticlehq/browser/dist/reticle-inject.js")
                    return self.respond(200, sdk.read_bytes(), "text/javascript; charset=utf-8")
                with lock:
                    if url.path == "/api/projection":
                        return self.respond(200, store.projection(audience, variant))
                    if url.path.startswith("/api/artifacts/"):
                        parts = url.path.split("/")
                        if len(parts) != 5:
                            raise KeyError()
                        return self.respond(200, store.artifact(parts[3], parts[4], audience, variant))
                files = {"/": "index.html", "/index.html": "index.html", "/app.js": "app.js", "/style.css": "style.css"}
                # Exact client record URLs load only the shell; API still authorizes the record.
                name = files.get(url.path)
                if not name and url.path.startswith("/cases/"):
                    name = "index.html"
                if not name:
                    raise KeyError()
                mime = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8"}[Path(name).suffix]
                return self.respond(200, (WEB / name).read_bytes(), mime)
            except (KeyError, FileNotFoundError):
                return self.respond(404, {"error": "Record unavailable"})
            except PermissionError:
                return self.respond(403, {"error": "Audience unavailable"})
            except ValueError:
                return self.respond(400, {"error": "Invalid request"})

        def do_POST(self):
            expected = f"http://127.0.0.1:{self.server.server_port}"
            if not self.valid_host() or self.headers.get("Origin") != expected:
                return self.respond(403, {"error": "Same-origin local action required"})
            if self.headers.get("Content-Type", "").split(";")[0] != "application/json":
                return self.respond(415, {"error": "JSON required"})
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 32_768:
                    raise ValueError()
                payload = json.loads(self.rfile.read(length))
                if not isinstance(payload, dict):
                    raise ValueError()
                with lock:
                    if self.path == "/api/trigger":
                        result = store.trigger(payload.get("phase"), payload.get("request_id"), payload.get("variant", "standard"))
                    elif self.path == "/api/reviews":
                        result = store.review(payload)
                    elif self.path == "/api/prepare":
                        result = store.reprocess(payload.get("variant", "standard"), payload.get("expected_version"), payload.get("extractor_version"))
                    else:
                        return self.respond(404, {"error": "Action unavailable"})
                return self.respond(200, result)
            except PermissionError:
                return self.respond(403, {"error": "Action unavailable"})
            except KeyError:
                return self.respond(404, {"error": "Record unavailable"})
            except RuntimeError as error:
                return self.respond(409, {"error": str(error)})
            except (ValueError, TypeError):
                return self.respond(400, {"error": "Invalid request"})
            except OSError:
                return self.respond(503, {"error": "Save unavailable; draft retained. Retry when storage is available."})

    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    server.store = store
    return server


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--data-dir", type=Path, default=Path(__file__).parent / ".state")
    parser.add_argument("--reticle", action="store_true", help="Instrument this synthetic local app with installed pinned Reticle 3.6 SDK")
    parser.add_argument("--open", action="store_true", help="Open the local fictional viewer in your default browser")
    args = parser.parse_args()
    httpd = make_server(args.data_dir, args.port, args.reticle)
    url = f"http://127.0.0.1:{httpd.server_port}"
    print(f"SYNTHETIC local viewer: {url}", flush=True)
    if args.open:
        import webbrowser
        webbrowser.open(url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        httpd.server_close()

