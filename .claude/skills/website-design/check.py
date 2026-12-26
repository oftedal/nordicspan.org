"""Verify the Nordicspan site at desktop and mobile widths.

Usage (from the repository root):
    /tmp/pw/bin/python .claude/skills/website-design/check.py [--out DIR]

Requires Playwright with Chromium (see SKILL.md). Serves the repository on a
local port, unlocks the password gate using the hash in gate.js, and checks
every page listed in sitemap.xml. Exits non-zero if any check fails.
"""
import argparse
import functools
import http.server
import pathlib
import re
import socketserver
import sys
import threading
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[3]
VIEWPORTS = [("desktop", 1280, 900), ("mobile", 390, 844)]


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    handler = functools.partial(Quiet, directory=str(ROOT))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, f"http://127.0.0.1:{httpd.server_address[1]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/tmp/nordicspan-check")
    out = pathlib.Path(ap.parse_args().out)
    out.mkdir(parents=True, exist_ok=True)

    pages = ["/" + urlparse(u).path.lstrip("/") for u in re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text())]
    gate = re.search(r'H = "([0-9a-f]{64})"', (ROOT / "gate.js").read_text())
    httpd, base = serve()
    failures = []

    with sync_playwright() as p:
        browser = p.chromium.launch()

        if gate:
            pg = browser.new_page()
            for path in pages:
                pg.goto(base + path)
                if pg.is_visible("#main"):
                    failures.append(f"gate: {path} is not locked")
            pg.close()

        for tag, w, h in VIEWPORTS:
            ctx = browser.new_context(viewport={"width": w, "height": h})
            pg = ctx.new_page()
            errors = []
            pg.on("pageerror", lambda e: errors.append(str(e)))
            pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
            pg.goto(base + "/")
            if gate:
                pg.evaluate(f"localStorage.setItem('ns-gate', '{gate.group(1)}')")
            for path in pages:
                errors.clear()
                pg.goto(base + path)
                height = pg.evaluate("document.documentElement.scrollHeight")
                overflow = pg.evaluate("document.documentElement.scrollWidth > window.innerWidth")
                contacts = pg.locator("#contact").count()
                name = path.strip("/").replace(".html", "") or "home"
                pg.screenshot(path=str(out / f"{tag}-{name}.png"), full_page=True)
                broken = []
                for href in pg.eval_on_selector_all("a[href]", "els => els.map(e => e.getAttribute('href'))"):
                    if href.startswith(("http", "mailto:", "#")):
                        continue
                    target = href.split("#")[0].lstrip("./") or ""
                    if pg.request.get(f"{base}/{target}").status != 200:
                        broken.append(href)
                status = "ok"
                if overflow:
                    failures.append(f"{tag} {path}: horizontal overflow"); status = "FAIL"
                if broken:
                    failures.append(f"{tag} {path}: broken links {broken}"); status = "FAIL"
                if errors:
                    failures.append(f"{tag} {path}: console errors {errors}"); status = "FAIL"
                if contacts != 1:
                    failures.append(f"{tag} {path}: expected one #contact, found {contacts}"); status = "FAIL"
                print(f"{status:4} {tag:7} {path:18} height={height}px")
            ctx.close()
        browser.close()
    httpd.shutdown()

    print(f"\nScreenshots: {out}")
    if failures:
        print("\nFailures:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("All checks passed.")


if __name__ == "__main__":
    main()
