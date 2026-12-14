"""The Living Blueprint: one persistent isometric construction site for the Hoylu
story. Every narrative state reuses these groups (ids/classes below); CSS and
script.js move, recolour, reveal or hide them per step. Coordinates: x runs
down-right, y down-left, z up, in site units; iso() projects to the viewBox.

Run from the repo root: python3 scripts/hoylu-site.py
Regenerates the drawing and replaces svg.site inside public/hoylu/index.html."""
import math

S = 13.0                      # px per site unit
C, Sn = math.cos(math.radians(30)), 0.5
OX, OY = 470, 300             # screen position of site origin (0,0,0)
W, H = 1000, 820

BLUE, CORAL, YELLOW, GREEN, NAVY = "#6082FA", "#F9667F", "#FFD000", "#3EE07A", "#252D43"
LINE = "#8aa2ff"              # drafting line on navy
WHITE, PALE, PALE2, SHADE = "#ffffff", "#e8eefc", "#cfd9f3", "#aebbe0"

def iso(x, y, z=0):
    return (OX + (x - y) * C * S, OY + (x + y) * Sn * S - z * S)

def pts(*ps):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (iso(*p) for p in ps))

def poly(p, cls="", fill=None, stroke=None, sw=None, extra=""):
    a = [f'points="{pts(*p)}"']
    if cls: a.append(f'class="{cls}"')
    if fill: a.append(f'fill="{fill}"')
    if stroke: a.append(f'stroke="{stroke}"')
    if sw: a.append(f'stroke-width="{sw}"')
    return f'<polygon {" ".join(a)} {extra}/>'

def line(p, q, stroke=LINE, sw=1, cls="", extra=""):
    (a, b), (c, d) = iso(*p), iso(*q)
    k = f' class="{cls}"' if cls else ""
    return f'<line{k} x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'

def box(x, y, z, dx, dy, dz, top=WHITE, left=PALE, right=PALE2, stroke=BLUE, sw=1.2, cls=""):
    """Solid iso box; faces: top, left (+y side facing viewer-left), right (+x side facing viewer-right)."""
    t = poly([(x, y, z + dz), (x + dx, y, z + dz), (x + dx, y + dy, z + dz), (x, y + dy, z + dz)], fill=top)
    l = poly([(x, y + dy, z), (x + dx, y + dy, z), (x + dx, y + dy, z + dz), (x, y + dy, z + dz)], fill=left)
    r = poly([(x + dx, y, z), (x + dx, y + dy, z), (x + dx, y + dy, z + dz), (x + dx, y, z + dz)], fill=right)
    k = f' class="{cls}"' if cls else ""
    return f'<g{k} stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round">{l}{r}{t}</g>'

def g(content, cls="", id_="", extra=""):
    a = (f' id="{id_}"' if id_ else "") + (f' class="{cls}"' if cls else "") + (f" {extra}" if extra else "")
    return f"<g{a}>{content}</g>"

out = []

# ---------------------------------------------------------------- brand hexagon
hx, hy, hr = 560, 300, 285
hexp = " ".join(f"{hx + hr * math.cos(math.radians(a)):.1f},{hy + hr * math.sin(math.radians(a)):.1f}" for a in range(-90, 270, 60))
out.append(f'<defs><linearGradient id="hexg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7d97ff"/><stop offset="1" stop-color="#4e6ef0"/></linearGradient>'
           f'<linearGradient id="hexsheen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></linearGradient>'
           f'<radialGradient id="groundg" cx=".55" cy=".45" r=".65"><stop offset="0" stop-color="#2b3658"/><stop offset="1" stop-color="#1c2338"/></radialGradient>'
           f'<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9d6ff"/><stop offset="1" stop-color="#7f99f5"/></linearGradient></defs>')
# (the brand hexagon now floats behind the canvas as a page element; see styles.css .bg-hex)

# ---------------------------------------------------------------- ground: the site plate
GX, GY = 34, 26
ground = [poly([(0, 0, 0), (GX, 0, 0), (GX, GY, 0), (0, GY, 0)], fill="url(#groundg)", stroke=BLUE, sw=1.4)]
ground.append(poly([(0, GY, 0), (GX, GY, 0), (GX, GY, -1.2), (0, GY, -1.2)], fill="#1a2135", stroke=BLUE, sw=1.2))
ground.append(poly([(GX, 0, 0), (GX, GY, 0), (GX, GY, -1.2), (GX, 0, -1.2)], fill="#161c2e", stroke=BLUE, sw=1.2))
for i in range(2, GX, 2): ground.append(line((i, 0, 0), (i, GY, 0), stroke="#3b4f9c", sw=.6))
for j in range(2, GY, 2): ground.append(line((0, j, 0), (GX, j, 0), stroke="#3b4f9c", sw=.6))
# drafting dimension line along the front edge
a, b = iso(0, GY + 2.2, 0), iso(GX, GY + 2.2, 0)
ground.append(f'<g class="dims" stroke="{LINE}" stroke-width=".8" fill="none" opacity=".7"><line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>'
              + "".join(line((x, GY + 1.6, 0), (x, GY + 2.8, 0), sw=.8) for x in (0, 10, 20, 34)) + '</g>')
