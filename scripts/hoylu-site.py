"""Draw the construction site for the Hoylu concept page (laur3n.net/hoylu).

WHAT THIS MAKES
    One isometric drawing of a construction site: ground plate, a five-floor
    building, two tower cranes, a site trailer with a plan board, a concrete
    mixer, a pickup, crews, weather, a look-ahead planning board, six task
    cards and two collaborators' cursors. It is written as <svg class="site">
    straight into public/hoylu/index.html, replacing the previous drawing.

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
    drawing (viewBox 1000 × 820). Flat things that aren't part of the site
    (the planning board, cards, cursors) are placed straight in drawing pixels.

LAYERS (back to front) — the ids styles.css and script.js rely on
    #ground          the site plate, its grid and a dimension line
    #shadows         soft shadows of the building, trailer, vehicles, cranes
    #pour            the concrete pour bay (front right)
    #pour-stop       coral fill over the pour bay: "pour stopped" (chapter 4)
    #crane-a         tower crane behind the building (.trolley slides on the jib)
    #building        .level.lv0 … .lv4: each floor's slab, rooms (.zone) and
                     columns (.cols); .glazing on the lower two floors
    #progress        later glazing (.glazing-late / -final), .rebar, Level 2's
                     status band (.zone-flag) and the clash glow (.zone-conflict)
    #crane-b         tower crane in front of the building
    #trailer         the site trailer
    #trailer-board   the small "The plan" board on the trailer (.tb-live bar)
    #mixer #pickup   vehicles
    #people          crews; #foreman (with phone) and #next-crew (drywall)
    #weather         .storm tint, .rain drops (.drop), clouds (chapter 4)
    #sheet           the "Level 2 · Look-ahead" board, with .reports (chapter 6)
                     and .formats (four ways to plan, chapter 2)
    #signal          the dashed pulse from the foreman's phone to the board
    #cards           six task cards #c1…#c6 and #deps (lines, drawn by script.js)
    #cursors         #cur-ana and #cur-dev (chapter 5)

DATA FOR script.js (stored on the SVG as data-blueprint)
    layouts   where the six cards sit in each arrangement (LAYOUTS below)
    anchors   named points labels can be pinned to (ANCHORS below)
    card      the card size

COMMON EDITS
    Rename a task ............. CARDS
    Change a card arrangement . LAYOUTS (script.js picks one per chapter)
    Move or add a person ...... layer_people()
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

BLUE, CORAL, YELLOW, GREEN, NAVY = "#6082FA", "#F9667F", "#FFD000", "#3EE07A", "#252D43"   # Hoylu brand colours
LINE = "#8aa2ff"                          # drafting lines on navy
WHITE, PALE, PALE2, SHADE = "#ffffff", "#e8eefc", "#cfd9f3", "#aebbe0"   # light faces of solid things, lightest to darkest
CRANE_EDGE = "#9a7a00"                    # outlines on yellow crane parts

# Site layout, in site units
GX, GY = 34, 26                           # ground plate size
BX, BY, BW, BD, FH = 9, 5, 12, 9, 3.4     # building: corner x, y; width; depth; floor height
PX, PY = 22, 15                           # pour bay corner (8 × 7 units)
TX, TY = 2, 17                            # site trailer corner (9 × 3.6 units)

# Flat panels, in drawing pixels
BX0, BY0, BWd, BHt = 232, 300, 156, 92    # the trailer's "The plan" board: x, y, width, height
SX, SY, SW, SH = 24, 40, 330, 250         # the look-ahead board (#sheet): x, y, width, height

# The task cards: id and label. script.js moves them; styles.css colours them by status.
CARDS = [("c1", "Framing · L2"), ("c2", "Pour slab · L3"), ("c3", "Electrical · L2"),
         ("c4", "Plumbing · L2"), ("c5", "Drywall · L2"), ("c6", "Inspection · L2")]
CARD_W, CARD_H = 100, 28                  # card size in drawing pixels
CHIP = {"c1": YELLOW, "c2": CORAL, "c3": BLUE, "c4": "#12d4c9", "c5": GREEN, "c6": "#b8c6fb"}   # each task's colour on the four planning boards

RAIN_DROPS = 120                          # chapter 4's rain
RAIN_SEED = 4                             # fixed, so the drops land in the same places every run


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


def line(p, q, stroke=LINE, sw=1, cls="", extra=""):
    """A straight line between two site points."""
    (a, b), (c, d) = iso(*p), iso(*q)
    k = f' class="{cls}"' if cls else ""
    return f'<line{k} x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def box(x, y, z, dx, dy, dz, top=WHITE, left=PALE, right=PALE2, stroke=BLUE, sw=1.2, cls=""):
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


def front_window(x0, z, width=3.4):
    """A glass panel on the building's front-left face (the +y side)."""
    y = BY + BD + .01
    return poly([(x0, y, z + .3), (x0 + width, y, z + .3), (x0 + width, y, z + FH - .7), (x0, y, z + FH - .7)], fill="url(#glass)", stroke=BLUE, sw=.8)


