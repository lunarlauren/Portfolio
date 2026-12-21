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

    Like V1, each chapter also shows Hoylu at work in the scene: a small,
    wordless plan board (top right) whose coloured tasks are tied by dashed
    lines to the part of the site they plan, and ONE short label (LABELS).
    V2's older in-drawing words (lifecycle stepper, chapter titles, callouts,
    planning panels, caption) are removed; the chapter copy tells the story.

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
VIEW_W, VIEW_H, MARGIN = 720, 590, 14
v1.S, v1.OX, v1.OY = 13.0, 0.0, 0.0        # fit_camera() sets the origin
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
# Camera and clean-up
# =============================================================================
def fit_camera():
    """Centre the scene in the drawing: its extremes are the plate's corners
    (with its edge), the crane's top and the back trees."""
    v1.OX = v1.OY = 0.0
    cx, cy, ch, jib = CRANE
    pts_ = [iso(0, 0, 3.4), iso(GX, 0, -1.1), iso(GX, GY, -1.1), iso(0, GY, -1.1),
            iso(cx - 3.5, cy, ch + 3.4), iso(cx + 1 + jib, cy, ch + 1.5), iso(GX + 2.6, 0, 0)]
    xs, ys = [p[0] for p in pts_], [p[1] for p in pts_]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    scale = min((VIEW_W - 2 * MARGIN) / w, (VIEW_H - 2 * MARGIN) / h)
    v1.S *= scale
    v1.OX, v1.OY = 0.0, 0.0
    pts_ = [iso(0, 0, 3.4), iso(GX, 0, -1.1), iso(GX, GY, -1.1), iso(0, GY, -1.1),
            iso(cx - 3.5, cy, ch + 3.4), iso(cx + 1 + jib, cy, ch + 1.5), iso(GX + 2.6, 0, 0)]
    xs, ys = [p[0] for p in pts_], [p[1] for p in pts_]
    v1.OX = (VIEW_W - (max(xs) - min(xs))) / 2 - min(xs)
    v1.OY = (VIEW_H - (max(ys) - min(ys))) / 2 - min(ys)


def strip_text(svg):
    """Remove every visible word from the drawing (its <title> and <desc>
    stay for screen readers)."""
    m0 = svg.index('<g id="life-model"')
    end = gend(svg, m0)
    head, model_, tail = svg[:m0], svg[m0:end], svg[end:]
    # before the model: the frame, "PROJECT LIFECYCLE", the stepper line and nodes
    head = re.sub(r'<rect x="12" y="12" width="696" height="566"[^>]*/>', "", head)
    head = re.sub(r'<text x="40" y="42"[^>]*>PROJECT LIFECYCLE</text>', "", head)
    head = re.sub(r'<path d="M56 69L665 69"[^>]*/>', "", head)
    while '<g class="life-node"' in head:
        i = head.index('<g class="life-node"')
        head = head[:i] + head[gend(head, i):]
    # after it: each chapter's title, callouts and planning panel, and the tagline bar
    while '<g class="life-state"' in tail:
        i = tail.index('<g class="life-state"')
        tail = tail[:i] + tail[gend(tail, i):]
    tail = re.sub(r'<rect x="22" y="545" width="676" height="24"[^>]*/>\s*<text x="360" y="561"[^>]*>[^<]*</text>', "", tail)
    tail = re.sub(r'<filter id="life-panel-shadow".*?</filter>', "", tail)
    head = re.sub(r'<filter id="life-panel-shadow".*?</filter>', "", head)
    return head + model_ + tail


# =============================================================================
# Hoylu in the scene: one plan board and one short label per chapter
# =============================================================================
# The board floats in the sky at the top right, like V1's plan above the
# trailer. Its tasks are wordless coloured bars; dashed lines tie them to the
# part of the site they plan. Each chapter's board and label sit in
# <g class="life-state" data-life="k">, which V2's CSS shows one at a time.
BD_X, BD_Y, BD_W, BD_H = 474, 40, 232, 124      # the board, in drawing pixels
LABELS = {
    0: (LAVENDER, "One plan, concept to handover"),
    1: (BLUE, "Every option on one board"),
    2: (YELLOW, "Design steps in sequence"),
    3: (GREEN, "Owner and bidders, one plan"),
    4: (YELLOW, "Each task tied to its route"),
    5: (GREEN, "Done on site, updated in the plan"),
    6: (GREEN, "Every issue closed and signed off"),
}
CHIPS = {"blue": v1.UI_BLUE, "green": v1.UI_GREEN, "yellow": v1.COMMITTED, "coral": v1.UI_CORAL,
         "teal": v1.UI_TEAL, "lav": "#c9c4fb"}


