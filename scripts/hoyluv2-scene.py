"""Draw the site scene for Hoylu V2 (laur3n.net/hoyluv2), in V1's style.

WHAT THIS MAKES
    V2 tells the story of one project from pre-design to handover. This script
    draws that project as a full construction-site scene, like V1's drawing
    (/hoylu/, scripts/hoylu-site.py), and writes it into public/hoyluv2/
    index.html as the <g id="life-model"> inside svg.lifecycle-art.

    It reuses V1's own parts, imported from scripts/hoylu-site.py: the line
    style and palette, iso() projection, box(), the tower crane, Hoylu's
    workers (scripts/hoylu-art/figure-*.svg) and machines (/hoylu/img/
    machines.svg). Change those there and both versions follow.

    The same site stays on screen through every chapter; each chapter shows
    one of these layers (V2's CSS picks them by class, see "#life-model
    .model-layer" in index.html):

        step 0  .model-overview      the finished building as a dashed outline
        step 1  .model-plot          survey stakes and four concept zones
        step 2-3 .model-mass         the agreed massing block
        step 4  .model-detail        the open frame with the MEP shaft and routes
        step 5  .model-construction  the site at work; floors rise with data-build
                                     (.build-one/-two/-three/-glass)
        step 6  .model-finish        the glazed building, plaza, trees and people

    It also floats each chapter's planning panel over the scene as a smaller
    card (.life-panel) and points the two callouts of each chapter at the
    scene (ANCHORS below).

HOW TO RUN (from the repo root)
    python3 scripts/hoyluv2-scene.py
    Safe to run again: it replaces its own output.
"""
import importlib.util
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "public" / "hoyluv2" / "index.html"

spec = importlib.util.spec_from_file_location("v1", ROOT / "scripts" / "hoylu-site.py")
v1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v1)          # builds V1's drawing in memory only; writes nothing

# --- V2's camera: same projection, fitted to V2's 720 × 590 drawing ---------
v1.S, v1.OX, v1.OY = 11.0, 330.0, 214.0
v1.MACHINE_WIDTH = {"loader": 92, "excavator": 116}
iso, box, poly, line, g, figure = v1.iso, v1.box, v1.poly, v1.line, v1.g, v1.figure
TOP, LEFT, RIGHT, EDGE, EDGE_SOFT, GRID = v1.TOP, v1.LEFT, v1.RIGHT, v1.EDGE, v1.EDGE_SOFT, v1.GRID
GROUND, GROUND_L, GROUND_R, GLASS = v1.GROUND, v1.GROUND_L, v1.GROUND_R, v1.GLASS
BLUE, CORAL, YELLOW, MINT, LAVENDER, PALE = v1.BLUE, v1.CORAL, v1.YELLOW, v1.MINT, v1.LAVENDER, v1.PALE
GREEN = v1.GREEN
LW = v1.LW

# --- the site, in site units --------------------------------------------------
GX, GY = 32, 24                            # plate
ROAD = 20.5                                # the road runs along the front-left edge, from y = ROAD to GY
BX, BY, BW, BD, FH, NL = 9, 4, 13, 9, 3.0, 4    # building corner, size, floor height, floors
TX, TY = 1.5, 13.4                         # site trailer (construction)
CRANE = (3.5, 6.0, 11.5, 12)                # tower crane: x, y, height, jib (kept clear of the lifecycle stepper)
FIG = 50                                   # workers' drawn height


def P(x, y, z=0):
    return f"{iso(x, y, z)[0]:.1f},{iso(x, y, z)[1]:.1f}"


def quad(a, b, c, d, **kw):
    return poly([a, b, c, d], **kw)


def dashed(points, colour=LAVENDER, sw=1.1, dash="4 3", closed=True):
    d = "M" + " L".join(P(*p) for p in points) + (" Z" if closed else "")
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{sw}" stroke-dasharray="{dash}" stroke-linejoin="round"/>'