out.append(g("".join(ground), id_="ground"))
def shadow(x, y, dx, dy, length):
    """A soft parallelogram shadow cast toward -x (light from the upper right)."""
    return poly([(x, y, 0), (x, y + dy, 0), (x - length, y + dy + length * .25, 0), (x - length, y + length * .25, 0)], fill="#05070d", extra='opacity=".35"') + \
           poly([(x, y, 0), (x + dx, y, 0), (x + dx, y + dy, 0), (x, y + dy, 0)], fill="#05070d", extra='opacity=".25"')
out.append(g(shadow(9, 5, 12, 9, 7) + shadow(2, 17, 9, 3.6, 2.4) + shadow(25, 23.2, 8, 2.4, 1.6) + shadow(1, 23.2, 4.6, 2.1, 1.2)
             + shadow(5, 3, .9, .9, 9) + shadow(27, 12, .9, .9, 7), id_="shadows"))

# ---------------------------------------------------------------- tower cranes
def crane(id_, x, y, hgt, jib, counter, angle_flip=False, trolley=.65):
    p = []
    w = .9
    # lattice mast
    p.append(box(x, y, 0, w, w, hgt, top=YELLOW, left="#ffe14d", right="#e6bb00", stroke="#9a7a00", sw=.8))
    for k in range(0, int(hgt), 2):
        p.append(line((x, y + w, k), (x + w, y + w, k + 2), stroke="#9a7a00", sw=.7))
        p.append(line((x + w, y, k), (x + w, y + w, k + 2), stroke="#9a7a00", sw=.7))
    zt = hgt
    # cab
    p.append(box(x - .2, y - .2, zt, 1.3, 1.3, 1.1, top="#fff", left=PALE, right=PALE2, stroke=BLUE, sw=.8))
    # jib along +x (front), counter-jib along -x
    p.append(box(x + w, y + .25, zt + .6, jib, .4, .45, top=YELLOW, left="#ffe14d", right="#e6bb00", stroke="#9a7a00", sw=.7))
    p.append(box(x - counter, y + .25, zt + .6, counter, .4, .45, top=YELLOW, left="#ffe14d", right="#e6bb00", stroke="#9a7a00", sw=.7))
    p.append(box(x - counter, y + .05, zt - .1, 1.6, .8, .9, top="#d5dbea", left="#b9c3da", right="#9eabc8", stroke=BLUE, sw=.7))
    # pendant ties
    p.append(line((x + .45, y + .45, zt + 3), (x + w + jib * .9, y + .45, zt + 1.05), stroke="#9a7a00", sw=.8))
    p.append(line((x + .45, y + .45, zt + 3), (x - counter + .4, y + .45, zt + 1.05), stroke="#9a7a00", sw=.8))
    p.append(line((x + .45, y + .45, zt + 1.1), (x + .45, y + .45, zt + 3), stroke="#9a7a00", sw=1))
    # trolley + hook + load: a group script/CSS slides along the jib
    tx = x + w + jib * trolley
    hook_top, hook_bot = iso(tx, y + .45, zt + .6), iso(tx, y + .45, zt - 6)
    load = box(tx - .8, y - .3, zt - 7.4, 1.6, 1.5, 1.2, top="#f0f3fb", left="#cfd9f3", right="#aebbe0", stroke=BLUE, sw=.8)
    p.append(g(f'<line x1="{hook_top[0]:.1f}" y1="{hook_top[1]:.1f}" x2="{hook_bot[0]:.1f}" y2="{hook_bot[1]:.1f}" stroke="#d0d6e6" stroke-width="1"/>' + load, cls="trolley"))
    return g("".join(p), id_=id_, cls="crane")
# ---------------------------------------------------------------- foundation + concrete pour bay (front right)
PX, PY = 22, 15
out.append(g(poly([(PX, PY, 0), (PX + 8, PY, 0), (PX + 8, PY + 7, 0), (PX, PY + 7, 0)], fill="#2a3352", stroke=LINE, sw=1, extra='stroke-dasharray="4 3"')
             + poly([(PX, PY, .05), (PX + 8, PY, .05), (PX + 8, PY + 7, .05), (PX, PY + 7, .05)], cls="pour-fill", fill="#c4ccdc")
             + "".join(line((PX + i, PY, .1), (PX + i, PY + 7, .1), stroke="#7f8db3", sw=.5) for i in range(2, 8, 2)), id_="pour"))

