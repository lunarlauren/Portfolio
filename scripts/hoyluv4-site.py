"""Draw the lifecycle illustrations for Hoylu V4 (laur3n.net/hoyluv4).

WHAT THIS MAKES
    V4 is V1's page, unchanged, plus one section ("One project. Every phase.",
    section#lifecycle) that explains Hoylu across the construction project
    lifecycle from Marius's customer-journey document. This script draws its
    five small pictures of the same building at each phase, in V1's line
    style, and writes them into public/hoyluv4/index.html as
    svg.ph-pre, ph-schem, ph-detail, ph-build, ph-hand.

    The site drawing itself (svg.site) is V1's, copied as is.

HOW TO RUN (from the repo root)
    python3 scripts/hoyluv4-site.py
"""
import importlib.util
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "public" / "hoyluv4" / "index.html"

spec = importlib.util.spec_from_file_location("v2", ROOT / "scripts" / "hoyluv2-site.py")
v2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v2)                 # V2's helpers, built on V1's; writes nothing on import
v1 = v2.v1
iso, box, poly, line, figure = v1.iso, v1.box, v1.poly, v1.line, v1.figure
EDGE, EDGE_SOFT, GLASS, TOP = v1.EDGE, v1.EDGE_SOFT, v1.GLASS, v1.TOP
YELLOW, CORAL, MINT, BLUE, LAVENDER, GREEN = v1.YELLOW, v1.CORAL, v1.MINT, v1.BLUE, v1.LAVENDER, v1.GREEN

W, D = 12, 10                       # every phase sits on the same plot…
BX, BY, BW, BD, FH = 3, 2.5, 6, 4.5, 2.2     # …with the same footprint
TOPZ = 3 * FH + .3


def plot():
    p = [poly([(0, 0, 0), (W, 0, 0), (W, D, 0), (0, D, 0)], fill=v1.GROUND, stroke=EDGE_SOFT, sw=1),
         poly([(0, D, 0), (W, D, 0), (W, D, -.8), (0, D, -.8)], fill=v1.GROUND_L),
         poly([(W, 0, 0), (W, D, 0), (W, D, -.8), (W, 0, -.8)], fill=v1.GROUND_R)]
    p += [line((i, 0, 0), (i, D, 0), stroke=v1.GRID, sw=.6) for i in range(2, W, 2)]
    p += [line((0, j, 0), (W, j, 0), stroke=v1.GRID, sw=.6) for j in range(2, D, 2)]
    return "".join(p)


def frame_svg(cls, body, label):
    pts = [iso(0, D, -.8), iso(W, 0, -.8), iso(W, D, -.8), iso(0, 0, 0), iso(BX, BY, TOPZ + 5)]
    x0, x1 = min(p[0] for p in pts) - 6, max(p[0] for p in pts) + 6
    y0, y1 = min(p[1] for p in pts) - 4, max(p[1] for p in pts) + 6
    inner = re.sub(r'\bid="[^"]+"', "", plot() + body)
    return v2.tidy(f'<svg class="ph {cls}" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}" xmlns="http://www.w3.org/2000/svg" '
                   f'role="img" aria-label="{label}">{inner}</svg>')


def foot(z=.03):
    return [(BX, BY, z), (BX + BW, BY, z), (BX + BW, BY + BD, z), (BX, BY + BD, z)]


def ph_pre():
    b = [poly([(BX - 1, BY - 1, .03), (BX + BW + 1, BY - 1, .03), (BX + BW + 1, BY + BD + 1, .03), (BX - 1, BY + BD + 1, .03)],
              fill="none", stroke=CORAL, sw=1.2, extra='stroke-dasharray="5 4"')]
    b.append(poly(foot(.04), fill="#e6ebf7", stroke="#c9d4ff", sw=1, extra='fill-opacity=".12"'))
    b.append(v2.path([(BX + .5, BY + .6, .05), (BX + 3, BY + .4, .05), (BX + 3.2, BY + 3.8, .05), (BX + .6, BY + 3.9, .05), (BX + .45, BY + .7, .05)], stroke="#c9d4ff", sw=1.2))
    b.append(v2.path([(BX + 3.6, BY + .8, .05), (BX + 5.6, BY + 1.4, .05), (BX + 5.4, BY + 3.6, .05), (BX + 3.7, BY + 3.4, .05)], stroke="#c9d4ff", sw=1.2, extra='stroke-dasharray="3 2"'))
    for x, y, c in ((BX + 1, BY + 4.6, YELLOW), (BX + 1.9, BY + 4.9, CORAL), (BX + 4.4, BY + 4.5, MINT), (BX + 5.2, BY + 4.8, BLUE)):
        b.append(poly([(x, y, .06), (x + .7, y, .06), (x + .7, y + .7, .06), (x, y + .7, .06)], fill=c))
    b.append(figure("tablet", BX + .6, BY + BD + 2.4, height=56) + figure("tablet", BX + BW + 1.4, BY + 3, height=56, flip=True))
    return frame_svg("ph-pre", "".join(b), "The plot before anything is built: a site boundary, concept sketches and sticky notes")


