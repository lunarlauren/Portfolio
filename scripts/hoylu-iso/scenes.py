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


def ncursor(pt, name, color, cls="ncur", style=""):
    """Multiplayer cursor: coloured arrow with a name tag, floats in place."""
    x, y = pt
    w = len(name) * 6.6 + 18
    return (f'<g class="{cls}" style="{style}"><g transform="translate({f(x)} {f(y)})">'
            f'<path d="M0 0V18L5 13.4L8.4 21L11.4 19.7L8 12.3H14Z" fill="{color}" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<rect x="13" y="18" width="{f(w)}" height="19" rx="9.5" fill="{color}"/>'
            f'<text x="{f(13 + w / 2)}" y="31" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">{name}</text></g></g>')


def phone(iso, x, y, z=0, w=1.1, h=2.2, depth=None, content=None, cls="item", style=""):
    """Upright smartphone on a small dock, screen looking to +x."""
    dp = depth if depth is not None else x + y + 1
    with iso.group(dp, cls=cls, style=style):
        lbox(iso, x - .25, y - .15, z, .7, w + .3, .1, depth=0)
        lbox(iso, x, y, z + .1, .12, w, h, depth=.1, top=WHITE)
        m = on_side(iso, x + .12, y, z + .1)
        g = rq(iso, m, .08, .1, w - .16, h - .2, WHITE)
        g += rq(iso, m, w / 2 - .14, h - .2, .28, .05, NAVY)
        iso.add(.2, g + (content(m, w, h) if content else ""))
    return m


def status_list(iso, m, w, h, rows=4, flip=1, cls="status"):
    """Task rows with status chips; row `flip` changes from in-progress to done."""
    s = rq(iso, m, .14, h - .55, w - .28, .22, NAVY)
    step = (h - .9) / rows
    for i in range(rows):
        v = h - .9 - (i + 1) * step + .12
        s += rq(iso, m, .16, v, w - .32, step - .12, "#eef2fa")
        s += rq(iso, m, .26, v + step * .45, (w - .6) * .55, .07, NAVY)
        cw = (w - .6) * .3
        cu = w - .2 - cw
        base = [TEAL, BLUE, CORAL, BLUE][i % 4]
        if i == flip:
            s += (f'<g class="chip-was">' + rq(iso, m, cu, v + step * .3, cw, step * .4, BLUE) + "</g>"
                  + f'<g class="chip-now">' + rq(iso, m, cu, v + step * .3, cw, step * .4, TEAL) + "</g>")
            tp = m(cu + cw / 2, v + step * .5)
            s += f'<circle class="tap" cx="{f(tp[0])}" cy="{f(tp[1])}" r="9" fill="none" stroke="{TEAL}" stroke-width="2"/>'
        else:
            s += rq(iso, m, cu, v + step * .3, cw, step * .4, base)
    return s