out.append(crane("crane-a", 5, 3, 22, 13, 4))  # behind the building: drawn first
# ---------------------------------------------------------------- the building: 5 levels on a 12 x 9 footprint
BX, BY, BW, BD, FH = 9, 5, 12, 9, 3.4
levels = []
for lv in range(5):
    z = lv * FH
    parts = []
    # slab
    parts.append(box(BX, BY, z, BW, BD, .45, top="#f4f7ff", left=PALE, right=PALE2, cls="slab"))
    # level plan drawn on the slab top: rooms + zones (level 2 = lv 1 gets the task zones)
    zt = z + .46
    if lv in (1, 2):
        zones = [("za", BX + .6, BY + .6, 5.2, 3.8), ("zb", BX + 6.2, BY + .6, 5.2, 3.8),
                 ("zc", BX + .6, BY + 4.8, 5.2, 3.6), ("zd", BX + 6.2, BY + 4.8, 5.2, 3.6)]
        for zid, x0, y0, dx, dy in zones:
            parts.append(poly([(x0, y0, zt), (x0 + dx, y0, zt), (x0 + dx, y0 + dy, zt), (x0, y0 + dy, zt)],
                              cls=f"zone zone-{zid} lv{lv}", fill="#dfe7fb", stroke="#9fb3ee", sw=.8))
        # interior walls
        parts.append(line((BX + 6, BY + .3, zt), (BX + 6, BY + BD - .3, zt), stroke=BLUE, sw=1.4))
        parts.append(line((BX + .3, BY + 4.5, zt), (BX + BW - .3, BY + 4.5, zt), stroke=BLUE, sw=1.4))
    # columns up to next level (top level: columns only, still framing)
    if lv < 4:
        cols = []
        for cx in (0, 4, 8, 12):
            for cy in (0, 4.5, 9):
                x, y = BX + min(cx, BW - .5), BY + min(cy, BD - .5)
                cols.append(box(x, y, z + .45, .5, .5, FH - .45, top=WHITE, left=PALE, right=SHADE, sw=.8))
        parts.append(g("".join(cols), cls="cols"))
    levels.append(g("".join(parts), cls=f"level lv{lv}", extra=f'data-level="{lv}"'))
# glazing on the lower two levels' front faces (left face = +y side, right face = +x side)
glaze = []
for lv in (0, 1):
    z = lv * FH + .45
    for i in range(3):
        x0 = BX + .3 + i * 4
        glaze.append(poly([(x0, BY + BD + .01, z + .3), (x0 + 3.4, BY + BD + .01, z + .3), (x0 + 3.4, BY + BD + .01, z + FH - .7), (x0, BY + BD + .01, z + FH - .7)], fill="url(#glass)", stroke=BLUE, sw=.8))
    for i in range(2):
        y0 = BY + .3 + i * 4.5
        glaze.append(poly([(BX + BW + .01, y0, z + .3), (BX + BW + .01, y0 + 3.9, z + .3), (BX + BW + .01, y0 + 3.9, z + FH - .7), (BX + BW + .01, y0, z + FH - .7)], fill="url(#glass)", stroke=BLUE, sw=.8))
out.append(g("".join(levels) + g("".join(glaze), cls="glazing"), id_="building"))

out.append(crane("crane-b", 27, 12, 16, 8, 3, trolley=.5))

# ---------------------------------------------------------------- site trailer (front left) with the planning workspace window
TX, TY = 2, 17
tr = [box(TX, TY, .3, 9, 3.6, 3.2, top="#f4f7ff", left=WHITE, right=PALE2, stroke=BLUE, sw=1.1)]
for i in range(3):   # windows on the long (left) face
    x0 = TX + .8 + i * 2.6
    tr.append(poly([(x0, TY + 3.61, 1.6), (x0 + 1.9, TY + 3.61, 1.6), (x0 + 1.9, TY + 3.61, 2.9), (x0, TY + 3.61, 2.9)], fill="url(#glass)", stroke=BLUE, sw=.8))
tr.append(poly([(TX + 9.01, TY + 1, .3), (TX + 9.01, TY + 2.2, .3), (TX + 9.01, TY + 2.2, 2.8), (TX + 9.01, TY + 1, 2.8)], fill="#c7d2ef", stroke=BLUE, sw=.8))
tr.append(box(TX + 9.2, TY + .9, 0, 1.2, 1.4, .3, top=PALE, left=PALE2, right=SHADE, stroke=BLUE, sw=.7))   # step
tr.append(box(TX - .2, TY - .2, .0, .4, .4, .3, top=SHADE, left=SHADE, right=SHADE, stroke=BLUE, sw=.6))
out.append(g("".join(tr), id_="trailer"))
# the trailer's plan board: a schedule panel standing on the trailer roof
BX0, BY0, BWd, BHt = 232, 300, 156, 92
rt = iso(TX + 4.5, TY + 1.8, 3.5)
board = [f'<line x1="{rt[0]:.1f}" y1="{rt[1]:.1f}" x2="{rt[0]:.1f}" y2="{BY0 + BHt}" stroke="{BLUE}" stroke-width="2"/>',
         f'<rect x="{BX0}" y="{BY0}" width="{BWd}" height="{BHt}" rx="6" fill="#1b2238" stroke="{LINE}" stroke-width="1.4"/>',
         f'<text x="{BX0 + 10}" y="{BY0 + 17}" fill="#dfe6ff" font-size="11" font-weight="700">The plan</text>']
for i, (x0, w, cls) in enumerate(((10, 70, "tb-bar"), (40, 80, "tb-bar tb-live"), (70, 70, "tb-bar"))):
    board.append(f'<rect class="{cls}" x="{BX0 + x0}" y="{BY0 + 28 + i * 20}" width="{w}" height="12" rx="3" fill="{BLUE if i != 1 else YELLOW}"/>')
out.append(g("".join(board), id_="trailer-board"))