def side_window(y0, z, depth=3.9):
    """A glass panel on the building's front-right face (the +x side)."""
    x = BX + BW + .01
    return poly([(x, y0, z + .3), (x, y0 + depth, z + .3), (x, y0 + depth, z + FH - .7), (x, y0, z + FH - .7)], fill="url(#glass)", stroke=BLUE, sw=.8)


# =============================================================================
# Layers, back to front. Each function returns one top-level group.
# =============================================================================
def defs():
    """Gradients used by the layers."""
    return ('<defs>'
            '<radialGradient id="groundg" cx=".55" cy=".45" r=".65"><stop offset="0" stop-color="#2f3a5e"/><stop offset="1" stop-color="#262f49"/></radialGradient>'
            '<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9d6ff"/><stop offset="1" stop-color="#7f99f5"/></linearGradient>'
            '</defs>')


def layer_ground():
    """The site plate: a navy slab with a faint 2-unit grid and a drafting
    dimension line along its front edge."""
    p = [poly([(0, 0, 0), (GX, 0, 0), (GX, GY, 0), (0, GY, 0)], fill="url(#groundg)", stroke=BLUE, sw=1.4)]
    p.append(poly([(0, GY, 0), (GX, GY, 0), (GX, GY, -1.2), (0, GY, -1.2)], fill="#1a2135", stroke=BLUE, sw=1.2))   # front-left edge
    p.append(poly([(GX, 0, 0), (GX, GY, 0), (GX, GY, -1.2), (GX, 0, -1.2)], fill="#161c2e", stroke=BLUE, sw=1.2))   # front-right edge
    for i in range(2, GX, 2): p.append(line((i, 0, 0), (i, GY, 0), stroke="#3b4f9c", sw=.6))
    for j in range(2, GY, 2): p.append(line((0, j, 0), (GX, j, 0), stroke="#3b4f9c", sw=.6))
    a, b = iso(0, GY + 2.2, 0), iso(GX, GY + 2.2, 0)
    p.append(f'<g class="dims" stroke="{LINE}" stroke-width=".8" fill="none" opacity=".7"><line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>'
             + "".join(line((x, GY + 1.6, 0), (x, GY + 2.8, 0), sw=.8) for x in (0, 10, 20, 34)) + '</g>')
    return g("".join(p), id_="ground")


def shadow(x, y, dx, dy, length):
    """A soft shadow under a dx × dy footprint, cast `length` units toward -x
    (the light comes from the upper right)."""
    return poly([(x, y, 0), (x, y + dy, 0), (x - length, y + dy + length * .25, 0), (x - length, y + length * .25, 0)], fill="#05070d", extra='opacity=".35"') + \
           poly([(x, y, 0), (x + dx, y, 0), (x + dx, y + dy, 0), (x, y + dy, 0)], fill="#05070d", extra='opacity=".25"')


def layer_shadows():
    return g(shadow(9, 5, 12, 9, 7)            # building
             + shadow(2, 17, 9, 3.6, 2.4)      # trailer
             + shadow(25, 23.2, 8, 2.4, 1.6)   # mixer
             + shadow(1, 23.2, 4.6, 2.1, 1.2)  # pickup
             + shadow(5, 3, .9, .9, 9)         # crane A
             + shadow(27, 12, .9, .9, 7),      # crane B
             id_="shadows")


def layer_pour():
    """The concrete pour bay: a dashed outline, the wet concrete and float lines."""
    return g(poly([(PX, PY, 0), (PX + 8, PY, 0), (PX + 8, PY + 7, 0), (PX, PY + 7, 0)], fill="#2a3352", stroke=LINE, sw=1, extra='stroke-dasharray="4 3"')
             + poly([(PX, PY, .05), (PX + 8, PY, .05), (PX + 8, PY + 7, .05), (PX, PY + 7, .05)], cls="pour-fill", fill="#c4ccdc")
             + "".join(line((PX + i, PY, .1), (PX + i, PY + 7, .1), stroke="#7f8db3", sw=.5) for i in range(2, 8, 2)), id_="pour")


def layer_pour_stop():
    """Coral over the pour bay, shown in chapter 4 when rain stops the pour."""
    return g(poly([(PX, PY, .07), (PX + 8, PY, .07), (PX + 8, PY + 7, .07), (PX, PY + 7, .07)], cls="pour-stop", fill=CORAL), id_="pour-stop")


