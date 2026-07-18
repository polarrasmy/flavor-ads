#!/usr/bin/env python3
"""Zero-dependency integrity gate for the Flavor static site."""

from __future__ import annotations

import http.server
import re
import threading
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"


class Parser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[tuple[str, str, dict[str, str | None]]] = []
        self.ids: set[str] = set()
        self.meta_assets: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"] or "")
        if tag == "meta" and values.get("property") in ("og:image", "twitter:image") and values.get("content"):
            self.meta_assets.append(values["content"] or "")
        for attribute in ("href", "src"):
            if values.get(attribute):
                self.refs.append((tag, values[attribute] or "", values))


def is_external(url: str) -> bool:
    parts = urlsplit(url)
    return bool(parts.scheme or parts.netloc or url.startswith(("mailto:", "tel:", "data:")))


def check() -> list[str]:
    errors: list[str] = []
    if not INDEX.is_file():
        return ["missing index.html"]
    source = INDEX.read_text(encoding="utf-8")
    parser = Parser()
    parser.feed(source)

    if not re.search(r'<html\s+lang="ar"\s+dir="rtl"', source, re.IGNORECASE):
        errors.append("initial document must be Arabic RTL")
    if "data-ar" not in source or "data-en" not in source:
        errors.append("page must retain paired Arabic and English content")
    for tag, url, attrs in parser.refs:
        if url == "#":
            errors.append(f"placeholder {tag} link is not allowed")
            continue
        if url.startswith("#"):
            if url[1:] not in parser.ids:
                errors.append(f"missing anchor target: {url}")
            continue
        if is_external(url):
            if tag == "a" and attrs.get("target") == "_blank" and "noopener" not in (attrs.get("rel") or "").split():
                errors.append(f"external target=_blank link lacks noopener: {url}")
            continue
        path = urlsplit(url).path.removeprefix("./")
        if path and not (ROOT / path).is_file():
            errors.append(f"missing local {tag} target: {url}")
    for url in parser.meta_assets:
        if not is_external(url) and not (ROOT / urlsplit(url).path.removeprefix("./")).is_file():
            errors.append(f"missing social preview asset: {url}")

    forbidden = ("data-count=", "<!-- TESTIMONIALS -->", "Mohamed Adel", "Sara Mansour", "Ahmed Fouad")
    for marker in forbidden:
        if marker in source:
            errors.append(f"unsupported evidence marker remains: {marker}")
    if "e.target.reset()" in source:
        errors.append("mailto forms must not erase visitor drafts")
    if "prefilled email draft" not in source or "مسودة إيميل مجهّزة" not in source:
        errors.append("forms must describe the mailto result accurately in both languages")
    menu_contracts = (
        'aria-controls="mobileMenu"',
        "requestAnimationFrame(()=>mm.querySelector('.mlink').focus())",
        "if(restoreFocus)requestAnimationFrame(()=>burgerBtn.focus())",
        "if(mm.classList.contains('open'))closeMobileMenu(true)",
        "syncMenuLabels()",
    )
    for contract in menu_contracts:
        if contract not in source:
            errors.append(f"mobile menu focus contract is missing: {contract}")

    scripts = re.findall(r"<script(?:\s[^>]*)?>(.*?)</script>", source, re.DOTALL | re.IGNORECASE)
    if not scripts:
        errors.append("missing inline JavaScript")

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args: object, **kwargs: object) -> None:
            super().__init__(*args, directory=str(ROOT), **kwargs)

        def log_message(self, _format: str, *_args: object) -> None:
            pass

    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{server.server_port}/index.html", timeout=5) as response:
                if response.status != 200 or not response.read():
                    errors.append("unhealthy index HTTP response")
        except (urllib.error.URLError, TimeoutError) as exc:
            errors.append(f"index HTTP request failed: {exc}")
        finally:
            server.shutdown()
            thread.join(timeout=5)
    return errors


def main() -> int:
    errors = check()
    if errors:
        print(f"Static check failed with {len(errors)} error(s):")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Static check passed: bilingual content, links, evidence policy, form safety, and HTTP route are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
