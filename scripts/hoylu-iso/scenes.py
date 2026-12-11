"""Hoylu concept illustrations, v3: thin floating software cards paired with
construction imagery (buildings going up, crane, trucks, crews, materials),
after Hoylu's own marketing graphics. Each function returns an inline <svg>;
the classes on its parts are animated in public/hoylu/styles.css."""
import math
from iso import Iso, PAL, light, dark, mix, f, COS, SIN

NAVY = "#252d43"
NAVY_D = "#1d2335"
BLUE = "#6082fa"
CORAL = "#f9667f"
TEAL = "#12d4c9"
YELLOW = "#ffd000"
ORANGE = "#ff855e"
LAV = "#b8c6fb"
PINK = "#f6b6c4"
WHITE = "#ffffff"
SIDE = "#d3daea"
CONC = "#e4e9f2"
STEEL = "#aeb6c6"
WOOD = "#c9a27a"
TILE_SIDE = {BLUE: "#4a69d8", CORAL: "#d94b64", NAVY: "#161b2a", TEAL: "#0ea89f", YELLOW: "#d1ab00"}

CARD_T = .1        # card thickness: thin, like a sheet on a table
DARK_T = .12


# ------------------------------------------------------------------ helpers
def card(iso, x, y, z, w, d, dark_card=False, r=.4, drop=1.0, shadow=True):
    if dark_card:
        return iso.slab(x, y, z, w, d, t=DARK_T, top="url(#__UID__-darkg)", side="#141927", r=r, edge="#3a4462", drop=drop, shadow=shadow)
    return iso.slab(x, y, z, w, d, t=CARD_T, top="url(#__UID__-cardg)", side="url(#__UID__-sideg)", r=r, drop=drop, shadow=shadow)


def tile(iso, m, u, v, w, h, color, cls="", extra=""):
    """Slightly raised rounded tile on a card (pull-plan sticky)."""
    s = iso.rr_on(lambda a, b: (m(a, b)[0], m(a, b)[1] + 1.8), u, v, w, h, .12, TILE_SIDE.get(color, dark(color, .25)))
    s += iso.rr_on(m, u, v, w, h, .12, color)
    return f'<g class="{cls}"{extra}>{s}</g>'


def bar(iso, m, u, v, w, h, color, cls="", extra=""):
    return f'<g class="{cls}"{extra}>' + iso.rr_on(m, u, v, w, h, h / 2, color) + "</g>"


def schedule(iso, m, W, D, cls="sched"):
    s = ""
    for i in range(5):
        s += iso.rr_on(m, .5 + i * 1.05, .35, .8, .22, .11, NAVY)
    for r in range(6):
        s += iso.rr_on(m, .4, 1.0 + r * .62, W - .8, .03, .01, "#e3e8f3")
    bars = [(.6, 1.1, 1.8, BLUE), (2.0, 1.72, 1.5, CORAL), (3.0, 2.34, 2.0, BLUE),
            (4.4, 2.96, 1.4, CORAL), (1.2, 3.58, 1.6, BLUE), (5.2, 4.2, 1.1, CORAL)]
    out = []
    for i, (u, v, w, c) in enumerate(bars):
        out.append(bar(iso, m, u, v, w, .26, c, cls="gbar" + (" gbar-react" if i == 3 else ""), extra=f' style="--i:{i}"'))
    pts = []
    for (u, v, w, c) in bars[:4]:
        pts += [m(u + w, v + .13), m(u + w + .25, v + .13)]
    out.append(f'<path class="dep" d="M{"L".join(f"{f(a)} {f(b)}" for a, b in pts[:-1])}" stroke="{NAVY}" stroke-width="1.2" fill="none"/>')
    ex, ey = pts[-2]
    out.append(f'<path class="ms" d="M{f(ex + 6)} {f(ey - 4)}l5 3-5 3-5-3z" fill="{NAVY}"/>')
    return f'<g class="{cls}">{s}{"".join(out)}</g>'


def sync_line(a, b, color, i=0):
    return (f'<g class="sync" style="--i:{i}"><line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{color}" '
            f'stroke-width="1.4" stroke-dasharray="3 5" opacity=".75"/>'
            f'<circle class="pulse" cx="{f(a[0])}" cy="{f(a[1])}" r="3.2" fill="{color}" style="--dx:{f(b[0] - a[0])}px;--dy:{f(b[1] - a[1])}px"/></g>')


# --- construction props ------------------------------------------------------
def frame_building(iso, x, y, z, w, d, floors, fh, depth, cls="bldg", top_open=True):
    """Concrete frame going up: slabs with columns at the corners/edges."""
    with iso.group(depth, cls=cls):
        for i in range(floors):
            with iso.group(i, cls="bfloor", style=f"--i:{i}"):
                iso.box(x, y, z + i * fh, w, d, .14, CONC, depth=0, edge=True)
                cols = [(x, y), (x + w - .18, y), (x, y + d - .18), (x + w - .18, y + d - .18), (x + w / 2 - .09, y)]
                if i == floors - 1 and top_open:
                    cols = cols[:2] + [cols[4]]
                for j, (cx, cy) in enumerate(cols):
                    iso.box(cx, cy, z + i * fh + .14, .18, .18, fh - .14, STEEL, depth=1 + (cx + cy) * .01)
        if not top_open:
            iso.box(x, y, z + floors * fh, w, d, .14, CONC, depth=floors + 1, edge=True)


