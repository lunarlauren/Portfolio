"""Hoylu concept illustrations, v2: clean floating isometric software layers
with large flat hexagons, after Hoylu's own marketing graphics.
Each function returns an inline <svg>; classes are animated in styles.css."""
import math
from iso import Iso, PAL, light, dark, mix, f, COS, SIN

NAVY = "#252d43"
NAVY_D = "#1d2335"
BLUE = "#6082fa"
CORAL = "#f9667f"
TEAL = "#12d4c9"
YELLOW = "#ffd000"
LAV = "#b8c6fb"
PINK = "#f6b6c4"
WHITE = "#ffffff"
SIDE = "#d3daea"
TILE_SIDE = {BLUE: "#4a69d8", CORAL: "#d94b64", NAVY: "#161b2a", TEAL: "#0ea89f", YELLOW: "#d1ab00"}


def hexagon(cx, cy, r, fill, cls="", extra=""):
    pts = " ".join(f"{f(cx + r * math.cos(math.radians(a)))},{f(cy + r * math.sin(math.radians(a)))}" for a in range(-90, 270, 60))
    return f'<polygon class="hex {cls}" points="{pts}" fill="{fill}"{extra}/>'


def under_hex(color, where="tr", scale=.62, second=None):
    """Big flat hexagon behind a scene, partly off the frame."""
    def fn(x0, y0, w, h):
        r = h * scale
        pos = {"tr": (x0 + w * .86, y0 + h * .12), "tl": (x0 + w * .12, y0 + h * .1),
               "br": (x0 + w * .9, y0 + h * .95), "bl": (x0 + w * .08, y0 + h * .92)}[where]
        s = hexagon(pos[0], pos[1], r, color, cls="hex-main")
        if second:
            c2, w2 = second
            p2 = {"tr": (x0 + w * .92, y0 + h * .05), "bl": (x0 + w * .05, y0 + h * 1.0), "br": (x0 + w * .98, y0 + h * .98), "tl": (x0, y0)}[w2]
            s += hexagon(p2[0], p2[1], r * .55, c2, cls="hex-alt")
        return f'<g class="hex-layer">{s}</g>'
    return fn


def tile(iso, m, u, v, w, h, color, cls="", extra=""):
    """Raised rounded tile on a plate (like pull-plan stickies)."""
    s = iso.rr_on(lambda a, b: (m(a, b)[0], m(a, b)[1] + 3), u, v, w, h, .12, TILE_SIDE.get(color, dark(color, .25)))
    s += iso.rr_on(m, u, v, w, h, .12, color)
    return f'<g class="{cls}"{extra}>{s}</g>'


def bar(iso, m, u, v, w, h, color, cls="", extra=""):
    return f'<g class="{cls}"{extra}>' + iso.rr_on(m, u, v, w, h, h / 2, color) + "</g>"


def schedule(iso, m, W, D, cls="sched", bars=None, dep=True, extra_cls=""):
    """Master schedule surface: header pills, row lines, gantt bars, dependency line."""
    s = ""
    for i in range(5):
        s += iso.rr_on(m, .5 + i * 1.05, .35, .8, .22, .11, NAVY)
    for r in range(6):
        s += iso.rr_on(m, .4, 1.0 + r * .62, W - .8, .03, .01, "#e3e8f3")
    bars = bars or [(.6, 1.1, 1.8, BLUE), (2.0, 1.72, 1.5, CORAL), (3.0, 2.34, 2.0, BLUE),
                    (4.4, 2.96, 1.4, CORAL), (1.2, 3.58, 1.6, BLUE), (5.2, 4.2, 1.1, CORAL)]
    out = []
    for i, (u, v, w, c) in enumerate(bars):
        out.append(bar(iso, m, u, v, w, .26, c, cls="gbar" + (" gbar-react" if i == 3 else ""), extra=f' style="--i:{i}"'))
    if dep:
        pts = []
        for (u, v, w, c) in bars[:4]:
            pts += [m(u + w, v + .13), m(u + w + .25, v + .13)]
        path = "M" + "L".join(f"{f(a)} {f(b)}" for a, b in pts[:-1])
        out.append(f'<path class="dep" d="{path}" stroke="{NAVY}" stroke-width="1.2" fill="none"/>')
        ex, ey = pts[-2]
        out.append(f'<path class="ms" d="M{f(ex + 6)} {f(ey - 4)}l5 3-5 3-5-3z" fill="{NAVY}"/>')
    return f'<g class="{cls} {extra_cls}">{s}{"".join(out)}</g>'


