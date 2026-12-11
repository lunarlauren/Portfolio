"""Hoylu concept illustrations, v4: line-art isometric, after Hoylu's own
product graphics. A navy platform with a fine blue grid; objects drawn as
navy solids with thin blue outlines; white or dark screens with blue/coral
content; a solid coral hexagonal hub; dotted links with coral nodes; cursors
working on the screens. No people, no text on objects. Each function returns
an inline <svg>; class names are animated in public/hoylu/styles.css."""
import math
from iso import Iso, f, COS, SIN

BG = "#252d43"
LINE = "#5b76e6"
LINE_SOFT = "#3f55a8"
T_FILL = "#2b3452"     # top faces
L_FILL = "#242c45"     # +y faces
R_FILL = "#1f263b"     # +x faces
WHITE = "#ffffff"
BLUE = "#6082fa"
CORAL = "#f9667f"
CORAL_L = "#ff8a9e"
CORAL_D = "#d94b64"
NAVY = "#252d43"
TEAL = "#12d4c9"
YELLOW = "#ffd000"
SW = 1.15


# ------------------------------------------------------------------ primitives
def poly(iso, pts, fill, stroke=LINE, sw=SW, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    return f'<polygon points="{iso.pts(pts)}" fill="{fill}"{st}{extra}/>'


def lbox(iso, x, y, z, w, d, h, depth=None, top=T_FILL, l=L_FILL, r=R_FILL, stroke=LINE, sw=SW, cls="", style=""):
    """Outlined isometric box: the whole look is built from these."""
    P = iso.P
    t = [P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h), P(x, y + d, z + h)]
    lf = [P(x, y + d, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x, y + d, z + h)]
    rf = [P(x + w, y, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x + w, y, z + h)]
    g = poly(iso, lf, l, stroke, sw) + poly(iso, rf, r, stroke, sw) + poly(iso, t, top, stroke, sw)
    attrs = (f' class="{cls}"' if cls else "") + (f' style="{style}"' if style else "")
    iso.add(depth if depth is not None else x + y + (w + d) / 2 + z * .02, f"<g{attrs}>{g}</g>")


def on_front(iso, x, y, z):
    """Mapper for a face looking toward +y."""
    return lambda u, v: iso.P(x + u, y, z + v)


def on_side(iso, x, y, z):
    """Mapper for a face looking toward +x."""
    return lambda u, v: iso.P(x, y + u, z + v)


def rq(iso, m, u, v, w, h, fill, extra=""):
    return f'<polygon points="{iso.pts([m(u, v), m(u + w, v), m(u + w, v + h), m(u, v + h)])}" fill="{fill}"{extra}/>'


def platform(iso, x, y, w, d, h=.5, grid=1.0, depth=-500):
    lbox(iso, x, y, -h, w, d, h, depth=depth, top=BG, l="#222a3f", r="#1d2437")
    P = iso.P
    path = ""
    i = grid
    while i < w - 1e-6:
        a, b = P(x + i, y, 0), P(x + i, y + d, 0)
        path += f"M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}"
        i += grid
    j = grid
    while j < d - 1e-6:
        a, b = P(x, y + j, 0), P(x + w, y + j, 0)
        path += f"M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}"
        j += grid
    iso.add(depth + 1, f'<path d="{path}" stroke="{LINE_SOFT}" stroke-width=".7" opacity=".55" fill="none"/>')


