#!/usr/bin/env python3
"""Mechanical integrity checks for the WI public homepage."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")

class Structure(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.tags: list[str] = []
        self.images: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append(tag)
        values = {key: value or "" for key, value in attrs}
        if "id" in values:
            self.ids.add(values["id"])
        if tag == "img":
            self.images.append(values)

parser = Structure()
parser.feed(HTML)

required_phrases = [
    "designs, deploys, and operates secure personalised agents",
    "existing software, channels, devices, and model preferences",
    "monitor, maintain, adapt, secure, govern, and audit",
    "Request a mapping session",
]
required_ids = {"top", "how-it-works", "operating-model", "governance", "main-content"}
prohibited = [
    "open design",
    "paperclip",
    "nexu-io",
    "api.github.com",
    "static.workflow-intelligence.io",
    "/_astro/",
    "github.com",
    "robots, mascots",
]

errors: list[str] = []
for phrase in required_phrases:
    if phrase.lower() not in HTML.lower():
        errors.append(f"missing required service language: {phrase!r}")
for section_id in sorted(required_ids - parser.ids):
    errors.append(f"missing section id: {section_id}")
for term in prohibited:
    if term in HTML.lower():
        errors.append(f"prohibited scaffold/reference found in homepage: {term!r}")
if "main" not in parser.tags:
    errors.append("missing <main> landmark")
if "header" not in parser.tags or "footer" not in parser.tags:
    errors.append("missing header or footer landmark")
for image in parser.images:
    if not image.get("alt"):
        errors.append("image without alt text")

css = ROOT / "assets" / "wi-homepage.css"
if not css.is_file():
    errors.append("missing same-origin homepage stylesheet")
if "http://" in HTML or "https://" in HTML.replace("https://workflow-intelligence.io/", ""):
    errors.append("unexpected remote resource reference in homepage")

if errors:
    print("WI homepage integrity check: FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("WI homepage integrity check: PASS")
print(f"- HTML: {len(HTML.encode('utf-8'))} bytes")
print(f"- required sections: {', '.join(sorted(required_ids))}")
print("- scaffold, remote asset, and foreign-brand checks: clear")