def board_frame(cols=0):
    x, y, w, h = BD_X, BD_Y, BD_W, BD_H
    p = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{v1.UI_COL}" stroke="{v1.UI_LINE}" stroke-width="1.2"/>',
         f'<path d="M{x} {y + 16} V{y + 7} a7 7 0 0 1 7 -7 H{x + w - 7} a7 7 0 0 1 7 7 V{y + 16} Z" fill="{v1.UI_BG}"/>']
    p += [f'<circle cx="{x + 10 + i * 8}" cy="{y + 8}" r="2.2" fill="{c}"/>' for i, c in enumerate((CORAL, YELLOW, GREEN))]
    p.append(f'<rect x="{x + w - 46}" y="{y + 5.5}" width="36" height="5" rx="2.5" fill="{v1.UI_PANEL}"/>')
    for k in range(1, cols):
        cx = x + 8 + k * (w - 16) / cols
        p.append(f'<line x1="{cx:.1f}" y1="{y + 22}" x2="{cx:.1f}" y2="{y + h - 6}" stroke="{v1.UI_PANEL}" stroke-width="1"/>')
    return "".join(p)


def task(x, y, w, chip, cls="", h=9):
    """A wordless Hoylu task: tinted body, a solid tab and a status notch."""
    c = CHIPS[chip]
    k = f' class="{cls}"' if cls else ""
    return (f'<g{k}><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="2" fill="{v1.tint(c, .5)}"/>'
            f'<rect class="tk-tab" x="{x:.1f}" y="{y:.1f}" width="3.2" height="{h}" rx="1.5" fill="{c}"/>'
            f'<rect x="{x + 6:.1f}" y="{y + h / 2 - 1:.1f}" width="{max(4, w * .45):.1f}" height="2" rx="1" fill="{v1.UI_PANEL}" opacity=".55"/></g>')


