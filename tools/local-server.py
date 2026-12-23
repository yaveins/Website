"""Local preview server for the Yaveins site.

Serves website/ like Netlify does and accepts the contact form's POST to "/",
so the form can be tested offline. Submissions are printed and saved to
tools/local-submissions.jsonl. On Netlify, Netlify Forms handles the POST instead.

Run:  python tools/local-server.py   then open http://127.0.0.1:8080
"""
import json, sys, datetime, pathlib
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "website"
LOG = ROOT / "tools" / "local-submissions.jsonl"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(SITE), **kw)

    def send_head(self):
        # Behave like Netlify: /privacy serves privacy.html, unknown paths get 404.html.
        path = self.path.split("?")[0].split("#")[0]
        target = SITE / path.lstrip("/")
        if path != "/" and not target.exists() and (SITE / (path.lstrip("/") + ".html")).exists():
            self.path = path + ".html"
        elif path != "/" and not target.exists() and (SITE / "404.html").exists():
            body = (SITE / "404.html").read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            from io import BytesIO
            return BytesIO(body)
        return super().send_head()

    def do_POST(self):
        if self.path.split("?")[0] != "/":
            self.send_error(404)
            return
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode("utf-8")
        data = {k: v[0] for k, v in parse_qs(body, keep_blank_values=True).items()}
        if data.get("company_url"):  # honeypot filled in: treat as spam, like Netlify
            print("[form] spam submission ignored")
        else:
            data["received_at"] = datetime.datetime.now().isoformat(timespec="seconds")
            with LOG.open("a", encoding="utf-8") as f:
                f.write(json.dumps(data, ensure_ascii=False) + "\n")
            print("[form] new submission:", json.dumps(data, ensure_ascii=False))
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"OK")


if __name__ == "__main__":
    print(f"Serving {SITE} at http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
