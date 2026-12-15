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
    restyled to the same outline. There are no pictures: even the task list on
    the foreman's phone is drawn.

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
    drawing (viewBox 1000 × 820). The plan — the boards, cards and cursors —
    is flat and read straight on, so it's placed in drawing pixels.

LAYERS (back to front) — the ids styles.css and script.js rely on
    #ground          the site plate, its grid and a dimension line
    #shadows         soft shadows of the building, trailer, vehicles, cranes
    #pour            the concrete pour bay (front right)
    #pour-stop       coral fill over the pour bay: "pour stopped" (chapter 4)
    #crane-a         tower crane behind the building
    #building        .level.lv0 … .lv4: each floor's slab, rooms (.zone) and
                     columns (.cols); .glazing on the lower two floors
    #progress        later glazing (.glazing-late / -final), .rebar, Level 2's
                     status tint (.zone-flag) and the clash glow (.zone-conflict)
    #crane-b         tower crane in front of the building
    #trailer         the site trailer
    #trailer-board   the small "The plan" panel above the trailer (.tb-live bar)
    #loader #mixer #pickup   vehicles
    #people          Hoylu's workers; #foreman (with tablet) and #next-crew
                     (drywall) are the ones the story moves
    #phone-ui        a phone with a task list, beside the foreman (chapters 3-4)
    #weather         .storm sky, .rain drops (.drop), clouds (chapter 4)
    #sheet           the "Level 2 · Look-ahead" board, read straight on, with
                     .formats (four ways to plan, chapter 2) and .reports (PPC
                     donut and why work slipped, chapter 6)
    #signal          the dashed pulse from the foreman's phone to the panel
    #cards           six task cards #c1…#c6 and #deps (lines, drawn by script.js)
    #cursors         #cur-ana and #cur-dev (chapter 5)

DATA FOR script.js (stored on the SVG as data-blueprint)
    layouts   where the six bars sit in each arrangement (LAYOUTS below)
    card      the card size
    anchors   named points labels can be pinned to (ANCHORS below)

COMMON EDITS
    Rename a task ............. CARDS
    Change a card arrangement . LAYOUTS (script.js picks one per chapter)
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
GRID = "#4b5a8c"                          # ground grid lines
PANEL = "#252d43"                         # navy panels
GLASS = "#4a5c99"                         # window panes

# Site layout, in site units
GX, GY = 34, 26                           # ground plate size
BX, BY, BW, BD, FH = 9, 5, 12, 9, 3.4     # building: corner x, y; width; depth; floor height
PX, PY = 22, 15                           # pour bay corner (8 × 7 units)
TX, TY = 2, 17                            # site trailer corner (9 × 3.6 units)

# Flat panels (the plan, read straight on), in drawing pixels
BX0, BY0, BWd, BHt = 232, 282, 156, 110   # the trailer's "The plan" board: x, y, width, height
SX, SY, SW, SH = 24, 40, 330, 250         # the look-ahead board (#sheet): x, y, width, height
LINE, GREEN = "#8aa2ff", "#3EE07A"        # drafting lines on navy; "done" green
CARD_W, CARD_H = 118, 28                  # task card size
CHIP = {"c1": YELLOW, "c2": CORAL, "c3": BLUE, "c4": "#12d4c9", "c5": GREEN, "c6": "#b8c6fb"}   # each task's colour on the four planning boards

# The task cards: id and label. script.js moves them; styles.css colours them by status.
CARDS = [("c1", "Framing · L2"), ("c2", "Pour slab · L3"), ("c3", "Electrical · L2"),
         ("c4", "Plumbing · L2"), ("c5", "Drywall · L2"), ("c6", "Inspection · L2")]
# Each card's trade, shown as a coloured chip like the team chips in Hoylu's app
TRADE = {"c1": "Fram", "c2": "Conc", "c3": "Elec", "c4": "Plmb", "c5": "Dry", "c6": "Insp"}
# A line of sample detail on each card, as Hoylu shows duration and crew size
DETAIL = {"c1": "3 days · 6 crew", "c2": "2 days · 8 crew", "c3": "4 days · 4 crew",
          "c4": "3 days · 3 crew", "c5": "5 days · 6 crew", "c6": "1 day · 2 crew"}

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
FIGURE_FILL, FIGURE_OUTLINE = "#6082fa", "#141927"   # the workers: Hoylu blue with dark outlines
FIGURE_LINE = 0.6    # the workers' outlines, relative to everything else (finer, so the small figures stay crisp)
STROKE_SCALE = 0.5   # then every outline is multiplied by this: 0.5 = the fine hairline look.
                     # styles.css §11 uses the same halved widths for the task cards and dependency lines.
FIG_HEIGHT = 64  # workers are drawn about this tall, so their outlines are scaled to match LW


# =============================================================================
# Drawing helpers
# =============================================================================
def iso(x, y, z=0):
    """Site point (x, y, z) → drawing point (px, py)."""
    return (OX + (x - y) * COS30 * S, OY + (x + y) * SIN30 * S - z * S)



def pts(*points):
    """Site points → an SVG points="…" list."""
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (iso(*p) for p in points))



def poly(points, cls="", fill=None, stroke=None, sw=None, extra=""):
    """A flat polygon through site points."""
    a = [f'points="{pts(*points)}"']
    if cls: a.append(f'class="{cls}"')
    if fill: a.append(f'fill="{fill}"')
    if stroke: a.append(f'stroke="{stroke}"')
    if sw: a.append(f'stroke-width="{sw}"')
    return f'<polygon {" ".join(a)} {extra}/>'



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



def g(content, cls="", id_="", extra=""):
    """Wrap content in a <g> group with an optional id and class."""
    a = (f' id="{id_}"' if id_ else "") + (f' class="{cls}"' if cls else "") + (f" {extra}" if extra else "")
    return f"<g{a}>{content}</g>"



def machine_symbols():
    """Hoylu's machines (scripts/hoylu-art/machine-*.svg, simplified from
    Lauren's illustration) as <symbol>s in the drawing's line style. Their
    outline width is set so it matches LW once drawn at MACHINE_WIDTH."""
    out = []
    for name, width in MACHINE_WIDTH.items():
        src = (pathlib.Path(__file__).resolve().parent / "hoylu-art" / f"machine-{name}.svg").read_text()
        vb = re.search(r'viewBox="([^"]+)"', src).group(1)
        vw = float(vb.split()[2])
        inner = re.sub(r"<!--.*?-->", "", src[src.index(">", src.index("<svg")) + 1:src.rindex("</svg>")], flags=re.S)
        sw = LW * STROKE_SCALE * vw / width
        out.append(f'<symbol id="mach-{name}" viewBox="{vb}" style="fill:{LEFT};stroke:{EDGE};stroke-width:{sw:.2f}px;'
                   f'stroke-linejoin:round;stroke-linecap:round">{inner}</symbol>')
    return "".join(out)


