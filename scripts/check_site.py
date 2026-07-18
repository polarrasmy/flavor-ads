from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.refs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.append(values["id"] or "")
        for key in ("src", "href", "poster"):
            if values.get(key):
                self.refs.append(values[key] or "")


parser = SiteParser()
parser.feed(HTML)
duplicates = sorted({item for item in parser.ids if parser.ids.count(item) > 1})
missing: list[str] = []
for reference in parser.refs:
    if reference.startswith(("#", "mailto:", "tel:", "data:", "javascript:")):
        continue
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc:
        continue
    path = unquote(parsed.path)
    if path and not (ROOT / path).exists():
        missing.append(reference)

banned = [
    "250\">0",
    "120\">0",
    "40\" data-suffix=\"M+",
    "180\" data-suffix=\"%+",
    "Brands that trust our flavor",
    "الحملة جابت ضعف المبيعات",
    "doubled sales in just 3 months",
    "first consultation is free",
    "أول استشارة مجانية",
    "Got it! We'll get back to you soon",
    "You're subscribed!",
    'href="#"',
]
found = [claim for claim in banned if claim in HTML]

assert not duplicates, f"duplicate ids: {duplicates}"
assert not missing, f"missing local references: {missing}"
assert not found, f"unsupported proof remains: {found}"
assert "prefers-reduced-motion" in HTML
assert 'lang="ar" dir="rtl"' in HTML
print(f"PASS: {len(parser.ids)} ids, {len(parser.refs)} references, no banned proof")