def tower_crane(iso, x, y, z, H=3.4, jib=3.0, depth=None, cls="mini-crane"):
    with iso.group(depth if depth is not None else x + y + z + 5, cls=cls):
        iso.box(x, y, z, .2, .2, H, YELLOW, depth=0, top="#ffe14d", l="#e0b600", r="#b38f00")
        ls = ""
        for i in range(int(H / .35)):
            a, b = iso.P(x, y + .2, z + i * .35), iso.P(x + .2, y + .2, z + (i + 1) * .35)
            ls += f"M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}"
        iso.add(.5, f'<path d="{ls}" stroke="#8a7200" stroke-width=".8" fill="none"/>')
        iso.box(x - .9, y + .03, z + H, jib + .9, .14, .14, YELLOW, depth=1, top="#ffe14d", l="#e0b600", r="#b38f00")
        iso.box(x - .9, y - .02, z + H + .14, .4, .24, .22, "#8b93a6", depth=1.1)
        iso.box(x - .04, y - .04, z + H - .3, .28, .28, .3, "#e9edf5", depth=1.05)
        a = iso.P(x + jib - .5, y + .1, z + H)
        b = iso.P(x + jib - .5, y + .1, z + H - 1.3)
        iso.add(2, f'<g class="mini-hook"><line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#c7ced9" stroke-width="1"/>'
                   f'<rect x="{f(b[0] - 8)}" y="{f(b[1])}" width="16" height="4" rx="1" fill="{ORANGE}"/></g>')


def truck(iso, x, y, z, color=BLUE, depth=None, cls="truck", k=.55, load=WOOD):
    """Flatbed delivery truck scaled by k."""
    def B(a, b, c, w, d, h, col, dp, **kw):
        iso.box(x + a * k, y + b * k, z + c * k, w * k, d * k, h * k, col, depth=dp, **kw)
    with iso.group(depth if depth is not None else x + y + 3, cls=cls):
        B(0, 0, .35, 3.2, 1.3, .22, "#3d434f", 0)
        for i in range(3):
            B(.2, .2, .57 + i * .2, 2.6, .9, .18, load if i % 2 == 0 else dark(load, .1), .5 + i * .01)
        B(3.2, 0, .35, 1.25, 1.3, 1.2, color, 1)
        mf = iso.on_yz(x + 4.45 * k, y, z + .35 * k)
        iso.add(1.2, iso.rect_on(mf, .15 * k, .5 * k, 1.0 * k, .5 * k, "#24365c", 0))
        for wx in (.6, 2.4, 3.8):
            mw = iso.on_xz(x + wx * k, y + 1.31 * k, z)
            iso.add(2, iso.circle_on(mw, 0, .36 * k, .36 * k, "#15181e") + iso.circle_on(mw, 0, .36 * k, .15 * k, "#8a93a6"))


def cone(iso, x, y, z=0, depth=None, s=.8):
    px, py = iso.P(x, y, z)
    iso.add(depth if depth is not None else x + y + z,
            f'<g transform="translate({f(px)} {f(py)}) scale({s})"><ellipse rx="7" ry="2.5" fill="#c95f3f"/>'
            f'<path d="M-6 0L0 -15L6 0Z" fill="{ORANGE}"/><path d="M-3.6 -6H3.6L2.4 -9H-2.4Z" fill="#f4f6fb"/></g>')


def stack(iso, x, y, z, n=3, w=1.6, d=.6, color=WOOD, depth=None, h=.1):
    with iso.group(depth if depth is not None else x + y + z + 1):
        for i in range(n):
            iso.box(x, y, z + i * h, w, d, h * .9, color if i % 2 == 0 else dark(color, .08), depth=i * .01)


def beams(iso, x, y, z, depth=None):
    with iso.group(depth if depth is not None else x + y + z + 1):
        for i in range(3):
            iso.box(x, y + i * .28, z, 2.0, .2, .14, ORANGE if i != 1 else dark(ORANGE, .1), depth=i * .01)
        iso.box(x + .3, y, z + .14, .18, .8, .14, "#8b93a6", depth=1)


def hard_hat(iso, x, y, z, color=YELLOW, depth=None, s=1.0):
    px, py = iso.P(x, y, z)
    iso.add(depth if depth is not None else x + y + z,
            f'<g transform="translate({f(px)} {f(py)}) scale({s})"><ellipse rx="13" ry="4.4" fill="{dark(color, .22)}"/>'
            f'<path d="M-10 -1A10 10.5 0 0 1 10 -1Z" fill="{color}"/><path d="M-1.4 -11H1.4V-1H-1.4Z" fill="{light(color, .35)}"/></g>')


def plan_roll(iso, x, y, z, depth=None):
    """Rolled drawings: a blue cylinder lying along x."""
    a, b = iso.P(x, y, z + .12), iso.P(x + 1.6, y, z + .12)
    iso.add(depth if depth is not None else x + y + z,
            f'<g><line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#8ea5fc" stroke-width="7" stroke-linecap="round"/>'
            f'<line x1="{f(a[0])}" y1="{f(a[1] - 1.5)}" x2="{f(b[0])}" y2="{f(b[1] - 1.5)}" stroke="#c3d0ff" stroke-width="2" stroke-linecap="round"/>'
            f'<ellipse cx="{f(b[0])}" cy="{f(b[1])}" rx="3.6" ry="3.4" fill="#4a69d8"/><circle cx="{f(b[0])}" cy="{f(b[1])}" r="1.2" fill="#c3d0ff"/></g>')


def spool(iso, x, y, z, depth=None):
    px, py = iso.P(x, y, z)
    iso.add(depth if depth is not None else x + y + z,
            f'<g transform="translate({f(px)} {f(py)})"><ellipse cy="0" rx="13" ry="7.5" fill="#8a6a48"/>'
            f'<rect x="-7" y="-14" width="14" height="14" fill="{ORANGE}"/><ellipse cy="-14" rx="7" ry="4" fill="{dark(ORANGE, .1)}"/>'
            f'<ellipse cy="-15" rx="13" ry="7.5" fill="{WOOD}"/><ellipse cy="-15" rx="3" ry="1.8" fill="#6b4f33"/></g>')


