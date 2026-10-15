"""Protocol-only client for an identity-bound local broker session.

No isolation is provided by this client. Secure dispatch remains blocked.
"""

import json
import socket
import sys


def request(host, port, session, request_id, operation, params):
    if host != "127.0.0.1":
        raise ValueError("Broker must be loopback")
    payload = dict(session=session, request_id=request_id, operation=operation, params=params)
    with socket.create_connection((host, port), timeout=10) as conn:
        conn.sendall((json.dumps(payload, ensure_ascii=False) + "\n").encode())
        with conn.makefile("rb") as stream:
            line = stream.readline(1_000_001)
    if not line.endswith(b"\n"):
        raise RuntimeError("Broker response incomplete")
    return json.loads(line)


def main():
    # This process has ordinary host capabilities. It is never a secure worker.
    if len(sys.argv) > 1 and sys.argv[1] == "--secure":
        raise SystemExit("Secure worker isolation and model gateway verification unavailable")
    raise SystemExit("Import request() for protocol-only client use; secure dispatch blocked")


if __name__ == "__main__":
    main()
