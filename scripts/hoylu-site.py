"""Draw the construction site for the Hoylu concept page (laur3n.net/hoylu).

WHAT THIS MAKES
    One isometric drawing of a construction site in Hoylu's own visual style
    (navy solids with blue outlines, like its "How to Hoylu" art): a ground
    plate, a five-floor building, two tower cranes, a site trailer with a
    floating plan panel, a concrete mixer, a track loader, a pickup, crews and
    Hoylu's people, weather, a look-ahead plan board with six raised task bars,
    and two collaborators' cursors. It is written straight into
    public/hoylu/index.html, replacing the previous drawing (the <svg> whose
    class is "site").

    Everything is vector line art with ONE outline weight (LW); the workers'
    outlines are scaled so they match it at their drawn size. The workers are Hoylu's own,
    cut from its crane illustration (scripts/hoylu-art/figure-*.svg) and
    restyled to the same outline; the only picture is Hoylu's mobile task list
    on the foreman's phone (public/hoylu/img/task-list-mobile.webp).

    The page never swaps drawings. The same drawing stays on screen through the
    whole story, and each chapter shows, hides, recolours or moves its parts:
        styles.css §11   what each chapter shows (by the ids and classes below)
        script.js        the camera, the card layouts, the sticky note, labels

HOW TO RUN (from the repo root)
    python3 scripts/hoylu-site.py
    Then reload the page. Nothing else needs building.

COORDINATES
    Things are placed in SITE UNITS on the ground plate, as (x, y, z):

                 x →  (runs down and to the right on screen)
          ↙ y         (runs down and to the left)
          z ↑         (straight up)

    The plate is GX × GY = 34 × 26 units; one unit is S = 13 drawing pixels
    along each axis. iso(x, y, z) turns a site point into a point in the
    drawing (viewBox 1000 × 820). The plan board floats up and to the left of
    the site on the same axes (PB_X, PB_Y, PB_Z), so task bars can slide from
    the board onto the building's floors. Cursors and the phone are placed
    straight in drawing pixels.

LAYERS (back to front) — the ids styles.css and script.js rely on
    #ground          the site plate, its grid and a dimension line
    #shadows         soft shadows of the building, trailer, vehicles, cranes
    #pour            the concrete pour bay (front right)
    #pour-stop       coral fill over the pour bay: "pour stopped" (chapter 4)
    #crane-a         tower crane behind the building
    #building        .level.lv0 … .lv4: each floor's slab, rooms (.zone) and
                     columns (.cols); .glazing on the lower two floors
    #progress        later glazing (.glazing-late / -final), .rebar, Level 2's
                     status band (.zone-flag) and the clash glow (.zone-conflict)
    #crane-b         tower crane in front of the building
    #trailer         the site trailer
    #trailer-board   the small "The plan" panel above the trailer (.tb-live bar)
    #loader #mixer #pickup   vehicles
    #people          Hoylu's workers; #foreman (with tablet) and #next-crew
                     (drywall) are the ones the story moves
    #phone-ui        Hoylu's mobile task list, beside the foreman (chapters 3-4)
    #weather         .storm sky, .rain drops (.drop), clouds (chapter 4)
    #sheet           the "Level 2 · Look-ahead" plan board: .lanes (one per
                     trade), .formats (four ways to plan, chapter 2) and
                     .reports (insight columns, chapter 6)
    #signal          the dashed pulse from the foreman's phone to the panel
    #cards           six task bars #c1…#c6 (.bar-top/-side/-end faces,
                     .bar-label, .bar-check, .bar-flag) and #deps (arrows)
    #cursors         #cur-ana and #cur-dev (chapter 5)

DATA FOR script.js (stored on the SVG as data-blueprint)
    layouts   where the six bars sit in each arrangement (LAYOUTS below)
    links     the dependency arrows for each board layout (LINKS below)
    anchors   named points labels can be pinned to (ANCHORS below)

COMMON EDITS
    Rename a task ............. CARDS (label and bar length)
    Change a bar arrangement .. GRID_LAYOUTS (lane and start); script.js picks one per chapter
    Move or add a person ...... layer_people() (figures: FIGURES and scripts/hoylu-art)
    Rain amount ............... RAIN_DROPS
    Colours ................... the palette constants just below
"""
import json
import math
import pathlib
import random
import re


# =============================================================================
# Projection and palette
# =============================================================================
S = 13.0                                  # drawing pixels per site unit
COS30, SIN30 = math.cos(math.radians(30)), 0.5
OX, OY = 470, 300                         # where site point (0, 0, 0) lands in the drawing
W, H = 1000, 820                          # the drawing's viewBox

# Hoylu brand colours (as in Hoylu's "How to Hoylu" art)
BLUE, CORAL, YELLOW, MINT, WHITE = "#6082fa", "#fa607b", "#ffd000", "#5fd3b5", "#fafbff"
LAVENDER, PALE = "#a3b5fc", "#e6ebf7"

# The dark line style: navy solids with blue outlines
TOP, LEFT, RIGHT = "#3e4a76", "#2d375a", "#222a45"     # the three visible faces of a solid
EDGE = "#86a0ff"                          # outlines (bright enough to read on navy: 4.5:1+)
EDGE_SOFT = "#6a82d8"                     # quieter outlines (ground, board plate)
GROUND, GROUND_L, GROUND_R = "#323c62", "#1f263b", "#181e30"   # the plate tops and edges
LANE, GRID = "#3d4870", "#4b5a8c"         # plan-board lanes and grid lines
PANEL, PANEL_EDGE, PANEL_L, PANEL_R = "#252d43", "#707585", "#161a26", "#11141e"   # floating panels
GLASS = "#4a5c99"                         # window panes
INK = "#1b2236"                           # dark text on light bars
LINE_TEXT = "#9aa4bf"                     # the grey "text lines" on panels

# Site layout, in site units
GX, GY = 34, 26                           # ground plate size
BX, BY, BW, BD, FH = 9, 5, 12, 9, 3.4     # building: corner x, y; width; depth; floor height
PX, PY = 22, 15                           # pour bay corner (8 × 7 units)
TX, TY = 2, 17                            # site trailer corner (9 × 3.6 units)

# The look-ahead plan board (#sheet): a plate floating up and to the left of the site
PB_X, PB_Y, PB_Z = -23, 7, 12             # back corner of the plate, and its height
PB_LX, PB_LY, PB_T = 19.2, 11.4, .5       # size along x and y, and thickness
PB_HEAD = 2.4                             # header strip (title and weeks) at the back
LANE_D = 1.5                              # depth of each lane (one per task)
BAR_X0 = PB_X + 1.6                       # where bars can start (after the lane tabs)
BAR_SPAN = 17.4                           # room for bars along x (eight "weeks" of 2.175)
BAR_W, BAR_H = 1.0, .55                   # task bar depth and height

# The small "The plan" panel floating above the trailer
TP_X, TP_Y, TP_Z, TP_LX, TP_LY = TX + .5, TY + .2, 6.2, 8, 3.2

