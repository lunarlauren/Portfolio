"""Tiny isometric SVG kit for the Hoylu concept illustrations.

World axes: x runs to the lower right, y to the lower left, z up.
Visible box faces: top, +y face ("left", lit) and +x face ("right", shaded).
"""
import math

COS = math.cos(math.radians(30))
SIN = 0.5

PAL = {
    "ground": "#252930", "groundLine": "#2f343d",
    "concrete": "#d9dfea", "steel": "#8ea5fc", "wall": "#2b2f37",
    "wood": "#c9a27a", "table": "#3a404c", "navy": "#3a4256",
    "blue": "#6082fa", "blueSoft": "#8ea5fc", "coral": "#fa738a",
    "orange": "#ff855e", "magenta": "#da59e5", "yellow": "#ffd000",
    "teal": "#12d4c9", "white": "#f4f6fb", "screen": "#10131b",
    "glass": "#2d3a5c",
}
SKIN = ["#f1c7a5", "#c98d63", "#8d5a3b", "#e2a982", "#6b4430"]


def _hex(c):
    c = c.lstrip("#")
    return [int(c[i:i + 2], 16) for i in (0, 2, 4)]


def mix(c, t, a):
    r = [round(x + (y - x) * a) for x, y in zip(_hex(c), _hex(t))]
    return "#%02x%02x%02x" % tuple(r)


def light(c, a=.22):
    return mix(c, "#ffffff", a)


def dark(c, a=.25):
    return mix(c, "#000000", a)


def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


class Node:
    def __init__(self, depth=0, svg="", attrs=""):
        self.depth, self.svg, self.attrs, self.children = depth, svg, attrs, None

    def render(self):
        if self.children is None:
            return self.svg
        kids = "".join(c.render() for c in sorted(self.children, key=lambda n: n.depth))
        return f"<g{self.attrs}>{kids}</g>"