def studs(iso, x, y, z, n=5, h=1.3, depth=None):
    with iso.group(depth if depth is not None else x + y + z + 1):
        iso.box(x, y, z, n * .42, .14, .08, "#c9ced8", depth=0)
        for i in range(n):
            iso.box(x + i * .42, y, z + .08, .08, .14, h, "#c9ced8", depth=.1 + i * .01)
        iso.box(x, y, z + h + .08, n * .42, .14, .08, "#c9ced8", depth=1)


def site_ground(iso, x, y, z, w, d, depth=-50):
    s, m = card(iso, x, y, z, w, d, dark_card=True, r=.5, drop=.8)
    iso.add(depth, s)
    g = ""
    for i in range(1, int(w)):
        a, b = m(i, .3), m(i, d - .3)
        g += f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#2b3350"/>'
    for j in range(1, int(d)):
        a, b = m(.3, j), m(w - .3, j)
        g += f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#2b3350"/>'
    iso.add(depth + .1, g)
    return m


def crew(iso, x, y, z, vest="orange", hat="yellow", skin=0, pose="stand", flip=False, depth=None, cls=""):
    """Small worker figure on the cards (shared with the v1 kit, scaled down)."""
    return iso.worker(x, y, z, vest=vest, hat=hat, skin=skin, pose=pose, flip=flip, depth=depth,
                      cls=("crew " + cls).strip(), k=iso.U * 1.55 / 66)


def callout(iso, n, x, y, text, color, anchor):
    w = len(text) * 8.4 + 58
    ax, ay = anchor
    self_x = x - w / 2 if x > ax else x + w / 2
    iso._t(x - w / 2 - 4, y - 22); iso._t(x + w / 2 + 4, y + 22)
    return (f'<g class="callout c{n}"><path d="M{f(ax)} {f(ay)}L{f(self_x)} {f(y)}" stroke="{color}" stroke-width="1.4" stroke-dasharray="2 3"/>'
            f'<circle cx="{f(ax)}" cy="{f(ay)}" r="3.5" fill="{color}"/>'
            f'<g class="callout-pill" transform="translate({f(x)} {f(y)})">'
            f'<rect x="{f(-w / 2)}" y="-19" width="{f(w)}" height="38" rx="19" fill="#1d2335" stroke="{color}" stroke-width="2"/>'
            f'<circle cx="{f(-w / 2 + 19)}" r="13" fill="{color}"/>'
            f'<text x="{f(-w / 2 + 19)}" y="5" text-anchor="middle" font-size="14" font-weight="700" fill="{NAVY}">{n}</text>'
            f'<text x="{f(-w / 2 + 40)}" y="5" font-size="14.5" font-weight="600" fill="#fff">{text}</text></g></g>')