def sync_line(iso, a, b, color, cls="sync", i=0):
    return (f'<g class="{cls}" style="--i:{i}"><line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{color}" '
            f'stroke-width="1.4" stroke-dasharray="3 5" opacity=".75"/>'
            f'<circle class="pulse" cx="{f(a[0])}" cy="{f(a[1])}" r="3.2" fill="{color}" style="--dx:{f(b[0] - a[0])}px;--dy:{f(b[1] - a[1])}px"/></g>')


def mini_building(iso, x, y, z, floors=3, w=2.4, d=1.8, fh=.55, cls="mini-bldg"):
    s = ""
    with iso.group(x + y + z, cls=cls):
        for i in range(floors):
            with iso.group(i, cls="mb-floor", style=f"--i:{i}"):
                iso.box(x, y, z + i * fh, w, d, .1, "#e9edf5", depth=0)
                iso.box(x + .12, y + .12, z + i * fh + .1, w - .24, d - .24, fh - .1, BLUE if i < floors - 1 else LAV, depth=1,
                        top=light(BLUE, .2), l=mix(BLUE, WHITE, .15), r=dark(BLUE, .2))
        iso.box(x, y, z + floors * fh, w, d, .1, "#e9edf5", depth=floors + 1)
    return s


def crane_mini(iso, x, y, z, H=3.2, jib=2.8):
    with iso.group(x + y + z + 5, cls="mini-crane"):
        iso.box(x, y, z, .18, .18, H, YELLOW, depth=0, top="#ffe14d", l="#e0b600", r="#b38f00")
        iso.box(x - .8, y + .02, z + H, jib + .8, .14, .14, YELLOW, depth=1, top="#ffe14d", l="#e0b600", r="#b38f00")
        iso.box(x - .8, y - .02, z + H + .14, .35, .22, .22, "#8b93a6", depth=1.1)
        a = iso.P(x + jib - .4, y + .09, z + H)
        b = iso.P(x + jib - .4, y + .09, z + H - 1.2)
        iso.add(2, f'<g class="mini-hook"><line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#c7ced9" stroke-width="1"/>'
                   f'<rect x="{f(b[0] - 6)}" y="{f(b[1])}" width="12" height="4" rx="1" fill="{CORAL}"/></g>')


