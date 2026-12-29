#!/usr/bin/env python3
"""Mali server za igru: slusa samo na ovom racunaru.   python3 posluzi.py [vrata]"""
import gzip, os, posixpath, sys, urllib.parse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
KOREN = os.path.dirname(os.path.abspath(__file__))
SMIJE = ("index.html", "js/", "pogon/", "likovi/", "svijet/", "pokreti/", "teksture/", "zvuci/")
TIP = {".js": "text/javascript", ".mjs": "text/javascript", ".json": "application/json", ".html": "text/html; charset=utf-8", ".css": "text/css", ".ogg": "audio/ogg", ".glb": "model/gltf-binary", ".jpg": "image/jpeg", ".png": "image/png", ".svg": "image/svg+xml"}


class Ruka(SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(s): s.daj(True)
    def do_HEAD(s): s.daj(False)

    def daj(s, tijelo):
        u = posixpath.normpath(urllib.parse.unquote(urllib.parse.urlsplit(s.path).path))
        if u == "/": s.send_response(302); s.send_header("Location", "/w/index.html"); s.send_header("Content-Length", "0"); return s.end_headers()
        f = None
        if u.startswith("/three/"): f = os.path.join(KOREN, "node_modules/three", u[7:])
        elif u.startswith("/w/") and u[3:].startswith(SMIJE): f = os.path.join(KOREN, u[3:])
        if not f or ".." in u or not os.path.isfile(f): s.send_response(404); s.send_header("Content-Length", "0"); return s.end_headers()
        q = os.path.splitext(f)[1]; b = open(f, "rb").read() if tijelo else b""; s.send_response(200); s.send_header("Content-Type", TIP.get(q, "application/octet-stream")); s.send_header("Cache-Control", "no-cache")
        if tijelo and q in (".json", ".js") and len(b) > 4000 and "gzip" in s.headers.get("Accept-Encoding", ""): b = gzip.compress(b, 3); s.send_header("Content-Encoding", "gzip")
        s.send_header("Content-Length", str(len(b) if tijelo else os.path.getsize(f))); s.end_headers()
        if tijelo: s.wfile.write(b)

    def log_message(s, *a): pass


if __name__ == "__main__":
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 8095; ThreadingHTTPServer.daemon_threads = True; ThreadingHTTPServer(("127.0.0.1", v), Ruka).serve_forever()
