"""Draw the illustrations for Hoylu V3 (laur3n.net/hoyluv3).

WHAT THIS MAKES
    V3's journey uses V2's site drawing as is (scripts/hoyluv2-site.py, which
    builds on V1's scripts/hoylu-site.py): one project from the first sketch to
    the finished building. This script writes V3's own copy of it, plus:

        svg.close-site   the finished building, for the closing section
        svg.vg-gc / vg-trade / vg-owner / vg-design
                         four small scenes for "Every team. One shared
                         understanding." (general contractors, trade partners,
                         owners, design teams), in the same line style

    It writes only V3 files: public/hoyluv3/index.html (the SVGs, nothing
    else) and public/hoyluv3/img/machines.svg.

HOW TO RUN (from the repo root)
    python3 scripts/hoyluv3-site.py
"""
import importlib.util
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "public" / "hoyluv3" / "index.html"
MACHINES = ROOT / "public" / "hoyluv3" / "img" / "machines.svg"

spec = importlib.util.spec_from_file_location("v2", ROOT / "scripts" / "hoyluv2-site.py")
v2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v2)                 # V2's builder (and, through it, V1's); writes nothing on import
v1 = v2.v1
v1.MACHINES_FILE = "/hoyluv3/img/machines.svg?v=1"
iso, box, poly, line, g, figure = v1.iso, v1.box, v1.poly, v1.line, v1.g, v1.figure
TOP, LEFT, RIGHT, EDGE, EDGE_SOFT, GLASS = v1.TOP, v1.LEFT, v1.RIGHT, v1.EDGE, v1.EDGE_SOFT, v1.GLASS
YELLOW, CORAL, MINT, BLUE, LAVENDER = v1.YELLOW, v1.CORAL, v1.MINT, v1.BLUE, v1.LAVENDER


# =============================================================================
# Team vignettes: a small plot each, drawn at the site's own scale
# =============================================================================
def plot(w, d):
    p = [poly([(0, 0, 0), (w, 0, 0), (w, d, 0), (0, d, 0)], fill=v1.GROUND, stroke=EDGE_SOFT, sw=1),
         poly([(0, d, 0), (w, d, 0), (w, d, -.8), (0, d, -.8)], fill=v1.GROUND_L),
         poly([(w, 0, 0), (w, d, 0), (w, d, -.8), (w, 0, -.8)], fill=v1.GROUND_R)]
    p += [line((i, 0, 0), (i, d, 0), stroke=v1.GRID, sw=.6) for i in range(2, int(w), 2)]
    p += [line((0, j, 0), (w, j, 0), stroke=v1.GRID, sw=.6) for j in range(2, int(d), 2)]
    return "".join(p)


def vignette(cls, w, d, body, top_z):
    """An SVG of a w × d plot with `body` on it, framed to fit."""
    pts = [iso(0, d, -.8), iso(w, 0, -.8), iso(w, d, -.8), iso(0, 0, top_z)]
    x0, x1 = min(p[0] for p in pts) - 6, max(p[0] for p in pts) + 6
    y0, y1 = min(p[1] for p in pts) - 6, max(p[1] for p in pts) + 6
    inner = re.sub(r'\bid="[^"]+"', "", plot(w, d) + body)   # vignettes carry no ids
    return v2.tidy(f'<svg class="vg {cls}" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}" '
                   f'xmlns="http://www.w3.org/2000/svg" focusable="false" aria-hidden="true">{inner}</svg>')


def vg_gc():
    """General contractors: the site trailer with its plan, a tower crane, a supervisor."""
    b = [v1.crane("", 9, 1.5, 10, 5, 2.5, trolley=.7)]
    b.append(box(1, 4.5, .3, 6.5, 2.8, 2.6))
    for i in range(3):
        x0 = 1.6 + i * 2
        b.append(poly([(x0, 7.31, 1.3), (x0 + 1.4, 7.31, 1.3), (x0 + 1.4, 7.31, 2.4), (x0, 7.31, 2.4)], fill=GLASS, stroke=EDGE, sw=.8))
    b.append(figure("tablet", 8.6, 8.4, height=58))
    b.append(figure("tablet", 10, 9.2, height=58, flip=True))
    return vignette("vg-gc", 13, 11, "".join(b), 13)


def vg_trade():
    """Trade partners: a floor going up, a crew with a barrow, materials staged."""
    b = [box(1, 1, 0, 7, 5, .4, top="#46538a", left="#323d66", right="#283152")]
    for cx in (0, 3.3, 6.55):
        for cy in (0, 4.55):
            b.append(box(1 + cx, 1 + cy, .4, .45, .45, 3, top="#56649e", left="#3e4a7a", right="#323d66", sw=.7))
    b.append(box(1, 1, 3.4, 7, 5, .4, top="#46538a", left="#323d66", right="#283152"))
    b.append(box(9, 2, 0, 1.6, 1.4, .25, top=TOP) + box(9.1, 2.1, .25, 1.4, 1.2, .8))
    b.append(figure("wheelbarrow", 6.5, 8.6, height=58))
    b.append(figure("tablet", 9.6, 6.8, height=58, flip=True))
    return vignette("vg-trade", 12, 10, "".join(b), 6)