def crane(id_, x, y, height, jib, counter, trolley=.65):
    """A tower crane at (x, y): a lattice mast `height` units tall, a jib
    reaching `jib` units toward +x and a counter-jib `counter` units toward -x.
    The hook and its load hang from a .trolley group, `trolley` of the way
    along the jib; styles.css slides it between chapters."""
    p = []
    w = .9
    # lattice mast
    p.append(box(x, y, 0, w, w, height, top=YELLOW, left="#ffe14d", right="#e6bb00", stroke=CRANE_EDGE, sw=.8))
    for k in range(0, int(height), 2):
        p.append(line((x, y + w, k), (x + w, y + w, k + 2), stroke=CRANE_EDGE, sw=.7))
        p.append(line((x + w, y, k), (x + w, y + w, k + 2), stroke=CRANE_EDGE, sw=.7))
    top = height
    # cab
    p.append(box(x - .2, y - .2, top, 1.3, 1.3, 1.1, top="#fff", left=PALE, right=PALE2, stroke=BLUE, sw=.8))
    # jib, counter-jib and the counterweight
    p.append(box(x + w, y + .25, top + .6, jib, .4, .45, top=YELLOW, left="#ffe14d", right="#e6bb00", stroke=CRANE_EDGE, sw=.7))
    p.append(box(x - counter, y + .25, top + .6, counter, .4, .45, top=YELLOW, left="#ffe14d", right="#e6bb00", stroke=CRANE_EDGE, sw=.7))
    p.append(box(x - counter, y + .05, top - .1, 1.6, .8, .9, top="#d5dbea", left="#b9c3da", right="#9eabc8", stroke=BLUE, sw=.7))
    # pendant ties from the mast top to both jibs
    p.append(line((x + .45, y + .45, top + 3), (x + w + jib * .9, y + .45, top + 1.05), stroke=CRANE_EDGE, sw=.8))
    p.append(line((x + .45, y + .45, top + 3), (x - counter + .4, y + .45, top + 1.05), stroke=CRANE_EDGE, sw=.8))
    p.append(line((x + .45, y + .45, top + 1.1), (x + .45, y + .45, top + 3), stroke=CRANE_EDGE, sw=1))
    # trolley: hook cable and load
    tx = x + w + jib * trolley
    hook_top, hook_bot = iso(tx, y + .45, top + .6), iso(tx, y + .45, top - 6)
    load = box(tx - .8, y - .3, top - 7.4, 1.6, 1.5, 1.2, top="#f0f3fb", left="#cfd9f3", right="#aebbe0", stroke=BLUE, sw=.8)
    p.append(g(f'<line x1="{hook_top[0]:.1f}" y1="{hook_top[1]:.1f}" x2="{hook_bot[0]:.1f}" y2="{hook_bot[1]:.1f}" stroke="#d0d6e6" stroke-width="1"/>' + load, cls="trolley"))
    return g("".join(p), id_=id_, cls="crane")


def layer_building():
    """Five floors (.level.lv0 = ground floor … lv4 = roof, still framing) on a
    BW × BD footprint. Each floor is a slab; Levels 2 and 3 (lv1, lv2) carry
    four rooms (.zone) that the tasks belong to; columns (.cols) stand between
    floors. Chapter 1 lifts the floors apart (styles.css §11)."""
    levels = []
    for lv in range(5):
        z = lv * FH
        parts = [box(BX, BY, z, BW, BD, .45, top="#f4f7ff", left=PALE, right=PALE2, cls="slab")]
        top = z + .46
        if lv in (1, 2):
            rooms = [("za", BX + .6, BY + .6, 5.2, 3.8), ("zb", BX + 6.2, BY + .6, 5.2, 3.8),
                     ("zc", BX + .6, BY + 4.8, 5.2, 3.6), ("zd", BX + 6.2, BY + 4.8, 5.2, 3.6)]
            for zid, x0, y0, dx, dy in rooms:
                parts.append(poly([(x0, y0, top), (x0 + dx, y0, top), (x0 + dx, y0 + dy, top), (x0, y0 + dy, top)],
                                  cls=f"zone zone-{zid} lv{lv}", fill="#dfe7fb", stroke="#9fb3ee", sw=.8))
            # interior walls between the rooms
            parts.append(line((BX + 6, BY + .3, top), (BX + 6, BY + BD - .3, top), stroke=BLUE, sw=1.4))
            parts.append(line((BX + .3, BY + 4.5, top), (BX + BW - .3, BY + 4.5, top), stroke=BLUE, sw=1.4))
        if lv < 4:   # columns up to the next floor (the roof has none above it)
            cols = []
            for cx in (0, 4, 8, 12):
                for cy in (0, 4.5, 9):
                    x, y = BX + min(cx, BW - .5), BY + min(cy, BD - .5)
                    cols.append(box(x, y, z + .45, .5, .5, FH - .45, top=WHITE, left=PALE, right=SHADE, sw=.8))
            parts.append(g("".join(cols), cls="cols"))
        levels.append(g("".join(parts), cls=f"level lv{lv}", extra=f'data-level="{lv}"'))
    # glass on the two lowest floors, both front faces
    glaze = []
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
    rebar = "".join(line((BX + cx, BY + cy, 4 * FH + .45), (BX + cx, BY + cy, 4 * FH + 1.6), stroke=SHADE, sw=1.2)
                    for cx in (0.2, 4.2, 8.2, 11.8) for cy in (0.2, 4.7, 8.8))
    fy, z0, z1 = BY + BD + .02, FH + .5, 2 * FH - .1        # Level 2's band on the front face
    flag = poly([(BX, fy, z0), (BX + 6, fy, z0), (BX + 6, fy, z1), (BX, fy, z1)], cls="zone-flag", fill=YELLOW)
    flag_b = poly([(BX + 6, fy, z0), (BX + 12, fy, z0), (BX + 12, fy, z1), (BX + 6, fy, z1)], cls="zone-flag zone-flag-b", fill=BLUE)
    sx = BX + 12.02                                         # the clash glow on the side face
    clash = poly([(sx, BY, z0), (sx, BY + 9, z0), (sx, BY + 9, z1), (sx, BY, z1)], cls="zone-conflict", fill=CORAL)
    return g("".join(late) + g(rebar, cls="rebar") + flag + flag_b + clash, id_="progress")