def ph_schem():
    b = [box(BX, BY, 0, BW, BD, TOPZ, top="#46538a", left="#323d66", right="#283152", sw=1.1)]
    for lv in (1, 2):
        z = lv * FH
        b.append(line((BX, BY + BD, z), (BX + BW, BY + BD, z), stroke=EDGE_SOFT, sw=.8))
        b.append(line((BX + BW, BY, z), (BX + BW, BY + BD, z), stroke=EDGE_SOFT, sw=.8))
    b.append(poly([(BX + .6, BY + .6, TOPZ), (BX + BW - .6, BY + .6, TOPZ), (BX + BW - .6, BY + BD - .6, TOPZ), (BX + .6, BY + BD - .6, TOPZ)],
                  fill="none", stroke=LAVENDER, sw=.8, extra='stroke-dasharray="3 3"'))
    b.append(figure("tablet", BX + BW + 1.6, BY + BD + 1.2, height=56, flip=True))
    return frame_svg("ph-schem", "".join(b), "The same footprint as a massing model")


def floors(n, cols_up_to, slab=True, mep=False):
    out = []
    for lv in range(n):
        z = lv * FH
        out.append(box(BX, BY, z, BW, BD, .3, top="#46538a", left="#323d66", right="#283152"))
        if lv < cols_up_to:
            for cx in (0, BW / 2 - .2, BW - .4):
                for cy in (0, BD - .4):
                    out.append(box(BX + cx, BY + cy, z + .3, .4, .4, FH - .3, top="#56649e", left="#3e4a7a", right="#323d66", sw=.7))
        if mep and lv < n - 1:
            zz = z + 1.4
            out.append(v2.path([(BX + 2.8, BY + 2, zz), (BX + BW - .6, BY + 2, zz), (BX + BW - .6, BY + .6, zz)], stroke=YELLOW, sw=2))
            out.append(v2.path([(BX + 2.8, BY + 2.2, zz - .2), (BX + 2.8, BY + BD - .6, zz - .2), (BX + .6, BY + BD - .6, zz - .2)], stroke=MINT, sw=1.6))
    return out


def ph_detail():
    b = floors(4, 3, mep=True)
    b.append(box(BX + 2.4, BY + 1.6, .3, .8, .8, 3 * FH, top=YELLOW, left=YELLOW, right=YELLOW, stroke=YELLOW, sw=.8).replace("<g ", '<g opacity=".35" ', 1))
    return frame_svg("ph-detail", "".join(b), "The design model opened up: floors, columns, a service shaft and its routes")


def ph_build():
    b = [v1.crane("", BX + BW + 1.6, BY - 1, 9, 4, 2, trolley=.4)]
    b += floors(3, 2)
    b += [line((BX + cx, BY + cy, 2 * FH + .3), (BX + cx, BY + cy, 2 * FH + 1.2), stroke=LAVENDER, sw=1) for cx in (.2, BW / 2, BW - .2) for cy in (.2, BD - .2)]
    b.append(box(.6, BY + BD + 1.2, 0, 1.4, 1.2, .25, top=TOP) + box(.7, BY + BD + 1.3, .25, 1.2, 1, .7))
    b.append(figure("wheelbarrow", BX + 2, BY + BD + 2.4, height=56) + figure("tablet", BX + BW + 1, BY + BD + 1.6, height=56, flip=True))
    return frame_svg("ph-build", "".join(b), "Construction: floors going up under a tower crane, with crews on site")


def ph_hand():
    b = [box(BX, BY, 0, BW, BD, TOPZ, top="#46538a", left=GLASS, right="#3d4d85")]
    for lv in (1, 2):
        z = lv * FH
        b.append(line((BX, BY + BD + .01, z), (BX + BW, BY + BD + .01, z), stroke=EDGE, sw=1))
        b.append(line((BX + BW + .01, BY, z), (BX + BW + .01, BY + BD, z), stroke=EDGE, sw=1))
    b += [line((BX + x, BY + BD + .01, 0), (BX + x, BY + BD + .01, TOPZ), stroke=EDGE, sw=.6) for x in (1.5, 3, 4.5)]
    b += [line((BX + BW + .01, BY + y, 0), (BX + BW + .01, BY + y, TOPZ), stroke=EDGE, sw=.6) for y in (1.5, 3)]
    b.append(box(BX + 1, BY + 1, TOPZ, 1.6, 1.2, .5))
    b.append(v2.tree(BX + BW + 2, BY + .6) + v2.tree(BX - 1.2, BY + BD + 1.6))
    b.append(figure("tablet", BX + 2.2, BY + BD + 2, height=56) + figure("tablet", BX + 3.5, BY + BD + 2.6, height=56, flip=True))
    return frame_svg("ph-hand", "".join(b), "The finished building, with the owner and contractor walking it")


PHASES = {"pre": ph_pre, "schem": ph_schem, "detail": ph_detail, "build": ph_build, "hand": ph_hand}


def main():
    html = PAGE.read_text()
    for key, fn in PHASES.items():
        svg = fn()
        if f"<!--phase:{key}-->" in html:
            html = html.replace(f"<!--phase:{key}-->", svg, 1)
        else:
            html, n = re.subn(rf'<svg class="ph ph-{key}".*?</svg>', lambda m: svg, html, count=1, flags=re.S)
            assert n == 1, key
    PAGE.write_text(html)
    print(f"Updated {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