# ======================================================================= hero
def scene_hero():
    uid = "hero"
    iso = Iso(ox=550, oy=120, U=27)
    W, D = 9.2, 6.2
    # bottom: the job site layer (dark)
    gap = 3.5
    with iso.group(0, cls="layer layer-site", style="--i:0"):
        s, m0 = iso.slab(0, 0, 0, W, D, t=.34, top=NAVY_D, side="#141927", r=.55, edge="#3a4462", drop=.9)
        iso.add(0, s)
        grid = ""
        for i in range(1, 9):
            a, b = m0(i, .3), m0(i, D - .3)
            grid += f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#2b3350"/>'
        for j in range(1, 6):
            a, b = m0(.3, j), m0(W - .3, j)
            grid += f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#2b3350"/>'
        iso.add(.1, grid)
        mini_building(iso, 2.0, 1.6, .34, floors=4, w=2.6, d=2.0, fh=.5)
        crane_mini(iso, 5.6, 1.2, .34, H=3.0, jib=2.6)
        iso.box(6.4, 3.8, .34, 1.6, .8, .5, CORAL, depth=12, top=light(CORAL, .2), l=CORAL, r=dark(CORAL, .25))
        iso.box(6.6, 4.8, .34, 1.0, .6, .3, "#c9a27a", depth=12.5)
        iso.add(20, iso.text_xy(.55, D - .55, .35, "JOB SITE", size=10, fill="#8ea5fc"))
    # middle: pull plan layer (white with tiles)
    with iso.group(1, cls="layer layer-plan", style="--i:1"):
        s, m1 = iso.slab(.4, .3, gap, W - .8, D - .6, t=.26, top=WHITE, side=SIDE, r=.5, drop=1.2)
        iso.add(0, s)
        cols = [BLUE, CORAL, BLUE, NAVY, CORAL, BLUE, CORAL, NAVY, BLUE, CORAL, BLUE, CORAL]
        tiles = ""
        k = 0
        for r in range(3):
            for c in range(4):
                if (r, c) in ((0, 3), (2, 0)):
                    continue
                col = cols[k % len(cols)]
                tiles += tile(iso, m1, .6 + c * 1.95, .45 + r * 1.42, 1.45, 1.0, col, cls="ptile", extra=f' style="--i:{k}"')
                k += 1
        tiles += tile(iso, m1, .6 + 3 * 1.95, .45, 1.45, 1.0, YELLOW, cls="ptile ptile-new", extra=' style="--i:12"')
        iso.add(1, tiles)
        iso.add(2, iso.text_xy(.75, D - .95, gap + .27, "PULL PLAN", size=10, fill=NAVY))
    # top: master schedule layer
    with iso.group(2, cls="layer layer-sched", style="--i:2"):
        s, m2 = iso.slab(.8, .6, gap * 2, W - 1.6, D - 1.2, t=.26, top=WHITE, side=SIDE, r=.5, drop=1.2)
        iso.add(0, s)
        iso.add(1, schedule(iso, m2, W - 1.6, D - 1.2))
        iso.add(2, iso.text_xy(1.0, D - 1.0, gap * 2 + .27, "MASTER SCHEDULE", size=10, fill=NAVY))
    # side panels: a daily huddle checklist and a reports card
    with iso.group(-5, cls="layer layer-side", style="--i:3"):
        s, ml = iso.slab(-1.6, 6.2, 3.2, 3.4, 2.75, t=.2, top=WHITE, side=SIDE, r=.32, drop=1.0)
        iso.add(0, s)
        c = iso.rr_on(ml, .25, .25, 2.9, .34, .17, TEAL)
        for j in range(3):
            c += iso.rr_on(ml, .3, .85 + j * .45, .26, .26, .07, TEAL if j < 2 else "#d3daea")
            c += iso.rr_on(ml, .75, .9 + j * .45, 2.0 - j * .4, .14, .07, NAVY if j < 2 else "#c0c8da")
        iso.add(1, c)
        iso.add(2, iso.text_xy(-1.45, 8.8, 3.41, "DAILY HUDDLE", size=8.5, fill=NAVY))
    with iso.group(-4, cls="layer layer-side", style="--i:4"):
        s, mr = iso.slab(9.6, -1.4, 4.4, 2.6, 2.6, t=.2, top=NAVY, side="#161b2a", r=.32, edge="#3a4462", drop=1.0)
        iso.add(0, s)
        for j, (h, col) in enumerate([(.6, TEAL), (1.0, BLUE), (.8, CORAL), (1.3, BLUE)]):
            with iso.group(1 + j * .01, cls="col3d hero-col", style=f"--i:{j}"):
                iso.box(9.95 + j * .55, -.4, 4.6, .36, .36, h, col, depth=0, top=light(col, .25), l=col, r=dark(col, .28))
        iso.add(3, iso.text_xy(9.75, 1.05, 4.61, "REPORTS", size=8.5, fill="#8ea5fc"))
    # sync lines between layers (field -> plan -> schedule)
    lines = ""
    for i, (x, y) in enumerate([(W - .9, 1.2), (W - .9, D - 1.6)]):
        a = iso.Pq(x - (.0 if i else .0), y, .34)
        b = iso.Pq(x - .2, y, gap)
        c = iso.Pq(x - .2, y, gap + .26)
        d = iso.Pq(x - .6, y - .1 if i else y + .1, gap * 2)
        lines += sync_line(iso, a, b, TEAL, i=i) + sync_line(iso, c, d, BLUE, i=i + 2)
    iso.add(10, f'<g class="syncs">{lines}</g>')
    # collaborators
    av = ""
    for i, (x, y, z, hat, skin, ring) in enumerate([(1.2, 4.6, .4, "yellow", 1, CORAL), (7.6, 1.0, gap + .3, "white", 2, BLUE),
                                                    (1.6, 1.0, gap * 2 + .3, "orange", 4, NAVY), (6.9, 4.6, gap * 2 + .3, "yellow", 0, TEAL)]):
        px, py = iso.P(x, y, z)
        av += iso.avatar(px, py - 24, hat=hat, skin=skin, ring=ring, r=12, cls=f"av av{i}", style=f"--i:{i}", cursor=(i % 2 == 1))
    iso.add(30, av)
    # an update travelling up from the field
    a = iso.Pq(7.2, 4.2, .9)
    b = iso.Pq(.4 + .6 + 3 * 1.95 + .7, .3 + .45 + .5, gap + .3)
    iso.add(31, f'<g class="field-card" style="--dx:{f(b[0] - a[0])}px;--dy:{f(b[1] - a[1])}px"><g transform="translate({f(a[0] - 15)} {f(a[1] - 10)})">'
                f'<rect width="30" height="20" rx="4" fill="#fff"/><rect width="4" height="20" rx="2" fill="{YELLOW}"/>'
                f'<rect x="9" y="6" width="14" height="3" rx="1.5" fill="{NAVY}"/><rect x="9" y="12" width="9" height="3" rx="1.5" fill="#9aa3b5"/></g></g>')
    # numbered callouts that narrate the loop: field -> pull plan -> schedule
    def callout(n, x, y, text, color, anchor):
        w = len(text) * 8.4 + 58
        ax, ay = anchor
        self_x = x - w / 2 if x > ax else x + w / 2
        line = f'<path d="M{f(ax)} {f(ay)}L{f(self_x)} {f(y)}" stroke="{color}" stroke-width="1.4" stroke-dasharray="2 3"/><circle cx="{f(ax)}" cy="{f(ay)}" r="3.5" fill="{color}"/>'
        iso._t(x - w / 2 - 4, y - 22); iso._t(x + w / 2 + 4, y + 22)
        return (f'<g class="callout c{n}">{line}<g class="callout-pill" transform="translate({f(x)} {f(y)})">'
                f'<rect x="{f(-w / 2)}" y="-19" width="{f(w)}" height="38" rx="19" fill="#1d2335" stroke="{color}" stroke-width="2"/>'
                f'<circle cx="{f(-w / 2 + 19)}" r="13" fill="{color}"/>'
                f'<text x="{f(-w / 2 + 19)}" y="5" text-anchor="middle" font-size="14" font-weight="700" fill="{NAVY}">{n}</text>'
                f'<text x="{f(-w / 2 + 40)}" y="5" font-size="14.5" font-weight="600" fill="#fff">{text}</text></g></g>')
    crate = iso.Pq(7.2, 4.2, .9)
    tile_pt = iso.Pq(.4 + .6 + 3 * 1.95 + .7, .3 + .45 + .5, gap + .3)
    sched_pt = iso.Pq(.8 + 1.0 + 4.4 + .7, .6 + 2.96 + .13, gap * 2 + .26)
    co = callout(1, crate[0] + 120, crate[1] + 86, "Field update", YELLOW, (crate[0] + 18, crate[1] + 6))
    co += callout(2, tile_pt[0] + 150, tile_pt[1] + 112, "Pull plan adjusts", CORAL, (tile_pt[0] + 26, tile_pt[1] + 8))
    co += callout(3, sched_pt[0] + 190, sched_pt[1] - 86, "Schedule stays current", BLUE, (sched_pt[0] + 6, sched_pt[1] - 4))
    iso.add(40, co)
    return iso.render(820, 700, "iso-hero", pad=8, uid=uid)


