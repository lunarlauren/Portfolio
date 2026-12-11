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

COPY = {
    1: ("Gather", "One place<br>to see the work."),
    2: ("Shape", "A workspace<br>that fits the plan."),
    3: ("Coordinate", "Keep the next<br>handoff visible."),
    4: ("Understand", "Turn activity<br>into insight."),
    5: ("Adapt", "Replan with<br>the team in view."),
}
FNS = {1: scenes.scene_gather, 2: scenes.scene_shape, 3: scenes.scene_handoff, 4: scenes.scene_signals, 5: scenes.scene_adapt}


def stage():
    out = ['<div class="visual-stage" aria-hidden="true">']
    for n in range(1, 6):
        kicker, title = COPY[n]
        active = " is-active" if n == 1 else ""
        out.append(f'<div class="visual-scene{active}" data-visual-scene="{n}">'
                   f'<div class="scene-copy"><p class="visual-kicker">{kicker}</p><h3>{title}</h3></div>'
                   f'{FNS[n]()}</div>')
    out.append("</div>")
    return "\n".join(out)


def put(html, name, body):
    start, end = f"<!-- iso:{name} -->", f"<!-- /iso:{name} -->"
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pat.search(html):
        sys.exit(f"marker iso:{name} not found in {PAGE}")
    return pat.sub(lambda m: f"{start}\n{body}\n{end}", html)


def main():
    html = open(PAGE, encoding="utf-8").read()
    html = put(html, "hero", f'<div class="hero-art-scene" aria-hidden="true">{scenes.scene_hero()}</div>')
    html = put(html, "story", stage())
    open(PAGE, "w", encoding="utf-8").write(html)
    print("updated", os.path.normpath(PAGE))


if __name__ == "__main__":
    main()
