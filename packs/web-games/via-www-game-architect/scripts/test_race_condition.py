#!/usr/bin/env python3
"""Test concurrent POST requests against an endpoint to catch race/dupe bugs.

Usage:
  # Self-test using built-in safe + vulnerable in-memory HTTP endpoints:
  python3 test_race_condition.py --selftest

  # Test a real local staging endpoint (e.g., claim quest reward / sell item):
  python3 test_race_condition.py --url http://127.0.0.1:8000/api/quests/123/claim \
      --requests 10 --expect-success 1 --same-idem-key
"""

from __future__ import annotations

import argparse
import concurrent.futures
import http.server
import json
import threading
import urllib.error
import urllib.request
import uuid


def send_post(url: str, body: bytes, headers: dict[str, str], timeout: float) -> int:
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            resp.read()
            return resp.status
    except urllib.error.HTTPError as err:
        err.read()
        return err.code


def run_race(
    url: str,
    requests_n: int,
    payload: dict[str, object],
    extra_headers: dict[str, str],
    same_idem_key: bool,
    timeout: float,
) -> list[int]:
    body = json.dumps(payload).encode("utf-8")
    shared_key = str(uuid.uuid4())
    barrier = threading.Barrier(requests_n)

    def worker(_: int) -> int:
        hdrs = {"Content-Type": "application/json", **extra_headers}
        hdrs["Idempotency-Key"] = shared_key if same_idem_key else str(uuid.uuid4())
        barrier.wait(timeout=timeout)
        return send_post(url, body, hdrs, timeout)

    with concurrent.futures.ThreadPoolExecutor(max_workers=requests_n) as pool:
        futs = [pool.submit(worker, i) for i in range(requests_n)]
        return [f.result() for f in futs]


def _selftest() -> int:
    safe_lock = threading.Lock()
    safe_claimed = {"count": 0}
    vuln_claimed = {"count": 0}

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:  # noqa: A002
            return

        def do_POST(self) -> None:  # noqa: N802
            length = int(self.headers.get("Content-Length", "0"))
            self.rfile.read(length)
            if self.path == "/safe":
                with safe_lock:
                    if safe_claimed["count"] == 0:
                        safe_claimed["count"] += 1
                        code = 200
                    else:
                        code = 409
            else:
                # Deliberately vulnerable check-then-act race (no lock).
                cur = vuln_claimed["count"]
                threading.Event().wait(0.03)
                if cur == 0:
                    vuln_claimed["count"] = cur + 1
                    code = 200
                else:
                    code = 409
            self.send_response(code)
            self.end_headers()

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        safe_codes = run_race(f"http://127.0.0.1:{port}/safe", 10, {"item": "sword"}, {}, False, 5.0)
        safe_2xx = sum(1 for c in safe_codes if 200 <= c < 300)
        assert safe_2xx == 1 and safe_claimed["count"] == 1, (safe_codes, safe_claimed)

        vuln_codes = run_race(f"http://127.0.0.1:{port}/vuln", 10, {"item": "sword"}, {}, False, 5.0)
        vuln_2xx = sum(1 for c in vuln_codes if 200 <= c < 300)
        assert vuln_2xx > 1, f"Expected vulnerable endpoint to trigger race, got {vuln_codes}"
    finally:
        server.shutdown()
        server.server_close()

    print(f"OK: selftest passed (safe_2xx={safe_2xx}, vuln_detected_2xx={vuln_2xx})")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Concurrent race/dupe tester for via-WWW game endpoints.")
    parser.add_argument("--selftest", action="store_true", help="Run built-in safe vs vulnerable server selftest")
    parser.add_argument("--url", default="", help="Target POST endpoint URL")
    parser.add_argument("--requests", type=int, default=10, help="Number of simultaneous requests (default: 10)")
    parser.add_argument("--expect-success", type=int, default=1, help="Expected number of 2xx responses (default: 1)")
    parser.add_argument("--payload", default="{}", help="JSON request body")
    parser.add_argument("--bearer", default="", help="Optional Bearer token")
    parser.add_argument("--cookie", default="", help="Optional Cookie header (for HttpOnly session)")
    parser.add_argument("--same-idem-key", action="store_true", help="Send identical Idempotency-Key across workers")
    parser.add_argument("--timeout", type=float, default=10.0, help="Per-request timeout in seconds")
    args = parser.parse_args()

    if args.selftest:
        return _selftest()
    if not args.url:
        parser.error("pass --url or --selftest")

    headers: dict[str, str] = {}
    if args.bearer:
        headers["Authorization"] = f"Bearer {args.bearer}"
    if args.cookie:
        headers["Cookie"] = args.cookie
    payload = json.loads(args.payload)

    codes = run_race(args.url, args.requests, payload, headers, args.same_idem_key, args.timeout)
    ok_2xx = sum(1 for c in codes if 200 <= c < 300)
    print(f"CODES: {codes} | 2xx={ok_2xx} (expected={args.expect_success})")
    if ok_2xx != args.expect_success:
        print("FAIL: potential race condition / duplicate mutation detected!", flush=True)
        return 1
    print("PASS: concurrency check satisfied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