def layer_trailer():
    """The site trailer, front left: windows on its long face, a door, a step."""
    p = [box(TX, TY, .3, 9, 3.6, 3.2, top="#f4f7ff", left=WHITE, right=PALE2, stroke=BLUE, sw=1.1)]
    for i in range(3):
        x0 = TX + .8 + i * 2.6
        p.append(poly([(x0, TY + 3.61, 1.6), (x0 + 1.9, TY + 3.61, 1.6), (x0 + 1.9, TY + 3.61, 2.9), (x0, TY + 3.61, 2.9)], fill="url(#glass)", stroke=BLUE, sw=.8))
    p.append(poly([(TX + 9.01, TY + 1, .3), (TX + 9.01, TY + 2.2, .3), (TX + 9.01, TY + 2.2, 2.8), (TX + 9.01, TY + 1, 2.8)], fill="#c7d2ef", stroke=BLUE, sw=.8))   # door
    p.append(box(TX + 9.2, TY + .9, 0, 1.2, 1.4, .3, top=PALE, left=PALE2, right=SHADE, stroke=BLUE, sw=.7))   # step
    p.append(box(TX - .2, TY - .2, .0, .4, .4, .3, top=SHADE, left=SHADE, right=SHADE, stroke=BLUE, sw=.6))   # corner jack
    return g("".join(p), id_="trailer")


def layer_trailer_board():
    """"The plan": a small schedule board on a post above the trailer, where
    the foreman's update lands in chapters 0 and 3 (.tb-live turns green)."""
    roof = iso(TX + 4.5, TY + 1.8, 3.5)
    p = [f'<line x1="{roof[0]:.1f}" y1="{roof[1]:.1f}" x2="{roof[0]:.1f}" y2="{BY0 + BHt}" stroke="{BLUE}" stroke-width="2"/>',
         f'<rect x="{BX0}" y="{BY0}" width="{BWd}" height="{BHt}" rx="6" fill="#1b2238" stroke="{LINE}" stroke-width="1.4"/>',
         f'<text x="{BX0 + 10}" y="{BY0 + 17}" fill="#dfe6ff" font-size="11" font-weight="700">The plan</text>']
    for i, (x0, w, cls) in enumerate(((10, 70, "tb-bar"), (40, 80, "tb-bar tb-live"), (70, 70, "tb-bar"))):
        p.append(f'<rect class="{cls}" x="{BX0 + x0}" y="{BY0 + 28 + i * 20}" width="{w}" height="12" rx="3" fill="{BLUE if i != 1 else YELLOW}"/>')
    return g("".join(p), id_="trailer-board")


def layer_mixer(x=25, y=23.2):
    """A concrete mixer truck parked by the pour bay, chute toward it."""
    p = [box(x, y, .6, 7.5, 2.4, .5, top="#e6ebf7", left=PALE, right=PALE2, stroke=BLUE, sw=.8)]           # chassis
    p.append(box(x + 6, y, 1.1, 2, 2.4, 1.9, top=WHITE, left=WHITE, right=PALE2, stroke=BLUE, sw=.8))       # cab
    p.append(poly([(x + 6.3, y + 2.41, 2), (x + 7.7, y + 2.41, 2), (x + 7.7, y + 2.41, 2.8), (x + 6.3, y + 2.41, 2.8)], fill="url(#glass)", stroke=BLUE, sw=.6))
    cx, cy = iso(x + 3, y + 1.2, 2.6)                                                                         # drum
    p.append(f'<g class="drum"><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="30" ry="17" fill="{YELLOW}" stroke="{CRANE_EDGE}" stroke-width="1" transform="rotate(30 {cx:.1f} {cy:.1f})"/>'
             f'<path d="M{cx-20:.1f} {cy-6:.1f} Q{cx:.1f} {cy+8:.1f} {cx+20:.1f} {cy+6:.1f}" stroke="{CRANE_EDGE}" stroke-width="1.2" fill="none"/></g>')
    a, b = iso(x + .2, y + .4, 2), iso(x - 1.6, y - .8, .9)                                                 # chute
    p.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#9eabc8" stroke-width="4" stroke-linecap="round"/>')
    for wx in (1, 3.2, 6.8):                                                                                  # wheels
        c = iso(x + wx, y + 2.4, .55)
        p.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="6" fill="{NAVY}" stroke="{BLUE}" stroke-width="1.2"/>')
    return g("".join(p), id_="mixer")