def link(x0, y0, site_pt, colour=EDGE, ring=True):
    """A dashed line from a board task to a point on site, with a ring there."""
    x1, y1 = iso(*site_pt)
    out = (f'<path d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" fill="none" stroke="{colour}" stroke-width="1.1" '
           f'stroke-dasharray="3 4" stroke-linecap="round" class="life-flow"/>')
    if ring:
        out += (f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="5" fill="{colour}" opacity=".18"/>'
                f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.6" fill="{v1.UI_BG}" stroke="{colour}" stroke-width="1.3"/>')
    return out


def label(k):
    colour, text = LABELS[k]
    w = 30 + len(text) * 8.1
    x, y = BD_X + BD_W - w, BD_Y - 35
    return (f'<g class="scene-label"><rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="27" rx="13.5" fill="{v1.UI_BG}" stroke="{EDGE_SOFT}" stroke-width="1"/>'
            f'<circle cx="{x + 14:.1f}" cy="{y + 13.5}" r="3.8" fill="{colour}"/>'
            f'<text x="{x + 24:.1f}" y="{y + 18.4}" font-size="14" font-weight="700" fill="#fff">{text}</text></g>')


def rows(n, top=None, gap=14):
    top = BD_Y + 26 if top is None else top
    return [top + i * gap for i in range(n)]


def state(k, content):
    return f'<g class="life-state scene-state" data-life="{k}">{content}{label(k)}</g>'


def chapter_states():
    x0, xw = BD_X + 10, BD_W - 20
    L = BD_X                                             # links leave from the board's left edge
    out = []

    # 0 · one plan across the whole life of the building: six phases, work spanning them
    p = [board_frame()]
    seg = xw / 6
    phase = ("lav", "blue", "teal", "yellow", "green", "green")
    p += [f'<rect x="{x0 + i * seg + 1:.1f}" y="{BD_Y + 24}" width="{seg - 2:.1f}" height="5" rx="2.5" fill="{CHIPS[c]}"/>' for i, c in enumerate(phase)]
    for r, (a, b, c) in zip(rows(6, BD_Y + 36, 13.5), ((0, 1.6, "lav"), (1, 2.4, "blue"), (1.8, 3.2, "teal"), (2.6, 4.4, "yellow"), (3.8, 5.6, "green"), (5, 6, "green"))):
        p.append(task(x0 + a * seg, r, (b - a) * seg - 2, c))
    p.append(link(L, BD_Y + 60, (BX + BW, BY, NL * FH), LAVENDER))
    out.append(state(0, "".join(p)))

    # 1 · concept options as sticky notes, each tied to its zone on the plot
    p = [board_frame()]
    notes = [("blue", (BX + 3.2, BY + 2.4, 0)), ("lav", (BX + 8.8, BY + 2.4, 0)),
             ("teal", (BX + 3.2, BY + 6.3, 0)), ("coral", (BX + 8.8, BY + 6.3, 0))]
    line_col = {"blue": BLUE, "lav": LAVENDER, "teal": MINT, "coral": CORAL}
    for i, (c, pt) in enumerate(notes):
        nx, ny = x0 + 6 + (i % 2) * 52, BD_Y + 28 + (i // 2) * 46
        p.append(f'<rect x="{nx}" y="{ny}" width="42" height="38" rx="3" fill="{CHIPS[c] if c != "teal" else v1.UI_TEAL}" opacity=".9"/>'
                 f'<rect x="{nx + 6}" y="{ny + 9}" width="26" height="3" rx="1.5" fill="{v1.UI_BG}" opacity=".35"/>'
                 f'<rect x="{nx + 6}" y="{ny + 16}" width="18" height="3" rx="1.5" fill="{v1.UI_BG}" opacity=".35"/>')
        p.append(link(nx, ny + 19, pt, line_col[c]))
    for j, (dx, dy) in enumerate(((122, 30), (162, 44), (128, 76), (170, 92))):
        p.append(f'<rect x="{BD_X + dx}" y="{BD_Y + dy}" width="30" height="24" rx="3" fill="{v1.UI_PANEL}"/>')
    out.append(state(1, "".join(p)))

    # 2 · design steps in order, each waiting on the last, landing on the massing
    p = [board_frame()]
    steps = [(0, 60, "blue"), (56, 64, "yellow"), (116, 70, "green")]
    for r, (a, w, c) in zip(rows(3, BD_Y + 34, 28), steps):
        p.append(task(x0 + a, r, w, c, h=12))
    for (a, w, _), (b, _, _), r in zip(steps, steps[1:], rows(2, BD_Y + 34, 28)):
        p.append(f'<path d="M{x0 + a + w:.1f} {r + 6} h6 v22 h{b - a - w - 6:.1f}" fill="none" stroke="{LAVENDER}" stroke-width="1.1" stroke-dasharray="2 3"/>')
    p.append(link(x0 + 116, BD_Y + 96, (BX + BW, BY + 3, NL * FH * .6), YELLOW))
    out.append(state(2, "".join(p)))

    # 3 · the owner's side and the bidder's side of the same plan
    p = [board_frame(cols=2)]
    half = (BD_W - 16) / 2
    for r in rows(5, BD_Y + 28, 18):
        p.append(task(x0, r, half - 16, "blue"))
        p.append(task(x0 + half + 2, r, half - 16, "green"))
    my = BD_Y + 62
    p.append(f'<path d="M{x0 + half - 12:.1f} {my} h18 m-4 -3 l4 3 l-4 3" fill="none" stroke="{BLUE}" stroke-width="1.3"/>'
             f'<path d="M{x0 + half + 8:.1f} {my + 18} h-18 m4 -3 l-4 3 l4 3" fill="none" stroke="{GREEN}" stroke-width="1.3"/>')
    p.append(link(L, BD_Y + 46, (5.9, 17.8, 4.2), BLUE))                    # to the owner's people
    p.append(link(L, BD_Y + 98, (BX + BW, BY + 4, NL * FH * .55), GREEN))  # to the building being bid
    out.append(state(3, "".join(p)))

    # 4 · a pull plan whose three tasks are the three routes in the frame
    p = [board_frame()]
    sx, sy = BX + 5, BY + 3.4
    routes = [("yellow", YELLOW, (BX + BW - .8, sy + .7, 1 * FH + 2.4)),
              ("green", GREEN, (BX + 1, BY + BD - .8, 2 * FH + 2.4)),
              ("blue", BLUE, (BX + BW - .8, BY + BD - 1, 3 * FH + 2.4))]
    for i, (r, (c, colour, pt)) in enumerate(zip(rows(3, BD_Y + 32, 30), routes)):
        p.append(task(x0 + i * 52, r, 96, c, h=12))
        p.append(link(x0 + i * 52, r + 6, pt, colour))
    out.append(state(4, "".join(p)))

    # 5 · the week's work: each floor's task turns green as the floor is built
    p = [board_frame(cols=5)]
    for i, r in enumerate(rows(3, BD_Y + 28, 24)):
        p.append(task(x0 + i * 40, r, 92, "yellow", cls=f"wk wk-{i + 1}", h=12))
    mx, my = x0, BD_Y + BD_H - 18
    p.append(f'<rect x="{mx}" y="{my}" width="{xw}" height="6" rx="3" fill="{v1.UI_PANEL}"/>'
             f'<rect class="wk-meter" x="{mx}" y="{my}" width="{xw}" height="6" rx="3" fill="{v1.UI_GREEN}"/>')
    p.append(link(L, BD_Y + 46, (BX + BW, BY + BD / 2, 3 * FH), GREEN))           # to the floor going up
    fx, fy = iso(BX + 8.5, BY + BD + 2.2, 4.2)                                      # from the crew's tablet
    p.append(f'<path d="M{fx:.1f} {fy:.1f}Q{(fx + L) / 2:.1f} {fy - 40:.1f} {L:.1f} {BD_Y + 98}" fill="none" stroke="{GREEN}" stroke-width="1.1" stroke-dasharray="3 4" class="life-flow"/>')
    out.append(state(5, "".join(p)))

    # 6 · handover issues moving to done, pinned to where they are on the building
    p = [board_frame(cols=3)]
    colw = (BD_W - 16) / 3
    cards = [(0, ["coral"]), (1, ["yellow", "yellow"]), (2, ["green", "green", "green"])]
    for col, cs in cards:
        for j, c in enumerate(cs):
            p.append(task(BD_X + 12 + col * colw, BD_Y + 26 + j * 26, colw - 10, c, h=18))
    p.append(link(BD_X + 12, BD_Y + 35, (BX + 5.3, BY + BD, 2.2), CORAL))               # the entrance doors
    for pt in ((BX + BW, BY + 2.5, 2.5 * FH), (BX + 2.5, BY + BD, 3.5 * FH)):
        x, y = iso(*pt)
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{GREEN}" opacity=".2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{v1.UI_BG}" stroke="{GREEN}" stroke-width="1.3"/>')
    out.append(state(6, "".join(p)))
    return "".join(out)


CSS_START, CSS_END = "/* hoyluv2-scene:start */", "/* hoyluv2-scene:end */"
CSS = CSS_START + """
/* Written by scripts/hoyluv2-scene.py. The week's plan in chapter 5 turns
   green floor by floor as the building rises (data-build 0, 1, 2). */
.wk :is(rect){transition:fill .45s ease}
.wk-meter{transform-box:fill-box;transform-origin:left;transform:scaleX(.2);transition:transform .6s ease}
.lifecycle-stage[data-build="1"] .wk-meter{transform:scaleX(.55)}
.lifecycle-stage[data-build="2"] .wk-meter{transform:scaleX(.9)}
.lifecycle-stage[data-build="0"] .wk-1 .tk-tab,
.lifecycle-stage[data-build="1"] :is(.wk-1,.wk-2) .tk-tab,
.lifecycle-stage[data-build="2"] :is(.wk-1,.wk-2,.wk-3) .tk-tab{fill:#9af371}
.lifecycle-stage[data-build="0"] .wk-1 > rect:first-child,
.lifecycle-stage[data-build="1"] :is(.wk-1,.wk-2) > rect:first-child,
.lifecycle-stage[data-build="2"] :is(.wk-1,.wk-2,.wk-3) > rect:first-child{fill:#cdf9b8}
@media(prefers-reduced-motion:reduce){.wk :is(rect),.wk-meter{transition:none}}
""" + CSS_END



def gend(t, i):
    d = 0
    for m in re.finditer(r"<g\b|</g>", t[i:]):
        d += 1 if m.group(0) == "<g" else -1
        if d == 0:
            return i + m.end()


def main():
    fit_camera()
    html = PAGE.read_text()
    a = html.index('<svg class="lifecycle-art"')
    b = html.index("</svg>", a)
    svg = html[a:b]

    m0 = svg.index('<g id="life-model"')
    svg = svg[:m0] + model() + svg[gend(svg, m0):]

    svg = strip_text(svg)
    svg = svg + chapter_states()
    if 'id="fig-tablet"' not in svg:
        svg = svg.replace("</defs>", v1.figure_symbols() + "</defs>", 1)
    svg = svg.replace(' data-style="v1-line"', "")
    html = html[:a] + svg + html[b:]
    html = re.sub(r'\s*<figcaption class="lifecycle-caption">[^<]*</figcaption>', "", html)
    if CSS_START in html:
        html = html[:html.index(CSS_START)] + CSS + html[html.index(CSS_END) + len(CSS_END):]
    else:
        html = html.replace("</style>", CSS + "\n</style>", 1)
    PAGE.write_text(html)
    print(f"Updated {PAGE.relative_to(ROOT)}: scene is {len(model()):,} characters.")


if __name__ == "__main__":
    main()