# The task bars: id, label and length in site units. script.js moves them;
# styles.css colours them by status.
CARDS = [("c1", "Framing", 4.4), ("c2", "Pour slab", 4.0), ("c3", "Electrical", 4.8),
         ("c4", "Plumbing", 4.4), ("c5", "Drywall", 4.4), ("c6", "Inspection", 4.2)]
LANE_TAB = {"c1": LAVENDER, "c2": PALE, "c3": CORAL, "c4": BLUE, "c5": MINT, "c6": YELLOW}   # each trade's colour tab

RAIN_DROPS = 120                          # chapter 4's rain
RAIN_SEED = 4                             # fixed, so the drops land in the same places every run

# Hoylu's workers, cut from Hoylu's crane illustration (public/hoylu/img/figure-*.svg):
# each figure's size in its own units and the point that stands on the ground (fractions)
FIGURES = {
    "tablet":      (.62, .98),    # a site lead with a tablet
    "wheelbarrow": (.3, .97),     # a labourer with a wheelbarrow
}
# (Hoylu's art also has workers reading drawings and two planners at a table;
#  their fine drawing detail turns into a blur at this size, so they're left out.)
LW = 1          # every outline in the drawing is this wide (in drawing units; the camera scales all alike)
FIG_HEIGHT = 64  # workers are drawn about this tall, so their outlines are scaled to match LW


# =============================================================================
# Drawing helpers
# =============================================================================
def iso(x, y, z=0):
    """Site point (x, y, z) → drawing point (px, py)."""
    return (OX + (x - y) * COS30 * S, OY + (x + y) * SIN30 * S - z * S)


def rel(u, v, w=0):
    """A site-unit offset (u, v, w) → a drawing-pixel offset (for things drawn at their own origin)."""
    return ((u - v) * COS30 * S, (u + v) * SIN30 * S - w * S)


def pts(*points):
    """Site points → an SVG points="…" list."""
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (iso(*p) for p in points))


def rpts(*points):
    """Offsets (u, v, w) → an SVG points="…" list, relative to an origin."""
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (rel(*p) for p in points))


def poly(points, cls="", fill=None, stroke=None, sw=None, extra=""):
    """A flat polygon through site points."""
    a = [f'points="{pts(*points)}"']
    if cls: a.append(f'class="{cls}"')
    if fill: a.append(f'fill="{fill}"')
    if stroke: a.append(f'stroke="{stroke}"')
    if sw: a.append(f'stroke-width="{sw}"')
    return f'<polygon {" ".join(a)} {extra}/>'


def rect_on_plane(x, y, z, dx, dy, **kw):
    """A flat rectangle lying on the plane at height z."""
    return poly([(x, y, z), (x + dx, y, z), (x + dx, y + dy, z), (x, y + dy, z)], **kw)


def line(p, q, stroke=EDGE, sw=1, cls="", extra=""):
    """A straight line between two site points."""
    (a, b), (c, d) = iso(*p), iso(*q)
    k = f' class="{cls}"' if cls else ""
    return f'<line{k} x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def box(x, y, z, dx, dy, dz, top=TOP, left=LEFT, right=RIGHT, stroke=EDGE, sw=1, cls=""):
    """A solid block from corner (x, y, z), dx × dy × dz units. The three
    visible faces: top, left (the +y side, facing down-left) and right (the
    +x side, facing down-right)."""
    t = poly([(x, y, z + dz), (x + dx, y, z + dz), (x + dx, y + dy, z + dz), (x, y + dy, z + dz)], fill=top)
    l = poly([(x, y + dy, z), (x + dx, y + dy, z), (x + dx, y + dy, z + dz), (x, y + dy, z + dz)], fill=left)
    r = poly([(x + dx, y, z), (x + dx, y + dy, z), (x + dx, y + dy, z + dz), (x + dx, y, z + dz)], fill=right)
    k = f' class="{cls}"' if cls else ""
    return f'<g{k} stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round">{l}{r}{t}</g>'


def plate(x, y, z, dx, dy, t, top=GROUND, left=GROUND_L, right=GROUND_R, stroke=EDGE_SOFT, sw=1, cls=""):
    """A thin plate whose top is at height z (the plan boards and panels)."""
    k = f' class="{cls}"' if cls else ""
    return (f'<g{k}>' + poly([(x, y + dy, z), (x + dx, y + dy, z), (x + dx, y + dy, z - t), (x, y + dy, z - t)], fill=left)
            + poly([(x + dx, y, z), (x + dx, y + dy, z), (x + dx, y + dy, z - t), (x + dx, y, z - t)], fill=right)
            + poly([(x, y, z), (x + dx, y, z), (x + dx, y + dy, z), (x, y + dy, z)], fill=top, stroke=stroke, sw=sw, extra='stroke-linejoin="round"')
            + '</g>')


def g(content, cls="", id_="", extra=""):
    """Wrap content in a <g> group with an optional id and class."""
    a = (f' id="{id_}"' if id_ else "") + (f' class="{cls}"' if cls else "") + (f" {extra}" if extra else "")
    return f"<g{a}>{content}</g>"


def text_on_plane(x, y, z, words, size=9, fill=PALE, weight=700, cls="", anchor_rel=False):
    """Text lying flat on a horizontal plane, reading along +x (like labels
    printed on Hoylu's isometric boards). (x, y, z) is the start of the baseline;
    with anchor_rel the point is an offset from the parent's origin."""
    px, py = rel(x, y, z) if anchor_rel else iso(x, y, z)
    k = f' class="{cls}"' if cls else ""
    return (f'<text{k} transform="matrix({COS30:.4f} .5 {-COS30:.4f} .5 {px:.1f} {py:.1f})" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{words}</text>')


def figure_symbols():
    """Hoylu's workers as reusable <symbol>s, restyled to the drawing's one
    outline colour and weight (numbers rounded to keep the page light)."""
    out = []
    for name in FIGURES:
        src = (pathlib.Path(__file__).resolve().parent / "hoylu-art" / f"figure-{name}.svg").read_text()
        vb = re.search(r'viewBox="([^"]+)"', src).group(1)
        inner = src[src.index(">", src.index("<svg")) + 1:src.rindex("</svg>")]
        inner = re.sub(r"ns0:|xmlns(:ns0)?=\"[^\"]*\"", "", inner)
        inner = re.sub(r"(-?\d+\.\d{2,})", lambda m: f"{float(m.group(1)):.1f}", inner)
        inner = re.sub(r"stroke:#[0-9a-fA-F]{6}", f"stroke:{EDGE}", inner)
        vh = float(vb.split()[3])
        inner = re.sub(r"stroke-width:[\d.]+px", f"stroke-width:{LW * vh / FIG_HEIGHT:.2f}px", inner)   # same weight as everything else once scaled
        out.append(f'<symbol id="fig-{name}" viewBox="{vb}">{inner}</symbol>')
    return "".join(out)


FIG_SIZE = {}   # filled in from the files' viewBoxes