def layer_pickup(x=1, y=23.2):
    """A pickup truck by the trailer."""
    p = [box(x, y, .5, 4.6, 2.1, .9, top=WHITE, left=WHITE, right=PALE2, stroke=BLUE, sw=.8),
         box(x + 2.4, y, 1.4, 1.9, 2.1, 1, top=WHITE, left=WHITE, right=PALE2, stroke=BLUE, sw=.8)]
    p.append(poly([(x + 2.6, y + 2.11, 1.6), (x + 4.1, y + 2.11, 1.6), (x + 4.1, y + 2.11, 2.2), (x + 2.6, y + 2.11, 2.2)], fill="url(#glass)", stroke=BLUE, sw=.6))
    for wx in (.9, 3.6):
        c = iso(x + wx, y + 2.1, .45)
        p.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="5" fill="{NAVY}" stroke="{BLUE}" stroke-width="1.2"/>')
    return g("".join(p), id_="pickup")


def person(id_, x, y, z=0, vest=YELLOW, hat=WHITE, pose="stand", scale=1.0, flip=False, cls=""):
    """A worker standing at site point (x, y, z), drawn upright (not skewed).
    pose: "stand", "phone" (holding a phone), "point" or "carry" (a board
    overhead). flip mirrors them. People are drawn 1.3× so they read on phones."""
    fx, fy = iso(x, y, z)
    s = scale * 1.3
    m = -1 if flip else 1
    legs = (f'<path d="M{-3*s:.1f} {-20*s:.1f} L{-4*s:.1f} {-1*s:.1f} M{3*s:.1f} {-20*s:.1f} L{4.5*s:.1f} {-1*s:.1f}" stroke="#2f3a5c" stroke-width="{4.2*s:.1f}" stroke-linecap="round"/>'
            f'<path d="M{-6.5*s:.1f} 0 H{-2*s:.1f} M{2*s:.1f} 0 H{7*s:.1f}" stroke="#1b2236" stroke-width="{2.6*s:.1f}" stroke-linecap="round"/>')
    torso = f'<path d="M{-6*s:.1f} {-21*s:.1f} Q{-6.5*s:.1f} {-33*s:.1f} 0 {-35*s:.1f} Q{6.5*s:.1f} {-33*s:.1f} {6*s:.1f} {-21*s:.1f} Z" fill="{vest}" stroke="#1b2236" stroke-width="{.9*s:.1f}"/>'
    stripe = f'<path d="M{-5.6*s:.1f} {-26*s:.1f} H{5.6*s:.1f}" stroke="#fff" stroke-width="{1.4*s:.1f}" opacity=".85"/>'   # hi-vis stripe
    if pose == "phone":
        arms = (f'<path d="M{-5.5*s:.1f} {-31*s:.1f} Q{-8*s:.1f} {-24*s:.1f} {-6*s:.1f} {-19*s:.1f}" stroke="#2f3a5c" stroke-width="{3.2*s:.1f}" fill="none" stroke-linecap="round"/>'
                f'<path d="M{5.5*s:.1f} {-31*s:.1f} Q{9*s:.1f} {-26*s:.1f} {4*s:.1f} {-28*s:.1f}" stroke="#2f3a5c" stroke-width="{3.2*s:.1f}" fill="none" stroke-linecap="round"/>'
                f'<rect x="{1.5*s:.1f}" y="{-33.5*s:.1f}" width="{4.4*s:.1f}" height="{7*s:.1f}" rx="{1*s:.1f}" fill="#1b2236" stroke="#fff" stroke-width="{.7*s:.1f}" class="phone"/>')
    elif pose == "point":
        arms = (f'<path d="M{-5.5*s:.1f} {-31*s:.1f} Q{-8*s:.1f} {-24*s:.1f} {-6*s:.1f} {-19*s:.1f}" stroke="#2f3a5c" stroke-width="{3.2*s:.1f}" fill="none" stroke-linecap="round"/>'
                f'<path d="M{5.5*s:.1f} {-31*s:.1f} L{14*s:.1f} {-36*s:.1f}" stroke="#2f3a5c" stroke-width="{3.2*s:.1f}" fill="none" stroke-linecap="round"/>')
    elif pose == "carry":
        arms = (f'<path d="M{-5.5*s:.1f} {-31*s:.1f} L{-7*s:.1f} {-40*s:.1f} M{5.5*s:.1f} {-31*s:.1f} L{7*s:.1f} {-40*s:.1f}" stroke="#2f3a5c" stroke-width="{3.2*s:.1f}" stroke-linecap="round"/>'
                f'<rect x="{-11*s:.1f}" y="{-44*s:.1f}" width="{22*s:.1f}" height="{3.4*s:.1f}" rx="1" fill="#e6ebf7" stroke="{BLUE}" stroke-width="{.7*s:.1f}"/>')
    else:
        arms = f'<path d="M{-5.5*s:.1f} {-31*s:.1f} Q{-8*s:.1f} {-24*s:.1f} {-6.5*s:.1f} {-18*s:.1f} M{5.5*s:.1f} {-31*s:.1f} Q{8*s:.1f} {-24*s:.1f} {6.5*s:.1f} {-18*s:.1f}" stroke="#2f3a5c" stroke-width="{3.2*s:.1f}" fill="none" stroke-linecap="round"/>'
    head = (f'<circle cx="0" cy="{-39.5*s:.1f}" r="{4.3*s:.1f}" fill="#f2c9a5" stroke="#1b2236" stroke-width="{.8*s:.1f}"/>'
            f'<path d="M{-5.4*s:.1f} {-41*s:.1f} Q0 {-49*s:.1f} {5.4*s:.1f} {-41*s:.1f} Z M{-6.6*s:.1f} {-41*s:.1f} H{6.6*s:.1f}" fill="{hat}" stroke="#1b2236" stroke-width="{.9*s:.1f}"/>')   # hard hat
    k = f' class="person {cls}"' if cls else ' class="person"'
    return f'<g id="{id_}"{k} transform="translate({fx:.1f} {fy:.1f}) scale({m} 1)"><ellipse cx="0" cy="0" rx="{8*s:.1f}" ry="{3*s:.1f}" fill="#000" opacity=".25"/>{legs}{torso}{stripe}{arms}{head}</g>'