def hub(iso, cx, cy, z=0, R=1.05, H=1.6, depth=None, cls="hub"):
    """Solid coral hexagonal prism with a simple white 'linked' glyph."""
    P = iso.P
    angs = [math.radians(30 + 60 * k) for k in range(6)]
    bot = [(cx + R * math.cos(a), cy + R * math.sin(a)) for a in angs]
    faces = []
    for k in range(6):
        a1 = angs[k]
        a2 = a1 + math.radians(60)
        nx, ny = math.cos((a1 + a2) / 2), math.sin((a1 + a2) / 2)
        if nx + ny <= 0.05:
            continue
        (x1, y1), (x2, y2) = bot[k], bot[(k + 1) % 6]
        shade = CORAL_D if nx > ny + .3 else (CORAL if abs(nx - ny) <= .3 else "#f25471")
        faces.append(poly(iso, [P(x1, y1, z), P(x2, y2, z), P(x2, y2, z + H), P(x1, y1, z + H)], shade, None))
    top = [P(x1, y1, z + H) for (x1, y1) in bot]
    g = "".join(faces) + poly(iso, top, CORAL_L, None)
    # neutral glyph on the top face: three linked nodes (not Hoylu's logo)
    n1, n2, n3 = P(cx - R * .35, cy - R * .15, z + H), P(cx + R * .3, cy - R * .3, z + H), P(cx + R * .05, cy + R * .4, z + H)
    g += (f'<path d="M{f(n1[0])} {f(n1[1])}L{f(n2[0])} {f(n2[1])}L{f(n3[0])} {f(n3[1])}Z" stroke="#fff" stroke-width="1.6" fill="none" opacity=".9"/>'
          + "".join(f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="3.4" fill="#fff"/>' for p in (n1, n2, n3)))
    iso.add(depth if depth is not None else cx + cy + 3, f'<g class="{cls}">{g}</g>')


def node(iso, x, y, z=0):
    px, py = iso.P(x, y, z)
    return f'<circle class="node" cx="{f(px)}" cy="{f(py)}" r="4" fill="{CORAL}"/>'


def link(iso, a, b, z=0, cls="flow", i=0, pulse=True):
    """Dotted link on the platform with coral nodes and a travelling pulse."""
    A, B = iso.P(a[0], a[1], z), iso.P(b[0], b[1], z)
    s = (f'<g class="{cls}" style="--i:{i}"><line x1="{f(A[0])}" y1="{f(A[1])}" x2="{f(B[0])}" y2="{f(B[1])}" stroke="{LINE}" stroke-width="1.3" stroke-dasharray="2 5" stroke-linecap="round"/>'
         + node(iso, *a, z) + node(iso, *b, z))
    if pulse:
        s += f'<circle class="pulse" cx="{f(A[0])}" cy="{f(A[1])}" r="3.4" fill="{CORAL}" style="--dx:{f(B[0] - A[0])}px;--dy:{f(B[1] - A[1])}px"/>'
    return s + "</g>"


def cursor(pt, cls="cursor", style=""):
    x, y = pt
    return (f'<g class="{cls}" style="{style}"><path transform="translate({f(x)} {f(y)})" d="M0 0V17L4.6 12.8L7.8 20L10.6 18.8L7.4 11.8H13Z" '
            f'fill="#fff" stroke="{NAVY}" stroke-width="1.2" stroke-linejoin="round"/></g>')


def monitor(iso, x, y, w=3.0, h=2.0, z=0, depth=None, facing="front", content=None, cls="item", style="", dark_screen=False):
    """Monitor on a stand. facing='front' screen looks to +y, 'side' to +x."""
    dp = depth if depth is not None else x + y + 1
    with iso.group(dp, cls=cls, style=style):
        zb = z + .9
        if facing == "front":
            lbox(iso, x + w / 2 - .5, y - .3, z, 1.0, .7, .06, depth=0)
            lbox(iso, x + w / 2 - .08, y - .06, z + .06, .16, .12, zb - z, depth=.1)
            lbox(iso, x, y, zb, w, .14, h, depth=.2)
            m = on_front(iso, x, y + .14, zb)
        else:
            lbox(iso, x - .3, y + w / 2 - .5, z, .7, 1.0, .06, depth=0)
            lbox(iso, x - .06, y + w / 2 - .08, z + .06, .12, .16, zb - z, depth=.1)
            lbox(iso, x, y, zb, .14, w, h, depth=.2)
            m = on_side(iso, x + .14, y, zb)
        iso.add(.3, rq(iso, m, .14, .14, w - .28, h - .28, "#1b2133" if dark_screen else WHITE) + (content(m, w, h) if content else ""))
    return m


def tablet(iso, x, y, w=1.6, h=2.4, z=0, depth=None, content=None, cls="item", style=""):
    """Upright tablet on a small stand, screen looking to +x."""
    dp = depth if depth is not None else x + y + 1
    with iso.group(dp, cls=cls, style=style):
        lbox(iso, x - .2, y - .1, z, .6, w + .2, .08, depth=0)
        lbox(iso, x, y, z + .08, .14, w, h, depth=.1)
        m = on_side(iso, x + .14, y, z + .08)
        iso.add(.2, rq(iso, m, .12, .12, w - .24, h - .24, WHITE) + (content(m, w, h) if content else ""))
    return m


def board(iso, x, y, w=3.2, d=2.4, z=.9, depth=None, content=None, cls="item", style="", dark=False):
    """A board lying on a low stand (top-facing surface)."""
    dp = depth if depth is not None else x + y + 1
    with iso.group(dp, cls=cls, style=style):
        lbox(iso, x + w / 2 - .1, y + d / 2 - .1, 0, .2, .2, z, depth=0)
        lbox(iso, x, y, z, w, d, .12, depth=.1)
        m = lambda u, v: iso.P(x + u, y + v, z + .12)
        iso.add(.2, rq(iso, m, .14, .14, w - .28, d - .28, "#1b2133" if dark else WHITE) + (content(m, w, d) if content else ""))
    return m


def tower(iso, x, y, z=0, w=1.4, d=1.4, floors=5, fh=.55, depth=None, cls="item", style="", chevrons=True):
    """Outlined tower with blue/white windows: the building going up."""
    dp = depth if depth is not None else x + y + 2
    with iso.group(dp, cls=cls, style=style):
        for i in range(floors):
            zz = z + i * fh
            with iso.group(i, cls="tfloor", style=f"--i:{i}"):
                lbox(iso, x, y, zz, w, d, fh, depth=0)
                mf = on_front(iso, x, y + d, zz)
                ms = on_side(iso, x + w, y, zz)
                n = max(2, int(w / .45))
                step = (w - .2) / n
                wins = ""
                for k in range(n):
                    lit = (i + k) % 3 == 0
                    wins += rq(iso, mf, .16 + k * step, .14, step * .6, fh - .3, WHITE if lit else BLUE, f' class="win" style="--i:{i * 3 + k}"')
                    wins += rq(iso, ms, .16 + k * step, .14, step * .6, fh - .3, BLUE if lit else WHITE, f' class="win" style="--i:{i * 3 + k + 1}"')
                iso.add(.5, wins)
        lbox(iso, x - .05, y - .05, z + floors * fh, w + .1, d + .1, .08, depth=floors + 1)
        if chevrons:
            c = iso.P(x + w / 2, y + d / 2, z + floors * fh + .4)
            ch = "".join(f'<path class="chev" style="--i:{k}" d="M{f(c[0] - 9)} {f(c[1] - k * 9)}l9 -7 9 7" stroke="{BLUE}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for k in range(3))
            iso.add(floors + 2, ch)
            iso._t(c[0], c[1] - 34)


def crane(iso, x, y, z=0, H=4.2, jib=3.4, depth=None, cls="item crane", style=""):
    with iso.group(depth if depth is not None else x + y + 6, cls=cls, style=style):
        lbox(iso, x - .3, y - .3, z, .8, .8, .12, depth=0)
        lbox(iso, x, y, z + .12, .22, .22, H, depth=.1)
        lat = ""
        for i in range(int(H / .45)):
            a, b = iso.P(x, y + .22, z + .12 + i * .45), iso.P(x + .22, y + .22, z + .12 + (i + 1) * .45)
            lat += f"M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}"
        iso.add(.2, f'<path d="{lat}" stroke="{LINE}" stroke-width=".8" fill="none"/>')
        lbox(iso, x - 1.0, y + .02, z + H + .12, jib + 1.0, .18, .16, depth=.3)
        lbox(iso, x - 1.0, y - .04, z + H + .28, .4, .3, .26, depth=.35, top=CORAL_L, l=CORAL, r=CORAL_D, stroke=None)
        a = iso.P(x + jib - .5, y + .11, z + H + .12)
        b = iso.P(x + jib - .5, y + .11, z + H - 1.4)
        iso.add(.5, f'<g class="hook"><line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{LINE}" stroke-width="1"/>'
                    f'<rect x="{f(b[0] - 9)}" y="{f(b[1])}" width="18" height="5" rx="1" fill="{CORAL}"/></g>')


def truck(iso, x, y, z=0, depth=None, cls="item truck", style="", k=.6):
    def B(a, b, c, w, d, h, dp, **kw):
        lbox(iso, x + a * k, y + b * k, z + c * k, w * k, d * k, h * k, depth=dp, **kw)
    with iso.group(depth if depth is not None else x + y + 3, cls=cls, style=style):
        B(0, 0, .35, 3.2, 1.3, .2, 0)
        for i in range(2):
            B(.2, .2, .55 + i * .22, 2.6, .9, .2, .5 + i * .01, top=WHITE if i else T_FILL)
        B(3.2, 0, .35, 1.25, 1.3, 1.15, 1)
        mf = on_side(iso, x + 4.45 * k, y, z + .35 * k)
        iso.add(1.2, rq(iso, mf, .15 * k, .5 * k, 1.0 * k, .45 * k, BLUE))
        for wx in (.6, 2.4, 3.8):
            c = iso.P(x + wx * k, y + 1.31 * k, z + .36 * k)
            iso.add(2, f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(7 * k / .6)}" ry="{f(8 * k / .6)}" fill="{R_FILL}" stroke="{LINE}" stroke-width="{SW}"/>')


def studs(iso, x, y, z=0, n=5, h=1.4, depth=None):
    with iso.group(depth if depth is not None else x + y + 1):
        lbox(iso, x, y, z, n * .45, .16, .08, depth=0)
        for i in range(n):
            lbox(iso, x + i * .45, y, z + .08, .1, .16, h, depth=.1 + i * .01)
        lbox(iso, x, y, z + h + .08, n * .45, .16, .08, depth=1)


def sheets(iso, x, y, z=0, n=4, depth=None):
    with iso.group(depth if depth is not None else x + y + 1):
        for i in range(n):
            lbox(iso, x, y, z + i * .1, 1.8, .9, .09, depth=i * .01, top=WHITE if i == n - 1 else T_FILL)


def spool(iso, x, y, z=0, depth=None):
    c = iso.P(x, y, z)
    iso.add(depth if depth is not None else x + y + z,
            f'<g transform="translate({f(c[0])} {f(c[1])})"><ellipse rx="16" ry="9" fill="{R_FILL}" stroke="{LINE}" stroke-width="{SW}"/>'
            f'<rect x="-8" y="-17" width="16" height="17" fill="{CORAL}"/><ellipse cy="-17" rx="16" ry="9" fill="{T_FILL}" stroke="{LINE}" stroke-width="{SW}"/>'
            f'<ellipse cy="-17" rx="4" ry="2.3" fill="{LINE}"/></g>')


def cone(iso, x, y, z=0):
    c = iso.P(x, y, z)
    iso.add(x + y + z, f'<g transform="translate({f(c[0])} {f(c[1])})"><path d="M-6 0L0 -15L6 0Z" fill="{CORAL}"/><path d="M-3.4 -6H3.4L2.3 -9H-2.3Z" fill="#fff"/></g>')


def callout(iso, n, x, y, text, color, anchor):
    w = len(text) * 8.4 + 58
    ax, ay = anchor
    self_x = x - w / 2 if x > ax else x + w / 2
    iso._t(x - w / 2 - 4, y - 22); iso._t(x + w / 2 + 4, y + 22)
    return (f'<g class="callout c{n}"><path d="M{f(ax)} {f(ay)}L{f(self_x)} {f(y)}" stroke="{color}" stroke-width="1.4" stroke-dasharray="2 3"/>'
            f'<circle cx="{f(ax)}" cy="{f(ay)}" r="3.5" fill="{color}"/>'
            f'<g transform="translate({f(x)} {f(y)})"><rect x="{f(-w / 2)}" y="-19" width="{f(w)}" height="38" rx="19" fill="#1d2335" stroke="{color}" stroke-width="1.6"/>'
            f'<circle cx="{f(-w / 2 + 19)}" r="13" fill="{color}"/>'
            f'<text x="{f(-w / 2 + 19)}" y="5" text-anchor="middle" font-size="14" font-weight="700" fill="{NAVY}">{n}</text>'
            f'<text x="{f(-w / 2 + 40)}" y="5" font-size="14.5" font-weight="600" fill="#fff">{text}</text></g></g>')


# --- screen contents -------------------------------------------------------
def chart(iso, m, w, h, cls="cbar"):
    s = ""
    vals = [.35, .55, .45, .7, .62, .85]
    bw = (w - .9) / len(vals)
    for i, v in enumerate(vals):
        col = BLUE if i in (3, 5) else NAVY
        s += f'<g class="{cls}" style="--i:{i}">' + rq(iso, m, .45 + i * bw + bw * .2, .3, bw * .55, (h - .9) * v, col) + "</g>"
    pts = [m(.45 + i * bw + bw * .47, .3 + (h - .9) * v + .12) for i, v in enumerate(vals)]
    s += f'<path class="trend" d="M{"L".join(f"{f(a)} {f(b)}" for a, b in pts)}" stroke="{NAVY}" stroke-width="1.2" fill="none"/>'
    s += "".join(f'<circle cx="{f(a)}" cy="{f(b)}" r="2" fill="{NAVY if i < 5 else CORAL}"/>' for i, (a, b) in enumerate(pts))
    return s


def gantt(iso, m, w, h, cls="gbar", react=None):
    s = rq(iso, m, w * .55, .2, .03, h - .4, CORAL, ' opacity=".7"')
    rows = [(.3, 1.0), (.8, 1.1), (1.4, .9), (1.9, 1.0), (2.2, .7)]
    for i, (u, ww) in enumerate(rows):
        if u + ww > w - .2:
            ww = w - .2 - u
        v = h - .55 - i * ((h - .8) / len(rows))
        c = cls + (" gbar-react" if react == i else "")
        s += f'<g class="{c}" style="--i:{i}">' + rq(iso, m, u, v, ww, .16, CORAL if i == react else BLUE) + "</g>"
    return s


def checklist(iso, m, w, h, cls="tick"):
    s = ""
    for i in range(4):
        v = h - .6 - i * .48
        s += rq(iso, m, .3, v, .28, .28, WHITE, f' stroke="{NAVY}" stroke-width="1"')
        s += rq(iso, m, .7, v + .06, w - 1.1, .16, NAVY if i < 3 else "#c4cbe0")
        if i < 3:
            a = m(.34, v + .16); b = m(.42, v + .06); c = m(.56, v + .26)
            s += (f'<path class="{cls}" style="--i:{i}" d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}L{f(c[0])} {f(c[1])}" '
                  f'stroke="{CORAL}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return s


def tiles(iso, m, w, d, cls="ptile", new=None):
    s = ""
    for k in (1, 2):
        s += rq(iso, m, .14, d * k / 3, w - .28, .02, "#c9d1ea") + rq(iso, m, w * k / 3, .14, .02, d - .28, "#c9d1ea")
    spots = [(.35, .3, BLUE), (1.35, .95, CORAL), (2.25, .35, BLUE), (.55, 1.55, CORAL), (1.2, 1.6, NAVY)]
    for i, (u, v, c) in enumerate(spots):
        if u + .5 > w - .2 or v + .45 > d - .2:
            continue
        s += f'<g class="{cls}" style="--i:{i}">' + rq(iso, m, u, v, .5, .42, c) + "</g>"
    if new:
        u, v = new
        s += f'<g class="{cls} ptile-new" style="--i:9">' + rq(iso, m, u, v, .5, .42, YELLOW) + "</g>"
    return s


# ======================================================================= hero
def scene_hero():
    uid = "hero"
    iso = Iso(ox=410, oy=150, U=34)
    hc = (5.0, 5.0)
    hub(iso, *hc, R=1.0, H=1.7)
    m_board = board(iso, .6, 1.4, 3.0, 2.3, z=.95, cls="item", style="--i:0",
                    content=lambda m, w, d: tiles(iso, m, w, d, new=(2.2, 1.55)))
    monitor(iso, 3.6, .6, w=3.0, h=2.1, cls="item", style="--i:1", content=lambda m, w, h: chart(iso, m, w, h))
    tower(iso, 7.2, 1.4, floors=5, cls="item", style="--i:2")
    tablet(iso, 2.2, 6.0, w=1.6, h=2.3, cls="item", style="--i:3", content=lambda m, w, h: checklist(iso, m, w, h))
    m_g = monitor(iso, 8.5, 3.9, w=2.8, h=1.9, facing="side", cls="item", style="--i:4", dark_screen=True,
                  content=lambda m, w, h: gantt(iso, m, w, h, react=2))
    links = (link(iso, (2.6, 6.0), hc, cls="flow f-tab", i=0) + link(iso, hc, (2.6, 3.0), cls="flow f-board", i=1)
             + link(iso, hc, (5.1, 1.7), cls="flow f-chart", i=2) + link(iso, hc, (7.9, 3.2), cls="flow f-tower", i=3)
             + link(iso, hc, (8.2, 5.3), cls="flow f-gantt", i=4))
    iso.add(-100, f'<g class="flows">{links}</g>')
    # cursors working on the board and the schedule
    iso.add(150, cursor(m_board(2.5, 1.8), cls="cursor cur-board") + cursor(m_g(1.4 + .45, .9), cls="cursor cur-gantt"))
    tab_pt = iso.Pq(2.4, 7.0, 2.0)
    board_pt = m_board(2.45, 1.75)
    g_pt = iso.Pq(8.6, 5.6, 2.2)
    co = callout(iso, 1, tab_pt[0] - 60, tab_pt[1] + 160, "Field update", YELLOW, (tab_pt[0] + 4, tab_pt[1] + 30))
    co += callout(iso, 2, board_pt[0] - 40, board_pt[1] - 110, "Pull plan adjusts", CORAL, (board_pt[0], board_pt[1] - 4))
    co += callout(iso, 3, g_pt[0] + 60, g_pt[1] + 150, "Schedule stays current", BLUE, (g_pt[0] + 10, g_pt[1]))
    iso.add(200, co)
    return iso.render(820, 720, "iso-hero", pad=8, uid=uid)


# ================================================================= 1 gather
def scene_gather():
    """Drawings, photos, a schedule, a checklist and an RFI drop onto one board."""
    uid = "s1"
    iso = Iso(ox=410, oy=150, U=34)
    # the shared workspace: one large dark board lying on low legs
    with iso.group(0, cls="item", style="--i:0"):
        for (lx, ly) in ((1.4, 1.6), (8.2, 1.6), (1.4, 7.8), (8.2, 7.8)):
            lbox(iso, lx, ly, 0, .2, .2, .55, depth=lx + ly)
        lbox(iso, 1.0, 1.2, .55, 7.8, 7.0, .14, depth=20)
        mb = lambda u, v: iso.P(1.0 + u, 1.2 + v, .69)
        g = rq(iso, mb, .2, .2, 7.4, 6.6, "#1b2133")
        for k in range(1, 4):
            g += rq(iso, mb, .2 + k * 1.85, .3, .02, 6.4, "#2c3654")
        iso.add(21, g)
    z = .69
    def sheet(x, y, w, d, i, fy, fill, content):
        with iso.group(30 + i, cls="dock", style=f"--i:{i};--fx:0px;--fy:{fy}px"):
            lbox(iso, x, y, z, w, d, .06, depth=0, top=fill)
            m = lambda u, v: iso.P(x + u, y + v, z + .06)
            iso.add(1, content(m, w, d))
    blue_lines = lambda m, w, d: "".join(rq(iso, m, .3, .35 + k * .42, w - .6 - (k % 2) * .6, .05, "#c3d0ff") for k in range(int((d - .4) / .42)))
    photo = lambda m, w, d: rq(iso, m, .2, .2, w - .4, d - .4, "#9fb8f0") + rq(iso, m, .5, .5, w * .45, d * .45, "#e9edf5") + rq(iso, m, w * .55, .4, .1, d - .8, YELLOW)
    sched = lambda m, w, d: "".join(rq(iso, m, .3 + (k % 3) * .4, .35 + k * .38, 1.3, .16, [BLUE, CORAL][k % 2]) for k in range(int((d - .4) / .38)))
    checks = lambda m, w, d: "".join(rq(iso, m, .3, .35 + k * .45, .22, .22, TEAL if k < 2 else "#c4cbe0") + rq(iso, m, .65, .4 + k * .45, w - 1.0, .12, NAVY) for k in range(3))
    rfi = lambda m, w, d: rq(iso, m, .25, .25, w - .5, .25, NAVY) + rq(iso, m, .25, .7, w - .9, .12, "#fff") + rq(iso, m, .25, .95, w - 1.3, .12, "#fff")
    sheet(1.5, 1.6, 3.2, 2.4, 1, -150, "#2c4aa6", blue_lines)
    sheet(5.2, 1.6, 3.2, 2.0, 2, -190, WHITE, sched)
    sheet(1.5, 4.5, 2.0, 2.6, 3, -170, WHITE, photo)
    sheet(4.0, 4.1, 2.2, 1.9, 4, -210, WHITE, checks)
    sheet(6.6, 4.3, 1.8, 1.5, 5, -160, CORAL, rfi)
    # three people's cursors arranging the board
    iso.add(60, cursor(iso.P(3.2, 3.1, z + .1), cls="cursor cur-a") + cursor(iso.P(7.2, 5.0, z + .1), cls="cursor cur-b"))
    hub(iso, 8.6, 8.6, R=.7, H=1.1, cls="hub hub-pop")
    iso.add(-100, '<g class="flows">' + link(iso, (8.6, 8.6), (8.0, 7.4), i=0) + '</g>')
    return iso.render(820, 720, "iso-gather", pad=26, uid=uid)


# ================================================================== 2 shape
def scene_shape():
    uid = "s2"
    iso = Iso(ox=410, oy=150, U=34)
    with iso.group(5, cls="item", style="--i:0"):
        lbox(iso, 1.2, 2.2, 0, .2, .2, 1.2, depth=0)
        lbox(iso, 7.0, 2.2, 0, .2, .2, 1.2, depth=0)
        lbox(iso, .8, 2.2, 1.2, 6.8, .16, 3.4, depth=.1)
        m = on_front(iso, .8, 2.36, 1.2)
        s = rq(iso, m, .16, .16, 6.48, 3.08, "#1b2133")
        for c in range(6):
            s += rq(iso, m, .5 + c * 1.0, .3, .02, 2.6, "#34405f")
        for r in range(3):
            s += rq(iso, m, .3, .45 + r * .85, .25, .6, [BLUE, CORAL, TEAL][r])
        for c in range(5):
            s += rq(iso, m, .65 + c * 1.0, 2.85, .7, .14, "#c4cbe0", f' class="week" style="--i:{c}"')
        notes = [(0, 2), (1, 2), (1, 1), (2, 1), (2, 2), (3, 1), (2, 0), (3, 0), (4, 0), (4, 2)]
        for i, (c, r) in enumerate(notes):
            s += f'<g class="note" style="--i:{i}">' + rq(iso, m, .7 + c * 1.0, .5 + r * .85, .6, .5, [TEAL, CORAL, BLUE][r]) + "</g>"
        mp = m(5.95, 3.0)
        s += f'<g class="milestone"><path transform="translate({f(mp[0])} {f(mp[1])})" d="M0 -8L8 0L0 8L-8 0Z" fill="{YELLOW}"/></g>'
        s += cursor(m(3.25, 2.2), cls="cursor cur-note")
        iso.add(.2, s)
    with iso.group(20, cls="item", style="--i:1"):
        lbox(iso, 6.2, 6.0, 0, 2.6, 2.6, .12, depth=0)
        for i, c in enumerate([BLUE, CORAL, TEAL, WHITE]):
            with iso.group(1 + i, cls="model-floor", style=f"--i:{i}"):
                lbox(iso, 6.6, 6.4, .12 + i * .6, 1.8, 1.8, .6, depth=0)
                mf = on_front(iso, 6.6, 8.2, .12 + i * .6)
                ms = on_side(iso, 8.4, 6.4, .12 + i * .6)
                iso.add(.5, rq(iso, mf, .2, .14, 1.4, .3, c) + rq(iso, ms, .2, .14, 1.4, .3, c))
    crane(iso, 9.0, 5.4, H=3.6, jib=2.4, cls="item crane", style="--i:2")
    hub(iso, 3.0, 7.0, R=.8, H=1.3, cls="hub hub-pop")
    links = link(iso, (3.0, 7.0), (3.6, 2.6), i=0) + link(iso, (3.0, 7.0), (6.4, 7.2), i=1)
    iso.add(-100, f'<g class="flows">{links}</g>')
    return iso.render(820, 720, "iso-shape", pad=26, uid=uid)


# ================================================================ 3 handoff
def scene_handoff():
    uid = "s3"
    iso = Iso(ox=410, oy=150, U=34)
    with iso.group(8, cls="item", style="--i:0"):
        lbox(iso, .8, 5.0, 0, 1.0, .5, 1.6, depth=0)
        mp = on_front(iso, .8, 5.5, 0)
        iso.add(.1, rq(iso, mp, .2, .9, .6, .45, WHITE) + rq(iso, mp, .3, 1.05, .12, .15, CORAL) + rq(iso, mp, .5, 1.05, .12, .15, BLUE))
        lbox(iso, 1.8, 5.18, 1.3, 2.4, .14, .14, depth=.2)
        spool(iso, 2.6, 7.6, 0, depth=.5)
    tablet(iso, 3.6, 6.2, w=1.5, h=2.1, cls="item", style="--i:1", content=lambda m, w, h: checklist(iso, m, w, h))
    with iso.group(4, cls="item", style="--i:2"):
        studs(iso, 5.4, 1.2, 0, n=6, h=1.8, depth=0)
        sheets(iso, 6.0, 2.6, 0, n=5, depth=1)
    monitor(iso, 8.0, 3.2, w=2.6, h=1.8, facing="side", cls="item", style="--i:3", dark_screen=True, content=lambda m, w, h: gantt(iso, m, w, h))
    hub(iso, 5.0, 5.4, R=.85, H=1.4, cls="hub hub-pop")
    a = iso.Pq(3.0, 5.6, 0)
    b = iso.Pq(6.8, 2.2, 1.0)
    with iso.group(60, cls="handoff-tile", style=f"--hx:{f(b[0] - a[0])}px;--hy:{f(b[1] - a[1])}px"):
        lbox(iso, 2.6, 5.4, .02, .9, .6, .14, depth=0, top=YELLOW, l="#e0b600", r="#b38f00", stroke=None)
        c = iso.Pq(3.05, 5.7, .16)
        iso.add(1, f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="6" fill="{NAVY}"/><path class="check" d="M{f(c[0] - 3)} {f(c[1])}l2 2 4-4.2" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    mid = ((a[0] + b[0]) / 2 - 10, min(a[1], b[1]) - 70)
    iso.add(59, f'<path class="handoff-path" d="M{f(a[0])} {f(a[1])}Q{f(mid[0])} {f(mid[1])} {f(b[0])} {f(b[1])}" stroke="{YELLOW}" stroke-width="1.5" stroke-dasharray="3 5" fill="none"/>')
    rb = (b[0], b[1] - 34)
    iso.add(61, f'<g class="ready-badge"><g transform="translate({f(rb[0])} {f(rb[1])})"><rect x="-28" y="-11" width="56" height="22" rx="11" fill="{YELLOW}"/>'
                f'<text y="4" text-anchor="middle" font-size="9.5" font-weight="700" letter-spacing=".12em" fill="{NAVY}">READY</text></g></g>')
    links = link(iso, (5.0, 5.4), (2.2, 5.6), i=0) + link(iso, (5.0, 5.4), (6.6, 2.4), i=1) + link(iso, (5.0, 5.4), (4.3, 6.8), i=2) + link(iso, (5.0, 5.4), (8.4, 4.4), i=3)
    iso.add(-100, f'<g class="flows">{links}</g>')
    return iso.render(820, 720, "iso-handoff", pad=26, uid=uid)


# ================================================================ 4 signals
def scene_signals():
    uid = "s4"
    iso = Iso(ox=410, oy=150, U=34)
    tower(iso, 1.4, 1.4, floors=6, w=2.0, d=2.0, fh=.6, cls="item signal-tower", style="--i:0")
    tp = iso.P(3.4, 2.4, 3.0)
    iso.add(40, f'<g class="risk-ping"><g transform="translate({f(tp[0] + 22)} {f(tp[1])})"><circle r="11" fill="{CORAL}" class="ping-ring"/><circle r="10" fill="{CORAL}"/>'
                f'<rect x="-1.3" y="-6" width="2.6" height="7" rx="1.2" fill="#fff"/><circle cy="4" r="1.4" fill="#fff"/></g></g>')
    monitor(iso, 5.0, 1.0, w=3.6, h=2.4, cls="item", style="--i:1", content=lambda m, w, h: chart(iso, m, w, h))
    monitor(iso, 8.5, 3.8, w=2.6, h=1.8, facing="side", cls="item", style="--i:2", dark_screen=True,
            content=lambda m, w, h: "".join(f'<g class="dash-bar" style="--i:{k}">' + rq(iso, m, .3, h - .6 - k * .42, (w - .6) * v, .2, c) + "</g>"
                                           for k, (v, c) in enumerate([(.62, TEAL), (.8, BLUE), (.35, CORAL)])))
    hub(iso, 4.6, 6.0, R=.85, H=1.4, cls="hub hub-pop")
    links = link(iso, (4.6, 6.0), (3.0, 3.6), i=0) + link(iso, (4.6, 6.0), (6.6, 1.8), i=1) + link(iso, (4.6, 6.0), (8.2, 5.1), i=2)
    iso.add(-100, f'<g class="flows">{links}</g>')
    cone(iso, 1.0, 8.4); cone(iso, 1.8, 9.0)
    return iso.render(820, 720, "iso-signals", pad=26, uid=uid)


# ================================================================== 5 adapt
def scene_adapt():
    uid = "s5"
    iso = Iso(ox=410, oy=150, U=34)
    with iso.group(6, cls="item", style="--i:0"):
        lbox(iso, 4.6, 1.6, 0, .2, .2, 1.0, depth=0)
        lbox(iso, 1.2, 1.4, 1.0, 7.0, .16, 3.2, depth=.1)
        m = on_front(iso, 1.2, 1.56, 1.0)
        s = rq(iso, m, .16, .16, 6.68, 2.88, "#1b2133")
        for c in range(6):
            s += rq(iso, m, .5 + c * 1.05, 2.65, .8, .14, "#c4cbe0")
        s += rq(iso, m, 3.2, .3, .03, 2.2, CORAL, ' opacity=".7"')
        rows = [(.5, 1.6, BLUE, "keep"), (1.4, 1.8, CORAL, "slip"), (2.9, 1.5, BLUE, "follow"), (4.0, 1.9, BLUE, "follow"), (.9, 2.2, TEAL, "keep")]
        a = m(0, 0); b = m(1.1, 0)
        sx, sy = b[0] - a[0], b[1] - a[1]
        for r, (u, w, c, role) in enumerate(rows):
            v = 2.2 - r * .42
            s += f'<g class="abar abar-{role}" style="--sx:{f(sx)}px;--sy:{f(sy)}px;--i:{r}">' + rq(iso, m, u, v, w, .2, c) + "</g>"
        s += cursor(m(3.0, 1.62), cls="cursor cur-slip", style=f"--sx:{f(sx)}px;--sy:{f(sy)}px")
        iso.add(.2, s)
        up = m(6.0, 3.3)
    truck(iso, 1.6, 6.4, cls="item truck", style="--i:1")
    tp = iso.P(1.6 + 4.45 * .6, 6.4, 1.3)
    iso.add(30, f'<g class="delay-ping"><g transform="translate({f(tp[0] + 6)} {f(tp[1] - 12)})"><circle r="11" fill="{CORAL}" class="ping-ring"/><circle r="10" fill="{CORAL}"/>'
                f'<path d="M0 -5.5V0.5L3.2 2.6" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round"/></g></g>')
    crane(iso, 8.6, 6.0, H=3.4, jib=2.2, cls="item crane", style="--i:2")
    hub(iso, 6.0, 6.4, R=.8, H=1.3, cls="hub hub-pop")
    links = link(iso, (6.0, 6.4), (4.8, 2.0), i=0) + link(iso, (6.0, 6.4), (3.4, 7.0), i=1) + link(iso, (6.0, 6.4), (8.4, 6.6), i=2)
    iso.add(-100, f'<g class="flows">{links}</g>')
    cx, cy = iso.P(3.0, 6.6, 3.8)
    cloud = (f'<g class="cloud"><g transform="translate({f(cx)} {f(cy)})">'
             f'<path d="M-42 8Q-46 -10 -26 -10Q-20 -28 0 -24Q18 -34 30 -16Q50 -14 46 4Q46 14 32 14H-30Q-44 14 -42 8Z" fill="{T_FILL}" stroke="{LINE}" stroke-width="1.3"/>'
             + "".join(f'<line class="drop" style="--i:{i}" x1="{-28 + i * 10}" y1="20" x2="{-32 + i * 10}" y2="30" stroke="{BLUE}" stroke-width="1.6" stroke-linecap="round"/>' for i in range(7))
             + "</g></g>")
    iso._t(cx - 48, cy - 34); iso._t(cx + 50, cy + 32)
    iso.add(70, cloud)
    iso.add(71, f'<g class="updated-badge"><g transform="translate({f(up[0])} {f(up[1] - 18)})"><rect x="-48" y="-11" width="96" height="22" rx="11" fill="{TEAL}"/>'
                f'<text y="4" text-anchor="middle" font-size="9" font-weight="700" letter-spacing=".12em" fill="{NAVY}">PLAN UPDATED</text></g></g>')
    return iso.render(820, 720, "iso-adapt", pad=26, uid=uid)


# ================================================================== backdrop
def scene_backdrop():
    """The fixed diorama every scene sits on: a hexagon slightly behind a
    gridded platform, a soft hatched hexagon and a small accent hexagon.
    Drawn once; only the hexagon colours change per step (CSS)."""
    uid = "bd"
    iso = Iso(ox=410, oy=150, U=34)
    c = iso.Pq(5, 5, 0)
    def hexpts(cx, cy, r):
        return " ".join(f"{f(cx + r * math.cos(math.radians(a)))},{f(cy + r * math.sin(math.radians(a)))}" for a in range(-90, 270, 60))
    R = 262
    hx, hy = c[0] + 70, c[1] - 120
    back = (f'<defs><linearGradient id="bd-sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".32"/>'
            f'<stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#0c1022" stop-opacity=".25"/></linearGradient>'
            f'<pattern id="bd-hatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)"><rect width="2.6" height="12" fill="#b8c6fb" fill-opacity=".5"/></pattern>'
            f'<radialGradient id="bd-fade"><stop offset=".1" stop-color="#fff"/><stop offset=".85" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<mask id="bd-soft" maskContentUnits="objectBoundingBox"><rect width="1" height="1" fill="url(#bd-fade)"/></mask></defs>'
            f'<polygon class="bd-hatch" points="{hexpts(hx + 170, hy + 440, 160)}" fill="url(#bd-hatch)" mask="url(#bd-soft)"/>'
            f'<polygon class="bd-main" points="{hexpts(hx, hy, R)}"/>'
            f'<polygon points="{hexpts(hx, hy, R)}" fill="url(#bd-sheen)"/>'
            f'<polygon class="bd-accent" points="{hexpts(hx + 255, hy - 120, 52)}"/>'
            f'<polygon points="{hexpts(hx + 255, hy - 120, 52)}" fill="url(#bd-sheen)"/>')
    iso.add(-1000, back)
    platform(iso, 0, 0, 10, 10)
    return iso.render(820, 720, "iso-backdrop", pad=8, uid=uid)