# ================================================================= 1 gather
def scene_gather():
    uid = "s1"
    iso = Iso(ox=280, oy=120, U=28)
    # the shared workspace plate everything docks into
    s, mb = iso.slab(0, 0, 0, 8.4, 6.3, t=.32, top=NAVY_D, side="#141927", r=.55, edge="#3a4462", drop=.8)
    iso.add(0, s)
    iso.add(.5, iso.text_xy(.5, 5.95, .33, "PROJECT WORKSPACE", size=9, fill="#8ea5fc"))
    pieces = [
        ("drawing", .45, .45, 3.4, 2.4, (-3.0, -2.2, 3.2)),
        ("schedule", 4.2, .45, 3.7, 2.4, (2.8, -3.0, 4.2)),
        ("tasks", .45, 3.05, 3.4, 2.0, (-3.4, 2.4, 2.6)),
        ("photos", 4.2, 3.05, 3.7, 2.0, (3.0, 2.2, 3.4)),
    ]
    for i, (kind, x, y, w, d, (ox, oy, oz)) in enumerate(pieces):
        dx, dy = iso.vec(ox, oy, oz)
        with iso.group(1 + i * .1, cls="dock", style=f"--i:{i};--fx:{f(dx)}px;--fy:{f(dy)}px"):
            s, m = iso.slab(x, y, .32, w, d, t=.2, top=WHITE, side=SIDE, r=.32, drop=.25)
            iso.add(0, s)
            if kind == "drawing":
                c = ""
                c += iso.rr_on(m, .25, .25, w - .5, d - .5, .1, "#2c4aa6")
                for j in range(4):
                    c += iso.rr_on(m, .5, .55 + j * .38, (w - 1.2) * (1 - .18 * (j % 2)), .05, .02, "#a9c0ff")
                c += iso.rr_on(m, w - 1.2, d - 1.0, .7, .5, .05, "#a9c0ff", ' opacity=".55"')
            elif kind == "schedule":
                c = ""
                for j, (u, ww, col) in enumerate([(.3, 1.4, BLUE), (1.2, 1.2, CORAL), (1.9, 1.3, BLUE), (.7, 1.0, CORAL)]):
                    c += iso.rr_on(m, u, .3 + j * .5, ww, .22, .11, col)
            elif kind == "tasks":
                c = ""
                for j in range(3):
                    c += iso.rr_on(m, .3, .3 + j * .5, .3, .3, .08, TEAL if j < 2 else "#d3daea")
                    c += iso.rr_on(m, .8, .36 + j * .5, 1.8 - j * .3, .16, .08, NAVY if j < 2 else "#c0c8da")
            else:
                c = iso.rr_on(m, .25, .25, 1.6, d - .5, .1, "#9fb2e8") + iso.rr_on(m, 2.0, .25, 1.45, d - .5, .1, PINK)
                c += iso.rr_on(m, .5, .5, .5, .4, .2, "#fff", ' opacity=".6"')
            iso.add(1, c)
    av = ""
    for i, (x, y, hat, skin, ring) in enumerate([(.2, 2.6, "yellow", 1, CORAL), (8.2, 1.6, "white", 2, BLUE), (8.3, 4.6, "orange", 4, TEAL)]):
        px, py = iso.P(x, y, 1.2)
        av += iso.avatar(px, py - 20, hat=hat, skin=skin, ring=ring, r=12, cls="av", style=f"--i:{i}")
    iso.add(20, av)
    return iso.render(560, 360, "iso-gather", pad=22, uid=uid, under=under_hex(BLUE, "tr", .55))