# ---------------------------------------------------------------- vehicles: concrete mixer at the pour, pickup by the trailer
def mixer(x, y):
    p = [box(x, y, .6, 7.5, 2.4, .5, top="#e6ebf7", left=PALE, right=PALE2, stroke=BLUE, sw=.8)]
    p.append(box(x + 6, y, 1.1, 2, 2.4, 1.9, top=WHITE, left=WHITE, right=PALE2, stroke=BLUE, sw=.8))
    p.append(poly([(x + 6.3, y + 2.41, 2), (x + 7.7, y + 2.41, 2), (x + 7.7, y + 2.41, 2.8), (x + 6.3, y + 2.41, 2.8)], fill="url(#glass)", stroke=BLUE, sw=.6))
    # drum as stacked ellipse-ish polygons
    cx, cy = iso(x + 3, y + 1.2, 2.6)
    p.append(f'<g class="drum"><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="30" ry="17" fill="{YELLOW}" stroke="#9a7a00" stroke-width="1" transform="rotate(30 {cx:.1f} {cy:.1f})"/>'
             f'<path d="M{cx-20:.1f} {cy-6:.1f} Q{cx:.1f} {cy+8:.1f} {cx+20:.1f} {cy+6:.1f}" stroke="#9a7a00" stroke-width="1.2" fill="none"/></g>')
    # chute toward the pour bay
    a, b = iso(x + .2, y + .4, 2), iso(x - 1.6, y - .8, .9)
    p.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#9eabc8" stroke-width="4" stroke-linecap="round"/>')
    for wx in (1, 3.2, 6.8):
        c1 = iso(x + wx, y + 2.4, .55)
        p.append(f'<circle cx="{c1[0]:.1f}" cy="{c1[1]:.1f}" r="6" fill="{NAVY}" stroke="{BLUE}" stroke-width="1.2"/>')
    return g("".join(p), id_="mixer")
out.append(mixer(25, 23.2))

def pickup(x, y):
    p = [box(x, y, .5, 4.6, 2.1, .9, top=WHITE, left=WHITE, right=PALE2, stroke=BLUE, sw=.8),
         box(x + 2.4, y, 1.4, 1.9, 2.1, 1, top=WHITE, left=WHITE, right=PALE2, stroke=BLUE, sw=.8)]
    p.append(poly([(x + 2.6, y + 2.11, 1.6), (x + 4.1, y + 2.11, 1.6), (x + 4.1, y + 2.11, 2.2), (x + 2.6, y + 2.11, 2.2)], fill="url(#glass)", stroke=BLUE, sw=.6))
    for wx in (.9, 3.6):
        c1 = iso(x + wx, y + 2.1, .45)
        p.append(f'<circle cx="{c1[0]:.1f}" cy="{c1[1]:.1f}" r="5" fill="{NAVY}" stroke="{BLUE}" stroke-width="1.2"/>')
    return g("".join(p), id_="pickup")
out.append(pickup(1, 23.2))

# ---------------------------------------------------------------- people: drawn upright at an iso foot point
def person(id_, x, y, z=0, vest=YELLOW, hat=WHITE, pose="stand", phone=False, scale=1.0, flip=False, cls=""):
    fx, fy = iso(x, y, z)
    s = scale * 1.3   # people drawn a size up so they read on phones
    m = -1 if flip else 1
    legs = (f'<path d="M{-3*s:.1f} {-20*s:.1f} L{-4*s:.1f} {-1*s:.1f} M{3*s:.1f} {-20*s:.1f} L{4.5*s:.1f} {-1*s:.1f}" stroke="#2f3a5c" stroke-width="{4.2*s:.1f}" stroke-linecap="round"/>'
            f'<path d="M{-6.5*s:.1f} 0 H{-2*s:.1f} M{2*s:.1f} 0 H{7*s:.1f}" stroke="#1b2236" stroke-width="{2.6*s:.1f}" stroke-linecap="round"/>')
    torso = f'<path d="M{-6*s:.1f} {-21*s:.1f} Q{-6.5*s:.1f} {-33*s:.1f} 0 {-35*s:.1f} Q{6.5*s:.1f} {-33*s:.1f} {6*s:.1f} {-21*s:.1f} Z" fill="{vest}" stroke="#1b2236" stroke-width="{.9*s:.1f}"/>'
    stripe = f'<path d="M{-5.6*s:.1f} {-26*s:.1f} H{5.6*s:.1f}" stroke="#fff" stroke-width="{1.4*s:.1f}" opacity=".85"/>'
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
            f'<path d="M{-5.4*s:.1f} {-41*s:.1f} Q0 {-49*s:.1f} {5.4*s:.1f} {-41*s:.1f} Z M{-6.6*s:.1f} {-41*s:.1f} H{6.6*s:.1f}" fill="{hat}" stroke="#1b2236" stroke-width="{.9*s:.1f}"/>')
    k = f' class="person {cls}"' if cls else ' class="person"'
    return f'<g id="{id_}"{k} transform="translate({fx:.1f} {fy:.1f}) scale({m} 1)"><ellipse cx="0" cy="0" rx="{8*s:.1f}" ry="{3*s:.1f}" fill="#000" opacity=".25"/>{legs}{torso}{stripe}{arms}{head}</g>'

people = []
people.append(person("foreman", 20.5, 20.5, pose="phone", vest=YELLOW, hat=WHITE, scale=1.15))
people.append(person("pour-1", 24.5, 17, pose="stand", vest="#ff9f43", hat=YELLOW))
people.append(person("pour-2", 27, 20.5, pose="point", vest="#ff9f43", hat=YELLOW, flip=True))
people.append(person("pm", 6.5, 15.4, pose="point", vest=BLUE, hat=WHITE, scale=1.05))
people.append(person("lead", 9.4, 15.4, pose="stand", vest=CORAL, hat=WHITE, scale=1.05, flip=True))
people.append(g(person("drywall-1", 13, 24, pose="carry", vest=GREEN, hat=WHITE) + person("drywall-2", 15.3, 24.6, pose="carry", vest=GREEN, hat=WHITE), id_="next-crew"))
PEOPLE = g("".join(people), id_="people")