def trailer(iso, x, y, z=0, w=4.6, d=2.0, h=1.8, depth=None, cls="item", style=""):
    """Site office trailer: white body, blue windows, door and steps."""
    with iso.group(depth if depth is not None else x + y + 2, cls=cls, style=style):
        for (lx, ly) in ((x + .3, y + .3), (x + w - .5, y + .3), (x + .3, y + d - .5), (x + w - .5, y + d - .5)):
            lbox(iso, lx, ly, z, .2, .2, .3, depth=lx + ly - 20)
        lbox(iso, x, y, z + .3, w, d, h, depth=0, top="#e9edf6", l=WHITE, r="#d3daea")
        mf = on_front(iso, x, y + d, z + .3)
        g = rq(iso, mf, .4, .55, 1.0, .7, BLUE) + rq(iso, mf, 1.7, .55, 1.0, .7, BLUE) + rq(iso, mf, 3.3, 0, .8, 1.45, "#c4cbe0")
        g += rq(iso, mf, 0, h - .25, w, .12, CORAL)
        iso.add(1, g)
        lbox(iso, x + 3.3, y + d, z, .8, .5, .3, depth=2)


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
    phone(iso, 2.4, 6.3, w=1.3, h=2.5, cls="item", style="--i:3", content=lambda m, w, h: status_list(iso, m, w, h))
    m_g = monitor(iso, 8.5, 3.9, w=2.8, h=1.9, facing="side", cls="item", style="--i:4",
                  content=lambda m, w, h: gantt(iso, m, w, h, react=2))
    links = (link(iso, (2.6, 6.0), hc, cls="flow f-tab", i=0) + link(iso, hc, (2.6, 3.0), cls="flow f-board", i=1)
             + link(iso, hc, (5.1, 1.7), cls="flow f-chart", i=2) + link(iso, hc, (7.9, 3.2), cls="flow f-tower", i=3)
             + link(iso, hc, (8.2, 5.3), cls="flow f-gantt", i=4))
    iso.add(-100, f'<g class="flows">{links}</g>')
    # cursors working on the board and the schedule
    bp, gp = m_board(2.5, 1.8), m_g(1.4 + .45, .9)
    iso.add(150, ncursor(bp, "Ana · PM", CORAL, cls="ncur cur-board") + ncursor(gp, "Sam · Super", BLUE, cls="ncur cur-gantt"))
    iso._t(bp[0] + 80, bp[1] + 40); iso._t(gp[0] + 90, gp[1] + 40)
    tab_pt = iso.Pq(2.6, 7.4, 2.2)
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
        g = rq(iso, mb, .2, .2, 7.4, 6.6, WHITE)
        for k in range(1, 4):
            g += rq(iso, mb, .2 + k * 1.85, .3, .02, 6.4, "#dfe4f2")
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
        s = rq(iso, m, .16, .16, 6.48, 3.08, WHITE)
        for c in range(6):
            s += rq(iso, m, .5 + c * 1.0, .3, .02, 2.6, "#d6dcef")
        for r in range(3):
            s += rq(iso, m, .3, .45 + r * .85, .25, .6, [BLUE, CORAL, TEAL][r])
        for c in range(5):
            s += rq(iso, m, .65 + c * 1.0, 2.85, .7, .14, NAVY, f' class="week" style="--i:{c}"')
        notes = [(0, 2), (1, 2), (1, 1), (2, 1), (2, 2), (3, 1), (2, 0), (3, 0), (4, 0), (4, 2)]
        for i, (c, r) in enumerate(notes):
            s += f'<g class="note" style="--i:{i}">' + rq(iso, m, .7 + c * 1.0, .5 + r * .85, .6, .5, [TEAL, CORAL, BLUE][r]) + "</g>"
        mp = m(5.95, 3.0)
        s += f'<g class="milestone"><path transform="translate({f(mp[0])} {f(mp[1])})" d="M0 -8L8 0L0 8L-8 0Z" fill="{YELLOW}"/></g>'
        s += ncursor(m(3.25, 2.2), "Dev · Electrical", TEAL, cls="ncur cur-note")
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
    """Status from the field: a foreman taps a task done on a phone; the
    update flows through the hub to the building going up."""
    uid = "s3"
    iso = Iso(ox=410, oy=150, U=34)
    tower(iso, 6.6, .9, floors=4, w=1.8, d=1.8, fh=.6, cls="item", style="--i:0")
    crane(iso, 9.0, 3.2, H=3.2, jib=2.2, cls="item crane", style="--i:1")
    with iso.group(6, cls="item", style="--i:2"):
        studs(iso, 2.0, 1.0, 0, n=5, h=1.6, depth=0)
        sheets(iso, 2.4, 2.4, 0, n=4, depth=1)
    m = phone(iso, 3.0, 5.2, w=2.0, h=3.9, cls="item phone-big", style="--i:3",
              content=lambda m, w, h: status_list(iso, m, w, h, rows=4, flip=1))
    hub(iso, 6.6, 6.8, R=.8, H=1.3, cls="hub hub-pop")
    links = link(iso, (3.4, 6.2), (6.6, 6.8), cls="flow f-phone", i=0) + link(iso, (6.6, 6.8), (7.4, 2.8), cls="flow f-site", i=1)
    iso.add(-100, f'<g class="flows">{links}</g>')
    cone(iso, 8.8, 8.6); cone(iso, 9.4, 9.2)
    # the status pill that rises off the phone once the task is marked done
    tp = m(1.6, 2.4)
    iso.add(80, f'<g class="done-badge"><g transform="translate({f(tp[0] + 40)} {f(tp[1] - 40)})"><rect x="-38" y="-12" width="76" height="24" rx="12" fill="{TEAL}"/>'
                f'<path d="M-26 0l4 4 7-8" stroke="{NAVY}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<text x="6" y="4" text-anchor="middle" font-size="10" font-weight="700" letter-spacing=".1em" fill="{NAVY}">DONE</text></g></g>')
    iso._t(tp[0] + 90, tp[1] - 60)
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
    monitor(iso, 8.5, 3.8, w=2.6, h=1.8, facing="side", cls="item", style="--i:2",
            content=lambda m, w, h: "".join(f'<g class="dash-bar" style="--i:{k}">' + rq(iso, m, .3, h - .6 - k * .42, (w - .6) * v, .2, c) + "</g>"
                                           for k, (v, c) in enumerate([(.62, TEAL), (.8, BLUE), (.35, CORAL)])))
    hub(iso, 4.6, 6.0, R=.85, H=1.4, cls="hub hub-pop")
    links = link(iso, (4.6, 6.0), (3.0, 3.6), i=0) + link(iso, (4.6, 6.0), (6.6, 1.8), i=1) + link(iso, (4.6, 6.0), (8.2, 5.1), i=2)
    iso.add(-100, f'<g class="flows">{links}</g>')
    cone(iso, 1.0, 8.4); cone(iso, 1.8, 9.0)
    return iso.render(820, 720, "iso-signals", pad=26, uid=uid)