# ================================================================== 2 shape
def scene_shape():
    uid = "s2"
    iso = Iso(ox=280, oy=110, U=28)
    W, D = 9.0, 6.0
    s, m = iso.slab(0, 0, 0, W, D, t=.3, top=WHITE, side=SIDE, r=.55, drop=1.0)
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
    nc = [BLUE, CORAL, TEAL]
    t = ""
    for i, (c, r) in enumerate(notes):
        t += tile(iso, m, gx + c * cw + .2, gy + r * rh + .25, cw - .4, rh - .5, nc[r], cls="note", extra=f' style="--i:{i}"')
    iso.add(2, t)
    mp = m(gx + weeks * cw - .05, gy - .35)
    iso.add(3, f'<g class="milestone"><g transform="translate({f(mp[0])} {f(mp[1])})"><path d="M0 -10L10 0L0 10L-10 0Z" fill="{YELLOW}"/><path d="M0 -4L4 0L0 4L-4 0Z" fill="{NAVY}"/></g></g>')
    iso.add(3.5, iso.text_xy(.5, D - .4, .31, "PRODUCTION PLAN · TEMPLATE", size=8.5, fill=NAVY))
    av = ""
    p1 = m(gx + 3 * cw + .5, gy + 1 * rh + .2)
    av += iso.avatar(p1[0] + 4, p1[1] - 38, hat="yellow", skin=3, ring=CORAL, r=12, cls="av", style="--i:0", cursor=True)
    p2 = m(gx + 1 * cw, gy + 2 * rh + 1.2)
    av += iso.avatar(p2[0] - 10, p2[1] - 30, hat="white", skin=0, ring=BLUE, r=12, cls="av", style="--i:1", cursor=True)
    iso.add(20, av)
    return iso.render(560, 360, "iso-shape", pad=22, uid=uid, under=under_hex(CORAL, "bl", .58, second=(LAV, "tr")))