def figure(name, x, y, z=0, height=64, flip=False, id_="", cls=""):
    """Place one of Hoylu's workers so their feet stand on site point (x, y, z)."""
    if name not in FIG_SIZE:
        src = (pathlib.Path(__file__).resolve().parent / "hoylu-art" / f"figure-{name}.svg").read_text()
        _, _, vw, vh = map(float, re.search(r'viewBox="([^"]+)"', src).group(1).split())
        FIG_SIZE[name] = (vw, vh)
    vw, vh = FIG_SIZE[name]
    fx, fy = FIGURES[name]
    w = height * vw / vh
    px, py = iso(x, y, z)
    m = " scale(-1 1)" if flip else ""
    use = f'<use href="#fig-{name}" x="{-fx * w:.1f}" y="{-fy * height:.1f}" width="{w:.1f}" height="{height:.1f}"/>'
    return g(use, cls=cls, id_=id_, extra=f'transform="translate({px:.1f} {py:.1f}){m}"')


def front_window(x0, z, width=3.4):
    """A glass panel on the building's front-left face (the +y side)."""
    y = BY + BD + .01
    return poly([(x0, y, z + .3), (x0 + width, y, z + .3), (x0 + width, y, z + FH - .7), (x0, y, z + FH - .7)], fill=GLASS, stroke=EDGE, sw=.8)


def side_window(y0, z, depth=3.9):
    """A glass panel on the building's front-right face (the +x side)."""
    x = BX + BW + .01
    return poly([(x, y0, z + .3), (x, y0 + depth, z + .3), (x, y0 + depth, z + FH - .7), (x, y0, z + FH - .7)], fill=GLASS, stroke=EDGE, sw=.8)


def check_mark(cx, cy, r=6.5, fill=MINT, cls=""):
    """Hoylu's round status check, upright on screen."""
    k = f' class="{cls}"' if cls else ""
    return (f'<g{k}><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="#1a2030" stroke-width="1"/>'
            f'<polyline points="{cx - r*.45:.1f},{cy:.1f} {cx - r*.1:.1f},{cy + r*.35:.1f} {cx + r*.5:.1f},{cy - r*.35:.1f}" fill="none" stroke="{WHITE}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g>')


def flat_bar(x, y, z, dx, dy, dz, top, left, right, cls="", extra=""):
    """A small raised bar (Hoylu's task shape) without an outline."""
    k = f' class="{cls}"' if cls else ""
    return (f'<g{k} {extra}>' + poly([(x, y + dy, z), (x + dx, y + dy, z), (x + dx, y + dy, z + dz), (x, y + dy, z + dz)], fill=left)
            + poly([(x + dx, y, z), (x + dx, y + dy, z), (x + dx, y + dy, z + dz), (x + dx, y, z + dz)], fill=right)
            + poly([(x, y, z + dz), (x + dx, y, z + dz), (x + dx, y + dy, z + dz), (x, y + dy, z + dz)], fill=top) + '</g>')


BAR_COLOURS = {   # top, front, end faces — Hoylu's three shades of each colour
    "blue": (BLUE, "#4f6edb", "#4159b8"), "coral": (CORAL, "#d9506a", "#b9425a"), "mint": (MINT, "#43b398", "#348f7a"),
    "pale": (PALE, "#b9c2da", "#98a2be"), "lavender": (LAVENDER, "#8597e0", "#6f80c4"), "muted": ("#46517a", "#363f60", "#2c3450"),
    "yellow": (YELLOW, "#e0b800", "#c29f00"),
}


def bar(x, y, z, length, colour="blue", depth=.6, height=.3, cls="", extra=""):
    return flat_bar(x, y, z, length, depth, height, *BAR_COLOURS[colour], cls=cls, extra=extra)


# =============================================================================
# Layers, back to front. Each function returns one top-level group.
# =============================================================================
def defs():
    """Gradients and Hoylu's workers, used by the layers."""
    return ('<defs>' + figure_symbols() +
            '<radialGradient id="stormg"><stop offset="0" stop-color="#0b1020" stop-opacity=".62"/><stop offset=".7" stop-color="#0b1020" stop-opacity=".4"/><stop offset="1" stop-color="#0b1020" stop-opacity="0"/></radialGradient>'
            '</defs>')


def layer_ground():
    """The site plate, styled like Hoylu's plan boards: a navy slab with a
    faint 2-unit grid and a drafting dimension line along its front edge."""
    p = [poly([(0, 0, 0), (GX, 0, 0), (GX, GY, 0), (0, GY, 0)], fill=GROUND, stroke=EDGE_SOFT, sw=1)]
    p.append(poly([(0, GY, 0), (GX, GY, 0), (GX, GY, -1.2), (0, GY, -1.2)], fill=GROUND_L))   # front-left edge
    p.append(poly([(GX, 0, 0), (GX, GY, 0), (GX, GY, -1.2), (GX, 0, -1.2)], fill=GROUND_R))   # front-right edge
    for i in range(2, GX, 2): p.append(line((i, 0, 0), (i, GY, 0), stroke=GRID, sw=.6))
    for j in range(2, GY, 2): p.append(line((0, j, 0), (GX, j, 0), stroke=GRID, sw=.6))
    a, b = iso(0, GY + 2.2, 0), iso(GX, GY + 2.2, 0)
    p.append(f'<g class="dims" stroke="{EDGE_SOFT}" stroke-width=".8" fill="none" opacity=".8"><line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>'
             + "".join(line((x, GY + 1.6, 0), (x, GY + 2.8, 0), stroke=EDGE_SOFT, sw=.8) for x in (0, 10, 20, 34)) + '</g>')
    return g("".join(p), id_="ground")


def shadow(x, y, dx, dy, length):
    """A soft shadow under a dx × dy footprint, cast `length` units toward -x
    (the light comes from the upper right)."""
    return poly([(x, y, 0), (x, y + dy, 0), (x - length, y + dy + length * .25, 0), (x - length, y + length * .25, 0)], fill="#0b0e17", extra='opacity=".35"') + \
           poly([(x, y, 0), (x + dx, y, 0), (x + dx, y + dy, 0), (x, y + dy, 0)], fill="#0b0e17", extra='opacity=".25"')


def layer_shadows():
    return g(shadow(9, 5, 12, 9, 7)            # building
             + shadow(2, 17, 9, 3.6, 2.4)      # trailer
             + shadow(1, 23.2, 4.6, 2.1, 1.2), # pickup
             id_="shadows")


def layer_pour():
    """The concrete pour bay: a dashed outline, the wet concrete and float lines."""
    return g(poly([(PX, PY, 0), (PX + 8, PY, 0), (PX + 8, PY + 7, 0), (PX, PY + 7, 0)], fill="#232a40", stroke=EDGE, sw=1, extra='stroke-dasharray="4 3"')
             + poly([(PX, PY, .05), (PX + 8, PY, .05), (PX + 8, PY + 7, .05), (PX, PY + 7, .05)], cls="pour-fill", fill="#46517a")
             + "".join(line((PX + i, PY, .1), (PX + i, PY + 7, .1), stroke="#5a6690", sw=.6) for i in range(2, 8, 2)), id_="pour")


