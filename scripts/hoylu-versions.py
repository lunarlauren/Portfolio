"""Keep the draft bar the same on every version of the Hoylu concept.

Every Hoylu concept page starts with a bar: "You are viewing an old draft. Go
to version [dropdown]" (or "the latest draft" on the newest). VERSIONS below is
the one list of versions; this script rewrites the bar on every page from it.

Add a version: add it to VERSIONS (and set LATEST), then run
    python3 scripts/hoylu-versions.py
from the repo root.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSIONS = [
    ("hoylu", "V1 · Visual construction collaboration"),
    ("hoyluv2", "V2 · Project lifecycle story"),
    ("hoyluv3", "V3 · Homepage"),
    ("hoyluv4", "V4 · V1 plus a lifecycle section"),
    ("hoyluv5", "V5 · Homepage playground, updated hourly"),
]
LATEST = "hoyluv5"


def bar(current):
    opts = "".join(f'<option value="/{slug}/"{" selected" if slug == current else ""}>{name}</option>' for slug, name in VERSIONS)
    msg = "You are viewing the latest draft." if current == LATEST else "You are viewing an old draft."
    return (f'<div class="draft-bar" role="region" aria-label="Draft versions">\n'
            f'    <p>{msg} <label for="draft-version">Go to version</label>\n'
            f'      <select id="draft-version" onchange="if(this.value)location.href=this.value">{opts}</select></p>\n'
            f'  </div>')


for slug, _ in VERSIONS:
    page = ROOT / "public" / slug / "index.html"
    html = page.read_text()
    html, n = re.subn(r'<div class="draft-bar".*?</div>', lambda m: bar(slug), html, count=1, flags=re.S)
    assert n == 1, f"no draft bar in {page}"
    page.write_text(html)
    print("updated", page.relative_to(ROOT))