def vg_owner():
    """Owners: the finished building, and the owner walking it with the contractor."""
    bx, by, bw, bd, fh = 1.5, 1.5, 6, 4.5, 2.4
    b = [box(bx, by, 0, bw, bd, 3 * fh + .3, top="#46538a", left=GLASS, right="#3d4d85")]
    for lv in range(1, 3):
        z = lv * fh
        b.append(line((bx, by + bd, z), (bx + bw, by + bd, z), stroke=EDGE, sw=1))
        b.append(line((bx + bw, by, z), (bx + bw, by + bd, z), stroke=EDGE, sw=1))
    b += [line((bx + x, by + bd + .01, 0), (bx + x, by + bd + .01, 3 * fh), stroke=EDGE, sw=.6) for x in (1.5, 3, 4.5)]
    b += [line((bx + bw + .01, by + y, 0), (bx + bw + .01, by + y, 3 * fh), stroke=EDGE, sw=.6) for y in (1.5, 3)]
    b.append(box(bx + 1, by + 1, 3 * fh + .3, 1.8, 1.4, .6))
    b.append(v2.tree(9.6, 2.2))
    b.append(figure("tablet", 4, 8.6, height=58))
    b.append(figure("tablet", 5.4, 9.3, height=58, flip=True))
    return vignette("vg-owner", 11, 10.5, "".join(b), 3 * fh + 1.2)


def vg_design():
    """Architects and design-build teams: a drawing on the table, the massing model, two designers."""
    x0, y0, w, h = 1, 1, 7, 5
    b = [poly([(x0, y0, .03), (x0 + w, y0, .03), (x0 + w, y0 + h, .03), (x0, y0 + h, .03)], fill="#3a4f9c", stroke="#c9d4ff", sw=1.6)]
    b.append(poly([(x0 + .8, y0 + .8, .05), (x0 + 4.2, y0 + .8, .05), (x0 + 4.2, y0 + 3.4, .05), (x0 + .8, y0 + 3.4, .05)], fill="#46589f", stroke="#eef1ff", sw=2))
    b.append(line((x0 + 2.5, y0 + .8, .05), (x0 + 2.5, y0 + 3.4, .05), stroke="#eef1ff", sw=1.4))
    for (nx, ny, c) in ((x0 + 4.8, y0 + .8, YELLOW), (x0 + 5.6, y0 + 1.2, CORAL), (x0 + 4.9, y0 + 2.2, MINT)):
        b.append(poly([(nx, ny, .07), (nx + .7, ny, .07), (nx + .7, ny + .7, .07), (nx, ny + .7, .07)], fill=c))
    b.append(box(x0 + 1, y0 + 3.6, .05, 2.2, 1.6, 2.6, top="#56649e", left="#3e4a7a", right="#323d66", sw=.8))
    b.append(figure("tablet", 9.2, 4.6, height=58, flip=True))
    b.append(figure("tablet", 6.4, 8.4, height=58))
    return vignette("vg-design", 11, 9.5, "".join(b), 4)


VIGNETTES = {"gc": vg_gc, "trade": vg_trade, "owner": vg_owner, "design": vg_design}


def main():
    MACHINES.parent.mkdir(exist_ok=True)
    MACHINES.write_text('<svg xmlns="http://www.w3.org/2000/svg"><!-- Generated by scripts/hoyluv3-site.py from '
                        'scripts/hoylu-art/machine-*.svg: do not edit by hand. --><defs>' + v1.machine_symbols() + '</defs></svg>')
    html = PAGE.read_text()
    html, n = re.subn(r'<svg class="site" viewBox.*?</svg>', lambda m: v2.build_site(), html, count=1, flags=re.S)
    assert n == 1, 'no <svg class="site"> in the V3 page'
    html = re.sub(r'<svg class="close-site".*?</svg>', lambda m: v2.build_closing(), html, count=1, flags=re.S)
    for key, fn in VIGNETTES.items():
        svg = fn()
        if f"<!--vignette:{key}-->" in html:
            html = html.replace(f"<!--vignette:{key}-->", svg, 1)
        else:
            html = re.sub(rf'<svg class="vg vg-{key}".*?</svg>', lambda m: svg, html, count=1, flags=re.S)
    PAGE.write_text(html)
    print(f"Updated {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