class Iso:
    def __init__(self, ox, oy, U):
        self.ox, self.oy, self.U = ox, oy, U
        self.root = Node()
        self.root.children = []
        self.stack = [self.root]
        self.bb = [1e9, 1e9, -1e9, -1e9]
        self.track = True
        self._avn = 0

    def _t(self, a, b):
        if self.track:
            bb = self.bb
            bb[0] = min(bb[0], a); bb[1] = min(bb[1], b); bb[2] = max(bb[2], a); bb[3] = max(bb[3], b)

    # projection
    def P(self, x, y, z=0):
        p = (self.ox + (x - y) * COS * self.U, self.oy + (x + y) * SIN * self.U - z * self.U)
        self._t(*p)
        return p

    def Pq(self, x, y, z=0):
        """Projection without growing the bounding box (for motion offsets)."""
        return (self.ox + (x - y) * COS * self.U, self.oy + (x + y) * SIN * self.U - z * self.U)

    def vec(self, dx, dy, dz=0):
        """Screen-space offset for a world-space move (for CSS custom props)."""
        return ((dx - dy) * COS * self.U, (dx + dy) * SIN * self.U - dz * self.U)

    def pts(self, ps):
        return " ".join(f"{f(a)},{f(b)}" for a, b in ps)

    def add(self, depth, svg):
        self.stack[-1].children.append(Node(depth, svg))

    # grouping (for animation targets); children sort inside the group
    def group(self, depth, cls="", style="", extra=""):
        iso = self

        class _G:
            def __enter__(s):
                n = Node(depth, attrs=(f' class="{cls}"' if cls else "") + (f' style="{style}"' if style else "") + extra)
                n.children = []
                iso.stack[-1].children.append(n)
                iso.stack.append(n)
                return n

            def __exit__(s, *a):
                iso.stack.pop()
        return _G()

    def poly(self, depth, ps, fill, extra=""):
        self.add(depth, f'<polygon points="{self.pts(ps)}" fill="{fill}"{extra}/>')

    # primitives
    def box(self, x, y, z, w, d, h, color, depth=None, top=None, l=None, r=None, edge=False):
        P = self.P
        t = [P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h), P(x, y + d, z + h)]
        lf = [P(x, y + d, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x, y + d, z + h)]
        rf = [P(x + w, y, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x + w, y, z + h)]
        dp = depth if depth is not None else x + y + (w + d) / 2 + z * .02
        s = (f'<polygon points="{self.pts(lf)}" fill="{l or color}"/>'
             f'<polygon points="{self.pts(rf)}" fill="{r or dark(color, .28)}"/>'
             f'<polygon points="{self.pts(t)}" fill="{top or light(color, .2)}"/>')
        if edge:
            s += f'<polyline points="{self.pts([t[3], t[0], t[1]])}" fill="none" stroke="{light(color, .55)}" stroke-width=".8" stroke-opacity=".6"/>'
        self.add(dp, f"<g>{s}</g>")

    def plate(self, x, y, z, w, d, color, depth=None, extra=""):
        P = self.P
        ps = [P(x, y, z), P(x + w, y, z), P(x + w, y + d, z), P(x, y + d, z)]
        self.poly(depth if depth is not None else -100 + z, ps, color, extra)

    def grid(self, x, y, w, d, step, color, depth=-90, z=0):
        P = self.P
        ls = []
        i = step
        while i < w - 1e-6:
            a, b = P(x + i, y, z), P(x + i, y + d, z)
            ls.append(f"M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}")
            i += step
        j = step
        while j < d - 1e-6:
            a, b = P(x, y + j, z), P(x + w, y + j, z)
            ls.append(f"M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}")
            j += step
        self.add(depth, f'<path d="{"".join(ls)}" stroke="{color}" stroke-width="1" fill="none"/>')

    # planes for drawing on surfaces
    def on_xz(self, x0, y, z0):
        """Map (u,v) on a wall facing +y (u along x, v up)."""
        return lambda u, v: self.P(x0 + u, y, z0 + v)

    def on_yz(self, x, y0, z0):
        """Map (u,v) on a wall facing +x (u along y, v up)."""
        return lambda u, v: self.P(x, y0 + u, z0 + v)

    def on_xy(self, x0, y0, z):
        return lambda u, v: self.P(x0 + u, y0 + v, z)

    def rect_on(self, m, u, v, w, h, fill, depth, extra=""):
        ps = [m(u, v), m(u + w, v), m(u + w, v + h), m(u, v + h)]
        return f'<polygon points="{self.pts(ps)}" fill="{fill}"{extra}/>'

    def circle_on(self, m, cu, cv, r, fill, n=20, extra=""):
        ps = [m(cu + r * math.cos(2 * math.pi * i / n), cv + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
        return f'<polygon points="{self.pts(ps)}" fill="{fill}"{extra}/>'

    # people
    def person(self, x, y, z=0, vest="orange", hat="yellow", skin=0, tablet=False, arm_up=False,
               depth=None, cls="", hard_hat=True, shirt=None, scale=1.0):
        """A friendly worker, about 1.45 units tall, facing the viewer (+x/+y)."""
        k = scale
        dp = depth if depth is not None else x + y + .5 + z * .02
        with self.group(dp, cls=("person " + cls).strip()):
            pants = PAL["navy"]
            vc = PAL.get(vest, vest)
            self.box(x + .06 * k, y + .12 * k, z, .14 * k, .14 * k, .5 * k, pants, depth=0)
            self.box(x + .26 * k, y + .12 * k, z, .14 * k, .14 * k, .5 * k, pants, depth=.01)
            body = shirt or vc
            self.box(x, y + .06 * k, z + .48 * k, .46 * k, .28 * k, .5 * k, body, depth=1)
            if shirt:  # vest over a shirt: stripe band
                m = self.on_xz(x, y + .34 * k, z + .48 * k)
                self.add(1.1, self.rect_on(m, .04 * k, .05 * k, .38 * k, .4 * k, vc, 0))
            m = self.on_xz(x, y + .34 * k, z + .48 * k)
            self.add(1.2, self.rect_on(m, .0, .16 * k, .46 * k, .05 * k, "#f3f5f9", 0, ' opacity=".85"'))
            # arms
            armc = dark(body, .12)
            if arm_up:
                self.box(x + .46 * k, y + .14 * k, z + .78 * k, .1 * k, .12 * k, .55 * k, armc, depth=1.3)
            else:
                self.box(x + .46 * k, y + .14 * k, z + .5 * k, .1 * k, .12 * k, .44 * k, armc, depth=1.3)
            self.box(x - .1 * k, y + .14 * k, z + .5 * k, .1 * k, .12 * k, .44 * k, armc, depth=.9)
            # head
            hx, hy = self.P(x + .23 * k, y + .2 * k, z + 1.17 * k)
            r = .17 * self.U * k
            self.add(2, f'<rect x="{f(hx - r * .45)}" y="{f(hy + r * .7)}" width="{f(r * .9)}" height="{f(r * .5)}" fill="{SKIN[skin % len(SKIN)]}"/>'
                        f'<circle cx="{f(hx)}" cy="{f(hy)}" r="{f(r)}" fill="{SKIN[skin % len(SKIN)]}"/>')
            if hard_hat:
                hc = PAL.get(hat, hat)
                self.add(2.1, f'<ellipse cx="{f(hx)}" cy="{f(hy - r * .25)}" rx="{f(r * 1.35)}" ry="{f(r * .42)}" fill="{dark(hc, .18)}"/>'
                              f'<path d="M{f(hx - r * 1.02)} {f(hy - r * .3)}A{f(r * 1.02)} {f(r * 1.0)} 0 0 1 {f(hx + r * 1.02)} {f(hy - r * .3)}Z" fill="{hc}"/>'
                              f'<path d="M{f(hx - r * .2)} {f(hy - r * 1.25)}h{f(r * .4)}v{f(r * .95)}h-{f(r * .4)}Z" fill="{light(hc, .3)}" opacity=".7"/>')
            else:
                self.add(2.1, f'<path d="M{f(hx - r)} {f(hy - r * .05)}A{f(r)} {f(r)} 0 0 1 {f(hx + r)} {f(hy - r * .05)}Q{f(hx)} {f(hy - r * .55)} {f(hx - r)} {f(hy - r * .05)}Z" fill="#2a2320"/>')
            if tablet:
                m = self.on_xz(x + .02 * k, y + .5 * k, z + .78 * k)
                self.add(3, f'<g class="tablet">{self.rect_on(m, 0, 0, .42 * k, .3 * k, "#0c0f16", 0)}'
                            f'{self.rect_on(m, .04 * k, .04 * k, .34 * k, .22 * k, PAL["blue"], 0, " class=tablet-glow")}</g>')

    def worker(self, x, y, z=0, vest="orange", hat="yellow", skin=0, pose="stand", flip=False,
               shirt="#3d4a6b", depth=None, cls="", hard_hat=True, hair="#2a2320", k=None):
        """Friendly rounded worker drawn in screen space at a world foot point.
        pose: stand | tablet | point | carry | wave | talk"""
        fx, fy = self.P(x, y, z)
        k = k or self.U * 2.35 / 66
        self._t(fx - 18 * k, fy - 72 * k); self._t(fx + 18 * k, fy + 6 * k)
        vc = PAL.get(vest, vest)
        hc = PAL.get(hat, hat)
        sk = SKIN[skin % len(SKIN)]
        pants = "#323a4f"
        p = []
        p.append('<ellipse cx="0" cy="0" rx="14" ry="5" fill="#000" opacity=".28"/>')
        # legs + boots
        p.append(f'<rect x="1.5" y="-27" width="6.5" height="26" rx="3" fill="{dark(pants, .2)}"/>')
        p.append(f'<rect x="-7.5" y="-26" width="6.5" height="26" rx="3" fill="{pants}"/>')
        p.append('<ellipse cx="5.5" cy="-1" rx="5" ry="2.6" fill="#1a1d24"/><ellipse cx="-4" cy="0" rx="5" ry="2.6" fill="#1f232b"/>')
        armw = 5.2
        def arm(x1, y1, x2, y2, x3=None, y3=None, col=None):
            col = col or dark(vc, .08)
            d = f"M{x1} {y1}L{x2} {y2}" + (f"L{x3} {y3}" if x3 is not None else "")
            hand = (x3, y3) if x3 is not None else (x2, y2)
            return (f'<path d="{d}" stroke="{col}" stroke-width="{armw}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                    f'<circle cx="{hand[0]}" cy="{hand[1]}" r="2.7" fill="{sk}"/>')
        back, front = "", ""
        if pose == "tablet":
            back = arm(9.5, -47, 11, -37, 5, -33)
            front = arm(-9.5, -47, -11, -37, -4, -33)
        elif pose == "point":
            back = arm(9.5, -47, 15, -56, 19, -66)
            front = arm(-9.5, -47, -11.5, -37, -12, -28)
        elif pose == "wave":
            back = arm(9.5, -47, 16, -52, 17, -62)
            front = arm(-9.5, -47, -11.5, -37, -12, -28)
        elif pose == "carry":
            back = arm(9.5, -47, 12, -40, 6, -36)
            front = arm(-9.5, -47, -11, -40, -5, -36)
        elif pose == "talk":
            back = arm(9.5, -47, 13, -38, 17, -42)
            front = arm(-9.5, -47, -11.5, -37, -12, -28)
        else:
            back = arm(9.5, -47, 11.5, -37, 12, -28)
            front = arm(-9.5, -47, -11.5, -37, -12, -28)
        p.append(f'<g class="arm-b">{back}</g>')
        # torso: shirt + vest with reflective band
        p.append(f'<path d="M-10 -25V-44Q-10 -51 -3 -51.5H3Q10 -51 10 -44V-25Q0 -22 -10 -25Z" fill="{shirt}"/>')
        p.append(f'<path d="M-10 -25V-44Q-10 -50 -5.5 -51L-2.5 -51.2L-.6 -38H.6L2.5 -51.2L5.5 -51Q10 -50 10 -44V-25Q0 -22 -10 -25Z" fill="{vc}"/>')
        p.append('<path d="M-10 -34.5H10V-31.5H-10Z" fill="#eef1f6" opacity=".92"/>')
        p.append(f'<path d="M3 -51V-25Q7 -24 10 -25V-44Q10 -50 5.5 -51Z" fill="#000" opacity=".16"/>')
        if pose == "tablet":
            p.append(f'<g class="tablet"><rect x="-8" y="-41" width="15" height="10.5" rx="1.6" fill="#0c0f16" transform="rotate(-8 0 -36)"/>'
                     f'<rect class="tablet-glow" x="-6.6" y="-39.7" width="12.2" height="7.9" rx=".8" fill="{PAL["blue"]}" transform="rotate(-8 0 -36)"/></g>')
        if pose == "carry":
            p.append(f'<g class="carry-item"><rect x="-9" y="-46" width="18" height="9" rx="1" fill="{PAL["wood"]}"/><rect x="-9" y="-46" width="18" height="2.2" fill="{light(PAL["wood"], .25)}"/></g>')
        p.append(f'<g class="arm-f">{front}</g>')
        # head
        p.append(f'<rect x="-2.6" y="-55" width="5.2" height="5" fill="{dark(sk, .12)}"/>')
        p.append(f'<circle cx="0" cy="-61" r="7.6" fill="{sk}"/>')
        p.append(f'<circle cx="-6.6" cy="-60" r="1.7" fill="{dark(sk, .1)}"/>')
        p.append(f'<path d="M1.5 -58.5Q3.5 -56.8 5.5 -58.4" stroke="{dark(sk, .45)}" stroke-width="1" fill="none" stroke-linecap="round"/>')
        p.append(f'<circle cx="2.6" cy="-61.5" r=".95" fill="{dark(sk, .6)}"/><circle cx="5.6" cy="-61.8" r=".95" fill="{dark(sk, .6)}"/>')
        if hard_hat:
            p.append(f'<ellipse cx=".5" cy="-63.4" rx="11.2" ry="2.6" fill="{dark(hc, .2)}"/>')
            p.append(f'<path d="M-8.4 -63.6A8.6 8.8 0 0 1 9 -63.6Z" fill="{hc}"/>')
            p.append(f'<path d="M-1 -72.2Q1 -72.4 2 -72V-63.8H-1Z" fill="{light(hc, .35)}" opacity=".75"/>')
        else:
            p.append(f'<path d="M-8 -61Q-8.5 -70 0 -69.5Q8 -69.5 7.8 -62Q4 -66 -3 -64.5Q-5 -62 -8 -61Z" fill="{hair}"/>')
        tr = f"translate({f(fx)} {f(fy)}) scale({'-' if flip else ''}{f(k * 100) and ('%.3f' % k)} {'%.3f' % k})"
        dp = depth if depth is not None else x + y + .4 + z * .02
        self.add(dp, f'<g class="{("worker " + cls).strip()}"><g transform="{tr}">{"".join(p)}</g></g>')
        return fx, fy - 72 * k

    def label_tag(self, x, y, text, fill, color="#000", size=9, pad=5, cls=""):
        w = len(text) * size * .62 + pad * 2
        h = size + pad * 1.4
        return (f'<g class="{cls}"><rect x="{f(x - w / 2)}" y="{f(y - h / 2)}" width="{f(w)}" height="{f(h)}" rx="3" fill="{fill}"/>'
                f'<text x="{f(x)}" y="{f(y + size * .36)}" text-anchor="middle" font-size="{size}" font-weight="700" letter-spacing=".08em" fill="{color}">{text}</text></g>')

    # ---- clean "floating UI layer" kit -------------------------------------
    def rrect_pts(self, m, u, v, w, h, r, n=5):
        r = min(r, w / 2, h / 2)
        pts = []
        for (cu, cv, a0) in ((u + w - r, v + r, -90), (u + w - r, v + h - r, 0), (u + r, v + h - r, 90), (u + r, v + r, 180)):
            for i in range(n + 1):
                a = math.radians(a0 + 90 * i / n)
                pts.append(m(cu + r * math.cos(a), cv + r * math.sin(a)))
        return pts

    def rr_on(self, m, u, v, w, h, r, fill, extra=""):
        return f'<polygon points="{self.pts(self.rrect_pts(m, u, v, w, h, r))}" fill="{fill}"{extra}/>'

    @staticmethod
    def hull(points):
        pts = sorted(set((round(a, 2), round(b, 2)) for a, b in points))
        if len(pts) < 3:
            return pts
        def cross(o, a, b):
            return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
        lo, up = [], []
        for p in pts:
            while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
                lo.pop()
            lo.append(p)
        for p in reversed(pts):
            while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
                up.pop()
            up.append(p)
        return lo[:-1] + up[:-1]

    def slab(self, x, y, z, w, d, t=.28, top="#ffffff", side="#c7cfe3", r=.45, shadow=True, edge=None, drop=None):
        """Rounded floating plate. Returns (svg, mapper for its top surface)."""
        mt = self.on_xy(x, y, z + t)
        mb = self.on_xy(x, y, z)
        tp = self.rrect_pts(mt, 0, 0, w, d, r)
        bp = self.rrect_pts(mb, 0, 0, w, d, r)
        s = ""
        if shadow:
            dz = drop if drop is not None else 1.1
            sp = self.rrect_pts(lambda u, v: self.Pq(x + u, y + v, z - dz), 0, 0, w, d, r)
            s += f'<polygon class="plate-shadow" points="{self.pts(sp)}" fill="#05070d" opacity=".42" filter="url(#__UID__-soft)"/>'
        s += f'<polygon points="{self.pts(self.hull(tp + bp))}" fill="{side}"/>'
        s += f'<polygon points="{self.pts(tp)}" fill="{top}"' + (f' stroke="{edge}" stroke-width="1"' if edge else "") + "/>"
        return s, mt

    def text_xy(self, x, y, z, text, size=9, fill="#252d43", weight=700, ls=".14em", anchor="start"):
        px, py = self.P(x, y, z)
        return (f'<text transform="matrix({COS:.4f} {SIN} {-COS:.4f} {SIN} {f(px)} {f(py)})" font-size="{size}" '
                f'font-weight="{weight}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}">{text}</text>')

    def avatar(self, sx, sy, hat="yellow", skin=0, ring="#6082fa", r=11, cls="", style="", cursor=False):
        """Round collaborator avatar (hard-hat head) with a tail, in screen space."""
        hc = PAL.get(hat, hat)
        sk = SKIN[skin % len(SKIN)]
        k = r / 11
        self._avn += 1
        cid = f"__UID__-av{self._avn}"
        g = (f'<path d="M0 {f(r + 7 * k)}L{f(-4 * k)} {f(r - 1)}H{f(4 * k)}Z" fill="{ring}"/>'
             f'<circle r="{f(r + 2.2 * k)}" fill="{ring}"/><circle r="{f(r)}" fill="#f4f6fb"/>'
             f'<clipPath id="{cid}"><circle r="{f(r)}"/></clipPath>'
             f'<g clip-path="url(#{cid})">'
             f'<rect x="{f(-7 * k)}" y="{f(4 * k)}" width="{f(14 * k)}" height="{f(12 * k)}" rx="{f(5 * k)}" fill="{ring}" opacity=".9"/>'
             f'<circle cy="{f(-.5 * k)}" r="{f(5.4 * k)}" fill="{sk}"/>'
             f'<ellipse cy="{f(-3.6 * k)}" rx="{f(8 * k)}" ry="{f(1.9 * k)}" fill="{dark(hc, .2)}"/>'
             f'<path d="M{f(-6 * k)} {f(-3.8 * k)}A{f(6 * k)} {f(6.2 * k)} 0 0 1 {f(6.2 * k)} {f(-3.8 * k)}Z" fill="{hc}"/></g>')
        if cursor:
            g += f'<path d="M{f(r * .7)} {f(r * .7)}l9 4-4 1.4-1.6 4z" fill="#fff" stroke="#252d43" stroke-width="1"/>'
        self._t(sx - r - 4, sy - r - 4); self._t(sx + r + 4, sy + r + 9)
        return f'<g class="avatar {cls}" style="{style}"><g transform="translate({f(sx)} {f(sy)})">{g}</g></g>'

    def render(self, w, h, cls, extra="", pad=14, fit=True, uid="iso", under=None):
        body = self.root.render().replace("__UID__", uid)
        vb = f"0 0 {w} {h}"
        if fit:
            x0, y0, x1, y1 = self.bb
            x0 -= pad; y0 -= pad; x1 += pad; y1 += pad
            bw, bh = x1 - x0, y1 - y0
            ar = w / h
            if bw / bh > ar:
                nh = bw / ar; y0 -= (nh - bh) / 2; bh = nh
            else:
                nw = bh * ar; x0 -= (nw - bw) / 2; bw = nw
            vb = f"{f(x0)} {f(y0)} {f(bw)} {f(bh)}"
        else:
            x0, y0, bw, bh = 0, 0, w, h
        defs = (f'<defs><filter id="{uid}-soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter>'
                f'<linearGradient id="{uid}-cardg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e9eefa"/></linearGradient>'
                f'<linearGradient id="{uid}-darkg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a3352"/><stop offset="1" stop-color="#181d2e"/></linearGradient>'
                f'<linearGradient id="{uid}-sideg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#dfe5f2"/><stop offset="1" stop-color="#b9c3da"/></linearGradient></defs>')
        if under:
            body = under(x0, y0, bw, bh) + body
        body = defs + body
        return (f'<svg class="iso {cls}" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" '
                f'focusable="false" aria-hidden="true"{extra}>{body}</svg>')