def layer_pour_stop():
    """Coral over the pour bay, shown in chapter 4 when rain stops the pour."""
    return g(poly([(PX, PY, .07), (PX + 8, PY, .07), (PX + 8, PY + 7, .07), (PX, PY + 7, .07)], cls="pour-stop", fill=CORAL), id_="pour-stop")


def layer_building():
    """Five floors (.level.lv0 = ground floor … lv4 = roof, still framing) on a
    BW × BD footprint, in the dark line style. Each floor is a slab; Levels 2
    and 3 (lv1, lv2) carry four rooms (.zone) that the tasks belong to; columns
    (.cols) stand between floors. Chapter 1 lifts the floors apart."""
    levels = []
    for lv in range(5):
        z = lv * FH
        parts = [box(BX, BY, z, BW, BD, .45, top="#46538a", left="#323d66", right="#283152", cls="slab")]
        top = z + .46
        if lv in (1, 2):
            rooms = [("za", BX + .6, BY + .6, 5.2, 3.8), ("zb", BX + 6.2, BY + .6, 5.2, 3.8),
                     ("zc", BX + .6, BY + 4.8, 5.2, 3.6), ("zd", BX + 6.2, BY + 4.8, 5.2, 3.6)]
            for zid, x0, y0, dx, dy in rooms:
                parts.append(poly([(x0, y0, top), (x0 + dx, y0, top), (x0 + dx, y0 + dy, top), (x0, y0 + dy, top)],
                                  cls=f"zone zone-{zid} lv{lv}", fill="#3a4673", stroke=EDGE_SOFT, sw=.8))
            parts.append(line((BX + 6, BY + .3, top), (BX + 6, BY + BD - .3, top), stroke=EDGE, sw=1.2))      # interior walls
            parts.append(line((BX + .3, BY + 4.5, top), (BX + BW - .3, BY + 4.5, top), stroke=EDGE, sw=1.2))
        if lv < 4:   # columns up to the next floor (the roof has none above it)
            cols = []
            for cx in (0, 4, 8, 12):
                for cy in (0, 4.5, 9):
                    x, y = BX + min(cx, BW - .5), BY + min(cy, BD - .5)
                    cols.append(box(x, y, z + .45, .5, .5, FH - .45, top="#56649e", left="#3e4a7a", right="#323d66", sw=.7))
            parts.append(g("".join(cols), cls="cols"))
        levels.append(g("".join(parts), cls=f"level lv{lv}", extra=f'data-level="{lv}"'))
    glaze = []   # glass on the two lowest floors, both front faces
    for lv in (0, 1):
        z = lv * FH + .45
        glaze += [front_window(BX + .3 + i * 4, z) for i in range(3)]
        glaze += [side_window(BY + .3 + i * 4.5, z) for i in range(2)]
    return g("".join(levels) + g("".join(glaze), cls="glazing"), id_="building")


def layer_progress():
    """How far the building has come: glass on Levels 3-4 (.glazing-late, shown
    in chapter 6) and the roof (.glazing-final), rebar on the roof, Level 2's
    status band on the front face (.zone-flag: yellow in progress, green once
    the field marks it done) and the coral clash glow on the side (.zone-conflict)."""
    late = []
    for lv, cls in ((2, "glazing-late"), (3, "glazing-late"), (4, "glazing-final")):
        z = lv * FH + .45
        late += [f'<g class="{cls}">' + front_window(BX + .3 + i * 4, z) + '</g>' for i in range(3)]
        late += [f'<g class="{cls}">' + side_window(BY + .3 + i * 4.5, z) + '</g>' for i in range(2)]
    rebar = "".join(line((BX + cx, BY + cy, 4 * FH + .45), (BX + cx, BY + cy, 4 * FH + 1.6), stroke=LAVENDER, sw=1.1)
                    for cx in (0.2, 4.2, 8.2, 11.8) for cy in (0.2, 4.7, 8.8))
    fy, z0, z1 = BY + BD + .02, FH + .5, 2 * FH - .1        # Level 2's band on the front face
    flag = poly([(BX, fy, z0), (BX + 6, fy, z0), (BX + 6, fy, z1), (BX, fy, z1)], cls="zone-flag", fill=YELLOW)
    flag_b = poly([(BX + 6, fy, z0), (BX + 12, fy, z0), (BX + 12, fy, z1), (BX + 6, fy, z1)], cls="zone-flag zone-flag-b", fill=BLUE)
    sx = BX + 12.02                                         # the clash glow on the side face
    clash = poly([(sx, BY, z0), (sx, BY + 9, z0), (sx, BY + 9, z1), (sx, BY, z1)], cls="zone-conflict", fill=CORAL)
    return g("".join(late) + g(rebar, cls="rebar") + flag + flag_b + clash, id_="progress")


def layer_trailer():
    """The site trailer, front left: windows on its long face, a door, a step."""
    p = [box(TX, TY, .3, 9, 3.6, 3.2)]
    for i in range(3):
        x0 = TX + .8 + i * 2.6
        p.append(poly([(x0, TY + 3.61, 1.6), (x0 + 1.9, TY + 3.61, 1.6), (x0 + 1.9, TY + 3.61, 2.9), (x0, TY + 3.61, 2.9)], fill=GLASS, stroke=EDGE, sw=.8))
    p.append(poly([(TX + 9.01, TY + 1, .3), (TX + 9.01, TY + 2.2, .3), (TX + 9.01, TY + 2.2, 2.8), (TX + 9.01, TY + 1, 2.8)], fill="#2b3452", stroke=EDGE, sw=.8))   # door
    p.append(box(TX + 9.2, TY + .9, 0, 1.2, 1.4, .3, sw=.7))                                  # step
    return g("".join(p), id_="trailer")


def layer_trailer_board():
    """"The plan": a small floating panel above the trailer (Hoylu's panel
    style), where the foreman's update lands in chapters 0 and 3 (.tb-live
    turns green). A post connects it to the trailer roof."""
    x, y, z = TP_X, TP_Y, TP_Z
    roof, under = iso(TX + 4.5, TY + 1.8, 3.5), iso(TX + 4.5, TY + 1.8, z - .3)
    p = [f'<line x1="{roof[0]:.1f}" y1="{roof[1]:.1f}" x2="{under[0]:.1f}" y2="{under[1]:.1f}" stroke="{EDGE}" stroke-width="1.6"/>',
         plate(x, y, z, TP_LX, TP_LY, .3, top=PANEL, left=PANEL_L, right=PANEL_R, stroke=PANEL_EDGE),
         rect_on_plane(x + .15, y + .15, z + .01, TP_LX - .3, .35, fill=BLUE),               # header strip
         text_on_plane(x + .5, y + 1.25, z + .02, "The plan", size=8.5, fill=PALE)]
    for i, (x0, w, cls, colour) in enumerate(((3.6, 3.2, "tb-bar", BLUE), (4.4, 3.2, "tb-bar tb-live", YELLOW), (1.4, 3.0, "tb-bar", BLUE))):
        p.append(rect_on_plane(x + x0, y + 1.05 + i * .7, z + .03, w, .42, cls=cls, fill=colour))
    return g("".join(p), id_="trailer-board")


