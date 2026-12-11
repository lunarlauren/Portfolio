"""Regenerate the isometric illustrations in public/hoylu/index.html.

    python3 scripts/hoylu-iso/build.py

Edit scenes.py (layout) or iso.py (drawing kit), then rerun. The SVGs are
written inline between <!-- iso:NAME --> markers so CSS can animate them.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scenes  # noqa: E402

PAGE = os.path.join(HERE, "..", "..", "public", "hoylu", "index.html")

SCENES = [("hero", scenes.scene_hero), ("gather", scenes.scene_gather), ("shape", scenes.scene_shape),
          ("handoff", scenes.scene_handoff), ("signals", scenes.scene_signals), ("adapt", scenes.scene_adapt)]


def stage():
    out = []
    for n, (name, fn) in enumerate(SCENES):
        active = " is-active" if n == 0 else ""
        hero = " hero-art" if n == 0 else ""
        out.append(f'<div class="stage-scene{hero}{active}" data-scene="{n}">{fn()}</div>')
    return "\n".join(out)


def put(html, name, body):
    start, end = f"<!-- iso:{name} -->", f"<!-- /iso:{name} -->"
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pat.search(html):
        sys.exit(f"marker iso:{name} not found in {PAGE}")
    return pat.sub(lambda m: f"{start}\n{body}\n{end}", html)


def main():
    html = open(PAGE, encoding="utf-8").read()
    html = put(html, "stage", stage())
    open(PAGE, "w", encoding="utf-8").write(html)
    print("updated", os.path.normpath(PAGE))


if __name__ == "__main__":
    main()