def machine(name, x, y, id_):
    """Place a machine so the bottom-centre of its picture sits on site point (x, y)."""
    src = (pathlib.Path(__file__).resolve().parent / "hoylu-art" / f"machine-{name}.svg").read_text()
    _, _, vw, vh = map(float, re.search(r'viewBox="([^"]+)"', src).group(1).split())
    w = MACHINE_WIDTH[name]
    h = w * vh / vw
    px, py = iso(x, y)
    return g(f'<use href="{MACHINES_FILE}#mach-{name}" x="{px - w / 2:.1f}" y="{py - h:.1f}" width="{w}" height="{h:.1f}"/>', id_=id_)


MACHINE_WIDTH = {"loader": 112, "excavator": 140}   # drawn width of each machine, in drawing units
# The machines are detailed (the loader alone is ~60 KB), so they live in their
# own file, which the browser fetches after the page and caches, instead of
# inside index.html. Bump ?v= when they change.
MACHINES_FILE = "/hoylu/img/machines.svg?v=2"


def figure_symbols():
    """Hoylu's workers as reusable <symbol>s, recoloured (FIGURE_FILL with a
    FIGURE_OUTLINE outline) at a fine line weight (numbers rounded to keep the
    page light)."""
    out = []
    for name in FIGURES:
        src = (pathlib.Path(__file__).resolve().parent / "hoylu-art" / f"figure-{name}.svg").read_text()
        vb = re.search(r'viewBox="([^"]+)"', src).group(1)
        inner = src[src.index(">", src.index("<svg")) + 1:src.rindex("</svg>")]
        inner = re.sub(r"ns0:|xmlns(:ns0)?=\"[^\"]*\"", "", inner)
        inner = re.sub(r"(-?\d+\.\d{2,})", lambda m: f"{float(m.group(1)):.1f}", inner)
        inner = re.sub(r"stroke:#[0-9a-fA-F]{6}", f"stroke:{FIGURE_OUTLINE}", inner)   # inverted: light figures, dark outlines
        inner = re.sub(r"fill:#1e2024", f"fill:{FIGURE_FILL}", inner)
        vh = float(vb.split()[3])
        inner = re.sub(r"stroke-width:[\d.]+px", f"stroke-width:{LW * STROKE_SCALE * FIGURE_LINE * vh / FIG_HEIGHT:.3f}px", inner)   # same weight as everything else once scaled
        styles = set(re.findall(r'style="([^"]*)"', inner))
        if len(styles) == 1:                         # every shape shares one style: state it once, on the symbol
            style = styles.pop()
            inner = inner.replace(f' style="{style}"', "")
            out.append(f'<symbol id="fig-{name}" viewBox="{vb}" style="{style}">{inner}</symbol>')
        else:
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