# ---------------------------------------------------------------- building progress: later glazing, top-floor rebar
late = []
for lv, cls in ((2, "glazing-late"), (3, "glazing-late"), (4, "glazing-final")):
    z = lv * FH + .45
    for i in range(3):
        x0 = BX + .3 + i * 4
        late.append(f'<g class="{cls}">' + poly([(x0, BY + BD + .01, z + .3), (x0 + 3.4, BY + BD + .01, z + .3), (x0 + 3.4, BY + BD + .01, z + FH - .7), (x0, BY + BD + .01, z + FH - .7)], fill="url(#glass)", stroke=BLUE, sw=.8) + '</g>')
    for i in range(2):
        y0 = BY + .3 + i * 4.5
        late.append(f'<g class="{cls}">' + poly([(BX + BW + .01, y0, z + .3), (BX + BW + .01, y0 + 3.9, z + .3), (BX + BW + .01, y0 + 3.9, z + FH - .7), (BX + BW + .01, y0, z + FH - .7)], fill="url(#glass)", stroke=BLUE, sw=.8) + '</g>')
rebar = "".join(line((BX + cx, BY + cy, 4 * FH + .45), (BX + cx, BY + cy, 4 * FH + 1.6), stroke=SHADE, sw=1.2) for cx in (0.2, 4.2, 8.2, 11.8) for cy in (0.2, 4.7, 8.8))
# level-2 status band on the building's front face (turns green when the field marks it done)
zf = poly([(BX, BY + BD + .02, FH + .5), (BX + 6, BY + BD + .02, FH + .5), (BX + 6, BY + BD + .02, 2 * FH - .1), (BX, BY + BD + .02, 2 * FH - .1)], cls="zone-flag", fill=YELLOW)
zf2 = poly([(BX + 6, BY + BD + .02, FH + .5), (BX + 12, BY + BD + .02, FH + .5), (BX + 12, BY + BD + .02, 2 * FH - .1), (BX + 6, BY + BD + .02, 2 * FH - .1)], cls="zone-flag zone-flag-b", fill=BLUE)
conflict = poly([(BX + 12.02, BY, FH + .5), (BX + 12.02, BY + 9, FH + .5), (BX + 12.02, BY + 9, 2 * FH - .1), (BX + 12.02, BY, 2 * FH - .1)], cls="zone-conflict", fill=CORAL)
out.insert(out.index(next(o for o in out if 'id="building"' in o)) + 1, g("".join(late) + g(rebar, cls="rebar") + zf + zf2 + conflict, id_="progress"))

# ---------------------------------------------------------------- weather
clouds = []
for (cx, cy, sc) in ((560, 140, 1.25), (700, 175, 1.0), (430, 190, .85)):
    clouds.append(f'<g transform="translate({cx} {cy}) scale({sc})"><path d="M-62 18 Q-70 -8 -40 -10 Q-34 -36 -6 -30 Q14 -50 38 -30 Q66 -30 64 -4 Q84 6 70 18 Z" fill="#9aa6c4" stroke="#6f7ea6" stroke-width="1.2"/></g>')
import random as _r
_r.seed(4)
drops = "".join(f'<line class="drop" x1="{x:.0f}" y1="{y:.0f}" x2="{x-8:.0f}" y2="{y+22:.0f}" stroke="#dbe6ff" stroke-width="2.2" stroke-linecap="round" style="--d:{_r.random():.2f}s"/>'
                for x, y in ((_r.uniform(330, 900), _r.uniform(150, 660)) for _ in range(120)))
storm = f'<rect class="storm" x="-200" y="-200" width="1400" height="1220" fill="#0b1020" opacity=".38"/>'
out.append(g(storm + g(drops, cls="rain") + "".join(clouds), id_="weather"))
stop = poly([(PX, PY, .07), (PX + 8, PY, .07), (PX + 8, PY + 7, .07), (PX, PY + 7, .07)], cls="pour-stop", fill=CORAL)
out.insert(out.index(next(o for o in out if 'id="pour"' in o)) + 1, g(stop, id_="pour-stop"))

# ---------------------------------------------------------------- the plan sheet: the trailer's planning workspace, drawn as a drafting sheet
SX, SY, SW, SH = 24, 40, 330, 250
sheet = [f'<rect class="sheet-bg" x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="6" fill="#1b2238" stroke="{LINE}" stroke-width="1.2"/>']
for x in range(SX + 100, SX + SW, 58):
    sheet.append(f'<line x1="{x}" y1="{SY + 40}" x2="{x}" y2="{SY + SH - 10}" stroke="#34427a" stroke-width=".8" stroke-dasharray="2 3"/>')
sheet.append(f'<line x1="{SX + 12}" y1="{SY + 34}" x2="{SX + SW - 12}" y2="{SY + 34}" stroke="#34427a" stroke-width="1"/>')
sheet.append(f'<text class="sheet-title" x="{SX + 14}" y="{SY + 23}" fill="#dfe6ff" font-size="12.5" font-weight="700">Level 2 · Look-ahead</text>')
for k, lab in enumerate(("Wk 1", "Wk 2", "Wk 3", "Wk 4")):
    sheet.append(f'<text x="{SX + 160 + k * 44}" y="{SY + 23}" fill="#8f9cc9" font-size="10" font-weight="600">{lab}</text>')