def layer_people():
    """The crews. #foreman marks work done on his phone (chapters 0, 3, 4);
    #next-crew, two drywallers, walks to the building in chapter 3."""
    crews = [
        person("foreman", 20.5, 20.5, pose="phone", vest=YELLOW, hat=WHITE, scale=1.15),
        person("pour-1", 24.5, 17, pose="stand", vest="#ff9f43", hat=YELLOW),               # concrete crew at the pour
        person("pour-2", 27, 20.5, pose="point", vest="#ff9f43", hat=YELLOW, flip=True),
        person("pm", 6.5, 15.4, pose="point", vest=BLUE, hat=WHITE, scale=1.05),            # project manager by the trailer
        person("lead", 9.4, 15.4, pose="stand", vest=CORAL, hat=WHITE, scale=1.05, flip=True),
        g(person("drywall-1", 13, 24, pose="carry", vest=GREEN, hat=WHITE)
          + person("drywall-2", 15.3, 24.6, pose="carry", vest=GREEN, hat=WHITE), id_="next-crew"),
    ]
    return g("".join(crews), id_="people")


def layer_weather():
    """Chapter 4's storm: a dark tint over everything, rain (each drop has its
    own start delay, --d) and three heavy clouds."""
    clouds = [f'<g transform="translate({cx} {cy}) scale({sc})"><path d="M-62 18 Q-70 -8 -40 -10 Q-34 -36 -6 -30 Q14 -50 38 -30 Q66 -30 64 -4 Q84 6 70 18 Z" fill="#9aa6c4" stroke="#6f7ea6" stroke-width="1.2"/></g>'
              for cx, cy, sc in ((560, 140, 1.25), (700, 175, 1.0), (430, 190, .85))]
    rng = random.Random(RAIN_SEED)
    drops = []
    for _ in range(RAIN_DROPS):              # each drop: a spot over the site, then its start delay
        x, y = rng.uniform(330, 900), rng.uniform(150, 660)
        drops.append(f'<line class="drop" x1="{x:.0f}" y1="{y:.0f}" x2="{x-8:.0f}" y2="{y+22:.0f}" stroke="#dbe6ff" stroke-width="2.2" stroke-linecap="round" style="--d:{rng.random():.2f}s"/>')
    storm = '<rect class="storm" x="-200" y="-200" width="1400" height="1220" fill="#0b1020" opacity=".38"/>'
    return g(storm + g("".join(drops), cls="rain") + "".join(clouds), id_="weather")


def planning_board(x, y, title, chips, extra=""):
    """One of chapter 2's four small boards: a title and the six task chips
    (chips: (card id, x, y, width) inside the board)."""
    b = [f'<rect x="{x}" y="{y}" width="157" height="98" rx="5" fill="#232c48" stroke="#4a5ea8" stroke-width="1"/>',
         f'<text x="{x + 9}" y="{y + 16}" fill="#fff" font-size="11" font-weight="700">{title}</text>', extra]
    b += [f'<rect x="{x + cx}" y="{y + cy}" width="{w}" height="10" rx="3" fill="{CHIP[c]}"/>' for c, cx, cy, w in chips]
    return "".join(b)


