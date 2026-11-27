import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from engine import run


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if not hmac.compare_digest(
            self.headers.get("Authorization", ""),
            "Bearer " + os.environ["RUNNER_TOKEN"],
        ):
            return self.send_error(403)
        length = int(self.headers.get("Content-Length", "0"))
        if not 0 < length <= 150000:
            return self.send_error(413)
        try:
            body = json.loads(self.rfile.read(length))
            if self.path == "/run":
                result = run(body)
            elif self.path == "/install":
                from packages import install

                result = install(body)
            else:
                return self.send_error(404)
        except (KeyError, TypeError, ValueError):
            return self.send_error(400)
        except Exception:
            self.log_error("runner operation failed")
            return self.send_error(503)
        data = json.dumps(result).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    from recovery import start

    start()
    ThreadingHTTPServer(("0.0.0.0", 8081), Handler).serve_forever()