for (x, y) in ((SX, SY), (SX + SW, SY), (SX, SY + SH), (SX + SW, SY + SH)):   # drafting corner ticks
    sheet.append(f'<path d="M{x-8} {y} H{x+8} M{x} {y-8} V{y+8}" stroke="{LINE}" stroke-width="1"/>')
# layout headings (shown per workspace format)
for name, cols in (("pull", ("Ready", "Doing", "Next")), ("weekly", ("Mon–Tue", "Wed–Thu", "Fri")), ("huddle", ("Today", "", "Tomorrow")), ("retro", ("Went well", "", "Improve"))):
    sheet.append(f'<g class="fmt-head fmt-{name}">' + "".join(f'<text x="{SX + 18 + i * 102}" y="{SY + 58}" fill="#b8c6fb" font-size="10.5" font-weight="700" letter-spacing=".08em">{c.upper()}</text>' for i, c in enumerate(cols) if c) + '</g>')
# reports, assembled from the same project data in scene 6
rep = [f'<g class="rep rep-donut" transform="translate({SX + 248} {SY + 118})"><circle r="38" fill="none" stroke="#34427a" stroke-width="12"/>'
       f'<circle class="donut" r="38" fill="none" stroke="{GREEN}" stroke-width="12" stroke-dasharray="239" stroke-dashoffset="239" transform="rotate(-90)"/>'
       f'<text y="5" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">PPC</text></g>']
for i, (lab, w, col) in enumerate((("Weather", 70, CORAL), ("Materials", 40, YELLOW), ("Crew", 26, BLUE))):
    y = SY + 182 + i * 20
    rep.append(f'<g class="rep rep-bar" style="--i:{i}"><text x="{SX + 172}" y="{y + 9}" fill="#b8c6fb" font-size="10" font-weight="600">{lab}</text>'
               f'<rect class="rep-fill" x="{SX + 232}" y="{y}" width="{w}" height="10" rx="3" fill="{col}"/></g>')
rep.append(f'<g class="rep rep-progress"><text x="{SX + 172}" y="{SY + 62}" fill="#b8c6fb" font-size="10" font-weight="600">Progress</text>'
           f'<rect x="{SX + 232}" y="{SY + 53}" width="84" height="10" rx="3" fill="#34427a"/><rect class="rep-fill" x="{SX + 232}" y="{SY + 53}" width="58" height="10" rx="3" fill="{BLUE}"/></g>')
sheet.append(g("".join(rep), cls="reports"))
CHIP = {"c1": YELLOW, "c2": CORAL, "c3": BLUE, "c4": "#12d4c9", "c5": GREEN, "c6": "#b8c6fb"}
def board(x, y, title, chips, extra=""):
    b = [f'<rect x="{x}" y="{y}" width="157" height="98" rx="5" fill="#232c48" stroke="#4a5ea8" stroke-width="1"/>',
         f'<text x="{x + 9}" y="{y + 16}" fill="#fff" font-size="11" font-weight="700">{title}</text>', extra]
    b += [f'<rect x="{x + cx}" y="{y + cy}" width="{w}" height="10" rx="3" fill="{CHIP[c]}"/>' for c, cx, cy, w in chips]
    return "".join(b)
fx0, fy0 = SX + 6, SY + 42
formats = [
    board(fx0, fy0, "Pull plan", [("c1", 9, 30, 40), ("c2", 9, 46, 40), ("c3", 58, 30, 40), ("c4", 58, 46, 40), ("c5", 107, 30, 40), ("c6", 107, 46, 40)],
          "".join(f'<path d="M{fx0 + 51 + k * 49} {fy0 + 40} h5" stroke="#8aa2ff" stroke-width="1.4"/>' for k in range(2))),
    board(fx0 + 163, fy0, "Weekly plan", [("c1", 9, 28, 46), ("c2", 30, 41, 46), ("c3", 58, 54, 46), ("c4", 72, 28, 40), ("c5", 96, 67, 46), ("c6", 112, 80, 36)],
          "".join(f'<line x1="{fx0 + 163 + 9 + k * 28}" y1="{fy0 + 24}" x2="{fx0 + 163 + 9 + k * 28}" y2="{fy0 + 92}" stroke="#34427a" stroke-dasharray="2 3"/>' for k in range(6))),
    board(fx0, fy0 + 104, "Daily huddle", [(c, 9, 26 + k * 12, 98) for k, c in enumerate(("c1", "c3", "c5", "c2", "c4", "c6"))],
          "".join(f'<circle cx="{fx0 + 124}" cy="{fy0 + 104 + 31 + k * 12}" r="4" fill="{GREEN if k < 3 else "none"}" stroke="{GREEN}" stroke-width="1.2"/>' for k in range(6))),
    board(fx0 + 163, fy0 + 104, "Retro", [("c1", 9, 34, 62), ("c5", 9, 50, 62), ("c6", 9, 66, 62), ("c2", 86, 34, 62), ("c3", 86, 50, 62), ("c4", 86, 66, 62)],
          f'<text x="{fx0 + 163 + 9}" y="{fy0 + 104 + 29}" fill="{GREEN}" font-size="9.5" font-weight="700">WENT WELL</text>'
          f'<text x="{fx0 + 163 + 86}" y="{fy0 + 104 + 29}" fill="{CORAL}" font-size="9.5" font-weight="700">IMPROVE</text>'),
]
sheet.append(g("".join(f'<g class="fmt" style="--i:{i}">{b}</g>' for i, b in enumerate(formats)), cls="formats"))
# leader line from the sheet down to the trailer it lives in
ta = iso(TX + 4.5, TY + 1.8, 3.6)
sheet.append(f'<path class="leader" d="M{SX + 90} {SY + SH} V{ta[1] - 40:.1f} L{ta[0]:.1f} {ta[1]:.1f}" fill="none" stroke="{LINE}" stroke-width="1" stroke-dasharray="3 3"/><circle cx="{ta[0]:.1f}" cy="{ta[1]:.1f}" r="3" fill="{LINE}"/>')
out.append(g("".join(sheet), id_="sheet"))

