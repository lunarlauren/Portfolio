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
WOOD = "#d9b38c"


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


# ------------------------------------------------------------- v5 additions
def worker(iso, x, y, z=0, pose="phone", vest=CORAL, hat=WHITE, skin="#f2d3c0", k=1.0, flip=False, cls="worker", style="", depth=None):
    """Realistically proportioned line-art worker (about 7.5 heads tall), drawn
    at a world foot point in a three-quarter view facing lower-left.
    Light fills with crisp blue outlines, white hard hat, safety vest.
    pose: phone | plans | carry | barrow | wait | stand.
    Returns the screen point of the phone / hands."""
    fx, fy = iso.P(x, y, z)
    s = iso.U / 34 * .95 * k
    iso._t(fx - 40 * s, fy - 104 * s); iso._t(fx + 40 * s, fy + 8 * s)
    OL = "#3a50b8"                      # outline
    CLOTH, PANTS, BOOT = "#e4eafd", "#b9c6f5", "#5d6fb8"
    ow = 1.15

    def limb(pts, w, fill):
        d = "M" + "L".join(f"{a} {b}" for a, b in pts)
        return (f'<path d="{d}" stroke="{OL}" stroke-width="{w + ow * 2}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                f'<path d="{d}" stroke="{fill}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')

    def hand(cx, cy):
        return f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{skin}" stroke="{OL}" stroke-width="{ow}"/>'

    def boot(cx, cy):
        return f'<path d="M{cx + 3} {cy - 3}H{cx - 3}Q{cx - 7} {cy - 3} {cx - 7.5} {cy}Q{cx - 7} {cy + 1.6} {cx - 3} {cy + 1.6}H{cx + 3}Z" fill="{BOOT}" stroke="{OL}" stroke-width="{ow}"/>'

    walking = pose in ("carry", "barrow")
    parts = ['<ellipse cx="-2" cy="1" rx="16" ry="4.5" fill="#0b1020" opacity=".3"/>']
    # legs (far leg first)
    if walking:
        far_leg, near_leg = [(3, -49), (5, -27), (9, -5)], [(-3, -49), (-7, -27), (-11, -4)]
        far_boot, near_boot = (10, -2), (-10, -1)
    else:
        far_leg, near_leg = [(2.6, -49), (3.4, -27), (2.8, -4)], [(-3.2, -49), (-4.4, -27), (-3.6, -3)]
        far_boot, near_boot = (3.8, -1.5), (-3, -0.5)
    parts.append(limb(far_leg, 5.8, PANTS) + boot(*far_boot))

    # far arm (behind the torso)
    if pose == "phone":
        far_arm, far_hand = [(8.6, -80), (9, -66), (2, -62)], (2, -62)
    elif pose == "plans":
        far_arm, far_hand = [(8.6, -80), (10, -67), (8, -62)], (8, -62)
    elif pose == "carry":
        far_arm, far_hand = [(8.6, -80), (11, -70), (12, -60)], (12, -60)
    elif pose == "barrow":
        far_arm, far_hand = [(8.6, -80), (6, -66), (-4, -53)], (-4, -53)
    elif pose == "wait":
        far_arm, far_hand = [(8.6, -80), (13, -68), (7, -55)], (7, -55)
    else:
        far_arm, far_hand = [(8.6, -80), (9, -66), (9, -55)], (9, -55)
    parts.append(limb(far_arm, 5.2, CLOTH) + hand(*far_hand))
    parts.append(limb(near_leg, 6.0, PANTS) + boot(*near_boot))
    kx, ky = near_leg[1]
    parts.append(f'<path d="M{kx - 2.4} {ky + 1}q2.4 -1 4.8 0" stroke="{OL}" stroke-width=".7" fill="none"/>')
    # torso + belt
    parts.append(f'<path d="M-7.5 -83Q-11.5 -82 -11.5 -76L-9 -50H8.5L10.6 -76Q10.6 -82 7 -83Z" fill="{CLOTH}" stroke="{OL}" stroke-width="{ow}" stroke-linejoin="round"/>')
    parts.append(f'<path d="M-8.6 -52H8.2V-49.5H-8.6Z" fill="{PANTS}" stroke="{OL}" stroke-width="{ow * .8}"/>')
    # safety vest with reflective bands
    parts.append(f'<path d="M-8 -82.5Q-11.2 -81 -11.2 -76L-9 -53H-1.6L-2.2 -82Z M1.6 -82L1.1 -53H8.3L10.3 -76Q10.3 -81 7 -82.5Z" fill="{vest}" stroke="{OL}" stroke-width="{ow}" stroke-linejoin="round"/>')
    parts.append(f'<path d="M-2.6 -83L0 -78.5L2.4 -83" stroke="{OL}" stroke-width=".9" fill="#fff"/><path d="M3 -71h4v3.4h-4z" fill="none" stroke="{OL}" stroke-width=".8"/>')
    parts.append('<path d="M-10.4 -64H-1.9M1.2 -64H9.6M-10 -58.5H-1.7M1.1 -58.5H9.2" stroke="#fff" stroke-width="2"/>')
    # neck + head (slightly tilted down for phone / plans)
    tilt = 3 if pose in ("phone", "plans") else 0
    hx, hy = -1 - tilt * .4, -90 + tilt * .5
    parts.append(f'<path d="M-2 -85V-81.5H2V-85Z" fill="{skin}" stroke="{OL}" stroke-width="{ow}"/>')
    parts.append(f'<ellipse cx="{hx}" cy="{hy}" rx="5.1" ry="6.1" fill="{skin}" stroke="{OL}" stroke-width="{ow}"/>')
    parts.append(f'<path d="M{hx + 3.6} {hy + .2}q1.4 .3 1 1.6" stroke="{OL}" stroke-width=".8" fill="none"/>')
    # hard hat: dome, ridge and brim
    parts.append(f'<path d="M{hx - 6.2} {hy - 2.2}Q{hx - 6} {hy - 10.4} {hx} {hy - 10.6}Q{hx + 6} {hy - 10.4} {hx + 6.2} {hy - 2.2}Z" fill="{hat}" stroke="{OL}" stroke-width="{ow}"/>')
    parts.append(f'<path d="M{hx - 7.6} {hy - 2}Q{hx - 1} {hy + .6} {hx + 7.4} {hy - 2.6}" stroke="{OL}" stroke-width="{ow * 1.6}" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{hx - .4} {hy - 10.4}V{hy - 3}" stroke="{OL}" stroke-width=".8"/>')
    # props + near arm (in front of the torso)
    hp = (-3, -63)
    if pose == "phone":
        parts.append(f'<g class="hand-phone" transform="rotate(-14 -1 -65)"><rect x="-5" y="-71" width="8" height="12.5" rx="1.6" fill="{NAVY}" stroke="{OL}" stroke-width=".9"/>'
                     f'<rect class="phone-glow" x="-4" y="-69.6" width="6" height="9.6" rx=".8" fill="{TEAL}"/></g>')
        parts.append(limb([(-9.5, -80), (-10, -67), (-3, -63)], 5.4, CLOTH) + hand(-3, -63))
    elif pose == "plans":
        parts.append(f'<path d="M-19 -74L4 -78L7 -64L-16 -60Z" fill="#fff" stroke="{OL}" stroke-width="{ow}"/>'
                     f'<path d="M-15 -71L1 -74M-14 -67L2 -70M-8 -75L-6 -63" stroke="{BLUE}" stroke-width=".9"/>')
        parts.append(limb([(-9.5, -80), (-12, -69), (-15, -66)], 5.4, CLOTH) + hand(-15, -66))
        hp = (-6, -70)
    elif pose == "carry":
        parts.append(f'<path d="M-26 -97L20 -80L20.6 -76.6L-25.4 -93.6Z" fill="{WOOD}" stroke="{OL}" stroke-width="{ow}"/>'
                     f'<path d="M-26 -97L-29 -95.4L-28.4 -92L-25.4 -93.6" fill="#b8936c" stroke="{OL}" stroke-width="{ow}"/>')
        parts.append(limb([(-9.5, -80), (-9, -88), (-4, -88)], 5.4, CLOTH) + hand(-4, -88))
        hp = (0, -86)
    elif pose == "barrow":
        parts.append(f'<path d="M-12 -50L-24 -38" stroke="{OL}" stroke-width="2.2" stroke-linecap="round"/><path d="M-4 -52L-16 -40" stroke="{OL}" stroke-width="2.2" stroke-linecap="round"/>'
                     f'<path d="M-50 -36L-28 -46L-14 -36L-36 -24Z" fill="#c7cedd" stroke="{OL}" stroke-width="{ow}"/>'
                     f'<path d="M-50 -36L-46 -26L-32 -15L-36 -24Z" fill="#9aa6c4" stroke="{OL}" stroke-width="{ow}"/><path d="M-36 -24L-32 -15L-16 -27L-14 -36Z" fill="#aeb8d2" stroke="{OL}" stroke-width="{ow}"/>'
                     f'<path d="M-44 -35l8 -3 5 4" stroke="#8a7a66" stroke-width="3" fill="none"/>'
                     f'<ellipse cx="-44" cy="-14" rx="4" ry="6" fill="{BOOT}" stroke="{OL}" stroke-width="{ow}"/>')
        parts.append(limb([(-9.5, -80), (-11, -66), (-12, -51)], 5.4, CLOTH) + hand(-12, -51))
        hp = (-12, -51)
    elif pose == "wait":
        parts.append(limb([(-9.5, -80), (-13, -68), (-8, -55)], 5.4, CLOTH) + hand(-8, -55))
        hp = (-8, -55)
    else:
        parts.append(limb([(-9.5, -80), (-9, -66), (-9.5, -55)], 5.4, CLOTH) + hand(-9.5, -55))
        hp = (-9.5, -55)
    sc = f"scale({'-' if flip else ''}{s:.3f} {s:.3f})"
    iso.add(depth if depth is not None else x + y + .5 + z * .02,
            f'<g class="{cls}" style="{style}"><g transform="translate({f(fx)} {f(fy)}) {sc}">{"".join(parts)}</g></g>')
    return fx + (-1 if flip else 1) * hp[0] * s, fy + hp[1] * s


def phone_ui(x, y, kind="done", cls="phone-ui", scale=1.0):
    """Large floating phone close-up (screen space) showing the field UI."""
    w, h = 96, 176
    g = [f'<rect x="0" y="0" width="{w}" height="{h}" rx="14" fill="{NAVY}" stroke="{LINE}" stroke-width="1.4"/>',
         f'<rect x="6" y="14" width="{w - 12}" height="{h - 26}" rx="6" fill="#fff"/>',
         f'<rect x="{w / 2 - 12}" y="6" width="24" height="3" rx="1.5" fill="{LINE}"/>',
         f'<rect x="14" y="24" width="50" height="6" rx="3" fill="{NAVY}"/>']
    if kind == "done":
        g.append(f'<rect x="14" y="38" width="68" height="34" rx="6" fill="#eef2fa"/><rect x="20" y="46" width="40" height="5" rx="2.5" fill="{NAVY}"/><rect x="20" y="56" width="28" height="4" rx="2" fill="#9aa3b5"/>')
        g.append(f'<g class="ui-was"><rect x="14" y="82" width="68" height="22" rx="11" fill="{BLUE}"/><text x="48" y="96.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">IN PROGRESS</text></g>')
        g.append(f'<g class="ui-now"><rect x="14" y="82" width="68" height="22" rx="11" fill="{TEAL}"/><path d="M28 93l4 4 7-8" stroke="{NAVY}" stroke-width="2" fill="none" stroke-linecap="round"/><text x="56" y="96.5" text-anchor="middle" font-size="9" font-weight="700" fill="{NAVY}">DONE</text></g>')
        g.append(f'<rect x="14" y="112" width="68" height="26" rx="6" fill="#eef2fa"/><circle class="ui-light" cx="26" cy="125" r="5" fill="#c4cbe0"/><rect x="36" y="122" width="36" height="5" rx="2.5" fill="{NAVY}"/>')
        g.append(f'<circle class="ui-tap" cx="48" cy="93" r="10" fill="none" stroke="{TEAL}" stroke-width="2"/>')
    else:  # variance reason
        g.append(f'<rect x="14" y="38" width="68" height="28" rx="6" fill="#fff1f3" stroke="{CORAL}"/><rect x="20" y="45" width="40" height="5" rx="2.5" fill="{NAVY}"/>'
                 f'<rect x="20" y="55" width="56" height="4" rx="2" fill="#f3c2cc"/><rect class="ui-prog" x="20" y="55" width="30" height="4" rx="2" fill="{CORAL}"/>')
        g.append(f'<text x="14" y="80" font-size="7.5" font-weight="700" letter-spacing=".08em" fill="#7d879f">VARIANCE REASON</text>')
        for i, (lab, ic) in enumerate([("Weather", "cloud"), ("Materials", "box"), ("Crew", "crew")]):
            yy = 86 + i * 20
            g.append(f'<g class="{"ui-pick" if i == 0 else "ui-opt"}"><rect x="14" y="{yy}" width="68" height="16" rx="8" fill="{"#eef2fa"}"/>'
                     f'<text x="32" y="{yy + 11}" font-size="8.5" font-weight="600" fill="{NAVY}">{lab}</text></g>')
        g.append(f'<g class="ui-sel"><rect x="14" y="86" width="68" height="16" rx="8" fill="{BLUE}"/>'
                 f'<path d="M20 97q-2.5 0-2.5-2.4t2.6-2.4q.8-2.6 3.4-2.6t3.3 2.6q2.3 0 2.3 2.4t-2.3 2.4z" fill="#fff"/>'
                 f'<text x="34" y="97" font-size="8.5" font-weight="700" fill="#fff">Weather</text></g>')
        g.append(f'<circle class="ui-tap" cx="48" cy="94" r="10" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    return f'<g class="{cls}"><g transform="translate({f(x)} {f(y)}) scale({scale})">{"".join(g)}</g></g>'


def mixer(iso, x, y, z=0, k=.62, depth=None, cls="item mixer", style=""):
    """Concrete mixer truck with a turning drum (stripes march)."""
    def B(a, b, c, w, d, h, dp, **kw):
        lbox(iso, x + a * k, y + b * k, z + c * k, w * k, d * k, h * k, depth=dp, **kw)
    with iso.group(depth if depth is not None else x + y + 3, cls=cls, style=style):
        B(0, 0, .35, 3.6, 1.3, .22, 0)
        B(3.6, 0, .35, 1.2, 1.3, 1.15, 1)
        mf = on_side(iso, x + 4.8 * k, y, z + .35 * k)
        iso.add(1.1, rq(iso, mf, .15 * k, .5 * k, 1.0 * k, .45 * k, BLUE))
        # drum: a cylinder along x drawn from two end ellipses
        cyl = []
        for (xx, r) in ((.2, .55), (3.3, .42)):
            c = iso.P(x + xx * k, y + .65 * k, z + 1.15 * k)
            cyl.append((c, r * iso.U * k))
        (c0, r0), (c1, r1) = cyl
        body = f'M{f(c0[0])} {f(c0[1] - r0)}L{f(c1[0])} {f(c1[1] - r1)}L{f(c1[0])} {f(c1[1] + r1)}L{f(c0[0])} {f(c0[1] + r0)}Z'
        iso.add(1.5, f'<path d="{body}" fill="{WHITE}" stroke="{LINE}" stroke-width="{SW}"/>'
                     f'<ellipse cx="{f(c0[0])}" cy="{f(c0[1])}" rx="{f(r0 * .55)}" ry="{f(r0)}" fill="#e3e8f3" stroke="{LINE}" stroke-width="{SW}"/>'
                     f'<path class="drum" d="M{f(c0[0])} {f(c0[1] - r0 * .4)}L{f(c1[0])} {f(c1[1] - r1 * .4)}M{f(c0[0])} {f(c0[1] + r0 * .35)}L{f(c1[0])} {f(c1[1] + r1 * .35)}" '
                     f'stroke="{CORAL}" stroke-width="3" stroke-dasharray="10 8" fill="none"/>')
        for wx in (.6, 2.6, 4.2):
            c = iso.P(x + wx * k, y + 1.31 * k, z + .36 * k)
            iso.add(2, f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(7 * k / .6)}" ry="{f(8 * k / .6)}" fill="{R_FILL}" stroke="{LINE}" stroke-width="{SW}"/>')


def pour(iso, x, y, w, d, pump_from, cls="pour"):
    """Formwork with concrete filling it, fed by a pump boom from `pump_from`."""
    lbox(iso, x, y, 0, w, d, .28, depth=x + y, top=T_FILL)
    m = lambda u, v: iso.P(x + u, y + v, .28)
    fill = rq(iso, m, .12, .12, w - .24, d - .24, "#c7cedd")
    a = iso.P(*pump_from)
    mid = iso.P(x + w * .55, y + d * .5, 3.0)
    tip = iso.P(x + w * .55, y + d * .5, 1.6)
    hose_end = iso.P(x + w * .55, y + d * .5, .35)
    boom = (f'<path d="M{f(a[0])} {f(a[1])}L{f(mid[0])} {f(mid[1])}L{f(tip[0])} {f(tip[1])}" stroke="{YELLOW}" stroke-width="5" stroke-linejoin="round" fill="none"/>'
            f'<path d="M{f(a[0])} {f(a[1])}L{f(mid[0])} {f(mid[1])}L{f(tip[0])} {f(tip[1])}" stroke="#8a7200" stroke-width="1" fill="none" stroke-dasharray="4 6"/>')
    stream = f'<line class="stream" x1="{f(tip[0])}" y1="{f(tip[1])}" x2="{f(hose_end[0])}" y2="{f(hose_end[1])}" stroke="#aab3c6" stroke-width="4" stroke-dasharray="5 4"/>'
    iso.add(x + y + .5, f'<g class="{cls}"><g class="pour-fill">{fill}</g></g>')
    iso.add(x + y + 20, f'<g class="boom">{boom}{stream}</g>')


def floorplan(iso, m, u0, v0, W, D):
    """A simple floor plan drawn on a surface: walls, doors, a stair."""
    navy = NAVY
    t = .07
    s = rq(iso, m, u0, v0, W, D, "#f4f7fd")
    walls = [(u0, v0, W, t), (u0, v0 + D - t, W, t), (u0, v0, t, D), (u0 + W - t, v0, t, D),
             (u0 + W * .45, v0, t, D * .62), (u0, v0 + D * .62, W * .7, t), (u0 + W * .7, v0 + D * .38, t, D * .62),
             (u0 + W * .7, v0 + D * .38, W * .3, t)]
    for (a, b, w, h) in walls:
        s += rq(iso, m, a, b, w, h, navy)
    for k in range(5):
        s += rq(iso, m, u0 + W * .76 + k * .14, v0 + D * .5, .05, D * .4, "#b9c3da")
    s += rq(iso, m, u0 + .25, v0 + .25, W * .2, .03, BLUE) + rq(iso, m, u0 + .25, v0 + .25, .03, D * .15, BLUE)
    return s


def pin(pt, color, i, cls="pin"):
    x, y = pt
    return (f'<g class="{cls}" style="--i:{i}"><g class="pin-bob"><g transform="translate({f(x)} {f(y)})">'
            f'<path d="M0 0L-5 -12H5Z" fill="{color}"/><rect x="-26" y="-36" width="52" height="25" rx="5" fill="#fff" stroke="{color}" stroke-width="1.6"/>'
            f'<rect x="-20" y="-30" width="4" height="13" rx="2" fill="{color}"/><rect x="-12" y="-29" width="28" height="4" rx="2" fill="{NAVY}"/>'
            f'<rect x="-12" y="-21" width="18" height="3.5" rx="1.75" fill="#9aa3b5"/></g></g></g>')


def board_style(iso, m, w, d, kind):
    """Board content for different work styles."""
    s = ""
    if kind == "huddle":
        s += rq(iso, m, .25, d - .55, w - .5, .25, TEAL)
        for k in range(3):
            s += rq(iso, m, .3, d - 1.0 - k * .45, .22, .22, TEAL if k < 2 else "#c4cbe0") + rq(iso, m, .65, d - .96 - k * .45, w - 1.1, .13, NAVY)
        for k in range(3):
            c = m(.45 + k * .4, .4)
            s += f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="6" fill="{[CORAL, BLUE, YELLOW][k]}" stroke="#fff" stroke-width="1.5"/>'
    elif kind == "retro":
        cols = [TEAL, CORAL, BLUE]
        cw = (w - .5) / 3
        for c in range(3):
            s += rq(iso, m, .25 + c * cw, d - .5, cw - .1, .18, cols[c])
            for r in range(2 + (c == 1)):
                s += rq(iso, m, .3 + c * cw, d - 1.0 - r * .45, cw - .2, .35, [ "#c9f3ef", "#ffd5dc", "#d6e0fe"][c])
    else:
        s += tiles(iso, m, w, d)
    return s


def tangle_card(iso, x, y, z, color, i, tx, ty, cls="tcard"):
    with iso.group(50 + i, cls=cls, style=f"--i:{i};--tx:{f(tx)}px;--ty:{f(ty)}px"):
        lbox(iso, x, y, z, 1.1, .7, .1, depth=0, top=WHITE, l="#e3e8f3", r="#c7cfe3")
        m = lambda u, v: iso.P(x + u, y + v, z + .1)
        iso.add(1, rq(iso, m, .1, .1, .12, .5, color) + rq(iso, m, .32, .4, .6, .08, NAVY) + rq(iso, m, .32, .2, .4, .08, "#9aa3b5"))


def report_screen(iso, x, y, kind, i, z=0):
    def content(m, w, h):
        if kind == "bars":
            return chart(iso, m, w, h)
        if kind == "ppc":
            pts = [m(.4 + j * .45, .4 + v * (h - 1.0)) for j, v in enumerate([.3, .45, .4, .62, .7, .86])]
            return (f'<path class="trend" d="M{"L".join(f"{f(a)} {f(b)}" for a, b in pts)}" stroke="{TEAL}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                    + "".join(f'<circle cx="{f(a)}" cy="{f(b)}" r="2.6" fill="{TEAL}"/>' for a, b in pts))
        c = m(w / 2, h / 2)
        circ = 2 * math.pi * 26
        return (f'<g transform="translate({f(c[0])} {f(c[1])})"><circle r="26" fill="none" stroke="#e3e8f3" stroke-width="10"/>'
                f'<circle class="donut" r="26" fill="none" stroke="{BLUE}" stroke-width="10" stroke-dasharray="{f(circ * .55)} {f(circ)}" transform="rotate(-90)"/>'
                f'<circle class="donut" r="26" fill="none" stroke="{CORAL}" stroke-width="10" stroke-dasharray="{f(circ * .25)} {f(circ)}" stroke-dashoffset="{f(-circ * .55)}" transform="rotate(-90)"/>'
                f'<circle class="donut" r="26" fill="none" stroke="{YELLOW}" stroke-width="10" stroke-dasharray="{f(circ * .2)} {f(circ)}" stroke-dashoffset="{f(-circ * .8)}" transform="rotate(-90)"/></g>')
    return monitor(iso, x, y, w=2.4, h=1.7, z=z, cls="item report", style=f"--i:{i}", content=content)


# ======================================================================= hero
def scene_hero():
    """The live job site: cranes, deliveries, a concrete pour, trailer planning."""
    uid = "hero"
    iso = Iso(ox=410, oy=150, U=34)
    hub(iso, 5.2, 5.4, R=.8, H=1.3)
    # concrete pour: mixer + boom filling formwork
    mixer(iso, .4, 3.4, cls="item mixer", style="--i:0")
    pour(iso, .6, .5, 3.2, 2.4, pump_from=(1.2, 3.6, 1.6))
    # building going up with a crane; a second crane by the pour
    tower(iso, 6.3, .8, floors=4, w=1.8, d=1.8, fh=.6, cls="item", style="--i:1")
    crane(iso, 8.9, 1.0, H=4.4, jib=3.2, cls="item crane c1", style="--i:2")
    crane(iso, 4.6, .4, H=3.6, jib=2.4, cls="item crane c2", style="--i:3")
    # trailer with its planning screen
    trailer(iso, .5, 6.9, w=4.0, d=1.8, h=1.6, cls="item", style="--i:4")
    m_board = monitor(iso, 5.0, 7.0, w=2.6, h=1.8, facing="side", cls="item", style="--i:5",
                      content=lambda m, w, h: tiles(iso, m, w, h, new=(1.6, .9)))
    # a delivery truck rolling in
    truck(iso, 6.6, 4.2, cls="item truck drive", style="--i:6")
    # foreman updating from the field
    wp = worker(iso, 3.6, 5.0, pose="phone", cls="worker p-field")
    worker(iso, 2.4, 4.2, pose="carry", vest=YELLOW, skin="#9a6a49", cls="worker w-carry")
    worker(iso, 4.6, 8.6, pose="plans", vest=TEAL, skin="#c98d63", cls="worker w-plans", flip=True)
    worker(iso, 8.6, 6.4, pose="barrow", vest=CORAL, skin="#e2a982", cls="worker w-barrow")
    links = (link(iso, (3.7, 5.2), (5.2, 5.4), cls="flow f-tab", i=0) + link(iso, (5.2, 5.4), (5.4, 7.6), cls="flow f-board", i=1)
             + link(iso, (5.2, 5.4), (6.9, 2.8), cls="flow f-gantt", i=2) + link(iso, (5.2, 5.4), (2.4, 3.2), cls="flow f-chart", i=3, pulse=True))
    iso.add(-100, f'<g class="flows">{links}</g>')
    bp = m_board(1.85, 1.1)
    iso.add(150, ncursor((bp[0] + 4, bp[1] + 4), "Ana · PM", CORAL, cls="ncur cur-board"))
    iso._t(bp[0] + 90, bp[1] + 40)
    site_pt = iso.Pq(7.2, 1.7, 2.6)
    co = callout(iso, 1, wp[0] - 150, wp[1] - 40, "Field update", YELLOW, (wp[0] - 4, wp[1]))
    co += callout(iso, 2, bp[0] - 10, bp[1] + 110, "Trailer re-plans", CORAL, (bp[0], bp[1] + 10))
    co += callout(iso, 3, site_pt[0] + 40, site_pt[1] - 150, "Site stays in sync", BLUE, (site_pt[0], site_pt[1] - 20))
    iso.add(200, co)
    return iso.render(820, 720, "iso-hero", pad=8, uid=uid)


# ======================================================= 1 plans + tasks
def scene_plans():
    """Blueprints and floor plans in the workspace; tasks appear on them."""
    uid = "s1"
    iso = Iso(ox=410, oy=150, U=34)
    with iso.group(0, cls="item", style="--i:0"):
        for (lx, ly) in ((1.4, 1.4), (8.2, 1.4), (1.4, 7.6), (8.2, 7.6)):
            lbox(iso, lx, ly, 0, .2, .2, .5, depth=lx + ly)
        lbox(iso, 1.0, 1.0, .5, 7.8, 7.2, .14, depth=20, top=WHITE)
    mb = lambda u, v: iso.P(1.0 + u, 1.0 + v, .64)
    plan = floorplan(iso, mb, .5, .5, 4.6, 4.2)
    iso.add(21, f'<g class="plan-draw">{plan}</g>')
    # blueprint sheet beside the plan
    with iso.group(22, cls="dock", style="--i:1;--fx:0px;--fy:-150px"):
        lbox(iso, 6.4, 1.5, .64, 2.0, 2.8, .05, depth=0, top="#2c4aa6")
        mm = lambda u, v: iso.P(6.4 + u, 1.5 + v, .69)
        bl = rq(iso, mm, .25, .25, 1.5, 2.3, "none", f' stroke="#c3d0ff" stroke-width="1"')
        bl += "".join(rq(iso, mm, .45 + k * .35, .45, .22, .5, "none", f' stroke="#c3d0ff" stroke-width="1"') for k in range(3))
        bl += rq(iso, mm, .45, 1.2, 1.1, .03, "#c3d0ff") + rq(iso, mm, .45, 1.6, .8, .03, "#c3d0ff")
        iso.add(1, bl)
    with iso.group(23, cls="dock", style="--i:2;--fx:0px;--fy:-190px"):
        lbox(iso, 6.4, 4.8, .64, 2.0, 2.4, .05, depth=0, top=WHITE)
        mm = lambda u, v: iso.P(6.4 + u, 4.8 + v, .69)
        iso.add(1, gantt(iso, lambda u, v: mm(v, u), 2.4, 2.0))
    # tasks pinned to rooms
    spots = [((1.0 + 1.4, 1.0 + 1.6), CORAL), ((1.0 + 3.6, 1.0 + 1.4), BLUE), ((1.0 + 1.8, 1.0 + 4.0), TEAL),
             ((1.0 + 4.2, 1.0 + 3.8), YELLOW), ((1.0 + 3.0, 1.0 + 2.6), BLUE)]
    pins = "".join(pin(iso.P(x, y, .64), c, i) for i, ((x, y), c) in enumerate(spots))
    for (x, y), _ in spots:
        p0 = iso.P(x, y, .64); iso._t(p0[0] + 30, p0[1] - 40)
    iso.add(60, pins)
    cp = iso.P(3.6, 4.6, .64)
    iso.add(70, ncursor(cp, "Sam · Super", BLUE, cls="ncur cur-a", style="--tx:60px;--ty:40px"))
    return iso.render(820, 720, "iso-plans", pad=26, uid=uid)


# ===================================================== 2 duplicate styles
def scene_styles():
    """One template duplicated into a huddle, a retro and a pull plan."""
    uid = "s2"
    iso = Iso(ox=410, oy=150, U=34)
    # the template
    board(iso, .8, 3.6, 2.6, 2.4, z=.8, cls="item tpl", style="--i:0",
          content=lambda m, w, d: rq(iso, m, .3, .3, w - .6, d - .6, "none", f' stroke="{LINE}" stroke-width="1.4" stroke-dasharray="5 4"')
          + rq(iso, m, .5, d - .7, 1.2, .2, NAVY) + rq(iso, m, .5, .5, w - 1.0, .9, "#eef2fa"))
    src = iso.Pq(2.1, 4.8, .9)
    places = [(4.4, .8, "huddle"), (6.6, 3.0, "retro"), (5.2, 6.0, "pull")]
    for i, (x, y, kind) in enumerate(places):
        dst = iso.Pq(x + 1.3, y + 1.2, .9)
        board(iso, x, y, 2.6, 2.4, z=.8, cls="dup", style=f"--i:{i};--fx:{f(src[0] - dst[0])}px;--fy:{f(src[1] - dst[1])}px",
              content=lambda m, w, d, k=kind: board_style(iso, m, w, d, k))
    # copy icon on the template
    cp = iso.P(2.1, 4.8, .95)
    iso.add(80, f'<g class="copy-badge"><g transform="translate({f(cp[0])} {f(cp[1] - 22)})"><circle r="15" fill="{BLUE}"/>'
                f'<rect x="-6" y="-7" width="9" height="11" rx="2" fill="none" stroke="#fff" stroke-width="1.6"/><rect x="-2" y="-3" width="9" height="11" rx="2" fill="{BLUE}" stroke="#fff" stroke-width="1.6"/></g></g>')
    hub(iso, 2.6, 7.4, R=.7, H=1.1, cls="hub hub-pop")
    iso.add(-100, '<g class="flows">' + link(iso, (2.6, 7.4), (2.1, 6.0), i=0) + link(iso, (2.6, 7.4), (5.2, 7.2), i=1) + '</g>')
    cp2 = iso.P(7.9, 4.2, .9)
    iso.add(90, ncursor(cp2, "Lee · Drywall", TEAL, cls="ncur cur-b", style="--tx:50px;--ty:40px"))
    return iso.render(820, 720, "iso-styles", pad=26, uid=uid)


# ======================================================= 3 green light
def scene_greenlight():
    """A foreman marks his task done on his phone; the next crew gets the green light."""
    uid = "s3"
    iso = Iso(ox=410, oy=150, U=34)
    # two work areas on the deck: finished slab (task A) and framing to start (task B)
    with iso.group(2, cls="item", style="--i:0"):
        lbox(iso, 1.0, 1.2, 0, 3.2, 2.6, .22, depth=0, top="#c7cedd")
        studs(iso, 5.6, 1.0, 0, n=6, h=1.6, depth=3)
    # traffic light for the next crew
    with iso.group(8, cls="item", style="--i:1"):
        lbox(iso, 5.0, 3.4, 0, .16, .16, 1.8, depth=0)
        lbox(iso, 4.86, 3.36, 1.8, .44, .24, 1.1, depth=.1, top=NAVY)
        mf = on_front(iso, 4.86, 3.6, 1.8)
        r = iso.P(4.86 + .22, 3.6, 1.8 + .85); yl = iso.P(4.86 + .22, 3.6, 1.8 + .55); g = iso.P(4.86 + .22, 3.6, 1.8 + .25)
        iso.add(.2, f'<circle class="tl-red" cx="{f(r[0])}" cy="{f(r[1])}" r="5" fill="{CORAL}"/><circle cx="{f(yl[0])}" cy="{f(yl[1])}" r="5" fill="#4a5470"/>'
                    f'<circle class="tl-green-off" cx="{f(g[0])}" cy="{f(g[1])}" r="5" fill="#4a5470"/><circle class="tl-green" cx="{f(g[0])}" cy="{f(g[1])}" r="5" fill="#3ee07a"/>'
                    f'<circle class="tl-glow" cx="{f(g[0])}" cy="{f(g[1])}" r="11" fill="#3ee07a" opacity=".35"/>')
    # the foreman on the finished slab, and the framing crew waiting
    wp = worker(iso, 2.6, 3.2, z=.22, pose="phone", vest=CORAL, cls="worker p-fore", k=1.45)
    worker(iso, 7.2, 3.0, pose="wait", vest=TEAL, hat=YELLOW, skin="#9a6a49", cls="worker p-next", k=1.4, flip=True)
    hub(iso, 4.6, 6.8, R=.75, H=1.2, cls="hub hub-pop")
    iso.add(-100, '<g class="flows">' + link(iso, (2.8, 4.2), (4.6, 6.8), cls="flow f-done", i=0) + link(iso, (4.6, 6.8), (5.1, 3.6), cls="flow f-go", i=1) + '</g>')
    # big phone close-up with a leader line to his hand
    ux, uy = wp[0] - 230, wp[1] - 40
    iso.add(120, f'<path class="lead" d="M{f(wp[0])} {f(wp[1])}L{f(ux + 96)} {f(uy + 60)}" stroke="{TEAL}" stroke-width="1.4" stroke-dasharray="3 4"/>'
                 + phone_ui(ux, uy, "done", scale=1.0))
    iso._t(ux - 6, uy - 6); iso._t(ux + 100, uy + 180)
    gp = iso.P(5.1, 3.5, 3.2)
    iso.add(121, f'<g class="go-badge"><g transform="translate({f(gp[0] + 40)} {f(gp[1] - 10)})"><rect x="-44" y="-12" width="88" height="24" rx="12" fill="#3ee07a"/>'
                 f'<text y="4.5" text-anchor="middle" font-size="10" font-weight="700" letter-spacing=".1em" fill="{NAVY}">GOOD TO GO</text></g></g>')
    iso._t(gp[0] + 90, gp[1] - 26)
    return iso.render(820, 720, "iso-greenlight", pad=26, uid=uid)


# ======================================================= 4 rained out
def scene_rain():
    """Rained out: the foreman logs 'weather' as the variance reason on his task."""
    uid = "s4"
    iso = Iso(ox=410, oy=150, U=34)
    pour(iso, 1.0, 1.0, 3.4, 2.6, pump_from=(4.8, 1.8, 1.2), cls="pour pour-stopped")
    mixer(iso, 5.0, 1.2, cls="item mixer idle", style="--i:0")
    with iso.group(9, cls="item", style="--i:1"):
        for (px, py) in ((2.0, 5.6), (6.4, 6.6), (3.8, 7.6)):
            c = iso.P(px, py, 0)
            iso.add(0, f'<ellipse class="puddle" cx="{f(c[0])}" cy="{f(c[1])}" rx="34" ry="12" fill="#3b4f8f" opacity=".55"/>')
        cone(iso, 7.8, 5.0); cone(iso, 8.4, 5.6)
    wp = worker(iso, 5.4, 5.2, pose="phone", vest=CORAL, cls="worker p-fore", k=1.5)
    # the incomplete task card, which receives a weather tag
    tc = iso.Pq(1.6, 4.4, 1.0)
    iso.add(60, f'<g class="task-card"><g transform="translate({f(tc[0] - 60)} {f(tc[1] - 70)})"><rect width="120" height="46" rx="8" fill="#fff" stroke="{CORAL}" stroke-width="1.6"/>'
                f'<rect x="10" y="10" width="64" height="6" rx="3" fill="{NAVY}"/><rect x="10" y="26" width="96" height="6" rx="3" fill="#f3c2cc"/><rect x="10" y="26" width="52" height="6" rx="3" fill="{CORAL}"/>'
                f'<g class="wx-tag"><rect x="72" y="-12" width="60" height="20" rx="10" fill="{BLUE}"/>'
                f'<path d="M80 2q-2.5 0-2.5-2.4t2.6-2.4q.8-2.6 3.4-2.6t3.3 2.6q2.3 0 2.3 2.4t-2.3 2.4z" fill="#fff"/>'
                f'<text x="108" y="2" text-anchor="middle" font-size="8.5" font-weight="700" fill="#fff">Weather</text></g></g></g>')
    iso._t(tc[0] - 64, tc[1] - 90); iso._t(tc[0] + 80, tc[1])
    ux, uy = wp[0] + 60, wp[1] - 150
    iso.add(120, f'<path class="lead" d="M{f(wp[0])} {f(wp[1])}L{f(ux)} {f(uy + 120)}" stroke="{BLUE}" stroke-width="1.4" stroke-dasharray="3 4"/>'
                 + phone_ui(ux, uy, "variance", scale=1.0))
    iso._t(ux - 6, uy - 6); iso._t(ux + 100, uy + 180)
    hub(iso, 3.4, 7.2, R=.7, H=1.1, cls="hub hub-pop")
    iso.add(-100, '<g class="flows">' + link(iso, (5.2, 5.6), (3.4, 7.2), cls="flow f-log", i=0) + link(iso, (3.4, 7.2), (2.6, 3.8), i=1) + '</g>')
    # heavy rain across the site
    for j, (cx, cy) in enumerate([iso.P(1.4, 1.2, 4.4), iso.P(3.6, .2, 5.0)]):
        cloud = (f'<g class="cloud" style="--i:{j}"><g transform="translate({f(cx)} {f(cy)})">'
                 f'<path d="M-46 9Q-50 -11 -29 -11Q-22 -31 0 -27Q20 -38 33 -18Q56 -16 51 4Q51 15 36 15H-33Q-48 15 -46 9Z" fill="#fff" stroke="{LINE}" stroke-width="1.3"/>'
                 + "".join(f'<line class="drop" style="--i:{i}" x1="{-34 + i * 8}" y1="22" x2="{-40 + i * 8}" y2="34" stroke="{BLUE}" stroke-width="1.8" stroke-linecap="round"/>' for i in range(10))
                 + "</g></g>")
        iso._t(cx - 52, cy - 40)
        iso.add(70 + j, cloud)
    return iso.render(820, 720, "iso-rain", pad=26, uid=uid)


# ======================================================= 5 untangle
def scene_untangle():
    """In the trailer, team leads pull a knot of dependencies into a clean sequence."""
    uid = "s5"
    iso = Iso(ox=410, oy=150, U=34)
    trailer(iso, .4, 7.6, w=3.6, d=1.6, h=1.5, cls="item", style="--i:0")
    with iso.group(4, cls="item", style="--i:1"):
        for (lx, ly) in ((1.4, 1.2), (8.4, 1.2), (1.4, 6.2), (8.4, 6.2)):
            lbox(iso, lx, ly, 0, .2, .2, .5, depth=lx + ly)
        lbox(iso, 1.0, .8, .5, 7.8, 5.8, .14, depth=20, top=WHITE)
    z = .64
    # five cards: messy positions -> neat row
    neat = [(1.4, 1.6), (2.9, 1.6), (4.4, 1.6), (5.9, 1.6), (7.4, 1.6)]
    messy = [(4.2, 4.6), (1.6, 3.6), (6.6, 4.4), (3.0, 2.0), (5.4, 2.6)]
    cols = [BLUE, CORAL, TEAL, YELLOW, BLUE]
    for i, ((nx, ny), (mx, my)) in enumerate(zip(neat, messy)):
        a, b = iso.Pq(mx, my, z), iso.Pq(nx, ny, z)
        tangle_card(iso, nx, ny, z, cols[i], i, a[0] - b[0], a[1] - b[1])
    # the knot: crossing curves between the messy positions
    knot = ""
    order = [0, 2, 1, 4, 3, 0, 4, 1]
    for k in range(len(order) - 1):
        a = iso.Pq(messy[order[k]][0] + .55, messy[order[k]][1] + .35, z + .1)
        b = iso.Pq(messy[order[k + 1]][0] + .55, messy[order[k + 1]][1] + .35, z + .1)
        mx_, my_ = (a[0] + b[0]) / 2 + (40 if k % 2 else -50), (a[1] + b[1]) / 2 + (-40 if k % 3 else 30)
        knot += f'<path d="M{f(a[0])} {f(a[1])}Q{f(mx_)} {f(my_)} {f(b[0])} {f(b[1])}" stroke="{[CORAL, BLUE, NAVY][k % 3]}" stroke-width="1.8" fill="none"/>'
    iso.add(45, f'<g class="knot">{knot}</g>')
    neat_lines = ""
    for k in range(4):
        a = iso.Pq(neat[k][0] + 1.1, neat[k][1] + .35, z + .1)
        b = iso.Pq(neat[k + 1][0], neat[k + 1][1] + .35, z + .1)
        neat_lines += f'<path class="nline" style="--i:{k}" d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}" stroke="{NAVY}" stroke-width="1.8" marker-end="url(#s5-arrow)"/>'
    iso.add(46, f'<defs><marker id="s5-arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8Z" fill="{NAVY}"/></marker></defs><g class="neat">{neat_lines}</g>')
    # team leads' cursors grab cards and pull them into line
    g1 = iso.Pq(4.75, 4.95, z + .1); g2 = iso.Pq(2.15, 3.95, z + .1); g3 = iso.Pq(7.15, 4.75, z + .1)
    def drag(i):
        a0, b0 = iso.Pq(messy[i][0], messy[i][1], z), iso.Pq(neat[i][0], neat[i][1], z)
        return f"--mx:{f(b0[0] - a0[0])}px;--my:{f(b0[1] - a0[1])}px"
    iso.add(90, ncursor(g1, "Ana · PM", CORAL, cls="ncur drag cur-a", style=drag(0))
                + ncursor(g2, "Dev · Electrical", TEAL, cls="ncur drag cur-b", style=drag(1))
                + ncursor(g3, "Lee · Drywall", BLUE, cls="ncur drag cur-c", style=drag(2)))
    iso._t(g3[0] + 110, g3[1] + 40)
    sp = iso.Pq(7.6, 6.0, 1.8)
    iso.add(95, f'<g class="suggest"><g transform="translate({f(sp[0] - 20)} {f(sp[1])})"><rect width="138" height="40" rx="10" fill="#fff" stroke="{YELLOW}" stroke-width="1.6"/>'
                f'<circle cx="20" cy="20" r="9" fill="{YELLOW}"/><text x="36" y="24" font-size="10.5" font-weight="700" fill="{NAVY}">Suggested sequence</text></g></g>')
    iso._t(sp[0] + 130, sp[1] + 44)
    hub(iso, 6.0, 8.2, R=.7, H=1.1, cls="hub hub-pop")
    iso.add(-100, '<g class="flows">' + link(iso, (6.0, 8.2), (4.0, 8.4), i=0) + link(iso, (6.0, 8.2), (6.4, 6.6), i=1) + '</g>')
    return iso.render(820, 720, "iso-untangle", pad=26, uid=uid)


# ======================================================= 6 mess -> reports
def scene_reports():
    """Scattered notes, photos and sheets fly into the hub; tidy reports rise."""
    uid = "s6"
    iso = Iso(ox=410, oy=150, U=34)
    hc = (4.6, 6.4)
    hub(iso, *hc, R=.85, H=1.4, cls="hub hub-pop")
    # the mess: scattered sheets, stickies and photos, each with its own flight to the hub
    junk = [(1.0, 5.0, WHITE, 1.2, .9), (1.6, 7.6, "#ffd5dc", .7, .7), (2.8, 8.6, WHITE, 1.0, 1.2), (.8, 3.6, "#d6e0fe", .7, .7),
            (6.6, 8.4, "#c9f3ef", .7, .7), (3.0, 4.2, "#9fb8f0", 1.1, .8), (7.4, 7.0, WHITE, 1.2, .9), (5.6, 8.9, "#fff3b0", .7, .7)]
    hp = iso.Pq(hc[0], hc[1], 1.0)
    for i, (x, y, col, w, d) in enumerate(junk):
        c = iso.Pq(x + w / 2, y + d / 2, .1)
        with iso.group(30 + i, cls="junk", style=f"--i:{i};--jx:{f(hp[0] - c[0])}px;--jy:{f(hp[1] - c[1])}px;--r:{(-1) ** i * (6 + i * 3)}deg"):
            lbox(iso, x, y, 0, w, d, .04, depth=0, top=col)
            m = lambda u, v, x=x, y=y: iso.P(x + u, y + v, .04)
            iso.add(1, rq(iso, m, .15, .15, w * .6, .06, NAVY) + rq(iso, m, .15, .35, w * .4, .06, "#9aa3b5"))
    # the tidy reports
    report_screen(iso, 1.0, 1.0, "bars", 0)
    report_screen(iso, 4.0, .6, "donut", 1)
    report_screen(iso, 7.0, 1.4, "ppc", 2)
    iso.add(-100, '<g class="flows">' + link(iso, hc, (2.2, 1.8), i=0) + link(iso, hc, (5.2, 1.4), i=1) + link(iso, hc, (8.2, 2.2), i=2) + '</g>')
    return iso.render(820, 720, "iso-reports", pad=26, uid=uid)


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