# ================================================================ 3 handoff
def scene_handoff():
    uid = "s3"
    iso = Iso(ox=280, oy=140, U=28)
    # trade A (electrical) lower-left, trade B (drywall) higher-right
    s, ma = iso.slab(0, 3.6, 0, 5.0, 3.8, t=.3, top=WHITE, side=SIDE, r=.5, drop=.9)
    iso.add(0, s)
    s2, mb = iso.slab(4.2, -1.4, 2.4, 5.0, 3.8, t=.3, top=WHITE, side=SIDE, r=.5, drop=1.6)
    iso.add(5, s2)
    for (m, x0, y0, z, col, label, n) in [(ma, 0, 3.6, .31, CORAL, "ELECTRICAL", 0), (mb, 4.2, -1.4, 2.71, TEAL, "DRYWALL", 1)]:
        c = iso.rr_on(m, .35, .35, 4.3, .4, .2, col)
        for r in range(3):
            c += iso.rr_on(m, .35, 1.0 + r * .82, 4.3, .62, .14, "#eef2f9")
            c += iso.rr_on(m, .55, 1.2 + r * .82, .22, .22, .06, col if r < 2 - n else "#cdd4e3")
            c += iso.rr_on(m, 1.0, 1.25 + r * .82, 2.0 - r * .3, .12, .06, NAVY if r < 2 - n else "#b9c1d3")
        iso.add(1 if n == 0 else 6, c)
        iso.add(1.5 if n == 0 else 6.5, iso.text_xy(x0 + .45, y0 + 3.45, z, label, size=8.5, fill=NAVY))
    # the task tile that moves between trades
    sx, sy, sz = 3.6, 6.0, .31
    a = iso.Pq(sx + .4, sy + .3, sz)
    b = iso.Pq(4.2 + 3.6 + .4, -1.4 + 3.0 + .3, 2.71)
    with iso.group(20, cls="handoff-tile", style=f"--hx:{f(b[0] - a[0])}px;--hy:{f(b[1] - a[1])}px"):
        iso.box(sx, sy, sz, .9, .7, .22, YELLOW, depth=0, top="#ffe14d", l=YELLOW, r="#c9a400")
        cx, cy = iso.Pq(sx + .45, sy + .35, sz + .22)
        iso.add(1, f'<g class="tile-check"><circle cx="{f(cx)}" cy="{f(cy)}" r="6" fill="{NAVY}"/>'
                   f'<path class="check" d="M{f(cx - 3)} {f(cy)}l2 2 4-4.2" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    mid = ((a[0] + b[0]) / 2 + 30, min(a[1], b[1]) - 60)
    iso.add(19, f'<path class="handoff-path" d="M{f(a[0])} {f(a[1])}Q{f(mid[0])} {f(mid[1])} {f(b[0])} {f(b[1])}" stroke="{NAVY}" stroke-opacity=".5" stroke-width="1.4" stroke-dasharray="3 5" fill="none"/>')
    iso._t(mid[0], mid[1])
    # people on each side
    pa = iso.P(.8, 4.4, .31)
    pb = iso.P(8.4, -.6, 2.71)
    av = iso.avatar(pa[0] - 4, pa[1] - 30, hat="yellow", skin=2, ring=CORAL, r=13, cls="av av-a", style="--i:0")
    av += iso.avatar(pb[0] + 10, pb[1] - 30, hat="white", skin=0, ring=TEAL, r=13, cls="av av-b", style="--i:1")
    rb = (pb[0] + 10, pb[1] - 66)
    av += (f'<g class="ready-badge"><g transform="translate({f(rb[0])} {f(rb[1])})"><rect x="-26" y="-10" width="52" height="20" rx="10" fill="{YELLOW}"/>'
           f'<text y="3.6" text-anchor="middle" font-size="9" font-weight="700" letter-spacing=".12em" fill="{NAVY}">READY</text></g></g>')
    iso._t(rb[0] - 30, rb[1] - 12)
    iso.add(30, av)
    return iso.render(560, 360, "iso-handoff", pad=22, uid=uid, under=under_hex(TEAL, "bl", .52, second=(BLUE, "tr")))


# ================================================================ 4 signals
def scene_signals():
    uid = "s4"
    iso = Iso(ox=280, oy=130, U=28)
    W, D = 8.6, 5.8
    s, m = iso.slab(0, 0, 0, W, D, t=.34, top=NAVY_D, side="#141927", r=.55, edge="#3a4462", drop=.8)
    iso.add(0, s)
    iso.add(.5, iso.text_xy(.5, D - .45, .35, "SMART REPORTS", size=9, fill="#8ea5fc"))
    # 3D progress columns
    data = [(1.6, TEAL), (2.4, TEAL), (2.0, BLUE), (2.9, BLUE), (1.2, CORAL), (2.2, BLUE)]
    for i, (h, c) in enumerate(data):
        x = .7 + i * .85
        with iso.group(1 + i * .01, cls="col3d", style=f"--i:{i}"):
            iso.box(x, 1.1, .34, .55, .55, h, c, depth=0, top=light(c, .25), l=c, r=dark(c, .28))
    # floor plate for the trend line
    s2, m2 = iso.slab(5.8, .6, .34, 2.4, 2.6, t=.18, top=WHITE, side=SIDE, r=.3, shadow=False)
    iso.add(3, s2)
    pts = [m2(.3 + j * .36, 2.1 - v) for j, v in enumerate([.2, .5, .4, .9, 1.1, 1.5])]
    iso.add(3.5, f'<path class="trend" d="M{"L".join(f"{f(a)} {f(b)}" for a, b in pts)}" stroke="{BLUE}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<circle class="trend-dot" cx="{f(pts[-1][0])}" cy="{f(pts[-1][1])}" r="3.5" fill="{BLUE}"/>')
    # gauge plate
    s3, m3 = iso.slab(5.8, 3.6, .34, 2.4, 1.8, t=.18, top=WHITE, side=SIDE, r=.3, shadow=False)
    iso.add(4, s3)
    gc = m3(1.2, .9)
    circ = 2 * math.pi * 14
    iso.add(4.5, f'<g transform="matrix({COS:.4f} {SIN} {-COS:.4f} {SIN} {f(gc[0])} {f(gc[1])})">'
                 f'<circle r="14" fill="none" stroke="#e3e8f3" stroke-width="5"/>'
                 f'<circle class="dash-ring" r="14" fill="none" stroke="{TEAL}" stroke-width="5" stroke-linecap="round" stroke-dasharray="{f(circ)}" '
                 f'stroke-dashoffset="{f(circ * .32)}" style="--c:{f(circ)};--o:{f(circ * .32)}" transform="rotate(-90)"/></g>')
    # risk + milestone markers floating above
    rx, ry = iso.P(.7 + 4 * .85 + .27, 1.37, .34 + 1.2)
    iso.add(10, f'<g class="risk-ping"><g transform="translate({f(rx)} {f(ry - 22)})"><circle r="11" fill="{CORAL}" class="ping-ring"/><circle r="10" fill="{CORAL}"/>'
                f'<rect x="-1.3" y="-6" width="2.6" height="7" rx="1.2" fill="#fff"/><circle cy="4" r="1.4" fill="#fff"/></g></g>')
    fx, fy = iso.P(.7 + 3 * .85 + .27, 1.37, .34 + 2.9)
    iso.add(11, f'<g class="milestone-flag"><g transform="translate({f(fx)} {f(fy)})"><rect x="-1" y="-26" width="2" height="26" fill="#e9edf5"/>'
                f'<path d="M1 -26H16L12 -21L16 -16H1Z" fill="{YELLOW}"/></g></g>')
    iso._t(fx, fy - 30); iso._t(rx, ry - 36)
    pa = iso.P(8.4, 2.8, .9)
    iso.add(20, iso.avatar(pa[0], pa[1] - 10, hat="white", skin=1, ring=BLUE, r=13, cls="av", style="--i:0"))
    return iso.render(560, 360, "iso-signals", pad=22, uid=uid, under=under_hex(BLUE, "br", .6, second=(NAVY, "tr")))


# ================================================================== 5 adapt
def scene_adapt():
    uid = "s5"
    iso = Iso(ox=280, oy=120, U=28)
    W, D = 9.0, 5.8
    s, m = iso.slab(0, 0, 0, W, D, t=.3, top=WHITE, side=SIDE, r=.55, drop=1.0)
    iso.add(0, s)
    for i in range(6):
        iso.add(.2, iso.rr_on(m, .6 + i * 1.35, .35, 1.0, .22, .11, NAVY))
    for r in range(5):
        iso.add(.3, iso.rr_on(m, .4, 1.0 + r * .85, W - .8, .03, .01, "#e3e8f3"))
    rows = [(.6, 2.0, BLUE, "keep"), (2.0, 2.2, CORAL, "slip"), (3.6, 1.8, BLUE, "follow"), (5.0, 2.2, BLUE, "follow"), (1.2, 2.6, TEAL, "keep")]
    shift = 1.3
    dx, dy = iso.vec(shift, 0)
    for r, (u, w, c, role) in enumerate(rows):
        v = 1.25 + r * .85
        extra = f' style="--sx:{f(dx)}px;--sy:{f(dy)}px;--i:{r}"'
        iso.add(1 + r * .01, bar(iso, m, u, v, w, .3, c, cls=f"abar abar-{role}", extra=extra))
    # dependency connectors that move with the chain
    dep = ""
    for (u1, w1, _, _), (u2, _, _, _), r in [(rows[1], rows[2], 1), (rows[2], rows[3], 2)]:
        a = m(u1 + w1, 1.25 + r * .85 + .15)
        b = m(u1 + w1 + .2, 1.25 + (r + 1) * .85 + .15)
        dep += f'<path d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}" stroke="{NAVY}" stroke-width="1.2" fill="none"/>'
    iso.add(1.5, f'<g class="adep" style="--sx:{f(dx)}px;--sy:{f(dy)}px">{dep}</g>')
    iso.add(2, iso.text_xy(.5, D - .4, .31, "LOOKAHEAD · WEEKS 12–17", size=8.5, fill=NAVY))
    # weather / delay signal
    cx, cy = iso.P(3.4, 1.6, 2.6)
    cloud = (f'<g class="cloud"><g transform="translate({f(cx)} {f(cy)})"><circle r="22" fill="{NAVY}"/>'
             f'<path d="M-11 4Q-13 -4 -5 -4Q-2 -11 5 -8Q12 -9 12 -1Q15 4 9 5H-7Q-12 5 -11 4Z" fill="#cfd8f5"/>'
             + "".join(f'<line class="drop" style="--i:{i}" x1="{-6 + i * 5}" y1="9" x2="{-8 + i * 5}" y2="14" stroke="#8ea5fc" stroke-width="1.6" stroke-linecap="round"/>' for i in range(4))
             + "</g></g>")
    iso._t(cx - 24, cy - 24)
    iso.add(10, cloud)
    av = ""
    for i, (x, y, z, hat, skin, ring) in enumerate([(8.6, 1.0, .5, "yellow", 0, CORAL), (8.4, 4.8, .5, "white", 2, TEAL), (.4, 4.2, .5, "orange", 4, BLUE)]):
        px, py = iso.P(x, y, z)
        av += iso.avatar(px, py - 22, hat=hat, skin=skin, ring=ring, r=12, cls="av", style=f"--i:{i}")
    bx, by = iso.P(8.6, 1.0, .5)
    av += (f'<g class="talk"><g transform="translate({f(bx + 16)} {f(by - 58)})"><rect x="0" y="-9" width="34" height="18" rx="9" fill="#fff"/>'
           f'<circle cx="10" r="2" fill="{NAVY}"/><circle cx="17" r="2" fill="{NAVY}"/><circle cx="24" r="2" fill="{NAVY}"/></g></g>')
    iso._t(bx + 52, by - 70)
    ux, uy = iso.P(W - .6, D - .5, .4)
    av += (f'<g class="updated-badge"><g transform="translate({f(ux - 30)} {f(uy + 4)})"><rect x="-46" y="-10" width="92" height="20" rx="10" fill="{TEAL}"/>'
           f'<text y="3.6" text-anchor="middle" font-size="8.5" font-weight="700" letter-spacing=".12em" fill="{NAVY}">PLAN UPDATED</text></g></g>')
    iso._t(ux - 80, uy + 16)
    iso.add(20, av)
    return iso.render(560, 360, "iso-adapt", pad=22, uid=uid, under=under_hex(CORAL, "tr", .55, second=(BLUE, "bl")))