# ---------------------------------------------------------------- the signal: phone -> trailer -> plan
fx, fy = iso(20.5, 20.5)
ph = (fx + 4, fy - 36)
tr_top = iso(TX + 6, TY + 1.8, 3.6)
bb = (BX0 + BWd / 2, BY0 + BHt + 2)
out.append(g(f'<path class="signal-path" d="M{ph[0]:.1f} {ph[1]:.1f} C{ph[0]:.1f} {ph[1] - 110:.1f} {bb[0] + 60:.1f} {bb[1] + 70:.1f} {bb[0] + 40:.1f} {bb[1]:.1f}" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 14"/>'
             f'<circle class="signal-end" cx="{bb[0] + 40:.1f}" cy="{bb[1]:.1f}" r="5" fill="{GREEN}"/>', id_="signal"))

# ---------------------------------------------------------------- task cards (one set, rearranged per scene by script.js)
CARDS = [("c1", "Framing · L2"), ("c2", "Pour slab · L3"), ("c3", "Electrical · L2"), ("c4", "Plumbing · L2"), ("c5", "Drywall · L2"), ("c6", "Inspection · L2")]
cards = []
for cid, lab in CARDS:
    cards.append(f'<g class="card" id="{cid}" data-x0="{cid}"><rect class="card-bg" width="100" height="28" rx="5"/><rect class="card-bar" width="5" height="28" rx="2"/>'
                 f'<text x="12" y="18" font-size="11" font-weight="700" fill="#1b2236">{lab}</text></g>')
out.append(g('<g id="deps"></g>' + "".join(cards), id_="cards"))

# ---------------------------------------------------------------- collaborators' cursors (scene 5)
def cursor(id_, name, col):
    return (f'<g class="cursor" id="{id_}"><path d="M0 0 L0 17 L5 12.5 L9 20 L12 18.6 L8 11.4 L14 11 Z" fill="{col}" stroke="#fff" stroke-width="1.2"/>'
            f'<rect x="12" y="18" width="{len(name) * 6.6 + 14:.0f}" height="19" rx="9.5" fill="{col}"/><text x="19" y="31" font-size="11" font-weight="700" fill="#141a2b">{name}</text></g>')
out.append(g(cursor("cur-ana", "Ana · PM", CORAL) + cursor("cur-dev", "Dev · Electrical", "#1fb5ac"), id_="cursors"))

# ---------------------------------------------------------------- roles (scene 8) and evidence marks (scene 7)
def bbox_of(points, pad=10):
    xs = [iso(*p)[0] for p in points]; ys = [iso(*p)[1] for p in points]
    return min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad
def role(id_, box_, col):
    x, y, w, h = box_
    return f'<rect class="role" id="{id_}" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="14" fill="none" stroke="{col}" stroke-width="2.2" stroke-dasharray="7 6"/>'
roles = [role("role-gc", bbox_of([(TX, TY, 0), (TX + 9, TY + 3.6, 3.6), (TX, TY + 3.6, 0), (TX + 9, TY, 3.6)], 18), BLUE),
         role("role-trades", bbox_of([(BX, BY, 0), (BX + BW, BY + BD, 0), (BX, BY + BD, 2 * FH), (BX + BW, BY, 2 * FH)], 8), YELLOW),
         role("role-owner", bbox_of([(BX, BY, 0), (BX + BW, BY + BD, 0), (BX, BY, 5 * FH), (BX + BW, BY + BD, 5 * FH)], 30), GREEN),
         f'<rect class="role" id="role-db" x="{SX - 10}" y="{SY - 10}" width="{SW + 20}" height="{SH + 20}" rx="14" fill="none" stroke="{CORAL}" stroke-width="2.2" stroke-dasharray="7 6"/>']