def tree(x, y, r=1.1, h=2.2):
    """A round street tree: trunk and a ball crown, in the line style."""
    (bx, by), (tx, ty) = iso(x, y, 0), iso(x, y, h)
    rr = r * v1.S
    return (f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="{rr * .8:.1f}" ry="{rr * .4:.1f}" fill="#0b0e17" opacity=".3"/>'
            f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{EDGE}" stroke-width="{LW}"/>'
            f'<circle cx="{tx:.1f}" cy="{ty - rr * .6:.1f}" r="{rr:.1f}" fill="{LEFT}" stroke="{EDGE}" stroke-width="{LW}"/>'
            f'<path d="M{tx - rr * .55:.1f} {ty - rr * .85:.1f}a{rr * .6:.1f} {rr * .6:.1f} 0 0 1 {rr * .7:.1f} -{rr * .55:.1f}" fill="none" stroke="{LAVENDER}" stroke-width="{LW}" opacity=".7"/>')


def shadow(x, y, dx, dy, length, o=.3):
    return poly([(x, y, 0), (x, y + dy, 0), (x - length, y + dy + length * .25, 0), (x - length, y + length * .25, 0)],
                fill="#0b0e17", extra=f'opacity="{o}"')


# =============================================================================
# Always on screen
# =============================================================================
def ground():
    p = [poly([(0, 0, 0), (GX, 0, 0), (GX, GY, 0), (0, GY, 0)], fill=GROUND, stroke=EDGE_SOFT, sw=1)]
    p.append(poly([(0, GY, 0), (GX, GY, 0), (GX, GY, -1.1), (0, GY, -1.1)], fill=GROUND_L, stroke=EDGE_SOFT, sw=.6))
    p.append(poly([(GX, 0, 0), (GX, GY, 0), (GX, GY, -1.1), (GX, 0, -1.1)], fill=GROUND_R, stroke=EDGE_SOFT, sw=.6))
    for i in range(2, GX, 2): p.append(line((i, 0, 0), (i, ROAD - .6, 0), stroke=GRID, sw=.6))
    for j in range(2, int(ROAD), 2): p.append(line((0, j, 0), (GX, j, 0), stroke=GRID, sw=.6))
    # the road and its kerb along the front-left edge
    p.append(poly([(0, ROAD, .02), (GX, ROAD, .02), (GX, GY, .02), (0, GY, .02)], fill="#1b2134"))
    p.append(poly([(0, ROAD - .6, .03), (GX, ROAD - .6, .03), (GX, ROAD, .03), (0, ROAD, .03)], fill="#38446f", stroke=EDGE_SOFT, sw=.6))
    p.append(f'<path d="M{P(.5, ROAD + 1.75, .04)} L{P(GX - .5, ROAD + 1.75, .04)}" stroke="{GRID}" stroke-width="1.2" stroke-dasharray="6 6"/>')
    # a drafting dimension line along the right edge, as in V1
    a, b = iso(GX + 2, 0, 0), iso(GX + 2, ROAD - .6, 0)
    p.append(f'<g stroke="{EDGE_SOFT}" stroke-width=".8" opacity=".8"><line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>'
             + "".join(line((GX + 1.4, y, 0), (GX + 2.6, y, 0), stroke=EDGE_SOFT, sw=.8) for y in (0, 10, ROAD - .6)) + "</g>")
    # trees at the back of the plot, kept in every phase
    p += [tree(x, y) for x, y in ((1.6, 1.8), (1.6, 5.2), (4.6, 1.6))]
    return g("".join(p), id_="life-ground")


# =============================================================================
# The building, in its states
# =============================================================================
def footprint(z=0):
    return [(BX, BY, z), (BX + BW, BY, z), (BX + BW, BY + BD, z), (BX, BY + BD, z)]