def layer_sheet():
    """"Level 2 · Look-ahead": the planning workspace, drawn as a drafting sheet
    floating above the site, with a leader line down to the trailer it lives
    in. It holds the reports (chapter 6) and the four ways to plan (chapter 2);
    the task cards (layer_cards) sit on top of it in chapters 5-6."""
    p = [f'<rect class="sheet-bg" x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="6" fill="#1b2238" stroke="{LINE}" stroke-width="1.2"/>']
    for x in range(SX + 100, SX + SW, 58):                                                     # week columns
        p.append(f'<line x1="{x}" y1="{SY + 40}" x2="{x}" y2="{SY + SH - 10}" stroke="#34427a" stroke-width=".8" stroke-dasharray="2 3"/>')
    p.append(f'<line x1="{SX + 12}" y1="{SY + 34}" x2="{SX + SW - 12}" y2="{SY + 34}" stroke="#34427a" stroke-width="1"/>')
    p.append(f'<text class="sheet-title" x="{SX + 14}" y="{SY + 23}" fill="#dfe6ff" font-size="12.5" font-weight="700">Level 2 · Look-ahead</text>')
    for k, week in enumerate(("Wk 1", "Wk 2", "Wk 3", "Wk 4")):
        p.append(f'<text x="{SX + 160 + k * 44}" y="{SY + 23}" fill="#8f9cc9" font-size="10" font-weight="600">{week}</text>')
    for (x, y) in ((SX, SY), (SX + SW, SY), (SX, SY + SH), (SX + SW, SY + SH)):                 # drafting corner ticks
        p.append(f'<path d="M{x-8} {y} H{x+8} M{x} {y-8} V{y+8}" stroke="{LINE}" stroke-width="1"/>')

    # Reports (chapter 6): plan completion (PPC) donut, why work slipped, progress
    rep = [f'<g class="rep rep-donut" transform="translate({SX + 248} {SY + 118})"><circle r="38" fill="none" stroke="#34427a" stroke-width="12"/>'
           f'<circle class="donut" r="38" fill="none" stroke="{GREEN}" stroke-width="12" stroke-dasharray="239" stroke-dashoffset="239" transform="rotate(-90)"/>'
           f'<text y="5" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">PPC</text></g>']
    for i, (label, w, colour) in enumerate((("Weather", 70, CORAL), ("Materials", 40, YELLOW), ("Crew", 26, BLUE))):
        y = SY + 182 + i * 20
        rep.append(f'<g class="rep rep-bar" style="--i:{i}"><text x="{SX + 172}" y="{y + 9}" fill="#b8c6fb" font-size="10" font-weight="600">{label}</text>'
                   f'<rect class="rep-fill" x="{SX + 232}" y="{y}" width="{w}" height="10" rx="3" fill="{colour}"/></g>')
    rep.append(f'<g class="rep rep-progress"><text x="{SX + 172}" y="{SY + 62}" fill="#b8c6fb" font-size="10" font-weight="600">Progress</text>'
               f'<rect x="{SX + 232}" y="{SY + 53}" width="84" height="10" rx="3" fill="#34427a"/><rect class="rep-fill" x="{SX + 232}" y="{SY + 53}" width="58" height="10" rx="3" fill="{BLUE}"/></g>')
    p.append(g("".join(rep), cls="reports"))

    # Four ways to plan (chapter 2): the same six tasks on four boards
    x0, y0 = SX + 6, SY + 42
    boards = [
        planning_board(x0, y0, "Pull plan",
                       [("c1", 9, 30, 40), ("c2", 9, 46, 40), ("c3", 58, 30, 40), ("c4", 58, 46, 40), ("c5", 107, 30, 40), ("c6", 107, 46, 40)],
                       "".join(f'<path d="M{x0 + 51 + k * 49} {y0 + 40} h5" stroke="#8aa2ff" stroke-width="1.4"/>' for k in range(2))),          # hand-off arrows
        planning_board(x0 + 163, y0, "Weekly plan",
                       [("c1", 9, 28, 46), ("c2", 30, 41, 46), ("c3", 58, 54, 46), ("c4", 72, 28, 40), ("c5", 96, 67, 46), ("c6", 112, 80, 36)],
                       "".join(f'<line x1="{x0 + 163 + 9 + k * 28}" y1="{y0 + 24}" x2="{x0 + 163 + 9 + k * 28}" y2="{y0 + 92}" stroke="#34427a" stroke-dasharray="2 3"/>' for k in range(6))),   # day lines
        planning_board(x0, y0 + 104, "Daily huddle",
                       [(c, 9, 26 + k * 12, 98) for k, c in enumerate(("c1", "c3", "c5", "c2", "c4", "c6"))],
                       "".join(f'<circle cx="{x0 + 124}" cy="{y0 + 104 + 31 + k * 12}" r="4" fill="{GREEN if k < 3 else "none"}" stroke="{GREEN}" stroke-width="1.2"/>' for k in range(6))),   # check-ins
        planning_board(x0 + 163, y0 + 104, "Retro",
                       [("c1", 9, 34, 62), ("c5", 9, 50, 62), ("c6", 9, 66, 62), ("c2", 86, 34, 62), ("c3", 86, 50, 62), ("c4", 86, 66, 62)],
                       f'<text x="{x0 + 163 + 9}" y="{y0 + 104 + 29}" fill="{GREEN}" font-size="9.5" font-weight="700">WENT WELL</text>'
                       f'<text x="{x0 + 163 + 86}" y="{y0 + 104 + 29}" fill="{CORAL}" font-size="9.5" font-weight="700">IMPROVE</text>'),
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
    """Six task cards, white with a status bar on the left. They start in the
    "sched" layout; script.js moves them per chapter. #deps holds the
    dependency lines script.js draws."""
    cards = []
    for cid, label in CARDS:
        x, y = LAYOUTS["sched"][cid]
        cards.append(f'<g class="card" id="{cid}" transform="translate({x} {y})"><rect class="card-bg" width="{CARD_W}" height="{CARD_H}" rx="5"/><rect class="card-bar" width="5" height="{CARD_H}" rx="2"/>'
                     f'<text x="12" y="18" font-size="11" font-weight="700" fill="#1b2236">{label}</text></g>')
    return g('<g id="deps"></g>' + "".join(cards), id_="cards")


def cursor(id_, name, colour):
    """A collaborator's pointer with a name tag."""
    return (f'<g class="cursor" id="{id_}"><path d="M0 0 L0 17 L5 12.5 L9 20 L12 18.6 L8 11.4 L14 11 Z" fill="{colour}" stroke="#fff" stroke-width="1.2"/>'
            f'<rect x="12" y="18" width="{len(name) * 6.6 + 14:.0f}" height="19" rx="9.5" fill="{colour}"/><text x="19" y="31" font-size="11" font-weight="700" fill="#141a2b">{name}</text></g>')


def layer_cursors():
    """Chapter 5: two people reordering the plan together."""
    return g(cursor("cur-ana", "Ana · PM", CORAL) + cursor("cur-dev", "Dev · Electrical", "#1fb5ac"), id_="cursors")


# =============================================================================
# Data for script.js: card layouts and label anchors (drawing pixels)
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


LAYOUTS = {
    "sched":    rows([0, 40, 84, 110, 150, 196]),                 # the schedule: each task after the one it depends on
    "shift":    rows([0, 40, 84, 110, 194, 214]),                 # chapter 4: rain delay pushes the later tasks right
    "conflict": {**rows([0, 40, 84, 110, 150, 196]), "c4": [CX0 + 96, SY + 48 + 2 * 32 + 10]},   # chapter 5: plumbing lands on electrical
    "resolved": rows([0, 40, 84, 166, 196, 214]),                 # chapter 5, after: plumbing moved after electrical
    "pull":     {"c1": [CX0, SY + 70], "c2": [CX0, SY + 104], "c3": [CX0 + 102, SY + 70],      # chapter 2 (hidden behind the four boards)
                 "c4": [CX0 + 102, SY + 104], "c5": [CX0 + 204, SY + 70], "c6": [CX0 + 204, SY + 104]},
    "zones":    {"c1": card_at(*room_centre(1, 3, 2.4)), "c3": card_at(*room_centre(1, 9, 2.4)),   # chapter 1: each task on its room
                 "c4": card_at(*room_centre(1, 3, 6.7)), "c5": card_at(*room_centre(1, 9, 6.7)),
                 "c2": card_at(*room_centre(2, 3, 2.4)), "c6": card_at(*room_centre(2, 9, 6.7))},
    "reports":  {f"c{i+1}": [CX0, SY + 52 + i * 30] for i in range(6)},   # chapter 6: a list beside the reports
}

ANCHORS = {                                                       # points labels can be pinned to (script.js CHAPTERS → labels)
    "foreman":  [round(v, 1) for v in iso(20.5, 20.5)],
    "pour":     [round(v, 1) for v in iso(PX + 4, PY + 3.5)],
    "crew":     [round(v, 1) for v in iso(14, 24.4)],
    "lv2face":  [round(v, 1) for v in iso(BX + 3, BY + BD, 1.5 * FH + .2)],         # Level 2's front face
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
    crane("crane-a", 5, 3, 22, 13, 4),             # behind the building
    layer_building(),
    layer_progress(),
    crane("crane-b", 27, 12, 16, 8, 3, trolley=.5),  # in front of it
    layer_trailer(),
    layer_trailer_board(),
    layer_mixer(),
    layer_pickup(),
    layer_people(),
    layer_weather(),
    layer_sheet(),
    layer_signal(),
    layer_cards(),
    layer_cursors(),
]

BLUEPRINT = {"layouts": LAYOUTS, "anchors": ANCHORS, "card": [CARD_W, CARD_H]}
svg = (f'<svg class="site" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" focusable="false" aria-hidden="true" '
       f'font-family="Montserrat, system-ui, sans-serif" data-blueprint=\'{json.dumps(BLUEPRINT, separators=(",", ":"))}\'>'
       + "".join(LAYERS) + '</svg>')

if __name__ == "__main__":
    page = pathlib.Path(__file__).resolve().parent.parent / "public" / "hoylu" / "index.html"
    html, n = re.subn(r'<svg class="site".*?</svg>', lambda m: svg, page.read_text(), count=1, flags=re.S)
    assert n == 1, "Couldn't find <svg class=\"site\"> in index.html"
    page.write_text(html)
    print(f"Updated {page.relative_to(page.parents[2])}: drawing is {len(svg):,} characters.")