# ======================================================================= hero
def scene_hero():
    uid = "hero"
    iso = Iso(ox=550, oy=120, U=26)
    W, D = 10.0, 7.0
    gap = 4.3
    # job site: a building going up, crane, delivery, crew
    with iso.group(0, cls="layer layer-site", style="--i:0"):
        m0 = site_ground(iso, 0, 0, 0, W, D, depth=0)
        zt = DARK_T
        frame_building(iso, 6.2, 3.6, zt, 2.8, 2.2, 3, .62, depth=12)
        tower_crane(iso, 9.2, 2.2, zt, H=3.6, jib=2.4, depth=11)
        truck(iso, .6, 4.8, zt, depth=9, k=.55)
        stack(iso, 3.6, 5.6, zt, n=3, w=1.5, d=.6, depth=10)
        beams(iso, 4.2, 4.0, zt, depth=9.5)
        cone(iso, 9.4, 6.4, zt); cone(iso, 8.6, 6.7, zt)
        crew(iso, 5.2, 5.6, zt, vest="orange", hat="yellow", skin=2, pose="tablet", depth=13, cls="p-field")
        crew(iso, 3.2, 4.4, zt, vest="teal", hat="white", skin=4, pose="carry", flip=True, depth=11)
        iso.add(20, iso.text_xy(.5, D - .45, zt + .01, "JOB SITE", size=10, fill="#8ea5fc"))
    # pull plan card
    with iso.group(1, cls="layer layer-plan", style="--i:1"):
        s, m1 = card(iso, .6, .2, gap, W - 1.6, D - 1.4, r=.45, drop=1.4)
        iso.add(0, s)
        cols = [BLUE, CORAL, BLUE, NAVY, CORAL, BLUE, CORAL, NAVY, BLUE, CORAL]
        t, k = "", 0
        for r in range(3):
            for c in range(4):
                if (r, c) in ((0, 3), (2, 0)):
                    continue
                t += tile(iso, m1, .5 + c * 1.95, .45 + r * 1.42, 1.45, 1.0, cols[k % len(cols)], cls="ptile", extra=f' style="--i:{k}"')
                k += 1
        t += tile(iso, m1, .5 + 3 * 1.95, .45, 1.45, 1.0, YELLOW, cls="ptile ptile-new", extra=' style="--i:12"')
        iso.add(1, t)
        iso.add(2, iso.text_xy(.8, D - 1.55, gap + CARD_T + .01, "PULL PLAN", size=10, fill=NAVY))
    # master schedule card
    with iso.group(2, cls="layer layer-sched", style="--i:2"):
        s, m2 = card(iso, 1.2, .4, gap * 2, W - 2.8, D - 2.2, r=.45, drop=1.4)
        iso.add(0, s)
        iso.add(1, schedule(iso, m2, W - 2.8, D - 2.2))
        iso.add(2, iso.text_xy(1.4, D - 2.0, gap * 2 + CARD_T + .01, "MASTER SCHEDULE", size=10, fill=NAVY))
    # side cards: daily huddle + reports
    with iso.group(-5, cls="layer layer-side", style="--i:3"):
        s, ml = card(iso, -2.2, 6.6, 3.4, 3.4, 2.75, r=.3, drop=1.0)
        iso.add(0, s)
        c = iso.rr_on(ml, .25, .25, 2.9, .34, .17, TEAL)
        for j in range(3):
            c += iso.rr_on(ml, .3, .85 + j * .45, .26, .26, .07, TEAL if j < 2 else "#d3daea")
            c += iso.rr_on(ml, .75, .9 + j * .45, 2.0 - j * .4, .14, .07, NAVY if j < 2 else "#c0c8da")
        iso.add(1, c)
        iso.add(2, iso.text_xy(-2.05, 9.15, 3.5 + .01, "DAILY HUDDLE", size=8.5, fill=NAVY))
    with iso.group(-4, cls="layer layer-side", style="--i:4"):
        s, mr = card(iso, 10.2, -1.8, 5.2, 2.8, 2.6, dark_card=True, r=.3, drop=1.0)
        iso.add(0, s)
        b = ""
        for j, (h, col) in enumerate([(.5, TEAL), (.9, BLUE), (.7, CORAL), (1.2, BLUE)]):
            b += bar(iso, mr, .4 + j * .55, 2.1 - h * 1.3, .32, h * 1.3, col, cls="hbar", extra=f' style="--i:{j}"')
        iso.add(1, b)
        iso.add(3, iso.text_xy(10.35, .65, 5.2 + DARK_T + .01, "REPORTS", size=8.5, fill="#8ea5fc"))
    # sync lines between layers
    lines = ""
    for i, (x, y) in enumerate([(W - 1.3, 1.0), (W - 1.3, D - 1.7)]):
        a = iso.Pq(x, y, DARK_T); b2 = iso.Pq(x - .2, y, gap)
        c2 = iso.Pq(x - .2, y, gap + CARD_T); d2 = iso.Pq(x - .7, y + (-.1 if i else .1), gap * 2)
        lines += sync_line(a, b2, TEAL, i=i) + sync_line(c2, d2, BLUE, i=i + 2)
    iso.add(10, f'<g class="syncs">{lines}</g>')
    av = ""
    for i, (x, y, z, hat, skin, ring) in enumerate([(8.0, .6, gap + .2, "white", 2, BLUE), (2.0, .8, gap * 2 + .2, "orange", 4, NAVY),
                                                    (6.8, 4.2, gap * 2 + .2, "yellow", 0, TEAL)]):
        px, py = iso.P(x, y, z)
        av += iso.avatar(px, py - 24, hat=hat, skin=skin, ring=ring, r=12, cls=f"av av{i}", style=f"--i:{i}", cursor=(i % 2 == 0))
    iso.add(30, av)
    # field update card: from the foreman's tablet up into the pull plan
    a = iso.Pq(5.6, 5.8, 1.4)
    tp = iso.Pq(.6 + .5 + 3 * 1.95 + .7, .2 + .45 + .5, gap + .15)
    iso.add(31, f'<g class="field-card" style="--dx:{f(tp[0] - a[0])}px;--dy:{f(tp[1] - a[1])}px"><g transform="translate({f(a[0] - 15)} {f(a[1] - 10)})">'
                f'<rect width="30" height="20" rx="4" fill="#fff"/><rect width="4" height="20" rx="2" fill="{YELLOW}"/>'
                f'<rect x="9" y="6" width="14" height="3" rx="1.5" fill="{NAVY}"/><rect x="9" y="12" width="9" height="3" rx="1.5" fill="#9aa3b5"/></g></g>')
    sched_pt = iso.Pq(1.2 + 1.0 + 4.4 + .7, .4 + 2.96 + .13, gap * 2 + CARD_T)
    co = callout(iso, 1, a[0] + 150, a[1] + 96, "Field update", YELLOW, (a[0] + 10, a[1] + 8))
    co += callout(iso, 2, tp[0] + 150, tp[1] + 120, "Pull plan adjusts", CORAL, (tp[0] + 26, tp[1] + 8))
    co += callout(iso, 3, sched_pt[0] + 190, sched_pt[1] - 92, "Schedule stays current", BLUE, (sched_pt[0] + 6, sched_pt[1] - 4))
    iso.add(40, co)
    return iso.render(820, 720, "iso-hero", pad=8, uid=uid)