def wireframe():
    top = NL * FH
    c = [dashed(footprint(z), sw=1.1) for z in (0, top)]
    c += [dashed([(x, y, 0), (x, y, top)], closed=False) for x, y, _ in footprint()]
    c += [dashed(footprint(lv * FH), colour=EDGE_SOFT, sw=.8, dash="2 4") for lv in range(1, NL)]
    return "".join(c)


def stakes(points):
    out = []
    for x, y in points:
        out.append(line((x, y, 0), (x, y, 1.4), stroke=EDGE, sw=1.2))
        out.append(poly([(x, y, 1.4), (x + .9, y, 1.15), (x, y, .9)], fill=CORAL, stroke=CORAL, sw=.6))
    return "".join(out)


def mass():
    top = NL * FH
    p = [shadow(BX, BY, BW, BD, 6), box(BX, BY, 0, BW, BD, top, top="#46538a", left="#323d66", right="#283152")]
    for lv in range(1, NL):
        z = lv * FH
        p.append(line((BX, BY + BD, z), (BX + BW, BY + BD, z), stroke=EDGE_SOFT, sw=.8))
        p.append(line((BX + BW, BY, z), (BX + BW, BY + BD, z), stroke=EDGE_SOFT, sw=.8))
    p.append(dashed([(BX + 1, BY + 1, top), (BX + BW - 1, BY + 1, top), (BX + BW - 1, BY + BD - 1, top), (BX + 1, BY + BD - 1, top)],
                    colour=LAVENDER, sw=.8, dash="3 4"))
    return "".join(p)


def slab(lv, cls=""):
    z = lv * FH
    return box(BX, BY, z, BW, BD, .4, top="#46538a", left="#323d66", right="#283152", cls=cls)


def columns(lv):
    z = lv * FH + .4
    out = []
    for cx in (0, 4.2, 8.4, BW - .45):
        for cy in (0, 4.3, BD - .45):
            out.append(box(BX + cx, BY + cy, z, .45, .45, FH - .4, top="#56649e", left="#3e4a7a", right="#323d66", sw=.7))
    return "".join(out)


def frame(levels, roof=True):
    out = []
    for lv in levels:
        out.append(slab(lv) + columns(lv))
    if roof:
        out.append(slab(NL))
    return "".join(out)


def glass_band(lv, cls="", rooms=True):
    """Curtain wall on both front faces of one floor."""
    z0, z1 = lv * FH + .4, (lv + 1) * FH
    fy, fx = BY + BD + .01, BX + BW + .01
    p = [quad((BX, fy, z0), (BX + BW, fy, z0), (BX + BW, fy, z1), (BX, fy, z1), fill=GLASS, stroke=EDGE, sw=LW),
         quad((fx, BY, z0), (fx, BY + BD, z0), (fx, BY + BD, z1), (fx, BY, z1), fill="#3d4d85", stroke=EDGE, sw=LW)]
    p += [line((BX + x, fy, z0), (BX + x, fy, z1), stroke=EDGE, sw=.6) for x in range(2, BW, 2)]
    p += [line((fx, BY + y, z0), (fx, BY + y, z1), stroke=EDGE, sw=.6) for y in (2.25, 4.5, 6.75)]
    p.append(line((BX + .3, fy, z0 + 1.6), (BX + 1.6, fy, z1 - .2), stroke=PALE, sw=.6, extra='opacity=".35"'))   # a glint
    return g("".join(p), cls=cls)


def crane(x, y, height, jib, counter, trolley=.6):
    """V1's tower crane, with its hook and load in .life-crane-load (V2's CSS
    hoists it in chapter 5)."""
    full = v1.crane("life-crane", x, y, height, jib, counter, trolley)
    tx = x + 1 + jib * trolley
    hook = line((tx, y + .5, height + .7), (tx, y + .5, height - 6), sw=LW)
    load = box(tx - .8, y - .3, height - 7.4, 1.6, 1.5, 1.2)
    i = full.index(hook)
    return full[:i] + f'<g class="life-crane-load">{hook}{load}</g>' + full[i + len(hook) + len(load):]