def crane(id_, x, y, height, jib, counter, trolley=.62):
    """A tower crane at (x, y), in the line style of Hoylu's crane art: a
    lattice mast `height` units tall, a lattice jib reaching `jib` units toward
    +x, a counter-jib and counterweight toward -x, ties from the mast top, and
    a load hanging `trolley` of the way along the jib."""
    w, top = 1.0, height
    p = [box(x, y, 0, w, w, height)]                                            # mast
    for k in range(0, int(height), 2):                                          # lattice on both faces
        p.append(line((x, y + w, k), (x + w, y + w, k + 2), sw=LW))
        p.append(line((x + w, y, k), (x + w, y + w, k + 2), sw=LW))
    p.append(box(x - .25, y - .25, top, 1.5, 1.5, 1.2))                        # cab
    p.append(box(x + w, y + .25, top + .7, jib, .5, .5))                        # jib
    for k in range(int(jib)):
        p.append(line((x + w + k, y + .75, top + .7), (x + w + k + 1, y + .75, top + 1.2), sw=LW))
    p.append(box(x - counter, y + .25, top + .7, counter, .5, .5))             # counter-jib
    p.append(box(x - counter, y + .05, top - .2, 1.7, .9, 1))                  # counterweight
    p.append(line((x + .5, y + .5, top + 3.4), (x + w + jib * .9, y + .5, top + 1.2), sw=LW))   # ties
    p.append(line((x + .5, y + .5, top + 3.4), (x - counter + .4, y + .5, top + 1.2), sw=LW))
    p.append(line((x + .5, y + .5, top + 1.2), (x + .5, y + .5, top + 3.4), sw=LW))
    tx = x + w + jib * trolley                                                  # hook and load
    p.append(line((tx, y + .5, top + .7), (tx, y + .5, top - 6), sw=LW))
    p.append(box(tx - .8, y - .3, top - 7.4, 1.6, 1.5, 1.2))
    return g("".join(p), id_=id_, cls="crane")


def layer_vehicles():
    """A concrete mixer by the pour bay, a track loader at the back and a
    pickup by the trailer, all in the same line style as the building."""
    def wheel(px, py, z, r=5.5):
        c = iso(px, py, z)
        return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{GROUND_R}" stroke="{EDGE}" stroke-width="{LW}"/>'
    mx, my = 25, 23.2                                                            # mixer
    mixer = [box(mx, my, .6, 7.5, 2.4, .5), box(mx + 6, my, 1.1, 2, 2.4, 1.9),
             poly([(mx + 6.3, my + 2.41, 2), (mx + 7.7, my + 2.41, 2), (mx + 7.7, my + 2.41, 2.8), (mx + 6.3, my + 2.41, 2.8)], fill=GLASS, stroke=EDGE, sw=LW)]
    cx, cy = iso(mx + 3, my + 1.2, 2.6)
    mixer.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="30" ry="17" fill="{TOP}" stroke="{EDGE}" stroke-width="{LW}" transform="rotate(30 {cx:.1f} {cy:.1f})"/>'
                 f'<path d="M{cx-20:.1f} {cy-6:.1f} Q{cx:.1f} {cy+8:.1f} {cx+20:.1f} {cy+6:.1f} M{cx-10:.1f} {cy-13:.1f} Q{cx+6:.1f} {cy-2:.1f} {cx+26:.1f} {cy-4:.1f}" stroke="{EDGE}" stroke-width="{LW}" fill="none"/>')
    mixer += [wheel(mx + wx, my + 2.4, .55) for wx in (1, 3.2, 6.8)]
    lx, ly = 28.5, 2.5                                                           # track loader
    loader = [box(lx, ly, 0, 5, 3, .9), box(lx + .6, ly + .3, .9, 3.4, 2.4, 1.1), box(lx + .9, ly + .6, 2, 2, 1.8, 1.6, top=TOP),
              poly([(lx + 2.91, ly + .8, 2.3), (lx + 2.91, ly + 2.2, 2.3), (lx + 2.91, ly + 2.2, 3.3), (lx + 2.91, ly + .8, 3.3)], fill=GLASS, stroke=EDGE, sw=LW)]
    loader += [line((lx + k * .6, ly + 3, 0), (lx + k * .6, ly + 3, .9), sw=LW) for k in range(1, 9)]   # track treads
    loader.append(line((lx + 3.6, ly + 1.5, 1.6), (lx + 6.2, ly + 1.5, .6), sw=LW))                    # arm
    loader.append(box(lx + 6, ly - .1, 0, 1.3, 3.2, .9))                                                # bucket
    pickup = [box(1, 23.2, .5, 4.6, 2.1, .9), box(3.4, 23.2, 1.4, 1.9, 2.1, 1)]
    pickup.append(poly([(3.6, 25.31, 1.6), (5.1, 25.31, 1.6), (5.1, 25.31, 2.2), (3.6, 25.31, 2.2)], fill=GLASS, stroke=EDGE, sw=LW))
    pickup += [wheel(1 + wx, 25.3, .45, 5) for wx in (.9, 3.6)]
    return g("".join(loader), id_="loader") + g("".join(mixer), id_="mixer") + g("".join(pickup), id_="pickup")


def layer_people():
    """Everyone on site: Hoylu's workers from its crane illustration.
    #foreman marks work done on his tablet (chapters 0, 3, 4); #next-crew, the
    drywall crew with their barrows, walks to the building in chapter 3."""
    crews = [
        figure("tablet", 7.4, 15.6, height=64, flip=True, id_="pm"),                    # project manager by the trailer
        figure("tablet", 10.8, 16.2, height=64, id_="lead"),                            # superintendent
        figure("tablet", 20.5, 20.5, height=68, id_="foreman"),                         # marks work done; the pulse starts at his tablet
        figure("wheelbarrow", 24.2, 17.2, height=62, id_="pour-1"),                     # concrete crew at the pour
        figure("wheelbarrow", 27.4, 20.4, height=62, flip=True, id_="pour-2"),
        g(figure("wheelbarrow", 13, 24, height=62, id_="drywall-1")
          + figure("wheelbarrow", 15.4, 24.8, height=62, id_="drywall-2"), id_="next-crew"),
    ]
    return g("".join(crews), id_="people")


def layer_phone():
    """Hoylu's mobile task list, in a phone floating beside the foreman
    (chapters 3 and 4): where he marks work done and logs why it slipped."""
    x, y, w = 492, 386, 64
    h = w * 874 / 402
    return g(f'<rect x="{x - 4}" y="{y - 4}" width="{w + 8}" height="{h + 8}" rx="9" fill="#141927" stroke="{EDGE}" stroke-width="1.2"/>'
             f'<image href="/hoylu/img/task-list-mobile.webp" x="{x}" y="{y}" width="{w}" height="{h:.1f}"/>', id_="phone-ui")