# ================================================================== 5 adapt
def scene_adapt():
    """Back in the trailer: two trades clash on the lookahead; a suggested fix
    pops up; team leads accept it together and the bars untangle."""
    uid = "s5"
    iso = Iso(ox=410, oy=150, U=34)
    trailer(iso, .6, 6.4, w=4.4, d=1.9, h=1.7, cls="item", style="--i:0")
    with iso.group(6, cls="item", style="--i:1"):
        lbox(iso, 4.6, 1.6, 0, .2, .2, 1.0, depth=0)
        lbox(iso, 1.2, 1.4, 1.0, 7.0, .16, 3.2, depth=.1)
        m = on_front(iso, 1.2, 1.56, 1.0)
        s = rq(iso, m, .16, .16, 6.68, 2.88, WHITE)
        for c in range(6):
            s += rq(iso, m, .5 + c * 1.05, 2.65, .8, .14, NAVY)
        for r in range(5):
            s += rq(iso, m, .3, 2.25 - r * .42, 6.4, .02, "#e3e8f3")
        # steady rows
        s += rq(iso, m, .5, 2.2, 1.6, .2, BLUE) + rq(iso, m, .9, .52, 2.2, .2, BLUE) + rq(iso, m, 4.6, .94, 1.6, .2, TEAL)
        # the clash: drywall overlaps electrical on the same level
        s += rq(iso, m, 2.2, 1.78, 1.8, .2, CORAL)
        a0 = m(3.2, 1.36); a1 = m(4.6, 1.36)
        s += (f'<g class="clash" style="--cx:{f(a1[0] - a0[0])}px;--cy:{f(a1[1] - a0[1])}px">' + rq(iso, m, 3.2, 1.36, 1.6, .2, YELLOW) + "</g>")
        zone = rq(iso, m, 3.15, 1.3, .9, .72, CORAL, ' opacity=".18"')
        s += f'<g class="clash-zone">{zone}</g>'
        wp = m(3.6, 2.15)
        s += (f'<g class="warn"><g transform="translate({f(wp[0])} {f(wp[1])})"><circle r="9" fill="{CORAL}"/><rect x="-1.2" y="-5.5" width="2.4" height="6.5" rx="1" fill="#fff"/><circle cy="3.6" r="1.3" fill="#fff"/></g></g>'
              f'<g class="ok"><g transform="translate({f(wp[0])} {f(wp[1])})"><circle r="9" fill="{TEAL}"/><path d="M-4 0l3 3 5-6" stroke="{NAVY}" stroke-width="1.8" fill="none" stroke-linecap="round"/></g></g>')
        iso.add(.2, s)
    # suggested fix card floating by the screen
    sp = iso.Pq(7.4, .6, 3.9)
    sug = (f'<g class="suggest"><g transform="translate({f(sp[0] + 10)} {f(sp[1] - 40)})">'
           f'<rect x="0" y="0" width="150" height="84" rx="10" fill="#fff" stroke="{CORAL}" stroke-width="1.6"/>'
           f'<circle cx="20" cy="20" r="9" fill="{YELLOW}"/><path d="M17 24h6M18 27h4" stroke="{NAVY}" stroke-width="1.4"/>'
           f'<text x="36" y="24" font-size="10.5" font-weight="700" fill="{NAVY}">Suggested fix</text>'
           f'<rect x="14" y="38" width="112" height="6" rx="3" fill="#c4cbe0"/><rect x="14" y="50" width="80" height="6" rx="3" fill="#c4cbe0"/>'
           f'<g class="accept"><rect x="80" y="60" width="58" height="18" rx="9" fill="{BLUE}"/><text x="109" y="73" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">Accept</text></g></g></g>')
    iso._t(sp[0] + 170, sp[1] - 50); iso._t(sp[0], sp[1] + 50)
    iso.add(90, sug)
    # team leads' cursors converge on the clash and the suggestion
    cp = m(3.6, 1.5); ap = (sp[0] + 10 + 112, sp[1] - 40 + 70)
    iso.add(95, ncursor(cp, "Ana · PM", CORAL, cls="ncur cur-a", style="--tx:-40px;--ty:60px")
                + ncursor((cp[0] + 30, cp[1] + 40), "Dev · Electrical", TEAL, cls="ncur cur-b", style="--tx:30px;--ty:70px")
                + ncursor((ap[0] - 70, ap[1] + 4), "Lee · Drywall", BLUE, cls="ncur cur-c", style="--tx:40px;--ty:50px"))
    hub(iso, 6.6, 7.0, R=.8, H=1.3, cls="hub hub-pop")
    links = link(iso, (6.6, 7.0), (5.0, 7.4), i=0) + link(iso, (6.6, 7.0), (4.8, 2.0), i=1)
    iso.add(-100, f'<g class="flows">{links}</g>')
    cx, cy = iso.P(1.8, 6.6, 4.4)
    cloud = (f'<g class="cloud"><g transform="translate({f(cx)} {f(cy)})">'
             f'<path d="M-30 6Q-33 -7 -19 -7Q-14 -20 0 -17Q13 -24 21 -11Q36 -10 33 3Q33 10 23 10H-21Q-31 10 -30 6Z" fill="#fff" stroke="{LINE}" stroke-width="1.3"/>'
             + "".join(f'<line class="drop" style="--i:{i}" x1="{-18 + i * 9}" y1="15" x2="{-21 + i * 9}" y2="23" stroke="{BLUE}" stroke-width="1.6" stroke-linecap="round"/>' for i in range(5))
             + "</g></g>")
    iso._t(cx - 36, cy - 26)
    iso.add(70, cloud)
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