def trailer():
    p = [box(TX, TY, .3, 7.5, 3.2, 3)]
    for i in range(3):
        x0 = TX + .7 + i * 2.2
        p.append(quad((x0, TY + 3.21, 1.5), (x0 + 1.5, TY + 3.21, 1.5), (x0 + 1.5, TY + 3.21, 2.7), (x0, TY + 3.21, 2.7), fill=GLASS, stroke=EDGE, sw=.8))
    p.append(quad((TX + 7.51, TY + .9, .3), (TX + 7.51, TY + 2, .3), (TX + 7.51, TY + 2, 2.6), (TX + 7.51, TY + .9, 2.6), fill="#2b3452", stroke=EDGE, sw=.8))
    return g(shadow(TX, TY, 7.5, 3.2, 2) + "".join(p))


def pallets(x, y):
    return (box(x, y, 0, 1.6, 1.4, .25, top=TOP) + box(x + .1, y + .1, .25, 1.4, 1.2, .8)
            + box(x + 1.9, y + .2, 0, 1.6, 1.4, .25, top=TOP) + box(x + 2, y + .3, .25, 1.4, 1.2, .5))


def fence():
    """Site hoarding along the kerb during construction."""
    y = ROAD - .8
    p = [quad((.6, y, 0), (GX - .6, y, 0), (GX - .6, y, 1.3), (.6, y, 1.3), fill=LEFT, stroke=EDGE, sw=.7, extra='opacity=".85"')]
    p += [line((x, y + .01, 0), (x, y + .01, 1.3), stroke=EDGE_SOFT, sw=.6) for x in range(3, GX - 1, 3)]
    gate = quad((12.5, y + .02, 0), (16.5, y + .02, 0), (16.5, y + .02, 1.3), (12.5, y + .02, 1.3), fill=GROUND_L, stroke=EDGE, sw=.7)
    return "".join(p) + gate


def car(x, y, colour=TOP):
    return g(box(x, y, .3, 3.4, 1.6, .7, top=colour) + box(x + .8, y + .1, 1, 1.8, 1.4, .6, top="#56649e")
             + quad((x + 2.61, y + .15, 1.05), (x + 2.61, y + 1.45, 1.05), (x + 2.61, y + 1.45, 1.55), (x + 2.61, y + .15, 1.55), fill=GLASS, stroke=EDGE, sw=.6))


# =============================================================================
# The layers, one per phase
# =============================================================================
def layer_overview():
    plot = dashed([(BX - 2, BY - 2, 0), (BX + BW + 2, BY - 2, 0), (BX + BW + 2, BY + BD + 2, 0), (BX - 2, BY + BD + 2, 0)],
                  colour=EDGE_SOFT, sw=.9, dash="5 4")
    people = (figure("tablet", 6.2, 17.6, height=FIG, id_="", cls="")
              + figure("tablet", 7.6, 18.4, height=FIG, flip=True))
    return g(plot + wireframe() + people, cls="model-layer model-overview")


def layer_plot():
    plot = [poly(footprint(.02), fill="#2a3352", stroke=LAVENDER, sw=1.3, extra='stroke-dasharray="5 3"')]
    zones = [((BX + .6, BY + .6), 5.2, 3.6, BLUE), ((BX + 6.2, BY + .6), 5.2, 3.6, LAVENDER),
             ((BX + .6, BY + 4.6), 5.2, 3.4, MINT), ((BX + 6.2, BY + 4.6), 5.2, 3.4, CORAL)]
    for (x, y), dx, dy, c in zones:
        plot.append(poly([(x, y, .04), (x + dx, y, .04), (x + dx, y + dy, .04), (x, y + dy, .04)], fill=c, stroke=c, sw=1,
                         extra='fill-opacity=".2"'))
    plot.append(stakes([(BX, BY), (BX + BW, BY), (BX + BW, BY + BD), (BX, BY + BD)]))
    # a surveyor's tripod and the owner and architect walking the plot
    tx, ty = BX + BW + 3, BY + BD + 2.4
    plot += [line((tx, ty, 1.6), (tx + dx, ty + dy, 0), stroke=EDGE, sw=1) for dx, dy in ((-.6, .3), (.5, .5), (.1, -.6))]
    plot.append(box(tx - .3, ty - .3, 1.6, .6, .6, .5))
    people = figure("tablet", BX + 1.5, BY + BD + 3.4, height=FIG) + figure("tablet", BX + 3.1, BY + BD + 4.1, height=FIG, flip=True)
    return g("".join(plot) + people, cls="model-layer model-plot")