def layer_weather():
    """Chapter 4's storm: a soft dark sky (fades out at its edges, so nothing
    looks cut off), rain (each drop has its own start delay, --d) and three
    heavy clouds."""
    clouds = [f'<g transform="translate({cx} {cy}) scale({sc})"><path d="M-62 18 Q-70 -8 -40 -10 Q-34 -36 -6 -30 Q14 -50 38 -30 Q66 -30 64 -4 Q84 6 70 18 Z" fill="#46517a" stroke="{LAVENDER}" stroke-width="1.2"/></g>'
              for cx, cy, sc in ((560, 140, 1.25), (700, 175, 1.0), (430, 190, .85))]
    rng = random.Random(RAIN_SEED)
    drops = []
    for _ in range(RAIN_DROPS):              # each drop: a spot over the site, then its start delay
        x, y = rng.uniform(330, 900), rng.uniform(150, 660)
        drops.append(f'<line class="drop" x1="{x:.0f}" y1="{y:.0f}" x2="{x-8:.0f}" y2="{y+22:.0f}" stroke="{LAVENDER}" stroke-width="2" stroke-linecap="round" style="--d:{rng.random():.2f}s"/>')
    storm = '<ellipse class="storm" cx="610" cy="400" rx="430" ry="360" fill="url(#stormg)"/>'
    return g(storm + g("".join(drops), cls="rain") + "".join(clouds), id_="weather")


# --- the plan board ------------------------------------------------------------
def lane_y(lane):
    """Back edge (y) of task lane 0…5 on the plan board."""
    return PB_Y + PB_HEAD + lane * LANE_D


def bar_corner(lane, start):
    """Site point of a bar's back-left-bottom corner: lane 0…5, `start` units
    from where bars begin."""
    return (BAR_X0 + start, lane_y(lane) + .25, PB_Z + .02)


def mini_board(i, x, y, title, content):
    """One of chapter 2's four small boards, raised above the big one."""
    z = PB_Z + .7
    return (f'<g class="fmt" style="--i:{i}">' + plate(x, y, z, 9.1, 4.8, .25, top=PANEL, left=PANEL_L, right=PANEL_R, stroke=PANEL_EDGE)
            + text_on_plane(x + .4, y + 1.0, z + .02, title, size=9.5, fill=PALE) + content(x, y, z + .02) + '</g>')


def pull_plan(x, y, z):
    """Work planned backwards from a milestone: bars step back in time, each
    handing off to the next."""
    out = []
    spots = [(5.6, 1.5, "blue"), (3.9, 2.3, "blue"), (2.2, 3.1, "mint"), (.5, 3.9, "lavender")]
    for k, (bx, by, colour) in enumerate(spots):
        out.append(bar(x + bx, y + by, z, 2.4, colour))
    for (ax, ay, _), (bx, by, _) in zip(spots[1:], spots):          # hand-off arrows
        a, b = iso(x + ax + 2.4, y + ay + .3, z + .3), iso(x + bx, y + by + .3, z + .3)
        out.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="{WHITE}" stroke-width="1.2" fill="none"/><circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="1.8" fill="{WHITE}"/>')
    mx, my = iso(x + 8.4, y + 1.7, z + .3)                          # the milestone
    out.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{mx:.1f}" y2="{my - 16:.1f}" stroke="#bcbfcb" stroke-width="1.2"/>'
               f'<polygon points="{mx:.1f},{my - 28:.1f} {mx + 6:.1f},{my - 22:.1f} {mx:.1f},{my - 16:.1f} {mx - 6:.1f},{my - 22:.1f}" fill="{CORAL}"/>'
               f'<polygon points="{mx:.1f},{my - 28:.1f} {mx + 6:.1f},{my - 22:.1f} {mx:.1f},{my - 16:.1f}" fill="#c9455f"/>')
    return "".join(out)


def weekly_plan(x, y, z):
    """Lanes of work with this week's window outlined in coral."""
    out = [rect_on_plane(x + .3, y + 1.5 + k * 1.05, z, 8.5, .8, fill=LANE) for k in range(3)]
    for k, (bx, ln, colour) in enumerate(((.6, 2.4, "muted"), (3.3, 2.8, "blue"), (2.8, 2.2, "pale"), (6.4, 2.0, "muted"), (3.6, 2.4, "mint"))):
        out.append(bar(x + bx, y + 1.6 + (k % 3) * 1.05, z + .01, ln, colour))
    out.append(rect_on_plane(x + 2.6, y + 1.3, z + .05, 3.9, 3.35, fill="rgba(250,96,123,0.08)", stroke=CORAL, sw=1.6, extra='stroke-linejoin="round"'))
    return "".join(out)