out.append(g("".join(roles), id_="roles"))
marks = []
# Evidence callouts (chapter 7): a pin on the part of the site each story is
# about, and a leader line that ends at its label (an HTML tag script.js pins
# to the same end point), so no line ends in empty space.
MARKS = [  # pin, label end point
    ((SX + 200, SY + 150), (300, 345)),                                   # the schedule: time won back
    (iso(BX + BW, BY + BD, 5 * FH + .45), (720, 75)),                     # the building: a hospital that stayed open
    (iso(TX + 6, TY + 1.8, 3.6), (330, 612)),                             # the trailer: owner and trades in step
]
for i, (p, e) in enumerate(MARKS):
    marks.append(f'<g class="mark" style="--i:{i}"><path class="mark-line" d="M{p[0]:.1f} {p[1]:.1f} V{e[1]} H{e[0]}" fill="none" stroke="#fff" stroke-width="1.4"/>'
                 f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="5" fill="#fff"/><circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="11" fill="none" stroke="#fff" stroke-width="1"/>'
                 f'<circle cx="{e[0]}" cy="{e[1]}" r="3" fill="#fff"/></g>')
out.append(g("".join(marks), id_="marks"))

out.insert(out.index(next(o for o in out if 'id="weather"' in o)), PEOPLE)


# ---------------------------------------------------------------- data for script.js: layouts, anchors, explode offsets
import json
EXPLODE = {0: 0, 1: -52, 2: -112, 3: -172, 4: -232}
def zc(lv, zx, zy):  # zone centre on a level, exploded
    x, y = iso(BX + zx, BY + zy, lv * FH + .46)
    return x, y + EXPLODE[lv]
CW, CH = 100, 28
def at(cx, cy): return [round(cx - CW / 2, 1), round(cy - CH / 2, 1)]
X0 = SX + 16
rows = lambda xs, dy=0: {f"c{i+1}": [X0 + xs[i], SY + 48 + i * 32 + dy] for i in range(6)}
L = {
    "sched": rows([0, 40, 84, 110, 150, 196]),
    "shift": rows([0, 40, 84, 110, 194, 214]),
    "conflict": {**rows([0, 40, 84, 110, 150, 196]), "c4": [X0 + 96, SY + 48 + 2 * 32 + 10]},
    "resolved": rows([0, 40, 84, 166, 196, 214]),
    "pull": {"c1": [X0, SY + 70], "c2": [X0, SY + 104], "c3": [X0 + 102, SY + 70], "c4": [X0 + 102, SY + 104], "c5": [X0 + 204, SY + 70], "c6": [X0 + 204, SY + 104]},
    "weekly": {"c1": [X0, SY + 70], "c3": [X0, SY + 104], "c2": [X0 + 102, SY + 70], "c4": [X0 + 102, SY + 104], "c5": [X0 + 204, SY + 70], "c6": [X0 + 204, SY + 138]},
    "huddle": {"c1": [X0, SY + 70], "c2": [X0, SY + 104], "c3": [X0, SY + 138], "c4": [X0 + 204, SY + 70], "c5": [X0 + 204, SY + 104], "c6": [X0 + 204, SY + 138]},
    "retro": {"c1": [X0, SY + 70], "c2": [X0 + 14, SY + 106], "c3": [X0 + 4, SY + 142], "c4": [X0 + 204, SY + 70], "c5": [X0 + 192, SY + 106], "c6": [X0 + 210, SY + 142]},
    "zones": {"c1": at(*zc(1, 3, 2.4)), "c3": at(*zc(1, 9, 2.4)), "c4": at(*zc(1, 3, 6.7)), "c5": at(*zc(1, 9, 6.7)), "c2": at(*zc(2, 3, 2.4)), "c6": at(*zc(2, 9, 6.7))},
    "reports": {f"c{i+1}": [X0, SY + 52 + i * 30] for i in range(6)},
}
A = {
    "foreman": [round(v, 1) for v in iso(20.5, 20.5)], "pour": [round(v, 1) for v in iso(PX + 4, PY + 3.5)],
    "trailer": [round(v, 1) for v in iso(TX + 4.5, TY + 1.8, 3.6)], "crew": [round(v, 1) for v in iso(14, 24.4)],
    "lv2face": [round(v, 1) for v in iso(BX + 3, BY + BD, 1.5 * FH + .2)], "conflict": [round(v, 1) for v in iso(BX + 12, BY + 4.5, 1.5 * FH + .2)],
    "lv1": [round(v, 1) for v in zc(1, 6, 0)], "board": [BX0 + BWd / 2, BY0], "sheet": [SX + SW / 2, SY], "sheetR": [SX + SW, SY + 20],
    "top": [round(v, 1) for v in iso(BX + 6, BY + 4.5, 5 * FH + 1.5)], "mark1": [300, 345], "mark2": [720, 75], "mark3": [330, 612], "building": [round(v, 1) for v in iso(BX + BW, BY + BD / 2, FH)],
}
for cid, (x, y) in L["sched"].items():
    out[:] = [o.replace(f'data-x0="{cid}"', f'transform="translate({x} {y})"') for o in out]
DATA = {"layouts": L, "anchors": A, "explode": EXPLODE, "card": [CW, CH]}
svg = (f'<svg class="site" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" focusable="false" aria-hidden="true" '
       f'font-family="Montserrat, system-ui, sans-serif" data-blueprint=\'{json.dumps(DATA, separators=(",", ":"))}\'>' + "".join(out) + '</svg>')
import re, pathlib
page = pathlib.Path(__file__).resolve().parent.parent / "public" / "hoylu" / "index.html"
html, n = re.subn(r'<svg class="site".*?</svg>', lambda m: svg, page.read_text(), count=1, flags=re.S)
assert n == 1, "svg.site not found in index.html"
page.write_text(html)
print("updated", page.name, len(svg))