def layer_mass():
    people = figure("tablet", 5.2, 17.4, height=FIG) + figure("tablet", 6.7, 18.2, height=FIG, flip=True)
    return g(mass() + people, cls="model-layer model-mass")


def layer_detail():
    p = [shadow(BX, BY, BW, BD, 6, .25), frame(range(NL))]
    # the coordinated MEP shaft (yellow) and two routes off it
    sx, sy = BX + 5, BY + 3.4
    top = NL * FH + .4
    p.append(box(sx, sy, .4, 1.4, 1.4, top - .4, top=YELLOW, left=YELLOW, right=YELLOW, stroke=YELLOW, sw=1)
             .replace('<g ', '<g opacity=".35" ', 1))
    p.append(box(sx, sy, .4, 1.4, 1.4, top - .4, top="none", left="none", right="none", stroke=YELLOW, sw=1))
    for lv, colour, (ex, ey) in ((1, YELLOW, (BX + BW - .8, BY + 1)), (2, GREEN, (BX + 1, BY + BD - .8)), (3, BLUE, (BX + BW - .8, BY + BD - 1))):
        z = lv * FH + 2.4
        p.append(f'<path d="M{P(sx + .7, sy + .7, z)} L{P(ex, sy + .7, z)} L{P(ex, ey, z)}" fill="none" stroke="{colour}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    people = figure("tablet", BX + 2, BY + BD + 3.6, height=FIG) + figure("tablet", BX + 3.6, BY + BD + 4.2, height=FIG, flip=True)
    return g("".join(p) + people, cls="model-layer model-detail")


def layer_construction():
    p = [fence(), trailer(), shadow(BX, BY, BW, BD, 5, .25)]
    p.append(poly(footprint(.03), fill="#232a40", stroke=EDGE, sw=1, extra='stroke-dasharray="4 3"'))     # the dug footprint
    p.append(crane(CRANE[0], CRANE[1], CRANE[2], CRANE[3], 3.5))                                     # behind the building, jib over it
    p.append(g(slab(0) + columns(0) + slab(1), cls="build-level build-one"))
    p.append(g(columns(1) + slab(2), cls="build-level build-two"))
    rebar = "".join(line((BX + cx, BY + cy, 3 * FH + .4), (BX + cx, BY + cy, 3 * FH + 1.5), stroke=LAVENDER, sw=1.1)
                    for cx in (.2, 4.2, 8.2, 11.8) for cy in (.2, 4.5, 8.4))
    p.append(g(columns(2) + slab(3) + rebar, cls="build-level build-three"))
    p.append(g(glass_band(0) + glass_band(1), cls="build-level build-glass"))
    p.append(pallets(BX + BW + 1.4, BY + 1.2))
    p.append(v1.machine("excavator", 27.6, 13.2, "life-excavator"))
    p.append(v1.machine("loader", 27.2, 4.2, "life-loader"))
    crews = (figure("tablet", TX + 9.4, TY + 3.2, height=FIG, flip=True)
             + figure("tablet", TX + 10.6, TY + 4.6, height=FIG)
             + figure("wheelbarrow", BX + 3, BY + BD + 2.6, height=FIG)
             + figure("wheelbarrow", BX + 8.5, BY + BD + 2.2, height=FIG, flip=True)
             + figure("tablet", BX + BW + 2.4, BY + 5.4, height=FIG, flip=True))
    p.append(crews)
    p.append(car(22.5, ROAD + .6))
    return g("".join(p), cls="model-layer model-construction")


def layer_finish():
    top = NL * FH
    p = [shadow(BX, BY, BW, BD, 6, .3)]
    # the plaza in front of the entrance
    p.append(poly([(BX - 1, BY + BD, .02), (BX + BW + 1.5, BY + BD, .02), (BX + BW + 1.5, ROAD - .6, .02), (BX - 1, ROAD - .6, .02)],
                  fill="#38446f", stroke=EDGE_SOFT, sw=.6))
    p += [line((x, BY + BD, .03), (x, ROAD - .6, .03), stroke=EDGE_SOFT, sw=.5) for x in range(BX + 1, BX + BW + 2, 2)]
    for lv in range(NL):
        p.append(slab(lv))
        p.append(glass_band(lv))
    p.append(slab(NL))
    p.append(box(BX + 2, BY + 1.5, top + .4, 3, 2.2, .9))                    # roof plant
    p.append(box(BX + 7.5, BY + 4.5, top + .4, 2.4, 2.4, .6))
    p += [line((BX + 2.5 + i * .6, BY + 1.5, top + 1.3), (BX + 2.5 + i * .6, BY + 3.7, top + 1.3), stroke=EDGE_SOFT, sw=.6) for i in range(4)]
    # entrance canopy and doors on the front-left face
    ex = BX + 4
    p.append(quad((ex, BY + BD + .02, .4), (ex + 2.6, BY + BD + .02, .4), (ex + 2.6, BY + BD + .02, 2.4), (ex, BY + BD + .02, 2.4), fill="#2b3452", stroke=EDGE, sw=.8))
    p.append(box(ex - .4, BY + BD, 2.5, 3.4, 1.6, .2, top=TOP))
    # trees and benches on the plaza, a parked car, and people arriving
    trees = "".join(tree(x, y) for x, y in ((BX - .2, BY + BD + 2.3), (BX + BW + .8, BY + BD + 2.4), (BX + BW + 2.6, BY + 2)))
    people = (figure("tablet", ex + .8, BY + BD + 2.6, height=FIG)
              + figure("tablet", ex + 2.4, BY + BD + 3.2, height=FIG, flip=True)
              + figure("tablet", BX + BW - 1.5, BY + BD + 3.6, height=FIG))
    return g("".join(p) + trees + people + car(24.5, ROAD + .6, colour="#56649e"), cls="model-layer model-finish")


def model():
    body = ground() + layer_overview() + layer_plot() + layer_mass() + layer_detail() + layer_construction() + layer_finish()
    out = f'<g id="life-model">{body}</g>'
    out = re.sub(r'\b(points|d|x|y|x1|y1|x2|y2|cx|cy|r|rx|ry|width|height|transform)="([^"]*)"',
                 lambda m: f'{m.group(1)}="' + re.sub(r"-?\d+\.\d{2,}", lambda n: f"{float(n.group(0)):.1f}", m.group(2)) + '"', out)
    # V1's hairline look: every outline at STROKE_SCALE
    out = re.sub(r'stroke-width="([0-9.]+)"', lambda m: f'stroke-width="{float(m.group(1)) * v1.STROKE_SCALE:g}"', out)
    return out


# =============================================================================
# Callouts and floating panels
# =============================================================================
TOPZ = NL * FH
ANCHORS = {   # chapter → (left callout's point, right callout's point), in site units
    0: ((BX, BY + BD, TOPZ), (BX + BW, BY + BD / 2, TOPZ * .5)),
    1: ((BX + 3, BY + 2.4, 0), (BX + BW - 2.6, BY + 6.3, 0)),
    2: ((BX + 2, BY + BD, TOPZ * .7), (BX + BW, BY + 3, TOPZ * .6)),
    3: ((BX + 2, BY + BD, TOPZ * .7), (BX + BW, BY + 3, TOPZ * .6)),
    4: ((BX + 2, BY + BD, 2 * FH), (BX + 5.7, BY + 3.4, TOPZ + .2)),
    5: ((BX + 3, BY + BD + 2.6, 1.6), (CRANE[0] + 1 + CRANE[3] * .6, CRANE[1] + .5, CRANE[2] - 6.8)),
    6: ((BX, BY + BD, 3 * FH), (BX + 5.3, BY + BD + 1, 2.5)),
}
PANEL_T = "translate(-4.5 146.5) scale(.82)"   # its 676 × 133 box lands at (14, 479)     # the planning panel: smaller, floating at the bottom left
PANEL_SHADOW = ('<filter id="life-panel-shadow" x="-10%" y="-20%" width="120%" height="150%">'
                '<feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#060a14" flood-opacity=".55"/></filter>')


def callouts(state, k):
    (la, ra) = ANCHORS[k]
    lp, rp = iso(*la), iso(*ra)
    paths = list(re.finditer(r'<path d="M([\d.]+) ([\d.]+)L[\d. ]+"', state))
    state = state.replace(paths[0].group(0), f'<path d="M{paths[0].group(1)} {paths[0].group(2)}L{lp[0]:.0f} {lp[1]:.0f}"', 1)
    state = state.replace(paths[1].group(0), f'<path d="M{paths[1].group(1)} {paths[1].group(2)}L{rp[0]:.0f} {rp[1]:.0f}"', 1)
    # a small ring where each line meets the scene
    rings = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="#1a2a40" stroke="{EDGE}" stroke-width="1.2"/>' for x, y in (lp, rp))
    return state.replace('</g>', rings + '</g>', 1) if '<g class="life-annotations">' in state else state


def float_panel(state):
    if 'class="life-panel"' in state:
        state = re.sub(r'<g class="life-panel"[^>]*>', '<g class="life-panel" transform="%s" filter="url(#life-panel-shadow)">' % PANEL_T, state, count=1)
        return state
    i = state.index('<rect x="22" y="405"')
    return state[:i] + f'<g class="life-panel" transform="{PANEL_T}" filter="url(#life-panel-shadow)">' + state[i:-4] + "</g></g>"


def gend(t, i):
    d = 0
    for m in re.finditer(r"<g\b|</g>", t[i:]):
        d += 1 if m.group(0) == "<g" else -1
        if d == 0:
            return i + m.end()


def main():
    html = PAGE.read_text()
    a = html.index('<svg class="lifecycle-art"')
    b = html.index("</svg>", a)
    svg = html[a:b]

    m0 = svg.index('<g id="life-model"')
    svg = svg[:m0] + model() + svg[gend(svg, m0):]

    for k in range(7):
        i = svg.index(f'<g class="life-state" data-life="{k}">')
        j = gend(svg, i)
        state = svg[i:j]
        # drop old rings before re-pointing
        state = re.sub(r'<circle cx="\d+" cy="\d+" r="3" fill="#1a2a40" stroke="[^"]+" stroke-width="1.2"/>', "", state)
        svg = svg[:i] + float_panel(callouts(state, k)) + svg[j:]

    # the framed tagline under the old panel goes: the scene has no frame now
    svg = re.sub(r'<rect x="22" y="545" width="676" height="24"[^>]*/><text x="360" y="561"[^>]*>[^<]*</text>', "", svg)
    if "life-panel-shadow" not in svg.split("</defs>")[0]:
        svg = svg.replace("</defs>", PANEL_SHADOW + "</defs>", 1)
    if 'id="fig-tablet"' not in svg:
        svg = svg.replace("</defs>", v1.figure_symbols() + "</defs>", 1)
    svg = svg.replace(' data-style="v1-line"', "")
    PAGE.write_text(html[:a] + svg + html[b:])
    print(f"Updated {PAGE.relative_to(ROOT)}: scene is {len(model()):,} characters.")


if __name__ == "__main__":
    main()