def daily_huddle(x, y, z):
    """Today's tasks, each with a check-in: two done, one still to go."""
    out = []
    for k, colour in enumerate(("mint", "mint", "blue")):
        out.append(bar(x + .6, y + 1.6 + k * 1.05, z, 5.2, colour))
        cx, cy = iso(x + 6.8, y + 1.9 + k * 1.05, z + .6)
        out.append(check_mark(cx, cy, r=4.6) if k < 2 else f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.6" fill="none" stroke="{MINT}" stroke-width="1.3"/>')
    return "".join(out)


def retro(x, y, z):
    """What went well (mint) and what to improve (coral), side by side."""
    out = [text_on_plane(x + .5, y + 1.95, z, "Went well", size=7, fill=MINT),
           text_on_plane(x + 4.9, y + 1.95, z, "Improve", size=7, fill=CORAL)]
    out += [bar(x + .5, y + 2.3 + k * .75, z, 3.4, "mint", depth=.5) for k in range(3)]
    out += [bar(x + 4.9, y + 2.3 + k * .75, z, 3.4, "coral", depth=.5) for k in range(2)]
    return "".join(out)


def layer_sheet():
    """"Level 2 · Look-ahead": the plan, drawn like Hoylu's isometric boards —
    a navy plate with a lane per trade (a coloured tab at its start) and
    week lines. The task bars themselves are in layer_cards(). The plate also
    carries chapter 2's four small boards (.formats) and chapter 6's insight
    columns (.reports). A dashed leader runs down to the trailer."""
    x, y, z = PB_X, PB_Y, PB_Z
    p = [plate(x, y, z, PB_LX, PB_LY, PB_T)]
    lanes = [text_on_plane(x + .5, y + .95, z + .02, "Level 2 · Look-ahead", size=9.5, fill=PALE)]
    for k, week in enumerate(("Wk 1", "Wk 2", "Wk 3", "Wk 4")):
        lanes.append(text_on_plane(BAR_X0 + 9.0 + k * 2.2, y + 1.7, z + .02, week, size=7.5, fill=LINE_TEXT, weight=600))
    for r, (cid, _, _) in enumerate(CARDS):
        ly = lane_y(r)
        lanes.append(rect_on_plane(x + .2, ly + .1, z + .01, PB_LX - .4, LANE_D - .2, fill=LANE))
        lanes.append(rect_on_plane(x + .4, ly + .45, z + .015, .9, .6, fill=LANE_TAB[cid]))
    for k in range(9):                                                # week lines
        gx = BAR_X0 + k * BAR_SPAN / 8
        lanes.append(line((gx, y + PB_HEAD, z + .012), (gx, y + PB_LY - .1, z + .012), stroke=GRID, sw=.8))
    p.append(g("".join(lanes), cls="lanes"))

    # Chapter 2: four ways to plan the same work
    boards = [mini_board(0, x + .3, y + .3, "Pull plan", pull_plan), mini_board(1, x + 9.8, y + .3, "Weekly plan", weekly_plan),
              mini_board(2, x + .3, y + 5.4, "Daily huddle", daily_huddle), mini_board(3, x + 9.8, y + 5.4, "Retro", retro)]
    p.append(g("".join(boards), cls="formats"))

    # Chapter 6: insights — plan completion by week; the coral week is the rain
    rep = [text_on_plane(x + .5, y + 1.0, z + .02, "Plan completion by week", size=9.5, fill=PALE)]
    for k, (hgt, colour) in enumerate(((3.2, "blue"), (4.0, "blue"), (3.4, "blue"), (4.6, "blue"), (1.8, "coral"), (4.2, "blue"), (4.9, "blue"))):
        cx = BAR_X0 + .6 + k * 2.35
        rep.append(flat_bar(cx, y + 4.2, z + .02, 1.3, 1.3, hgt, *BAR_COLOURS[colour], cls="col-bar", extra=f'style="--i:{k}"'))
    for k, (ln, colour) in enumerate(((5.5, "coral"), (3.2, "pale"), (2.0, "lavender"))):   # why work slipped: weather, materials, crew
        rep.append(bar(BAR_X0 + .4, y + 7.0 + k * 1.0, z + .02, ln, colour, depth=.55, cls="rep-reason", extra=f'style="--i:{k}"'))
        rep.append(text_on_plane(BAR_X0 + .6 + ln, y + 7.45 + k * 1.0, z + .03, ("Weather", "Materials", "Crew")[k], size=7, fill=LINE_TEXT, weight=600))
    p.append(g("".join(rep), cls="reports"))

    a, b = iso(x + PB_LX, y + PB_LY, z - PB_T), iso(TP_X + TP_LX / 2, TP_Y, TP_Z + .1)   # leader to the trailer panel
    p.append(f'<path class="leader" d="M{a[0]:.1f} {a[1]:.1f} L{a[0]:.1f} {b[1] - 30:.1f} L{b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{EDGE_SOFT}" stroke-width="1" stroke-dasharray="3 3"/>'
             f'<circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="3" fill="{EDGE_SOFT}"/>')
    return g("".join(p), id_="sheet")


def layer_signal():
    """The dashed green pulse from the foreman's phone up to the plan panel
    above the trailer (chapters 0 and 3), ending in a dot on the panel."""
    fx, fy = iso(20.5, 20.5)
    phone = (fx - 14, fy - 50)                       # the foreman's tablet
    end = iso(TP_X + TP_LX * .7, TP_Y + TP_LY, TP_Z - .3)
    return g(f'<path class="signal-path" d="M{phone[0]:.1f} {phone[1]:.1f} C{phone[0]:.1f} {phone[1] - 110:.1f} {end[0] + 60:.1f} {end[1] + 70:.1f} {end[0]:.1f} {end[1]:.1f}" fill="none" stroke="{MINT}" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 14"/>'
             f'<circle class="signal-end" cx="{end[0]:.1f}" cy="{end[1]:.1f}" r="5" fill="{MINT}"/>', id_="signal")


def task_bar(cid, label, length):
    """One task: a raised bar drawn at its own origin (its back-left-bottom
    corner), so script.js can move it with a translate. Faces take their
    colours from styles.css (by data-st); .bar-check shows when done and
    .bar-flag (a constraint block) when blocked."""
    h, d = BAR_H, BAR_W
    faces = (f'<polygon class="bar-side" points="{rpts((0, d, 0), (length, d, 0), (length, d, h), (0, d, h))}"/>'
             f'<polygon class="bar-end" points="{rpts((length, 0, 0), (length, d, 0), (length, d, h), (length, 0, h))}"/>'
             f'<polygon class="bar-top" points="{rpts((0, 0, h), (length, 0, h), (length, d, h), (0, d, h))}"/>')
    words = text_on_plane(.35, .72, h, label, size=7.6, cls="bar-label", anchor_rel=True)
    fx, fy = rel(.4, .1, h)
    flag = (f'<g class="bar-flag" transform="translate({fx:.1f} {fy:.1f})">'
            f'<polygon points="{rpts((0, .8, 0), (1.3, .8, 0), (1.3, .8, .45), (0, .8, .45))}" fill="#d9506a"/>'
            f'<polygon points="{rpts((1.3, 0, 0), (1.3, .8, 0), (1.3, .8, .45), (1.3, 0, .45))}" fill="#b9425a"/>'
            f'<polygon points="{rpts((0, 0, .45), (1.3, 0, .45), (1.3, .8, .45), (0, .8, .45))}" fill="{CORAL}" stroke="{WHITE}" stroke-width=".7"/></g>')
    cx, cy = rel(length - .2, .5, h + .9)
    return (f'<g class="card" id="{cid}" transform="translate({{X}} {{Y}})">{faces}{words}{flag}'
            + check_mark(cx, cy, r=6, cls="bar-check") + '</g>')


def layer_cards():
    """The six task bars, starting in the "sched" layout; script.js moves them
    per chapter. #deps holds the dependency arrows script.js draws."""
    out = []
    for cid, label, length in CARDS:
        x, y = LAYOUTS["sched"][cid]
        out.append(task_bar(cid, label, length).replace("{X}", f"{x}").replace("{Y}", f"{y}"))
    return g('<g id="deps"></g>' + "".join(out), id_="cards")


def cursor(id_, name, colour):
    """A collaborator's pointer (Hoylu's white arrow) with a name tag."""
    return (f'<g class="cursor" id="{id_}"><path d="M0 0 L0 17 L5 12.5 L9 20 L12 18.6 L8 11.4 L14 11 Z" fill="{WHITE}" stroke="#1e2024" stroke-width="1.2" stroke-linejoin="round"/>'
            f'<rect x="12" y="18" width="{len(name) * 6.6 + 14:.0f}" height="19" rx="9.5" fill="{colour}"/><text x="19" y="31" font-size="11" font-weight="700" fill="#141a2b">{name}</text></g>')


def layer_cursors():
    """Chapter 5: two people reordering the plan together."""
    return g(cursor("cur-ana", "Ana · PM", CORAL) + cursor("cur-dev", "Dev · Electrical", MINT), id_="cursors")


# =============================================================================
# Data for script.js: bar layouts, dependency arrows and label anchors
# =============================================================================
# How far each floor lifts in chapter 1. These must match the translateY values
# in styles.css §11 ("Chapter 1"), so bars placed on a floor land on it.
EXPLODE = {0: 0, 1: -52, 2: -112, 3: -172, 4: -232}
LENGTH = {cid: length for cid, _, length in CARDS}


def on_room(cid, lv, zx, zy):
    """Bar position (its back-left-bottom corner, in drawing pixels) that centres bar `cid` on a room."""
    L = LENGTH[cid]
    x, y = iso(BX + zx - L / 2, BY + zy - BAR_W / 2, lv * FH + .46)
    return [round(x, 1), round(y + EXPLODE[lv], 1)]


# Board layouts: card → (lane, start in site units along the board)
GRID_LAYOUTS = {
    "sched":    {"c1": (0, 0), "c2": (1, 2.4), "c3": (2, 4.6), "c4": (3, 6.4), "c5": (4, 9.0), "c6": (5, 12.6)},   # each after the one it depends on
    "shift":    {"c1": (0, 0), "c2": (1, 5.4), "c3": (2, 4.6), "c4": (3, 6.4), "c5": (4, 11.4), "c6": (5, 13.2)},  # chapter 4: rain pushes the pour and what follows
    "conflict": {"c1": (0, 0), "c2": (1, 2.4), "c3": (2, 4.6), "c4": (2, 5.6), "c5": (4, 9.0), "c6": (5, 12.6)},   # chapter 5: plumbing lands on electrical's lane and time
    "resolved": {"c1": (0, 0), "c2": (1, 2.4), "c3": (2, 4.6), "c4": (3, 9.6), "c5": (4, 11.6), "c6": (5, 13.2)},  # chapter 5, after: plumbing moved after electrical
}


def to_pixels(lane, start):
    x, y = iso(*bar_corner(lane, start))
    return [round(x, 1), round(y, 1)]


LAYOUTS = {name: {cid: to_pixels(*spot) for cid, spot in grid.items()} for name, grid in GRID_LAYOUTS.items()}
LAYOUTS["pull"] = LAYOUTS["sched"]       # chapter 2 (the bars are hidden behind the four small boards)
LAYOUTS["reports"] = LAYOUTS["sched"]    # chapter 6 (the bars are hidden; the insight columns show)
LAYOUTS["zones"] = {"c1": on_room("c1", 1, 3, 2.4), "c3": on_room("c3", 1, 9, 2.4), "c4": on_room("c4", 1, 3, 6.7),   # chapter 1: each task on its room
                    "c5": on_room("c5", 1, 9, 6.7), "c2": on_room("c2", 2, 3, 2.4), "c6": on_room("c6", 2, 9, 6.7)}

DEPENDENCIES = [("c1", "c3"), ("c1", "c5"), ("c3", "c5"), ("c4", "c5"), ("c2", "c6"), ("c5", "c6")]


def dependency_arrow(grid, a, b):
    """Hoylu's dependency connector: from the end of bar a, a short step out,
    across to b's lane, and into b's start, with a dot and an arrowhead."""
    (la, sa), (lb, sb) = grid[a], grid[b]
    ztop = PB_Z + .02 + BAR_H
    ya, yb = lane_y(la) + .25 + BAR_W / 2, lane_y(lb) + .25 + BAR_W / 2
    xe = BAR_X0 + sa + LENGTH[a]
    xs = BAR_X0 + sb
    turn = max(xe + .6, min(xs - .6, xe + 1.2)) if xs > xe + .6 else xe + .6
    route = [iso(xe, ya, ztop), iso(turn, ya, ztop), iso(turn, yb, ztop), iso(xs, yb, ztop)]
    d = "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in route)
    tip, back1, back2 = iso(xs, yb, ztop), iso(xs - .55, yb - .25, ztop), iso(xs - .55, yb + .25, ztop)
    return {"from": a, "to": b, "d": d, "dot": [round(route[0][0], 1), round(route[0][1], 1)],
            "head": f"{tip[0]:.1f},{tip[1]:.1f} {back1[0]:.1f},{back1[1]:.1f} {back2[0]:.1f},{back2[1]:.1f}"}


LINKS = {name: [dependency_arrow(grid, a, b) for a, b in DEPENDENCIES] for name, grid in GRID_LAYOUTS.items()}

ANCHORS = {                                                       # points labels can be pinned to (script.js CHAPTERS → labels)
    "foreman":  [round(v, 1) for v in iso(20.5, 20.5)],
    "pour":     [round(v, 1) for v in iso(PX + 4, PY + 3.5)],
    "crew":     [round(v, 1) for v in iso(14, 24.4)],
    "lv2face":  [round(v, 1) for v in iso(BX + 3, BY + BD, 1.5 * FH + .2)],         # Level 2's front face
    "conflict": [round(v, 1) for v in iso(BX + 12, BY + 4.5, 1.5 * FH + .2)],       # Level 2's side face
    "lv1":      [round(v, 1) for v in (lambda p: (p[0], p[1] + EXPLODE[1]))(iso(BX + 6, BY, FH + .46))],   # Level 2's back edge, lifted
    "board":    [round(v, 1) for v in iso(TP_X + TP_LX / 2, TP_Y, TP_Z + .2)],      # top of the trailer's plan panel
}


# =============================================================================
# Assemble, back to front, and write into the page
# =============================================================================
LAYERS = [
    defs(),
    layer_ground(),
    layer_shadows(),
    layer_pour(),
    layer_pour_stop(),
    crane("crane-a", 5, 3, 22, 13, 4),                               # behind the building, jib over it
    layer_building(),
    layer_progress(),
    crane("crane-b", 27, 12, 16, 8, 3, trolley=.5),                  # in front of it
    layer_trailer(),
    layer_trailer_board(),
    layer_vehicles(),
    layer_people(),
    layer_phone(),
    layer_weather(),
    layer_sheet(),
    layer_signal(),
    layer_cards(),
    layer_cursors(),
]

BLUEPRINT = {"layouts": LAYOUTS, "links": LINKS, "anchors": ANCHORS}
svg = (f'<svg class="site" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" focusable="false" aria-hidden="true" '
       f'font-family="Montserrat, system-ui, sans-serif" data-blueprint=\'{json.dumps(BLUEPRINT, separators=(",", ":"))}\'>'
       + "".join(LAYERS) + '</svg>')

if __name__ == "__main__":
    page = pathlib.Path(__file__).resolve().parent.parent / "public" / "hoylu" / "index.html"
    html, n = re.subn(r'<svg class="site" viewBox.*?</svg>', lambda m: svg, page.read_text(), count=1, flags=re.S)
    assert n == 1, "Couldn't find <svg class=\"site\"> in index.html"
    page.write_text(html)
    print(f"Updated {page.relative_to(page.parents[2])}: drawing is {len(svg):,} characters.")
