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

SCENES = [("hero", scenes.scene_hero), ("plans", scenes.scene_plans), ("styles", scenes.scene_styles),
          ("greenlight", scenes.scene_greenlight), ("rain", scenes.scene_rain), ("untangle", scenes.scene_untangle),
          ("reports", scenes.scene_reports)]


def stage():
    """Backdrop + scenes, all sharing one viewBox so the diorama never moves."""
    svgs = [("backdrop", scenes.scene_backdrop())] + [(name, fn()) for name, fn in SCENES]
    boxes = [list(map(float, re.search(r'viewBox="([^"]+)"', svg).group(1).split())) for _, svg in svgs]
    x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes)
    x1 = max(b[0] + b[2] for b in boxes); y1 = max(b[1] + b[3] for b in boxes)
    w, h = x1 - x0, y1 - y0
    ar = 820 / 720
    if w / h > ar:
        nh = w / ar; y0 -= (nh - h) / 2; h = nh
    else:
        nw = h * ar; x0 -= (nw - w) / 2; w = nw
    vb = f'viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}"'
    out = [f'<div class="stage-backdrop">{re.sub(r"viewBox=\"[^\"]+\"", vb, svgs[0][1], count=1)}</div>']
    for n, (name, svg) in enumerate(svgs[1:]):
        active = " is-active" if n == 0 else ""
        hero = " hero-art" if n == 0 else ""
        out.append(f'<div class="stage-scene{hero}{active}" data-scene="{n}">{re.sub(r"viewBox=\"[^\"]+\"", vb, svg, count=1)}</div>')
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