# ================================================================= 1 gather
def scene_gather():
    uid = "s1"
    iso = Iso(ox=280, oy=120, U=28)
    s, mb = card(iso, 0, 0, 0, 8.4, 6.3, dark_card=True, r=.5, drop=.8)
    iso.add(0, s)
    iso.add(.5, iso.text_xy(.5, 5.95, DARK_T + .01, "PROJECT WORKSPACE", size=9, fill="#8ea5fc"))
    pieces = [("drawing", .45, .45, 3.4, 2.4, (-3.0, -2.2, 3.2)), ("schedule", 4.2, .45, 3.7, 2.4, (2.8, -3.0, 4.2)),
              ("tasks", .45, 3.05, 3.4, 2.0, (-3.4, 2.4, 2.6)), ("photos", 4.2, 3.05, 3.7, 2.0, (3.0, 2.2, 3.4))]
    z0 = DARK_T
    for i, (kind, x, y, w, d, (ox, oy, oz)) in enumerate(pieces):
        dx, dy = iso.vec(ox, oy, oz)
        with iso.group(1 + i * .1, cls="dock", style=f"--i:{i};--fx:{f(dx)}px;--fy:{f(dy)}px"):
            s, m = iso.slab(x, y, z0, w, d, t=.06, top=WHITE, side=SIDE, r=.28, drop=.2)
            iso.add(0, s)
            if kind == "drawing":       # building elevation on blueprint
                c = iso.rr_on(m, .2, .2, w - .4, d - .4, .1, "#2c4aa6")
                for fl in range(3):
                    c += iso.rr_on(m, .6, .5 + fl * .55, 2.0, .04, .01, "#c3d0ff")
                    for wi in range(4):
                        c += iso.rr_on(m, .75 + wi * .45, .62 + fl * .55, .22, .3, .02, "#a9c0ff", ' opacity=".7"')
                c += iso.rr_on(m, .6, .5, .04, 1.65, .01, "#c3d0ff") + iso.rr_on(m, 2.6, .5, .04, 1.65, .01, "#c3d0ff")
            elif kind == "schedule":
                c = ""
                for j, (u, ww, col) in enumerate([(.3, 1.4, BLUE), (1.2, 1.2, CORAL), (1.9, 1.3, BLUE), (.7, 1.0, CORAL)]):
                    c += iso.rr_on(m, u, .3 + j * .5, ww, .22, .11, col)
            elif kind == "tasks":
                c = ""
                for j in range(3):
                    c += iso.rr_on(m, .3, .3 + j * .5, .3, .3, .08, TEAL if j < 2 else "#d3daea")
                    c += iso.rr_on(m, .8, .36 + j * .5, 1.8 - j * .3, .16, .08, NAVY if j < 2 else "#c0c8da")
            else:                       # site photos
                c = iso.rr_on(m, .2, .2, 1.65, d - .4, .1, "#9fb8f0") + iso.rr_on(m, 2.0, .2, 1.5, d - .4, .1, "#f6c3cd")
                c += iso.rr_on(m, .45, .45, .8, 1.0, .02, "#e9edf5") + iso.rr_on(m, .55, .6, .6, .12, .02, "#6c7aa3")
                c += iso.rr_on(m, .55, .85, .6, .12, .02, "#6c7aa3") + iso.rr_on(m, 1.3, .3, .06, 1.3, .02, YELLOW)
                c += iso.rr_on(m, 2.3, .45, .9, .7, .02, "#fff", ' opacity=".65"')
            iso.add(1, c)
    # on the table around the workspace: hard hat, rolled drawings, a cone
    hard_hat(iso, 8.9, 5.0, 0, depth=20)
    plan_roll(iso, 1.0, 7.0, 0, depth=20)
    cone(iso, -.6, 4.5, 0, depth=19)
    crew(iso, 9.2, 1.4, 0, vest="orange", hat="yellow", skin=1, pose="tablet", flip=True, depth=18, cls="p-a")
    av = ""
    for i, (x, y, hat, skin, ring) in enumerate([(.2, 2.6, "yellow", 1, CORAL), (6.6, 5.6, "white", 2, TEAL)]):
        px, py = iso.P(x, y, 1.2)
        av += iso.avatar(px, py - 20, hat=hat, skin=skin, ring=ring, r=12, cls="av", style=f"--i:{i}")
    iso.add(20, av)
    return iso.render(820, 720, "iso-gather", pad=26, uid=uid)


# ================================================================== 2 shape
def scene_shape():
    uid = "s2"
    iso = Iso(ox=280, oy=110, U=28)
    W, D = 9.0, 6.0
    s, m = card(iso, 0, 0, 0, W, D, r=.5, drop=1.0)
    iso.add(0, s)
    weeks, rows = 5, 3
    gx, gy, cw, rh = 1.4, 1.0, 1.42, 1.45
    lines = ""
    for c in range(weeks + 1):
        lines += iso.rr_on(m, gx + c * cw, gy, .03, rh * rows, .01, "#dfe5f1")
    for r in range(rows + 1):
        lines += iso.rr_on(m, gx, gy + r * rh, cw * weeks, .03, .01, "#dfe5f1")
    heads = "".join(iso.rr_on(m, gx + c * cw + .25, .42, cw - .5, .24, .12, NAVY, f' class="week" style="--i:{c}"') for c in range(weeks))
    rowt = "".join(iso.rr_on(m, .45, gy + r * rh + .3, .6, rh - .6, .14, [BLUE, CORAL, TEAL][r], f' class="row-tag" style="--i:{r}"') for r in range(rows))
    iso.add(1, f'<g class="plan-grid">{lines}</g>{heads}{rowt}')
    notes = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 0), (3, 1), (2, 2), (3, 2), (4, 2), (4, 0)]
    t = "".join(tile(iso, m, gx + c * cw + .2, gy + r * rh + .25, cw - .4, rh - .5, [BLUE, CORAL, TEAL][r], cls="note", extra=f' style="--i:{i}"')
                for i, (c, r) in enumerate(notes))
    iso.add(2, t)
    mp = m(gx + weeks * cw - .05, gy - .35)
    iso.add(3, f'<g class="milestone"><g transform="translate({f(mp[0])} {f(mp[1])})"><path d="M0 -10L10 0L0 10L-10 0Z" fill="{YELLOW}"/><path d="M0 -4L4 0L0 4L-4 0Z" fill="{NAVY}"/></g></g>')
    iso.add(3.5, iso.text_xy(.5, D - .4, CARD_T + .01, "PRODUCTION PLAN · TEMPLATE", size=8.5, fill=NAVY))
    # the building the plan is for: floors stack up in the trades' colours
    s2, _ = card(iso, 9.8, 1.4, 0, 3.0, 3.0, dark_card=True, r=.3, drop=.6)
    iso.add(5, s2)
    for i, c in enumerate([BLUE, CORAL, TEAL, CONC]):
        with iso.group(6 + i * .01, cls="model-floor", style=f"--i:{i}"):
            iso.box(10.4, 2.0, DARK_T + i * .55, 1.8, 1.8, .1, CONC, depth=0)
            iso.box(10.5, 2.1, DARK_T + i * .55 + .1, 1.6, 1.6, .45, c, depth=1, top=light(c, .25), l=c, r=dark(c, .25))
    tower_crane(iso, 12.4, 1.6, DARK_T, H=2.8, jib=1.6, depth=8)
    av = ""
    p1 = m(gx + 3 * cw + .5, gy + 1 * rh + .2)
    av += iso.avatar(p1[0] + 4, p1[1] - 38, hat="yellow", skin=3, ring=CORAL, r=12, cls="av", style="--i:0", cursor=True)
    p2 = m(gx + 1 * cw, gy + 2 * rh + 1.2)
    av += iso.avatar(p2[0] - 10, p2[1] - 30, hat="white", skin=0, ring=BLUE, r=12, cls="av", style="--i:1", cursor=True)
    iso.add(20, av)
    return iso.render(820, 720, "iso-shape", pad=26, uid=uid)