# =============================================================================
# Layers, back to front. Each function returns one top-level group.
# =============================================================================
def defs():
    """Gradients and Hoylu's workers, used by the layers."""
    return ('<defs>' + figure_symbols() +
            '<radialGradient id="stormg"><stop offset="0" stop-color="#0b1020" stop-opacity=".62"/><stop offset=".7" stop-color="#0b1020" stop-opacity=".4"/><stop offset="1" stop-color="#0b1020" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="card-clip"><rect width="{CARD_W}" height="{CARD_H}" rx="4"/></clipPath>'   # a task card's outline (layer_cards)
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
    status, a see-through tint over the whole floor (.zone-flag: yellow in
    progress, green once the field marks it done) and the coral clash glow on the side (.zone-conflict)."""
    late = []
    for lv, cls in ((2, "glazing-late"), (3, "glazing-late"), (4, "glazing-final")):
        z = lv * FH + .45
        late += [f'<g class="{cls}">' + front_window(BX + .3 + i * 4, z) + '</g>' for i in range(3)]
        late += [f'<g class="{cls}">' + side_window(BY + .3 + i * 4.5, z) + '</g>' for i in range(2)]
    rebar = "".join(line((BX + cx, BY + cy, 4 * FH + .45), (BX + cx, BY + cy, 4 * FH + 1.6), stroke=LAVENDER, sw=1.1)
                    for cx in (0.2, 4.2, 8.2, 11.8) for cy in (0.2, 4.7, 8.8))
    fy, z0, z1 = BY + BD + .02, FH + .5, 2 * FH - .1        # Level 2's band on the front face
    sx = BX + 12.02                                         # the side face (clash glow, and Level 2's status)
    # Level 2's status wraps the whole floor (front and side) so it reads as
    # "this floor", not as a stray panel; styles.css tints it see-through.
    flag = g(poly([(BX, fy, z0), (BX + BW, fy, z0), (BX + BW, fy, z1), (BX, fy, z1)])
             + poly([(sx, BY, z0), (sx, BY + BD, z0), (sx, BY + BD, z1), (sx, BY, z1)]), cls="zone-flag")
    clash = poly([(sx, BY, z0), (sx, BY + 9, z0), (sx, BY + 9, z1), (sx, BY, z1)], cls="zone-conflict", fill=CORAL)
    return g("".join(late) + g(rebar, cls="rebar") + flag + clash, id_="progress")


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
    """"The plan": a small schedule board on a post above the trailer, where
    the foreman's update lands in chapters 0 and 3 (.tb-live turns green), and
    in chapter 4 the rained-out pour is marked incomplete and a new pour task is
    created and pushed forward."""
    roof = iso(TX + 4.5, TY + 1.8, 3.5)
    p = [f'<line x1="{roof[0]:.1f}" y1="{roof[1]:.1f}" x2="{roof[0]:.1f}" y2="{BY0 + BHt}" stroke="{EDGE}" stroke-width="1.6"/>',
         f'<rect x="{BX0}" y="{BY0}" width="{BWd}" height="{BHt}" rx="6" fill="{UI_COL}" stroke="{UI_LINE}" stroke-width="1.4"/>',
         f'<path d="M{BX0} {BY0 + 22} V{BY0 + 6} a6 6 0 0 1 6 -6 H{BX0 + BWd - 6} a6 6 0 0 1 6 6 V{BY0 + 22} Z" fill="{UI_BG}"/>',   # Hoylu's title bar
         f'<text x="{BX0 + 10}" y="{BY0 + 15}" fill="#fff" font-size="10" font-weight="700">The plan</text>']
    # Zoomed out like a real pull plan: two swimlanes of small tasks on a day
    # grid. Four tasks carry the story: framing (complete), the pour (.tb-live),
    # electrical after it (.tb-next) and, in chapter 4, a new pour task that
    # appears in the empty row and moves forward (styles.css).
    x0, h = BX0 + 14, 7
    row = lambda i: BY0 + 30 + i * 9.6
    for k in range(8):                                                          # day columns
        gx = x0 + k * 18
        p.append(f'<line x1="{gx}" y1="{BY0 + 26}" x2="{gx}" y2="{BY0 + BHt - 4}" stroke="{UI_PANEL}" stroke-width="1"/>')
    lane2 = row(5) - 1.6
    p.append(f'<line x1="{BX0 + 4}" y1="{lane2}" x2="{BX0 + BWd - 4}" y2="{lane2}" stroke="{UI_LINE}" stroke-width="1"/>')
    p.append(f'<rect x="{BX0 + 5}" y="{BY0 + 28}" width="4" height="{lane2 - BY0 - 30}" rx="1.5" fill="{UI_TEAL}"/>')        # Area 1
    p.append(f'<rect x="{BX0 + 5}" y="{lane2 + 2}" width="4" height="{BY0 + BHt - lane2 - 7}" rx="1.5" fill="{UI_CORAL}"/>')  # Area 2

    def task(cls, x, y, w, cid, status, extra=""):
        """A small Hoylu task on the plan: trade-tinted, a darker tab, and the
        status notch (stripe rising into a corner block) in the status colour.
        Chapter 3/4 recolour .tb-live's notch in styles.css."""
        return (f'<g class="{cls}" style="--st:{status}">'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="{tint(CHIP[cid], .45)}"{extra}/>'
                f'<path d="M{x + 1.5} {y} H{x + 3} V{y + h} H{x + 1.5} a1.5 1.5 0 0 1 -1.5 -1.5 V{y + 1.5} a1.5 1.5 0 0 1 1.5 -1.5 Z" fill="{CHIP[cid]}"/>'
                f'<path class="tb-status" d="M{x + 3} {y + h - .9} H{x + w - 7} L{x + w - 3.4} {y + h - 4.3} H{x + w} V{y + h - 1.5} a1.5 1.5 0 0 1 -1.5 1.5 H{x + 3} Z" fill="{status}"/></g>')
    G, Y, B = UI_GREEN, COMMITTED, UI_BLUE
    filler = [  # (row, x offset, width, trade, status)
        (0, 0, 32, "c4", G), (0, 40, 28, "c6", G), (0, 98, 32, "c5", B),
        (1, 50, 30, "c4", G), (1, 112, 26, "c6", B),
        (2, 0, 20, "c6", G),
        (5, 4, 30, "c6", Y), (5, 62, 34, "c1", B), (5, 108, 28, "c4", B),
        (6, 24, 44, "c4", B), (6, 102, 34, "c3", B),
        (7, 0, 26, "c5", Y), (7, 56, 36, "c6", B), (7, 104, 30, "c2", B)]
    for r, dx, w, cid, st in filler:
        p.append(task("tb-bg", x0 + dx, row(r), w, cid, st))
    p.append(task("tb-bar", x0 + 4, row(1), 40, "c1", G))                           # framing: complete
    lx, lw = x0 + 26, 42
    p.append(task("tb-bar tb-live", lx, row(3), lw, "c2", Y))                        # the pour: committed
    p.append(task("tb-bar tb-next", x0 + 74, row(2), 34, "c3", B))   # electrical: planned
    cx, cy = lx + lw - 2.2, row(3) + h - 2.1
    p.append(f'<path class="tb-x" d="M{cx - 1} {cy - 1} l2 2 M{cx + 1} {cy - 1} l-2 2" stroke="{NOTCH_INK}" stroke-width="1.8" stroke-linecap="round"/>')   # incomplete: the cross in the notch
    p.append(task("tb-new", lx, row(4), lw, "c2", B, ' stroke="#fff" stroke-width="1.6" stroke-dasharray="2.5 1.5"'))   # the new pour task: planned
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
    """Hoylu's track loader (back right) and excavator (front right), drawn
    from Lauren's illustration; a concrete mixer truck by the pour bay and a
    flatbed truck bringing materials by the trailer (ids #mixer and #pickup),
    drawn here in the same line style as the building."""
    def wheel(x, y, z, r=.52):
        """A wheel on a truck's near side (the plane y = const), drawn as the
        true isometric ellipse, with a hub."""
        rim = lambda rr: " ".join(f"{a:.1f},{b:.1f}" for a, b in (iso(x + rr * math.cos(t), y, z + rr * math.sin(t)) for t in (k * math.pi / 10 for k in range(20))))
        return (f'<polygon points="{rim(r)}" fill="#141927" stroke="{EDGE}" stroke-width="{LW}"/>'
                f'<polygon points="{rim(r * .45)}" fill="{RIGHT}" stroke="{EDGE}" stroke-width="{LW}"/>')

    def hull(points):
        """Convex hull (monotone chain) of drawing points."""
        pts_ = sorted(set(points))
        def half(seq):
            out = []
            for q in seq:
                while len(out) >= 2 and (out[-1][0] - out[-2][0]) * (q[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (q[0] - out[-2][0]) <= 0:
                    out.pop()
                out.append(q)
            return out
        lower, upper = half(pts_), half(reversed(pts_))
        return lower[:-1] + upper[:-1]

    # --- Concrete mixer truck by the pour bay, cab to the front (+x) --------
    mx, my, w = 24.4, 23, 2.4
    mixer = [box(mx, my, .5, 8.7, w, .35, top=RIGHT)]                            # chassis
    cab = [box(mx + 6.5, my + .05, .85, 2.2, w - .1, 2.05),                       # cab (drawn after the drum: it's nearer)
           box(mx + 8.7, my, .45, .3, w, .45, top=RIGHT)]                         # bumper
    cx0 = mx + 8.71                                                               # the cab's front face
    cab.append(poly([(cx0, my + .3, 2.0), (cx0, my + w - .35, 2.0), (cx0, my + w - .35, 2.75), (cx0, my + .3, 2.75)], fill=GLASS, stroke=EDGE, sw=LW))   # windscreen
    cab.append(poly([(mx + 6.8, my + w - .04, 2.0), (mx + 8.2, my + w - .04, 2.0), (mx + 8.2, my + w - .04, 2.75), (mx + 6.8, my + w - .04, 2.75)], fill=GLASS, stroke=EDGE, sw=LW))   # door window
    cab += [line((cx0, my + .5, z), (cx0, my + w - .5, z), stroke=EDGE, sw=LW) for z in (1.2, 1.4, 1.6)]   # grille
    cab += [poly([(cx0 + .01, y0, 1.15), (cx0 + .01, y0 + .3, 1.15), (cx0 + .01, y0 + .3, 1.45), (cx0 + .01, y0, 1.45)], fill=PALE, stroke=EDGE, sw=LW * .6) for y0 in (my + .12, my + w - .45)]   # headlights
    # The drum: rings across its length, tipped up toward the back. Its outline
    # is the hull of the rings; the visible half of a few rings are its fins.
    cyd = my + w / 2
    rings = [(mx + 5.7, 2.35, .5), (mx + 5.1, 2.55, 1.0), (mx + 4.1, 2.85, 1.2), (mx + 2.9, 3.15, 1.15), (mx + 1.9, 3.4, .92), (mx + 1.2, 3.55, .6)]
    circle = lambda x, z, r, a0=0, a1=2 * math.pi, n=24: [iso(x, cyd + r * math.cos(a0 + (a1 - a0) * k / n), z + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
    outline = hull([q for x, z, r in rings for q in circle(x, z, r)])
    mixer.append(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in outline)}" fill="{TOP}" stroke="{EDGE}" stroke-width="{LW}"/>')
    for x, z, r in rings[1:-1]:                                                    # fins: the near half of each ring
        arc = circle(x, z, r, -math.pi / 4, 3 * math.pi / 4, 14)
        mixer.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in arc)}" fill="none" stroke="{EDGE}" stroke-width="{LW}"/>')
    mixer.append(poly([(mx + .2, my + .9, 2.7), (mx + .2, my + 1.5, 2.7), (mx - .7, my + 1.5, 1.6), (mx - .7, my + .9, 1.6)], fill=RIGHT, stroke=EDGE, sw=LW))   # chute
    mixer += cab
    mixer += [wheel(mx + x, my + w, .55) for x in (1.3, 2.5, 7.6)]

    # --- Flatbed truck by the trailer, bringing materials ------------------
    fx, fy, fw = .6, 23.1, 2.2
    pickup = [box(fx, fy, .5, 7.2, fw, .3, top=RIGHT),                             # chassis
              box(fx, fy, .8, 5.0, fw, .22, top="#4a5c99"),                       # the flat bed
              box(fx + .4, fy + .35, 1.02, 1.5, 1.5, .25, top=TOP),               # pallet
              box(fx + .5, fy + .45, 1.27, 1.3, 1.3, .9),                         # load on the pallet
              box(fx + 2.3, fy + .35, 1.02, 1.5, 1.5, .25, top=TOP),
              box(fx + 2.4, fy + .45, 1.27, 1.3, 1.3, .6),
              box(fx + 5.2, fy + .05, .8, 2.0, fw - .1, 1.75)]                    # cab
    fx0 = fx + 7.2
    pickup.append(poly([(fx0, fy + .3, 1.75), (fx0, fy + fw - .35, 1.75), (fx0, fy + fw - .35, 2.4), (fx0, fy + .3, 2.4)], fill=GLASS, stroke=EDGE, sw=LW))
    pickup.append(poly([(fx + 5.5, fy + fw - .04, 1.75), (fx + 6.8, fy + fw - .04, 1.75), (fx + 6.8, fy + fw - .04, 2.4), (fx + 5.5, fy + fw - .04, 2.4)], fill=GLASS, stroke=EDGE, sw=LW))
    pickup += [wheel(fx + x, fy + fw, .5, .48) for x in (1.1, 6.2)]

    return (machine("loader", 32.6, 7.4, "loader")                                 # Hoylu's track loader, back right
            + machine("excavator", 33, 14, "excavator")                            # Hoylu's excavator, front right
            + g("".join(mixer), id_="mixer") + g("".join(pickup), id_="pickup"))


def layer_people():
    """Everyone on site: Hoylu's workers from its crane illustration.
    #foreman marks work done on his tablet (chapters 0, 3, 4); #next-crew (two contractors), the
    drywall crew with their barrows, walks to the building in chapter 3."""
    crews = [
        figure("tablet", 12.9, 17.6, height=64, flip=True, id_="pm"),                   # project manager by the trailer door
        figure("tablet", 13.4, 20.4, height=64, id_="lead"),                            # superintendent, in front of the trailer
        figure("tablet", 20.5, 20.5, height=68, id_="foreman"),                         # marks work done; the pulse starts at his tablet
        figure("wheelbarrow", 25.5, 15.3, height=62, id_="pour-1"),                      # concrete crew at the back of the pour, clear of the truck
        figure("wheelbarrow", 29.6, 16.8, height=62, flip=True, id_="pour-2"),
        g(figure("tablet", 13, 24, height=64, id_="crew-1")                     # the next crew: two contractors
          + figure("tablet", 14.6, 24.9, height=64, flip=True, id_="crew-2"), id_="next-crew"),   # facing each other, checking the plan
    ]
    return g("".join(crews), id_="people")


def layer_phone():
    """A phone floating beside the foreman (chapters 3 and 4), drawn as a
    simple illustration of a mobile task list: a row of tabs, a header, then
    one card per task (trade colour chip, task name, due date, and Hoylu's
    status notch in the status colour), in Hoylu's app style. The top task is
    complete (the foreman just marked it); two are red
    (incomplete: the variance he logs). Fills only, no outlines, so it stays
    crisp at this small size."""
    x, y, w, h = 492, 386, 64, 139
    def rect(rx, ry, rw, rh, fill, r=0.6):
        return f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="{r}" fill="{fill}"/>'
    parts = [f'<rect x="{x - 4}" y="{y - 4}" width="{w + 8}" height="{h + 8}" rx="9" fill="#141927" stroke="{EDGE}" stroke-width="1.2"/>',
             rect(x, y, w, h, UI_COL, 6)]
    # tabs: the third (task list) is the active one, underlined
    for i in range(5):
        parts.append(rect(x + 4 + i * 11.2, y + 6, 8, 8, "#c77dff" if i == 2 else UI_HEAD, 1.6))
    parts.append(rect(x + 3, y + 16.5, w - 6, 0.8, "#c77dff", 0.4))
    # title line ("Task List") and the column header
    parts += [rect(x + 4, y + 21, 4, 3, "#d8dcef", 0.4), rect(x + 10, y + 21.3, 16, 2.4, "#d8dcef", 1.2),
              rect(x + 4, y + 28, 7, 1.4, "#6f7697"), rect(x + 14, y + 28, 10, 1.4, "#6f7697"),
              rect(x + 40, y + 28, 7, 1.4, "#6f7697"), rect(x + 53, y + 28, 7, 1.4, "#6f7697")]
    # task rows: (trade chip colour, name width, status). Each row ends in
    # Hoylu's status notch and stripe: green complete, yellow committed, blue
    # planned, red incomplete. The top row is the task he just marked complete.
    rows = [("#9fb3c8", 20, "complete"), ("#e3d36b", 22, "committed"), ("#5b8def", 18, "incomplete"),
            ("#c77dff", 21, "committed"), ("#3ddc97", 17, "planned"), ("#efe7b4", 19, "incomplete"),
            ("#f5a623", 22, "planned"), ("#e3a0a0", 16, "planned")]
    status_colour = {"complete": UI_GREEN, "committed": COMMITTED, "planned": UI_BLUE, "incomplete": UI_CORAL}
    ry, rh = y + 32, 12.8
    for n, (chip, tw, status) in enumerate(rows):
        top, colour = ry + n * rh, status_colour[status]
        rw, rb = w - 5, ry + n * rh + rh - 1.8                  # row width and bottom edge
        parts += [rect(x + 2.5, top, rw, rh - 1.8, UI_PANEL, 1.4),
                  rect(x + 4.5, top + 2.2, 7, 6.6, chip, 1),
                  rect(x + 14, top + 3, tw, 1.8, "#d8dcef", 0.9),
                  rect(x + 14, top + 6.2, tw * 0.6, 1.5, "#8e95b3", 0.75),
                  rect(x + 40, top + 4.6, 8, 1.6, "#8e95b3", 0.8),
                  f'<path d="M{x + 2.5} {rb - 1} H{x + 2.5 + rw - 8.5} L{x + 2.5 + rw - 3.5} {rb - 5.5} H{x + 2.5 + rw} V{rb} H{x + 2.5} Z" fill="{colour}"/>']   # status notch + stripe, Hoylu's shape
    return g("".join(parts), id_="phone-ui")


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
        drops.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x-8:.0f}" y2="{y+22:.0f}" style="--d:{rng.random():.2f}s"/>'.replace(":0.", ":."))
    storm = '<ellipse class="storm" cx="610" cy="400" rx="430" ry="360" fill="url(#stormg)"/>'
    return g(storm + g("".join(drops), cls="rain", extra=f'stroke="{LAVENDER}" stroke-width="2" stroke-linecap="round"') + "".join(clouds), id_="weather")


def tint(hex_colour, amount=.55):
    """hex_colour mixed toward white by amount (0 = unchanged, 1 = white)."""
    r, gr, b = (int(hex_colour[i:i + 2], 16) for i in (1, 3, 5))
    return "#" + "".join(f"{round(c + (255 - c) * amount):02x}" for c in (r, gr, b))


# Hoylu's app colours, sampled from its Control Center: window #17171d, side
# columns #252731, panels #343541, rows #454452, accents below.
UI_BG, UI_COL, UI_PANEL, UI_HEAD, UI_LINE, UI_MUTED = "#17171d", "#252731", "#343541", "#454452", "#55546a", "#a3a2b3"
UI_BLUE, UI_GREEN, UI_YELLOW, UI_CORAL, UI_TEAL = "#b4caf6", "#9af371", "#f2d150", "#ee825e", "#89f3f5"
COMMITTED, NOTCH_INK = "#fcf037", "#393a46"   # Hoylu's committed yellow and notch icon colour, from its task card


def mini_task(x, y, w, cid, h=10):
    """A task as it appears in Hoylu's board and report views: tinted in the
    trade's colour, with a darker tab on its left edge (no status notch: that
    belongs to the full task card)."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{tint(CHIP[cid], .45)}"/>'
            f'<path d="M{x + 2} {y} H{x + 5} V{y + h} H{x + 2} a2 2 0 0 1 -2 -2 V{y + 2} a2 2 0 0 1 2 -2 Z" fill="{CHIP[cid]}"/>')


def planning_board(x, y, title, chips, extra=""):
    """One of chapter 2's four boards, drawn like a panel in Hoylu's app: a
    grey panel, a header strip with the title and a view menu, and the tasks
    (chips: (card id, x, y, width[, height]) inside the board; height defaults to 10)."""
    b = [f'<rect x="{x}" y="{y}" width="157" height="98" rx="4" fill="{UI_PANEL}" stroke="{UI_LINE}" stroke-width="1"/>',
         f'<path d="M{x} {y + 20} V{y + 4} a4 4 0 0 1 4 -4 H{x + 153} a4 4 0 0 1 4 4 V{y + 20} Z" fill="{UI_HEAD}"/>',
         f'<text x="{x + 8}" y="{y + 14}" fill="#fff" font-size="10" font-weight="700">{title}</text>',
         f'<path d="M{x + 143} {y + 8.5} l3 3 l3 -3" fill="none" stroke="{UI_BLUE}" stroke-width="1.2" stroke-linecap="round"/>', extra]
    b += [mini_task(x + cx, y + cy, w, c, h[0] if h else 10) for c, cx, cy, w, *h in chips]
    return "".join(b)


def layer_sheet():
    """"Level 2 · Look-ahead": the planning workspace, drawn as a drafting sheet
    floating above the site, with a leader line down to the trailer it lives
    in. It holds the reports (chapter 6) and the four ways to plan (chapter 2);
    the task cards (layer_cards) sit on top of it in chapters 5-6."""
    p = [f'<rect class="sheet-bg" x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="6" fill="{UI_COL}" stroke="{UI_LINE}" stroke-width="1.2"/>',
         f'<path d="M{SX} {SY + 34} V{SY + 6} a6 6 0 0 1 6 -6 H{SX + SW - 6} a6 6 0 0 1 6 6 V{SY + 34} Z" fill="{UI_BG}"/>']   # Hoylu's title bar
    for x in range(SX + 100, SX + SW, 58):                                                     # week columns
        p.append(f'<line x1="{x}" y1="{SY + 40}" x2="{x}" y2="{SY + SH - 10}" stroke="{UI_HEAD}" stroke-width=".8" stroke-dasharray="2 3"/>')
    # Heading. Two versions: the look-ahead with its weeks (chapters 5-6), and
    # chapter 2's, which says the boards are views of the same tasks (styles.css swaps them).
    head = [f'<text class="sheet-title" x="{SX + 14}" y="{SY + 23}" fill="#dfe6ff" font-size="12.5" font-weight="700">Level 2 · Look-ahead</text>']
    for k, week in enumerate(("Wk 1", "Wk 2", "Wk 3", "Wk 4")):
        head.append(f'<text x="{SX + 160 + k * 44}" y="{SY + 23}" fill="#8f9cc9" font-size="10" font-weight="600">{week}</text>')
    # The master schedule (from P6) above the look-ahead: the milestones the
    # field plan works toward, with dashed lines down into the weeks.
    my = SY - 22
    head.append(f'<text x="{SX}" y="{my + 4}" fill="#fff" font-size="10" font-weight="700">Master schedule · P6</text>'
                f'<line x1="{SX + 112}" y1="{my}" x2="{SX + SW}" y2="{my}" stroke="#8494cf" stroke-width="1.4"/>')
    for wx, name in ((SX + 194, "Level 2 framed"), (SX + 300, "Level 2 dry-in")):
        head.append(f'<line x1="{wx}" y1="{my + 5}" x2="{wx}" y2="{SY}" stroke="#8494cf" stroke-width="1" stroke-dasharray="2 3"/>'
                    f'<path d="M{wx} {my - 5} l5 5 l-5 5 l-5 -5 z" fill="{YELLOW}"/>'
                    f'<text x="{wx - 8}" y="{my - 8}" text-anchor="end" fill="#dfe6ff" font-size="8.5" font-weight="600">{name}</text>')
    p.append(g("".join(head), cls="head-lookahead"))
    p.append(g(f'<text x="{SX + 14}" y="{SY + 23}" fill="#dfe6ff" font-size="12.5" font-weight="700">Level 2 · Same tasks, any view</text>', cls="head-formats"))
    for (x, y) in ((SX, SY), (SX + SW, SY), (SX, SY + SH), (SX + SW, SY + SH)):                 # drafting corner ticks
        p.append(f'<path d="M{x-8} {y} H{x+8} M{x} {y-8} V{y+8}" stroke="{LINE}" stroke-width="1"/>')

    # Reports (chapter 6), drawn like Hoylu's Insights panel: a header with the
    # task count and PPC, a donut of task states in Hoylu's chart colours, a
    # legend, and bars of why work slipped (variance reasons). Sample numbers.
    rx0, ry0, rw = SX + 160, SY + 44, 184
    rep = [f'<g class="rep"><rect x="{rx0}" y="{ry0}" width="{rw}" height="198" rx="4" fill="{UI_PANEL}" stroke="{UI_LINE}" stroke-width="1"/>'
           f'<path d="M{rx0} {ry0 + 20} V{ry0 + 4} a4 4 0 0 1 4 -4 H{rx0 + rw - 4} a4 4 0 0 1 4 4 V{ry0 + 20} Z" fill="{UI_HEAD}"/>'
           f'<text x="{rx0 + 8}" y="{ry0 + 14}" fill="#fff" font-size="10" font-weight="700">Insights</text>'
           f'<text x="{rx0 + rw - 8}" y="{ry0 + 14}" text-anchor="end" fill="{UI_MUTED}" font-size="8.5" font-weight="600">Tasks <tspan fill="#fff" font-weight="700">24</tspan>   PPC <tspan fill="#fff" font-weight="700">78%</tspan></text></g>']
    states = (("Complete", 14, UI_GREEN), ("Committed", 4, COMMITTED), ("Planned", 4, UI_BLUE), ("Incomplete", 2, UI_CORAL))
    cx, cy, r = rx0 + 48, ry0 + 72, 30
    circ, start = 2 * math.pi * r, 0.0
    segs = []
    for i, (name, n, colour) in enumerate(states):
        length = circ * n / 24
        segs.append(f'<circle class="donut-seg" r="{r}" fill="none" stroke="{colour}" stroke-width="13" '
                    f'stroke-dasharray="{length - 1:.1f} {circ:.1f}" style="--len:{length:.1f};--i:{i}" '
                    f'transform="rotate({-90 + start * 360 / circ:.1f})"/>')
        start += length
    rep.append(f'<g class="rep rep-donut" transform="translate({cx} {cy})">' + "".join(segs)
               + f'<circle r="20" fill="{UI_COL}"/><text y="2" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">78%</text>'
               + f'<text y="11" text-anchor="middle" fill="{UI_MUTED}" font-size="6.5" font-weight="700">PPC</text></g>')
    rep.append('<g class="rep">' + "".join(
        f'<circle cx="{rx0 + 100}" cy="{ry0 + 51 + i * 13}" r="3" fill="{colour}"/>'
        f'<text x="{rx0 + 107}" y="{ry0 + 54 + i * 13}" fill="#dfe2ec" font-size="8" font-weight="600">{name} <tspan fill="{UI_MUTED}">{n}</tspan></text>'
        for i, (name, n, colour) in enumerate(states)) + '</g>')
    rep.append(f'<text class="rep" x="{rx0 + 8}" y="{ry0 + 128}" fill="#fff" font-size="9" font-weight="700">Why work slipped</text>')
    for i, (label, w, colour) in enumerate((("Weather", 92, UI_CORAL), ("Materials", 52, UI_YELLOW), ("Crew", 30, UI_TEAL))):
        y = ry0 + 138 + i * 18
        rep.append(f'<g class="rep rep-bar" style="--i:{i}"><text x="{rx0 + 8}" y="{y + 8}" fill="{UI_MUTED}" font-size="8.5" font-weight="600">{label}</text>'
                   f'<rect x="{rx0 + 60}" y="{y}" width="{rw - 70}" height="9" rx="2" fill="{UI_HEAD}"/>'
                   f'<rect class="rep-fill" x="{rx0 + 60}" y="{y}" width="{w}" height="9" rx="2" fill="{colour}"/></g>')
    p.append(g("".join(rep), cls="reports"))

    # Ways to plan (chapter 2): the same tasks as a pull plan, a look-ahead, a daily huddle and a takt plan
    x0, y0 = SX + 6, SY + 42
    boards = [
        planning_board(x0, y0, "Pull plan",
                       [("c1", 9, 30, 40), ("c2", 9, 46, 40), ("c3", 58, 30, 40), ("c4", 58, 46, 40), ("c5", 107, 30, 40), ("c6", 107, 46, 40)],
                       "".join(f'<path d="M{x0 + 51 + k * 49} {y0 + 40} h5" stroke="#8aa2ff" stroke-width="1.4"/>' for k in range(2))),          # hand-off arrows
        planning_board(x0 + 163, y0, "Look-ahead",
                       [("c1", 9, 28, 46), ("c2", 30, 41, 46), ("c3", 58, 54, 46), ("c4", 72, 28, 40), ("c5", 96, 67, 46), ("c6", 112, 80, 36)],
                       "".join(f'<line x1="{x0 + 163 + 9 + k * 28}" y1="{y0 + 24}" x2="{x0 + 163 + 9 + k * 28}" y2="{y0 + 92}" stroke="#34427a" stroke-dasharray="2 3"/>' for k in range(6))),   # day lines
        planning_board(x0, y0 + 104, "Daily huddle",
                       [(c, 9, 25 + k * 11, 104, 8) for k, c in enumerate(("c1", "c3", "c5", "c2", "c4", "c6"))],   # 8 tall, so all six fit with room below
                       "".join(f'<rect x="{x0 + 120}" y="{y0 + 104 + 25 + k * 11}" width="8" height="8" rx="1.5" fill="{"#4a90e2" if k < 3 else "none"}" stroke="{"#4a90e2" if k < 3 else UI_MUTED}" stroke-width="1"/>'
                               + (f'<path d="M{x0 + 121.8} {y0 + 104 + 29 + k * 11} l1.8 1.8 l3 -3.4" fill="none" stroke="#fff" stroke-width="1.1"/>' if k < 3 else "") for k in range(6))),   # check-ins, Hoylu's task tick
        planning_board(x0 + 163, y0 + 104, "Takt plan",                                          # a "train" of trades moving zone by zone
                       [(c, 32 + (z + k) * 24, 26 + z * 20, 22) for z in range(3) for k, c in enumerate(("c1", "c3", "c5"))],
                       "".join(f'<rect x="{x0 + 163 + 6}" y="{y0 + 104 + 25 + z * 20}" width="20" height="12" rx="2" fill="#159a8c"/>'
                               f'<text x="{x0 + 163 + 16}" y="{y0 + 104 + 33.5 + z * 20}" text-anchor="middle" fill="#fff" font-size="7.5" font-weight="700">Z{z + 1}</text>' for z in range(3))),   # zones, as Hoylu's area labels
    ]
    p.append(g("".join(f'<g class="fmt" style="--i:{i}">{b}</g>' for i, b in enumerate(boards)), cls="formats"))

    # leader line from the sheet down to the trailer
    ta = iso(TX + 4.5, TY + 1.8, 3.6)
    p.append(f'<path class="leader" d="M{SX + 90} {SY + SH} V{ta[1] - 40:.1f} L{ta[0]:.1f} {ta[1]:.1f}" fill="none" stroke="{LINE}" stroke-width="1" stroke-dasharray="3 3"/><circle cx="{ta[0]:.1f}" cy="{ta[1]:.1f}" r="3" fill="{LINE}"/>')
    return g("".join(p), id_="sheet")


def layer_signal():
    """The dashed green pulse from the foreman's phone up to the trailer's
    plan board (chapters 0 and 3), ending in a dot on the board."""
    fx, fy = iso(20.5, 20.5)
    phone = (fx + 4, fy - 36)
    end = (BX0 + BWd / 2, BY0 + BHt + 2)
    return g(f'<path class="signal-path" d="M{phone[0]:.1f} {phone[1]:.1f} C{phone[0]:.1f} {phone[1] - 110:.1f} {end[0] + 60:.1f} {end[1] + 70:.1f} {end[0] + 40:.1f} {end[1]:.1f}" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 14"/>'
             f'<circle class="signal-end" cx="{end[0] + 40:.1f}" cy="{end[1]:.1f}" r="5" fill="{GREEN}"/>', id_="signal")


def layer_cards():
    """Six task cards drawn like Hoylu's task cards: a card tinted in the
    trade's colour, a darker tab in the top-left corner with the trade's short
    name, the task in bold dark text, a line of detail (days · crew), and a
    status stripe along the bottom that styles.css colours by status (blue
    planned, yellow in progress, green done or ready, coral blocked; a blocked
    card also shows Hoylu's lock corner). They start in the "sched" layout;
    script.js moves them per chapter. #deps holds the dependency lines."""
    cards = []
    w, h = CARD_W, CARD_H
    # Hoylu's status notch, measured from its task card: a thin stripe along the
    # bottom edge that rises, at 45°, into a flat-topped block in the
    # bottom-right corner about half the card's height, with a soft shadow on
    # its slope and a large dark icon in the block (dotted circle = planned, lock =
    # committed, tick = complete, cross = incomplete). Colours in styles.css.
    # The card's rounded outline clips it (#card-clip). Stroke widths here are
    # doubled because STROKE_SCALE halves them.
    top, flat, foot = h - 14.8, w - 8, w - 22.8        # block top, where its flat top starts, where the slope meets the stripe
    notch = (f'<g clip-path="url(#card-clip)">'
             f'<path d="M{foot - .9} {h} L{flat - .9} {top}" stroke="#000" stroke-opacity=".16" stroke-width="3"/>'   # the slope's shadow
             f'<path class="card-status" d="M0 {h - 1.7} H{foot + 1.7} L{flat} {top} H{w} V{h} H0 Z"/></g>'
             f'<g class="ico ico-lock" fill="{NOTCH_INK}"><rect x="{w - 8.4}" y="{h - 7.4}" width="6" height="4.9" rx=".8"/>'
             f'<path d="M{w - 7.5} {h - 7.4} v-1.5 a2.1 2.1 0 0 1 4.2 0 v1.5" fill="none" stroke="{NOTCH_INK}" stroke-width="2.6"/></g>'
             f'<path class="ico ico-tick" d="M{w - 8.6} {h - 6.4} l2 2.1 l3.8 -4.4" fill="none" stroke="{NOTCH_INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<circle class="ico ico-plan" cx="{w - 5.4}" cy="{h - 6.4}" r="2.6" fill="none" stroke="{NOTCH_INK}" stroke-width="2.2" stroke-dasharray="1.6 1.7"/>'   # planned: Hoylu's dotted circle
             f'<path class="ico ico-cross" d="M{w - 7.6} {h - 8.6} l4 4 M{w - 3.6} {h - 8.6} l-4 4" stroke="{NOTCH_INK}" stroke-width="2.8" stroke-linecap="round"/>')
    for cid, label in CARDS:
        x, y = LAYOUTS["sched"][cid]
        cards.append(f'<g class="card" id="{cid}" transform="translate({x} {y})">'
                     f'<rect class="card-bg" width="{w}" height="{h}" rx="4" fill="{tint(CHIP[cid])}"/>'
                     f'<path d="M0 4 a4 4 0 0 1 4 -4 H26 V9.5 a3 3 0 0 1 -3 3 H0 Z" fill="{CHIP[cid]}"/>'
                     f'<text x="13" y="9" text-anchor="middle" font-size="7" font-weight="700" fill="#1b2236">{TRADE[cid]}</text>'
                     f'<text x="30" y="10.5" font-size="9" font-weight="700" fill="#1b2236">{label}</text>'
                     f'<text x="30" y="20" font-size="6.5" font-weight="600" fill="#3b4466">{DETAIL[cid]}</text>'
                     + notch + '</g>')
    return g('<g id="deps"></g>' + "".join(cards), id_="cards")


def cursor(id_, name, colour, ink="#fff"):
    """A collaborator's pointer, as Hoylu draws them: an arrow filled in the
    person's colour with a white outline, and a name tag in the same colour."""
    return (f'<g class="cursor" id="{id_}"><path d="M0 0 L0 17 L5 12.5 L9 20 L12 18.6 L8 11.4 L14 11 Z" fill="{colour}" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<rect x="11" y="15" width="{len(name) * 5.1 + 11:.0f}" height="14" rx="3" fill="{colour}" stroke="#fff" stroke-width="1"/>'
            f'<text x="16.5" y="25" font-size="8.5" font-weight="700" fill="{ink}">{name}</text></g>')


def layer_cursors():
    """Chapter 5: three people moving tasks around the plan together."""
    return g(cursor("cur-pm", "Project manager", UI_CORAL, UI_BG) + cursor("cur-elec", "Electrical", UI_TEAL, UI_BG)
             + cursor("cur-dry", "Drywall", UI_YELLOW, UI_BG), id_="cursors")   # roles, not names


# =============================================================================
# Data for script.js: bar layouts, dependency arrows and label anchors
# =============================================================================
# How far each floor lifts in chapter 1. These must match the translateY values
# in styles.css §11 ("Chapter 1"), so cards placed on a floor land on it.
EXPLODE = {0: 0, 1: -52, 2: -112, 3: -172, 4: -232}


def room_centre(lv, zx, zy):
    """The point (zx, zy) units into the building, on floor lv, after the lift."""
    x, y = iso(BX + zx, BY + zy, lv * FH + .46)
    return x, y + EXPLODE[lv]


def card_at(cx, cy):
    """Card position (top-left corner) that centres a card on (cx, cy)."""
    return [round(cx - CARD_W / 2, 1), round(cy - CARD_H / 2, 1)]


CX0 = SX + 16                                                     # left edge of card rows on the sheet
def rows(xs, dy=0):
    """Cards c1…c6 one per row, 32px apart, each indented by xs[i] (a Gantt-like stair)."""
    return {f"c{i+1}": [CX0 + xs[i], SY + 48 + i * 32 + dy] for i in range(6)}


# Chapter 1: where each task happens. A pin on its room (floor lv, point x, y
# on that floor), and its card in a tidy column to the right of the lifted
# floors, joined by a thin leader line (layer_room_pins). Cards sit in the
# order of their pins, top to bottom, so no two lines cross.
ROOMS = {"c2": (2, 6, 4.5),                                   # Pour slab · L3: the whole Level 3 deck
         "c1": (1, 3, 2.4), "c3": (1, 9, 2.4),                # Level 2's four rooms
         "c6": (1, 6, 4.5),                                   # Inspection · L2: the whole floor
         "c4": (1, 3, 6.7), "c5": (1, 9, 6.7)}
ZONE_X = 690                                                  # the column's left edge
_pins = sorted(ROOMS, key=lambda c: room_centre(*ROOMS[c])[1])
ZONE_CARDS = {}
for _i, _c in enumerate(_pins):
    _y = 214 if _i == 0 else 296 + (_i - 1) * 36            # Level 3's task, then a gap, then Level 2's five
    ZONE_CARDS[_c] = [ZONE_X, _y]


def layer_room_pins():
    """Chapter 1: a dot in each task's colour on its room, with a thin line to
    the task's card in the column beside the floors."""
    p = []
    for c, (lv, x, y) in ROOMS.items():
        px, py = room_centre(lv, x, y)
        cx, cy = ZONE_CARDS[c][0], ZONE_CARDS[c][1] + CARD_H / 2
        p.append(f'<path d="M{px:.1f} {py:.1f} L{cx - 14:.1f} {cy:.1f} H{cx}" fill="none" stroke="{CHIP[c]}" stroke-width="1" opacity=".8"/>'
                 f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="{CHIP[c]}" stroke="#1b2238" stroke-width="2"/>')
    return g("".join(p), cls="room-pins")


LAYOUTS = {
    "sched":    rows([0, 40, 84, 110, 150, 196]),                 # the schedule: each task after the one it depends on
    "shift":    rows([0, 40, 84, 110, 194, 214]),                 # chapter 4: rain delay pushes the later tasks right
    "conflict": {**rows([0, 40, 84, 110, 150, 196]), "c4": [CX0 + 96, SY + 48 + 2 * 32 + 10]},   # chapter 5: plumbing lands on electrical
    "resolved": rows([0, 40, 84, 166, 196, 214]),                 # chapter 5, after: plumbing moved after electrical
    "pull":     {"c1": [CX0, SY + 70], "c2": [CX0, SY + 104], "c3": [CX0 + 102, SY + 70],      # chapter 2 (hidden behind the four boards)
                 "c4": [CX0 + 102, SY + 104], "c5": [CX0 + 204, SY + 70], "c6": [CX0 + 204, SY + 104]},
    "zones":    ZONE_CARDS,                                       # chapter 1: a tidy list beside the floors, pinned to rooms
    "reports":  {f"c{i+1}": [CX0, SY + 52 + i * 30] for i in range(6)},   # chapter 6: a list beside the reports
}

ANCHORS = {                                                       # points labels can be pinned to (script.js CHAPTERS → labels)
    "foreman":  [round(v, 1) for v in iso(20.5, 20.5)],
    "pour":     [round(v, 1) for v in iso(PX + 4, PY + 3.5)],
    "crew":     [round(v, 1) for v in iso(14, 24.4)],
    "lv2face":  [round(v, 1) for v in iso(BX + 6, BY + BD, 1.5 * FH + .2)],         # Level 2's front face
    "conflict": [round(v, 1) for v in iso(BX + 12, BY + 4.5, 1.5 * FH + .2)],       # Level 2's side face
    "lv1":      [round(v, 1) for v in room_centre(1, 6, 0)],                         # Level 2's back edge, lifted
    "board":    [BX0 + BWd / 2, BY0],                                                 # top of the trailer's plan board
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
    layer_room_pins(),
    layer_cards(),
    layer_cursors(),
]

BLUEPRINT = {"layouts": LAYOUTS, "anchors": ANCHORS, "card": [CARD_W, CARD_H]}
svg = (f'<svg class="site" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" focusable="false" aria-hidden="true" '
       f'font-family="Montserrat, system-ui, sans-serif" data-blueprint=\'{json.dumps(BLUEPRINT, separators=(",", ":"))}\'>'
       + "".join(LAYERS) + '</svg>')

# Keep the page light: coordinates to one decimal place (well below a pixel at
# any zoom), and no leading zeros ("0.5" -> ".5").
_GEOMETRY = re.compile(r'\b(points|d|x|y|x1|y1|x2|y2|cx|cy|r|rx|ry|width|height|transform)="([^"]*)"')
svg = _GEOMETRY.sub(lambda m: f'{m.group(1)}="' + re.sub(r"-?\d+\.\d{2,}", lambda n: f"{float(n.group(0)):.1f}", m.group(2)) + '"', svg)
_open, _body = svg[:svg.index(">") + 1], svg[svg.index(">") + 1:]   # (the opening tag holds the JSON blueprint: leave it alone)
svg = _open + re.sub(r'(?<=[="\s,(:-])0\.(?=\d)', ".", _body)

# STROKE_SCALE (set at the top, beside LW) is applied last to every outline
# attribute (stroke-width up to 4; the PPC donut's thick ring is a shape, not an
# outline). The workers' strokes sit in style="" and are scaled in figure_symbols().
svg = re.sub(r'stroke-width="([0-9.]+)"',
             lambda m: f'stroke-width="{float(m.group(1)) * STROKE_SCALE:g}"' if float(m.group(1)) <= 4 else m.group(0), svg)

if __name__ == "__main__":
    machines = pathlib.Path(__file__).resolve().parent.parent / "public" / "hoylu" / "img" / "machines.svg"
    machines.parent.mkdir(exist_ok=True)
    machines.write_text('<svg xmlns="http://www.w3.org/2000/svg"><!-- Generated by scripts/hoylu-site.py from '
                        'scripts/hoylu-art/machine-*.svg: do not edit by hand. --><defs>' + machine_symbols() + '</defs></svg>')
    page = pathlib.Path(__file__).resolve().parent.parent / "public" / "hoylu" / "index.html"
    html, n = re.subn(r'<svg class="site" viewBox.*?</svg>', lambda m: svg, page.read_text(), count=1, flags=re.S)
    assert n == 1, "Couldn't find <svg class=\"site\"> in index.html"
    page.write_text(html)
    print(f"Updated {page.relative_to(page.parents[2])}: drawing is {len(svg):,} characters.")
