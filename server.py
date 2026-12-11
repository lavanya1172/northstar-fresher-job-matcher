from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import URLError, HTTPError
import json

ROOT = Path(__file__).resolve().parent
API = "https://onefresher.com/api/public/v1/jobs"


def fetch_jobs():
    query = urlencode({"q": "software", "fresher": "true", "posted_within_days": "3", "per_page": "20"})
    request = Request(API + "?" + query, headers={"User-Agent": "NorthstarResumeMatcher/1.0", "Accept": "application/json"})
    with urlopen(request, timeout=20) as response:
        payload = json.loads(response.read().decode("utf-8", errors="replace"))
    return payload.get("results", []) if isinstance(payload, dict) else []


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        route = self.path.split("?", 1)[0]
        if route == "/api/jobs":
            try:
                payload = {"onefresher": fetch_jobs()}
                status = 200
            except (HTTPError, URLError, TimeoutError, ValueError) as exc:
                payload = {"onefresher": [], "error": str(exc)}
                status = 502
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if route == "/":
            self.path = "/index.html"
        super().do_GET()


if __name__ == "__main__":
    address = ("127.0.0.1", 8765)
    print(f"Northstar is running at http://{address[0]}:{address[1]}/")
    print("Keep this window open while using the site.")
    ThreadingHTTPServer(address, Handler).serve_forever()