# ================================================================ 3 handoff
def scene_handoff():
    uid = "s3"
    iso = Iso(ox=280, oy=140, U=28)
    s, ma = card(iso, 0, 3.6, 0, 5.0, 3.8, r=.45, drop=.9)
    iso.add(0, s)
    s2, mb = card(iso, 3.2, -1.6, 4.4, 5.0, 3.8, r=.45, drop=2.4)
    iso.add(5, s2)
    for (m, x0, y0, z, col, label, n) in [(ma, 0, 3.6, CARD_T, CORAL, "ELECTRICAL", 0), (mb, 3.2, -1.6, 4.4 + CARD_T, TEAL, "DRYWALL", 1)]:
        c = iso.rr_on(m, .35, .35, 4.3, .4, .2, col)
        for r in range(3):
            c += iso.rr_on(m, .35, 1.0 + r * .82, 4.3, .62, .14, "#eef2f9")
            c += iso.rr_on(m, .55, 1.2 + r * .82, .22, .22, .06, col if r < 2 - n else "#cdd4e3")
            c += iso.rr_on(m, 1.0, 1.25 + r * .82, 2.0 - r * .3, .12, .06, NAVY if r < 2 - n else "#b9c1d3")
        iso.add(1 if n == 0 else 6, c)
        iso.add(1.5 if n == 0 else 6.5, iso.text_xy(x0 + .45, y0 + 3.45, z + .01, label, size=8.5, fill=NAVY))
    # trade icons on the card headers
    ip = ma(4.3, .55)
    iso.add(1.6, f'<path transform="translate({f(ip[0])} {f(ip[1] - 2)})" d="M1 -7L-4 1H0L-1 7L4 -1H0Z" fill="#fff"/>')
    # construction on each side: electrical rough-in, drywall going up
    sv, _ = card(iso, -2.7, 4.2, -.5, 2.3, 2.6, dark_card=True, r=.3, drop=.6)
    iso.add(-2, sv)
    zv = -.5 + DARK_T
    iso.box(-2.4, 4.4, zv, .6, .3, .8, "#8a93a6", depth=-1.95, top="#aeb6c6")
    mp = iso.on_xz(-2.4, 4.7, zv)
    iso.add(-1.94, iso.rect_on(mp, .1, .45, .4, .25, "#2b3350", 0) + iso.rect_on(mp, .2, .52, .08, .1, YELLOW, 0))
    spool(iso, -2.1, 6.1, zv, depth=-1.5)
    crew(iso, -1.0, 5.4, zv, vest="orange", hat="yellow", skin=2, pose="point", flip=True, depth=-1.4, cls="p-elec")
    sd, _ = card(iso, 8.0, -1.2, 4.0, 2.4, 2.8, dark_card=True, r=.3, drop=1.0)
    iso.add(4, sd)
    zd = 4.0 + DARK_T
    studs(iso, 8.2, -1.0, zd, n=5, h=1.1, depth=4.1)
    stack(iso, 8.3, .2, zd, n=5, w=1.6, d=.7, color="#eceff4", depth=4.2, h=.07)
    crew(iso, 9.9, .7, zd, vest="teal", hat="white", skin=0, pose="tablet", flip=True, depth=4.3, cls="p-dry")
    # the task tile that moves between trades
    sx, sy, sz = 3.6, 6.0, CARD_T
    a = iso.Pq(sx + .4, sy + .3, sz)
    b = iso.Pq(3.2 + 3.6 + .4, -1.6 + 3.0 + .3, 4.4 + CARD_T)
    with iso.group(20, cls="handoff-tile", style=f"--hx:{f(b[0] - a[0])}px;--hy:{f(b[1] - a[1])}px"):
        iso.box(sx, sy, sz, .9, .7, .12, YELLOW, depth=0, top="#ffe14d", l=YELLOW, r="#c9a400")
        cx, cy = iso.Pq(sx + .45, sy + .35, sz + .12)
        iso.add(1, f'<g class="tile-check"><circle cx="{f(cx)}" cy="{f(cy)}" r="6" fill="{NAVY}"/>'
                   f'<path class="check" d="M{f(cx - 3)} {f(cy)}l2 2 4-4.2" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    mid = ((a[0] + b[0]) / 2 + 60, (a[1] + b[1]) / 2 - 20)
    iso.add(19, f'<path class="handoff-path" d="M{f(a[0])} {f(a[1])}Q{f(mid[0])} {f(mid[1])} {f(b[0])} {f(b[1])}" stroke="{NAVY}" stroke-opacity=".55" stroke-width="1.4" stroke-dasharray="3 5" fill="none"/>')
    iso._t(mid[0], mid[1])
    pb = iso.P(7.4, -.8, 4.4 + CARD_T)
    rb = (pb[0] + 10, pb[1] - 66)
    iso.add(30, iso.avatar(pb[0] + 10, pb[1] - 30, hat="white", skin=0, ring=TEAL, r=13, cls="av av-b", style="--i:1")
            + f'<g class="ready-badge"><g transform="translate({f(rb[0])} {f(rb[1])})"><rect x="-26" y="-10" width="52" height="20" rx="10" fill="{YELLOW}"/>'
              f'<text y="3.6" text-anchor="middle" font-size="9" font-weight="700" letter-spacing=".12em" fill="{NAVY}">READY</text></g></g>')
    iso._t(rb[0] - 30, rb[1] - 12)
    return iso.render(820, 720, "iso-handoff", pad=26, uid=uid)


# ================================================================ 4 signals
def scene_signals():
    uid = "s4"
    iso = Iso(ox=280, oy=130, U=28)
    W, D = 9.0, 6.0
    site_ground(iso, 0, 0, 0, W, D, depth=0)
    z0 = DARK_T
    # the building, floor by floor: done (teal), in progress (blue), at risk (coral), next (ghost)
    bx, by, bw, bd, fh = .9, .9, 3.0, 2.6, .62
    states = [TEAL, TEAL, TEAL, BLUE, CORAL, None]
    for i, c in enumerate(states):
        z = z0 + i * fh
        with iso.group(5 + i * .1, cls="tfloor", style=f"--i:{i}"):
            iso.box(bx, by, z, bw, bd, .1, CONC, depth=0)
            if c is None:
                for (cx, cy) in [(bx, by), (bx + bw - .16, by), (bx, by + bd - .16), (bx + bw - .16, by + bd - .16)]:
                    iso.box(cx, cy, z + .1, .16, .16, fh - .1, STEEL, depth=1 + (cx + cy) * .01)
            else:
                iso.box(bx + .08, by + .08, z + .1, bw - .16, bd - .16, fh - .1, mix(c, NAVY_D, .35), depth=1,
                        top=light(mix(c, NAVY_D, .2), .15), l=mix(c, NAVY_D, .25), r=mix(c, "#0e1220", .5))
                ml = iso.on_xz(bx + .08, by + bd - .08, z + .1)
                mr = iso.on_yz(bx + bw - .08, by + .08, z + .1)
                win = "".join(iso.rect_on(ml, .2 + j * .7, .14, .44, fh - .38, light(c, .35), 0, ' opacity=".6"') for j in range(4))
                win += "".join(iso.rect_on(mr, .2 + j * .62, .14, .4, fh - .38, c, 0, ' opacity=".5"') for j in range(4))
                iso.add(1.1, win)
    tower_crane(iso, 4.6, .4, z0, H=4.6, jib=2.6, depth=9)
    fx, fy = iso.P(bx + bw - .5, by + .4, z0 + len(states) * fh)
    iso.add(11, f'<g class="milestone-flag"><g transform="translate({f(fx)} {f(fy)})"><rect x="-1" y="-26" width="2" height="26" fill="#e9edf5"/>'
                f'<path d="M1 -26H16L12 -21L16 -16H1Z" fill="{YELLOW}"/></g></g>')
    rx, ry = iso.P(bx + bw + .1, by + bd / 2, z0 + 4.5 * fh)
    iso.add(10, f'<g class="risk-ping"><g transform="translate({f(rx + 20)} {f(ry)})"><circle r="11" fill="{CORAL}" class="ping-ring"/><circle r="10" fill="{CORAL}"/>'
                f'<rect x="-1.3" y="-6" width="2.6" height="7" rx="1.2" fill="#fff"/><circle cy="4" r="1.4" fill="#fff"/></g></g>')
    iso._t(fx, fy - 30)
    # Smart Reports card floating beside the building
    s2, m2 = card(iso, 5.4, 1.8, 2.2, 3.4, 3.4, r=.35, drop=2.0)
    iso.add(30, s2)
    c = iso.rr_on(m2, .3, .3, 1.4, .26, .13, NAVY)
    for j, (wv, col) in enumerate([(.62, TEAL), (.8, BLUE), (.35, CORAL)]):
        c += iso.rr_on(m2, .3, .9 + j * .48, 2.8, .2, .1, "#e3e8f3")
        c += bar(iso, m2, .3, .9 + j * .48, 2.8 * wv, .2, col, cls="dash-bar", extra=f' style="--i:{j}"')
    pts = [m2(.4 + j * .5, 3.0 - v) for j, v in enumerate([.1, .3, .25, .5, .62, .8])]
    c += (f'<path class="trend" d="M{"L".join(f"{f(a)} {f(b)}" for a, b in pts)}" stroke="{BLUE}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<circle class="trend-dot" cx="{f(pts[-1][0])}" cy="{f(pts[-1][1])}" r="3.5" fill="{BLUE}"/>')
    iso.add(31, c)
    iso.add(32, iso.text_xy(5.6, 5.0, 2.2 + CARD_T + .01, "SMART REPORTS", size=8.5, fill=NAVY))
    truck(iso, 5.6, 4.4, z0, depth=14, k=.5, load="#8b93a6")
    cone(iso, .4, 5.0, z0); cone(iso, 1.1, 5.5, z0)
    crew(iso, 3.6, 4.6, z0, vest="#e9edf5", hat="white", skin=1, pose="tablet", depth=13, cls="p-owner")
    return iso.render(820, 720, "iso-signals", pad=26, uid=uid)


# ================================================================== 5 adapt
def scene_adapt():
    uid = "s5"
    iso = Iso(ox=280, oy=120, U=28)
    W, D = 9.0, 5.8
    # the site under the weather
    m0 = site_ground(iso, -1.0, 6.6, 0, 9.0, 3.6, depth=0)
    z0 = DARK_T
    frame_building(iso, -.4, 7.1, z0, 2.4, 2.0, 2, .62, depth=3)
    truck(iso, 3.0, 7.4, z0, depth=5, k=.55, cls="truck truck-wait")
    tp = iso.P(3.0 + 4.45 * .55, 7.4, z0 + 1.2)
    iso.add(6, f'<g class="delay-ping"><g transform="translate({f(tp[0] + 4)} {f(tp[1] - 14)})"><circle r="11" fill="{CORAL}" class="ping-ring"/><circle r="10" fill="{CORAL}"/>'
               f'<path d="M0 -5.5V0.5L3.2 2.6" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round"/></g></g>')
    cone(iso, 6.6, 8.2, z0); cone(iso, 7.2, 9.0, z0)
    crew(iso, 2.2, 9.2, z0, vest="orange", hat="yellow", skin=0, pose="talk", depth=7, cls="p-a")
    # the lookahead card
    s, m = card(iso, 0, 0, 2.6, W, D, r=.5, drop=2.2)
    iso.add(10, s)
    zc = 2.6
    c = "".join(iso.rr_on(m, .6 + i * 1.35, .35, 1.0, .22, .11, NAVY) for i in range(6))
    c += "".join(iso.rr_on(m, .4, 1.0 + r * .85, W - .8, .03, .01, "#e3e8f3") for r in range(5))
    iso.add(11, c)
    rows = [(.6, 2.0, BLUE, "keep"), (2.0, 2.2, CORAL, "slip"), (3.6, 1.8, BLUE, "follow"), (5.0, 2.2, BLUE, "follow"), (1.2, 2.6, TEAL, "keep")]
    dx, dy = iso.vec(1.3, 0)
    for r, (u, w, c2, role) in enumerate(rows):
        iso.add(12 + r * .01, bar(iso, m, u, 1.25 + r * .85, w, .3, c2, cls=f"abar abar-{role}", extra=f' style="--sx:{f(dx)}px;--sy:{f(dy)}px;--i:{r}"'))
    dep = ""
    for (u1, w1, _, _), r in [(rows[1], 1), (rows[2], 2)]:
        a = m(u1 + w1, 1.25 + r * .85 + .15); b = m(u1 + w1 + .2, 1.25 + (r + 1) * .85 + .15)
        dep += f'<path d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}" stroke="{NAVY}" stroke-width="1.2" fill="none"/>'
    iso.add(12.5, f'<g class="adep" style="--sx:{f(dx)}px;--sy:{f(dy)}px">{dep}</g>')
    iso.add(13, iso.text_xy(.5, D - .4, zc + CARD_T + .01, "LOOKAHEAD · WEEKS 12–17", size=8.5, fill=NAVY))
    # weather rolling in over the card
    cx, cy = iso.P(.4, 8.2, 3.4)
    cloud = (f'<g class="cloud"><g transform="translate({f(cx)} {f(cy)})">'
             f'<path d="M-40 8Q-44 -10 -24 -10Q-18 -28 2 -24Q20 -34 32 -16Q52 -14 48 4Q48 14 34 14H-28Q-42 14 -40 8Z" fill="#4a5470"/>'
             f'<path d="M-28 14H34Q44 14 47 8Q42 12 32 11H-26Q-36 11 -39 6Q-40 13 -28 14Z" fill="#3a4360"/>'
             + "".join(f'<line class="drop" style="--i:{i}" x1="{-26 + i * 10}" y1="20" x2="{-30 + i * 10}" y2="30" stroke="#8ea5fc" stroke-width="1.6" stroke-linecap="round"/>' for i in range(7))
             + "</g></g>")
    iso._t(cx - 46, cy - 34); iso._t(cx + 50, cy + 32)
    iso.add(20, cloud)
    av = ""
    for i, (x, y, z, hat, skin, ring) in enumerate([(8.6, 1.0, zc + .5, "yellow", 0, CORAL), (8.4, 4.8, zc + .5, "white", 2, TEAL)]):
        px, py = iso.P(x, y, z)
        av += iso.avatar(px, py - 22, hat=hat, skin=skin, ring=ring, r=12, cls="av", style=f"--i:{i}")
    bx, by = iso.P(8.6, 1.0, zc + .5)
    av += (f'<g class="talk"><g transform="translate({f(bx + 16)} {f(by - 58)})"><rect x="0" y="-9" width="34" height="18" rx="9" fill="#fff"/>'
           f'<circle cx="10" r="2" fill="{NAVY}"/><circle cx="17" r="2" fill="{NAVY}"/><circle cx="24" r="2" fill="{NAVY}"/></g></g>')
    iso._t(bx + 52, by - 70)
    ux, uy = iso.P(W - .6, D - .5, zc + .3)
    av += (f'<g class="updated-badge"><g transform="translate({f(ux - 30)} {f(uy + 4)})"><rect x="-46" y="-10" width="92" height="20" rx="10" fill="{TEAL}"/>'
           f'<text y="3.6" text-anchor="middle" font-size="8.5" font-weight="700" letter-spacing=".12em" fill="{NAVY}">PLAN UPDATED</text></g></g>')
    iso._t(ux - 80, uy + 16)
    iso.add(30, av)
    return iso.render(820, 720, "iso-adapt", pad=26, uid=uid)
