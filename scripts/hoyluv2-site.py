"""Draw the construction site for Hoylu V2 (laur3n.net/hoyluv2, also /hoylu2).

WHAT THIS MAKES
    V2 is V1's page (/hoylu/) told across the whole life of the project, from
    Marius's customer-journey document: pre-design, schematic design, detailed
    design (with tender and GC bid alongside), construction and client
    handover. It keeps V1's drawing, crews, machines, cards and story, and
    adds the stages before and after construction to the SAME site:

        #v2-hero-sheet   a blueprint and a small massing model on the ground
                         (the hero shows every stage of the one project)
        #v2-concept      site boundary, concept sketches and sticky notes on
                         the plot before anything is built (chapter 1, beat 0)
        #v2-people       the owner, architects and engineers around them
        #v2-mass         the schematic massing model (chapter 2, beat 0)
        #v2-mep          services in the exploded design model (chapter 2, 1-2)
        #v2-views        whiteboard, kanban, design pull plan, phase plan,
                         look-ahead and weekly plan: same tasks (chapter 2)
        #v2-tender       tender package branching to bidder workspaces, and
                         the GC's proposal coming back to the owner (chapter 2)
        #v2-plaza, #v2-finish   the finished building's plaza, trees, canopy,
                         roof plant, inspection pins and walkthrough (chapter 6)
        #v2-kanban       handover issues moving to Done (chapter 6)

    Chapters 1, 2 and 6 have three beats each (data-sub="0|1|2" on the stage,
    set by script.js from how far the chapter has scrolled). styles.css §16
    says what each beat shows.

    Everything of V1's comes from scripts/hoylu-site.py, imported here: change
    the site there and both versions follow. This script writes only V2 files.

HOW TO RUN (from the repo root)
    python3 scripts/hoyluv2-site.py
    It rewrites svg.site and svg.close-site in public/hoyluv2/index.html, and
    public/hoyluv2/img/machines.svg.
"""
import importlib.util
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "public" / "hoyluv2" / "index.html"
MACHINES = ROOT / "public" / "hoyluv2" / "img" / "machines.svg"

spec = importlib.util.spec_from_file_location("v1", ROOT / "scripts" / "hoylu-site.py")
v1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v1)                 # builds V1's drawing in memory only; writes nothing
v1.MACHINES_FILE = "/hoyluv2/img/machines.svg?v=1"   # V2's own copy of the machines

iso, box, poly, line, g, figure = v1.iso, v1.box, v1.poly, v1.line, v1.g, v1.figure
TOP, LEFT, RIGHT, EDGE, EDGE_SOFT, GRID, GLASS = v1.TOP, v1.LEFT, v1.RIGHT, v1.EDGE, v1.EDGE_SOFT, v1.GRID, v1.GLASS
BLUE, CORAL, YELLOW, MINT, LAVENDER, PALE, GREEN = v1.BLUE, v1.CORAL, v1.YELLOW, v1.MINT, v1.LAVENDER, v1.PALE, v1.GREEN
UI_BG, UI_COL, UI_PANEL, UI_HEAD, UI_LINE, UI_MUTED = v1.UI_BG, v1.UI_COL, v1.UI_PANEL, v1.UI_HEAD, v1.UI_LINE, v1.UI_MUTED
UI_BLUE, UI_GREEN, UI_CORAL, COMMITTED = v1.UI_BLUE, v1.UI_GREEN, v1.UI_CORAL, v1.COMMITTED
BX, BY, BW, BD, FH = v1.BX, v1.BY, v1.BW, v1.BD, v1.FH
SX, SY, SW, SH = v1.SX, v1.SY, v1.SW, v1.SH
CHIP, tint = v1.CHIP, v1.tint
TOPZ = 4 * FH + .45                        # the roof slab's top


def P(x, y, z=0):
    a, b = iso(x, y, z)
    return f"{a:.1f},{b:.1f}"


def path(points, stroke=EDGE, sw=1, fill="none", extra=""):
    return f'<path d="M{" L".join(P(*p) for p in points)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def flat(x, y, w, h, z=0):
    """A rectangle lying flat on the ground (or at height z)."""
    return [(x, y, z), (x + w, y, z), (x + w, y + h, z), (x, y + h, z)]


def text(x, y, s, size=10, fill="#fff", weight=700, anchor="start", cls=""):
    k = f' class="{cls}"' if cls else ""
    return f'<text{k} x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>'


def panel(x, y, w, h, title="", head=18, size=9.5):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{UI_PANEL}" stroke="{UI_LINE}" stroke-width="1"/>']
    if title:
        out.append(f'<path d="M{x} {y + head} V{y + 4} a4 4 0 0 1 4 -4 H{x + w - 4} a4 4 0 0 1 4 4 V{y + head} Z" fill="{UI_HEAD}"/>')
        out.append(text(x + 7, y + head - 5.5, title, size))
    return "".join(out)


def chip(x, y, w, cid, h=7, live=False):
    """A task in a mini board: the trade's tint with its tab, like V1's plan board."""
    c = CHIP[cid]
    o = (f'<rect x="{x - 1.6}" y="{y - 1.6}" width="{w + 3.2}" height="{h + 3.2}" rx="2.6" fill="none" stroke="#fff" stroke-width="1.3" class="live"/>' if live else "")
    return (o + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="{tint(c, .45)}"/>'
            f'<rect x="{x}" y="{y}" width="2.6" height="{h}" rx="1" fill="{c}"/>')


# =============================================================================
# The hero: every stage of the one project at once
# =============================================================================
def layer_hero_sheet():
    """A blueprint of the building lying on the plot, with the architect's
    massing model on it: the design stages beside the live site."""
    x0, y0, w, h = 22.6, .5, 9.4, 6.4          # the back-right of the plot, clear of the building and crews
    p = [poly(flat(x0, y0, w, h, .03), fill="#3a4f9c", stroke="#c9d4ff", sw=1.6)]
    p.append(poly(flat(x0 + .4, y0 + .4, w - .8, h - .8, .04), fill="none", stroke="#9fb1f5", sw=1))
    for k in range(1, 9):                                                   # the drafting grid
        p.append(line((x0 + .4 + k * (w - .8) / 9, y0 + .4, .04), (x0 + .4 + k * (w - .8) / 9, y0 + h - .4, .04), stroke="#5f74c4", sw=.6))
    # the plan: the building's outline, its two walls and room grid
    bx, by, bw, bd = x0 + 1, y0 + 1.1, 4.6, 3.4
    p.append(poly(flat(bx, by, bw, bd, .05), fill="#46589f", stroke="#eef1ff", sw=2))
    p.append(line((bx + bw / 2, by, .05), (bx + bw / 2, by + bd, .05), stroke="#eef1ff", sw=1.4))
    p.append(line((bx, by + bd / 2, .05), (bx + bw, by + bd / 2, .05), stroke="#eef1ff", sw=1.4))
    p += [line((bx + k, by - .5, .05), (bx + k, by - .1, .05), stroke="#c9d4ff", sw=1) for k in (0, bw / 2, bw)]   # dimension ticks
    p.append(line((bx, by - .3, .05), (bx + bw, by - .3, .05), stroke="#c9d4ff", sw=1))
    p.append(poly(flat(x0 + w - 2.6, y0 + h - 1.6, 2.2, 1.2, .05), fill="none", stroke="#c9d4ff", sw=1.2))    # title block
    # the massing model standing on the sheet
    p.append(box(x0 + 6.4, y0 + 1.4, .05, 2.2, 1.7, 2.8, top="#56649e", left="#3e4a7a", right="#323d66", sw=.8))
    p += [line((x0 + 6.4, y0 + 3.1, z), (x0 + 8.6, y0 + 3.1, z), stroke=EDGE_SOFT, sw=.6) for z in (.75, 1.45, 2.15)]
    return g("".join(p), id_="v2-hero-sheet")


# =============================================================================
# Pre-design: the plot before anything is built
# =============================================================================
def layer_concept():
    p = []
    # the site boundary, staked out
    sx0, sy0, sx1, sy1 = BX - 2.5, BY - 2, BX + BW + 2.5, BY + BD + 2.5
    p.append(poly(flat(sx0, sy0, sx1 - sx0, sy1 - sy0, .03), fill="none", stroke=CORAL, sw=1.2, extra='stroke-dasharray="6 4"'))
    for x, y in ((sx0, sy0), (sx1, sy0), (sx1, sy1), (sx0, sy1)):
        p.append(line((x, y, 0), (x, y, 1.6), stroke=EDGE, sw=1.2))
        p.append(poly([(x, y, 1.6), (x + 1, y, 1.35), (x, y, 1.1)], fill=CORAL))
    # three concept sketches on drafting sheets, a little askew
    def sheet(x, y, w, h, sk):
        q = [poly(flat(x, y, w, h, .04), fill="#e6ebf7", extra='fill-opacity=".12"', stroke="#c9d4ff", sw=.9)]
        return "".join(q) + sk
    # 1 · a floor-plan sketch: wobbly outline and rooms
    a = (BX + .2, BY + .4)
    wob = [(a[0] + .4, a[1] + .5), (a[0] + 4.8, a[1] + .3), (a[0] + 5, a[1] + 3.6), (a[0] + .5, a[1] + 3.8), (a[0] + .35, a[1] + .6)]
    sk1 = path([(x, y, .06) for x, y in wob], stroke="#c9d4ff", sw=1.2)
    sk1 += path([(a[0] + 2.6, a[1] + .4, .06), (a[0] + 2.7, a[1] + 3.7, .06)], stroke="#c9d4ff", sw=.8)
    sk1 += path([(a[0] + .5, a[1] + 2.1, .06), (a[0] + 4.9, a[1] + 2, .06)], stroke="#c9d4ff", sw=.8)
    p.append(sheet(a[0], a[1], 5.4, 4.3, sk1))
    # 2 · a massing idea: a curved form, hatched
    b = (BX + 6.4, BY + .2)
    curve = [(b[0] + .5 + 4.4 * t, b[1] + 3.6 - 2.6 * (t * (1 - t)) * 4 * .6 - 1.2 * t, .06) for t in [k / 10 for k in range(11)]]
    sk2 = path(curve, stroke="#c9d4ff", sw=1.2) + path([(b[0] + .5, b[1] + 3.6, .06), (b[0] + 4.9, b[1] + 3.6, .06)], stroke="#c9d4ff", sw=1)
    sk2 += "".join(path([(b[0] + .9 + k * .7, b[1] + 3.5, .06), (b[0] + 1.4 + k * .7, b[1] + 2.7, .06)], stroke="#8ea5fc", sw=.6) for k in range(5))
    p.append(sheet(b[0], b[1], 5.4, 4.2, sk2))
    # 3 · options side by side: two plan outlines and an arrow
    c = (BX + 2.8, BY + 5)
    sk3 = poly(flat(c[0] + .5, c[1] + .6, 2.2, 2.6, .06), fill="none", stroke="#c9d4ff", sw=1)
    sk3 += poly([(c[0] + 3.6, c[1] + .6, .06), (c[0] + 6.4, c[1] + .6, .06), (c[0] + 6.4, c[1] + 3.2, .06), (c[0] + 4.6, c[1] + 3.2, .06), (c[0] + 3.6, c[1] + 2.2, .06)],
                fill="none", stroke="#c9d4ff", sw=1)
    sk3 += path([(c[0] + 2.9, c[1] + 1.9, .06), (c[0] + 3.4, c[1] + 1.9, .06)], stroke=YELLOW, sw=1.2)
    p.append(sheet(c[0], c[1], 7, 3.8, sk3))
    # sticky notes, in Hoylu's chip colours
    notes = [(BX + 4.6, BY + 3.6, YELLOW), (BX + 5.4, BY + 4.1, CORAL), (BX + 10.6, BY + 4.4, MINT), (BX + 11.3, BY + 4.9, YELLOW),
             (BX + 1, BY + 8.6, BLUE), (BX + 9.9, BY + 8.4, LAVENDER), (BX + 10.6, BY + 8.9, CORAL)]
    for x, y, col in notes:
        p.append(poly(flat(x, y, .8, .8, .07), fill=col, extra='fill-opacity=".9"'))
        p.append(line((x + .15, y + .3, .08), (x + .6, y + .3, .08), stroke="#1b2134", sw=.5, extra='opacity=".5"'))
    return g("".join(p), id_="v2-concept")


def layer_people_design():
    """Owner, architects and engineers developing the idea around the plot."""
    crew = (figure("tablet", BX + 1.2, BY + BD + 2.2, height=64, id_="v2-owner")
            + figure("tablet", BX + 3, BY + BD + 3.2, height=64, flip=True)
            + figure("tablet", BX + BW + 1.6, BY + 6, height=64, flip=True)
            + figure("tablet", BX + BW + 2.4, BY + 8.2, height=64))
    return g(crew, id_="v2-people")


# =============================================================================
# Schematic and detailed design: the model develops
# =============================================================================
def layer_mass():
    """The schematic massing model: the building's envelope as one block,
    floor lines drawn on it."""
    p = [box(BX, BY, 0, BW, BD, TOPZ, top="#46538a", left="#323d66", right="#283152", sw=1.1)]
    for lv in range(1, 5):
        z = lv * FH
        p.append(line((BX, BY + BD, z), (BX + BW, BY + BD, z), stroke=EDGE_SOFT, sw=.7))
        p.append(line((BX + BW, BY, z), (BX + BW, BY + BD, z), stroke=EDGE_SOFT, sw=.7))
    p.append(poly(flat(BX + 1, BY + 1, BW - 2, BD - 2, TOPZ), fill="none", stroke=LAVENDER, sw=.8, extra='stroke-dasharray="3 3"'))
    return g("".join(p), id_="v2-mass")


def layer_mep():
    """Services through the exploded design model: a riser and, on each
    floor, ducts (yellow), pipes (mint) and power (blue). One group per floor
    so each moves with its floor (styles.css §16 copies V1's explode)."""
    out = []
    rx, ry = BX + 5.6, BY + 3.6
    for lv in range(5):
        z = lv * FH + .5
        q = [box(rx, ry, lv * FH + .45, 1, 1, .2, top=YELLOW, left=YELLOW, right=YELLOW, stroke=YELLOW, sw=.6)]   # the shaft opening
        if lv < 4:
            q.append(path([(rx + .5, ry + .5, z + .3), (BX + BW - .8, ry + .5, z + .3), (BX + BW - .8, BY + 1, z + .3)], stroke=YELLOW, sw=2.2))
            q.append(path([(rx + .5, ry + .5, z + .2), (rx + .5, BY + BD - .8, z + .2), (BX + 1, BY + BD - .8, z + .2)], stroke=MINT, sw=1.6))
            q.append(path([(BX + .8, BY + .8, z + .15), (BX + BW - .8, BY + .8, z + .15)], stroke=BLUE, sw=1.2, extra='stroke-dasharray="3 2"'))
        out.append(g("".join(q), cls=f"mep lv{lv}"))
    return g("".join(out), id_="v2-mep")


# =============================================================================
# Every way you plan: the same tasks in six views
# =============================================================================
def layer_views():
    x0, y0 = SX, SY
    p = [f'<rect x="{x0}" y="{y0}" width="{SW}" height="{SH}" rx="6" fill="{UI_COL}" stroke="{UI_LINE}" stroke-width="1.2"/>',
         f'<path d="M{x0} {y0 + 30} V{y0 + 6} a6 6 0 0 1 6 -6 H{x0 + SW - 6} a6 6 0 0 1 6 6 V{y0 + 30} Z" fill="{UI_BG}"/>',
         text(x0 + 14, y0 + 20, "Project workspace · same tasks, every view", 12)]
    w, h, gx, gy = 101, 100, 6, 8
    views = ["Whiteboard", "Kanban", "Design pull plan", "Phase plan", "Look-ahead", "Weekly work plan"]
    for k, name in enumerate(views):
        x, y = x0 + 10 + (k % 3) * (w + gx), y0 + 40 + (k // 3) * (h + gy)
        q = [panel(x, y, w, h, name, head=17, size=8.6)]
        ix, iy = x + 7, y + 25
        if k == 0:     # sticky notes and a sketch
            for i, cid in enumerate(("c1", "c2", "c3", "c4", "c5")):
                nx, ny = ix + (i % 3) * 28, iy + (i // 3) * 30
                q.append((f'<rect x="{nx - 1.6}" y="{ny - 1.6}" width="25.2" height="25.2" rx="2.6" fill="none" stroke="#fff" stroke-width="1.3" class="live"/>' if cid == "c3" else "")
                         + f'<rect x="{nx}" y="{ny}" width="22" height="22" rx="1.5" fill="{tint(CHIP[cid], .25)}"/>'
                         + f'<rect x="{nx + 4}" y="{ny + 8}" width="13" height="2" rx="1" fill="#1b2134" opacity=".45"/>')
            q.append(f'<path d="M{ix + 58} {iy + 40} q8 -12 18 -2 t18 -4" fill="none" stroke="{LAVENDER}" stroke-width="1.2"/>')
        elif k == 1:   # three columns of cards
            for c in range(3):
                q.append(f'<rect x="{ix + c * 29}" y="{iy}" width="26" height="66" rx="2" fill="{UI_COL}"/>')
            for c, cid, r in ((0, "c4", 0), (0, "c6", 1), (1, "c3", 0), (1, "c2", 1), (2, "c1", 0)):
                q.append(chip(ix + c * 29 + 3, iy + 4 + r * 12, 20, cid, h=8, live=cid == "c3"))
        elif k == 2:   # pulled back from a milestone
            mx = ix + 82
            q.append(f'<path d="M{mx} {iy + 2} l5 5 l-5 5 l-5 -5 z" fill="{YELLOW}"/>')
            for i, cid in enumerate(("c5", "c3", "c1")):
                q.append(chip(mx - 30 - i * 24, iy + 18 + i * 14, 26, cid, h=9, live=cid == "c3"))
            q.append(f'<path d="M{ix + 62} {iy + 41} h6 v-14 h4 M{ix + 38} {iy + 55} h6 v-14 h4" fill="none" stroke="{LAVENDER}" stroke-width=".8" stroke-dasharray="2 2"/>')
        elif k == 3:   # phases with tasks under them
            for i, col in enumerate(("#c9c4fb", UI_BLUE, "#89f3f5")):
                q.append(f'<rect x="{ix + i * 29}" y="{iy}" width="27" height="6" rx="3" fill="{col}"/>')
            for i, cid in enumerate(("c1", "c3", "c5", "c6")):
                q.append(chip(ix + 4 + i * 18, iy + 14 + i * 11, 30, cid, live=cid == "c3"))
        elif k == 4:   # weeks across, bars
            for i in range(1, 4):
                q.append(f'<line x1="{ix + i * 22}" y1="{iy}" x2="{ix + i * 22}" y2="{iy + 66}" stroke="{UI_HEAD}" stroke-width=".7" stroke-dasharray="2 2"/>')
            for i, (cid, a, ww) in enumerate((("c1", 0, 30), ("c2", 18, 28), ("c3", 30, 34), ("c4", 42, 30), ("c5", 56, 30))):
                q.append(chip(ix + a, iy + 4 + i * 12, ww, cid, live=cid == "c3"))
        else:          # this week, day by day, with check boxes
            for i in range(5):
                q.append(text(ix + 4 + i * 17, iy + 6, "MTWTF"[i], 7, UI_MUTED, 600))
            for i, (cid, d) in enumerate((("c1", 0), ("c3", 1), ("c4", 2), ("c5", 3))):
                q.append(chip(ix + 2 + d * 17, iy + 14 + i * 13, 34, cid, live=cid == "c3"))
                q.append(f'<rect x="{ix + 80}" y="{iy + 14 + i * 13}" width="6" height="6" rx="1" fill="none" stroke="{UI_MUTED}" stroke-width=".8"/>')
            q.append(f'<path d="M{ix + 81} {iy + 17} l1.5 1.5 l3 -3.5" fill="none" stroke="{UI_GREEN}" stroke-width="1.2"/>')
        p.append(g("".join(q), cls=f"v2-view v{k}"))
    return g("".join(p), id_="v2-views")


def layer_tender():
    """Tender and GC bid, branching off the design work: the owner's tender
    package goes out to three bidder workspaces (beat 0); a general
    contractor's proposal comes back with drawings, schedule and model (beat 1)."""
    p = []
    # the tender package
    tx, ty = SX, SY + SH + 26
    t = [panel(tx, ty, 104, 76, "Tender package", 17, 8.6)]
    t.append(f'<rect x="{tx + 8}" y="{ty + 24}" width="34" height="42" rx="2" fill="#2b3a6e" stroke="{LAVENDER}" stroke-width=".8"/>'
             f'<rect x="{tx + 13}" y="{ty + 30}" width="24" height="16" fill="none" stroke="#c9d4ff" stroke-width=".7"/>'
             f'<line x1="{tx + 25}" y1="{ty + 30}" x2="{tx + 25}" y2="{ty + 46}" stroke="#c9d4ff" stroke-width=".6"/>')
    t += [chip(tx + 50, ty + 26 + i * 11, 44 - i * 6, cid) for i, cid in enumerate(("c1", "c3", "c5", "c6"))]
    p.append(g("".join(t), cls="tn-package"))
    # three bidder workspaces, each a copy of the package's schedule
    bids = []
    for i, name in enumerate(("Bidder A", "Bidder B", "Bidder C")):
        bx, by = tx + 150, ty - 14 + i * 38
        bids.append(f'<path d="M{tx + 104} {ty + 38} C{tx + 128} {ty + 38} {tx + 124} {by + 16} {bx} {by + 16}" fill="none" stroke="{LAVENDER}" stroke-width="1" stroke-dasharray="3 3" class="tn-line"/>')
        bids.append(panel(bx, by, 84, 32, name, 13, 7.6))
        bids += [chip(bx + 6 + j * 25, by + 19, 21, cid, h=6) for j, cid in enumerate(("c1", "c3", "c5"))]
    p.append(g("".join(bids), cls="tn-bidders"))
    # the general contractor's proposal back to the owner
    gx, gy = tx + 252, ty - 22
    q = [panel(gx, gy, 118, 104, "GC proposal", 17, 8.6)]
    q.append(f'<rect x="{gx + 7}" y="{gy + 24}" width="34" height="30" rx="2" fill="#2b3a6e" stroke="{LAVENDER}" stroke-width=".8"/>'
             f'<rect x="{gx + 11}" y="{gy + 29}" width="26" height="20" fill="none" stroke="#c9d4ff" stroke-width=".7"/>')
    q += [chip(gx + 48, gy + 25 + i * 10, 30 + i * 7, cid, h=6) for i, cid in enumerate(("c1", "c3", "c4"))]
    # a small model of the building in the proposal
    mx, my = gx + 30, gy + 92
    for k in range(3):
        yy = my - k * 8
        q.append(f'<path d="M{mx - 18} {yy - 5} L{mx} {yy - 14} L{mx + 18} {yy - 5} L{mx} {yy + 4} Z" fill="#46538a" stroke="{EDGE}" stroke-width=".7"/>')
    q.append(f'<path d="M{gx + 104} {gy + 82} h-46" fill="none" stroke="{GREEN}" stroke-width="1.2" marker-end="url(#v2-arrow)"/>')
    q.append(f'<path d="M{gx + 4} {gy + 70} C{gx - 40} {gy + 70} {tx + 60} {ty + 118} {tx + 52} {ty + 80}" fill="none" stroke="{GREEN}" stroke-width="1.2" stroke-dasharray="3 3" marker-end="url(#v2-arrow)" class="tn-line"/>')
    p.append(g("".join(q), cls="tn-proposal"))
    return g("".join(p), id_="v2-tender")


# =============================================================================
# Client handover
# =============================================================================
def layer_plaza():
    p = [poly([(BX - 1.5, BY + BD, .02), (BX + BW + 1.6, BY + BD, .02), (BX + BW + 1.6, BY + BD + 4.6, .02), (BX - 1.5, BY + BD + 4.6, .02)],
              fill="#38446f", stroke=EDGE_SOFT, sw=.7)]
    p += [line((x, BY + BD, .03), (x, BY + BD + 4.6, .03), stroke=EDGE_SOFT, sw=.5) for x in range(int(BX), int(BX + BW + 2), 2)]
    return g("".join(p), id_="v2-plaza")


def tree(x, y, r=1.1, h=2.4):
    (bx, by), (tx, ty) = iso(x, y, 0), iso(x, y, h)
    rr = r * v1.S
    return (f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="{rr * .8:.1f}" ry="{rr * .4:.1f}" fill="#0b0e17" opacity=".3"/>'
            f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{EDGE}" stroke-width="1"/>'
            f'<circle cx="{tx:.1f}" cy="{ty - rr * .6:.1f}" r="{rr:.1f}" fill="{LEFT}" stroke="{EDGE}" stroke-width="1"/>'
            f'<path d="M{tx - rr * .55:.1f} {ty - rr * .85:.1f}a{rr * .6:.1f} {rr * .6:.1f} 0 0 1 {rr * .7:.1f} -{rr * .55:.1f}" fill="none" stroke="{LAVENDER}" stroke-width="1" opacity=".7"/>')


PINS = [("pin-a", (BX + 3, BY + BD + .02, FH + 1.6)), ("pin-b", (BX + BW + .02, BY + 3, 3 * FH + 1.6)), ("pin-c", (BX + 8.5, BY + BD + .02, 2 * FH + 1.6))]


def layer_finish():
    p = []
    ex = BX + 4.4                                                            # entrance on the front-left face
    p.append(poly([(ex, BY + BD + .03, .45), (ex + 3, BY + BD + .03, .45), (ex + 3, BY + BD + .03, 2.6), (ex, BY + BD + .03, 2.6)], fill="#2b3452", stroke=EDGE, sw=.9))
    p.append(box(ex - .4, BY + BD, 2.7, 3.8, 1.8, .22, top=TOP, sw=.9))                                   # canopy
    p.append(box(BX + 2, BY + 1.5, TOPZ, 3, 2.2, .9, sw=.9))                                              # roof plant
    p.append(box(BX + 7.5, BY + 4.5, TOPZ, 2.4, 2.4, .6, sw=.9))
    p.append(box(BX, BY, TOPZ, BW, .25, .6, top="#56649e", sw=.7) + box(BX + BW - .25, BY, TOPZ, .25, BD, .6, top="#56649e", sw=.7))   # parapet
    p.append(box(BX, BY + BD - .25, TOPZ, BW, .25, .6, top="#56649e", sw=.7) + box(BX, BY, TOPZ, .25, BD, .6, top="#56649e", sw=.7))
    trees = "".join(tree(x, y) for x, y in ((BX - .6, BY + BD + 3.2), (BX + BW + .9, BY + BD + 3.4), (BX + BW + 3, BY + 2.2), (BX - 2.4, BY + 3)))
    # inspection issues pinned where they are on the building
    pins = "".join(f'<g class="pin {pid}"><circle cx="{iso(*pt)[0]:.1f}" cy="{iso(*pt)[1]:.1f}" r="7" class="pin-halo"/>'
                   f'<circle cx="{iso(*pt)[0]:.1f}" cy="{iso(*pt)[1]:.1f}" r="3.6" class="pin-dot" stroke="{UI_BG}" stroke-width="1.2"/></g>' for pid, pt in PINS)
    # the owner and the general contractor walking it through together
    walk = g(figure("tablet", ex + .6, BY + BD + 2.6, height=64) + figure("tablet", ex + 2.2, BY + BD + 3.3, height=64, flip=True), id_="v2-walk")
    return g("".join(p) + trees + pins + walk, id_="v2-finish")


ISSUES = [  # (name, column at beat 1: 0 open, 1 in progress, 2 done)
    ("Fire alarm test", 0), ("Door hardware · L2", 0), ("HVAC balancing", 1), ("Roof membrane", 1), ("Elevator inspection", 2),
]


def layer_kanban():
    x0, y0 = SX, SY
    p = [f'<rect x="{x0}" y="{y0}" width="{SW}" height="{SH}" rx="6" fill="{UI_COL}" stroke="{UI_LINE}" stroke-width="1.2"/>',
         f'<path d="M{x0} {y0 + 30} V{y0 + 6} a6 6 0 0 1 6 -6 H{x0 + SW - 6} a6 6 0 0 1 6 6 V{y0 + 30} Z" fill="{UI_BG}"/>',
         text(x0 + 14, y0 + 20, "Handover · inspections and issues", 12)]
    cw = 102
    cols = [("Open", UI_CORAL), ("In progress", COMMITTED), ("Done", UI_GREEN)]
    for c, (name, col) in enumerate(cols):
        cx = x0 + 10 + c * (cw + 6)
        p.append(f'<rect x="{cx}" y="{y0 + 40}" width="{cw}" height="{SH - 50}" rx="4" fill="{UI_PANEL}"/>')
        p.append(f'<circle cx="{cx + 10}" cy="{y0 + 53}" r="3.2" fill="{col}"/>' + text(cx + 18, y0 + 56.5, name, 9))
    slot = {0: 0, 1: 0, 2: 0}
    for i, (name, c) in enumerate(ISSUES):
        k = slot[c]; slot[c] += 1
        x, y = x0 + 16 + c * (cw + 6), y0 + 66 + k * 34
        done_x, done_y = x0 + 16 + 2 * (cw + 6), y0 + 66 + i * 34
        st = (UI_CORAL, COMMITTED, UI_GREEN)[c]
        p.append(f'<g class="iss iss-{i}" style="--dx:{done_x - x}px;--dy:{done_y - y}px">'
                 f'<rect x="{x}" y="{y}" width="{cw - 12}" height="28" rx="3" fill="#f1f3fa"/>'
                 f'<rect class="iss-st" x="{x}" y="{y}" width="4" height="28" rx="1.5" fill="{st}"/>'
                 + text(x + 9, y + 12, name, 8, "#1b2134", 700)
                 + f'<rect x="{x + 9}" y="{y + 17}" width="{(cw - 30) * .6:.0f}" height="3" rx="1.5" fill="#1b2134" opacity=".25"/></g>')
    # the open fire-alarm issue is pinned on the building (pin-a)
    a = iso(*PINS[0][1])
    p.append(f'<path class="iss-link" d="M{x0 + 16 + cw - 12} {y0 + 80} C{x0 + 200} {y0 + 160} {a[0] - 80} {a[1] - 60} {a[0]} {a[1]}" fill="none" stroke="{CORAL}" stroke-width="1.1" stroke-dasharray="3 3"/>')
    return g("".join(p), id_="v2-kanban")


# =============================================================================
# Assemble
# =============================================================================
EXTRA_DEFS = (f'<marker id="v2-arrow" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
              f'<path d="M0 0 L8 4 L0 8 z" fill="{GREEN}"/></marker>')

ANCHORS = dict(v1.ANCHORS)
ANCHORS.update({
    "sketch": [round(iso(BX + 2.6, BY + 2.4, 0)[0], 1), round(iso(BX + 2.6, BY + 2.4, 0)[1], 1)],
    "boundary": [round(iso(BX + BW + 2.5, BY - 2, 1.6)[0], 1), round(iso(BX + BW + 2.5, BY - 2, 1.6)[1], 1)],
    "plans": [round(iso(BX + BW, BY, 0)[0], 1), round(iso(BX + BW, BY, 0)[1] - 172, 1)],
    "mass": [round(iso(BX + BW, BY, TOPZ)[0], 1), round(iso(BX + BW, BY, TOPZ)[1], 1)],
    "mep": [round(iso(BX + BW, BY + 1, 2 * FH)[0], 1), round(iso(BX + BW, BY + 1, 2 * FH)[1] - 112, 1)],
    "tender": [SX + 52, SY + SH + 26],
    "gcbid": [SX + 252 + 59, SY + SH + 4],
    "walk": [round(iso(BX + 5.6, BY + BD + 3, 4.8)[0], 1), round(iso(BX + 5.6, BY + BD + 3, 4.8)[1], 1)],
    "pins": [round(iso(*PINS[1][1])[0], 1), round(iso(*PINS[1][1])[1], 1)],
    "handover": [SX + SW / 2, SY],
})
BLUEPRINT = {"layouts": v1.LAYOUTS, "anchors": ANCHORS, "card": [v1.CARD_W, v1.CARD_H]}


def build_site():
    defs = v1.defs().replace("</defs>", EXTRA_DEFS + "</defs>")
    layers = [
        defs, v1.layer_ground(), layer_plaza(), layer_hero_sheet(), layer_concept(),
        v1.layer_shadows(), v1.layer_pour(), v1.layer_pour_stop(),
        v1.crane("crane-a", 5, 3, 22, 13, 4),
        layer_mass(), v1.layer_building(), layer_mep(), v1.layer_progress(), layer_finish(),
        v1.crane("crane-b", 27, 12, 16, 8, 3, trolley=.5),
        v1.layer_trailer(), v1.layer_trailer_board(), v1.layer_vehicles(), v1.layer_people(), layer_people_design(),
        v1.layer_phone(), v1.layer_weather(), v1.layer_sheet(), layer_views(), layer_tender(), layer_kanban(),
        v1.layer_signal(), v1.layer_room_pins(), v1.layer_cards(), v1.layer_cursors(),
    ]
    svg = (f'<svg class="site" viewBox="0 0 {v1.W} {v1.H}" xmlns="http://www.w3.org/2000/svg" focusable="false" aria-hidden="true" '
           f'font-family="Montserrat, system-ui, sans-serif" data-blueprint=\'{json.dumps(BLUEPRINT, separators=(",", ":"))}\'>'
           + "".join(layers) + "</svg>")
    return tidy(svg)


def build_closing():
    """The finished building on its own plot, for the closing section."""
    x0, y0, w, d = BX - 4, BY - 3, BW + 8, BD + 9.5
    plot = [poly(flat(x0, y0, w, d), fill=v1.GROUND, stroke=EDGE_SOFT, sw=1),
            poly([(x0, y0 + d, 0), (x0 + w, y0 + d, 0), (x0 + w, y0 + d, -1.2), (x0, y0 + d, -1.2)], fill=v1.GROUND_L),
            poly([(x0 + w, y0, 0), (x0 + w, y0 + d, 0), (x0 + w, y0 + d, -1.2), (x0 + w, y0, -1.2)], fill=v1.GROUND_R)]
    plot += [line((i, y0, 0), (i, y0 + d, 0), stroke=GRID, sw=.6) for i in range(int(x0) + 2, int(x0 + w), 2)]
    plot += [line((x0, j, 0), (x0 + w, j, 0), stroke=GRID, sw=.6) for j in range(int(y0) + 2, int(y0 + d), 2)]
    inner = ("".join(plot) + layer_plaza() + v1.shadow(BX, BY, BW, BD, 7) + v1.layer_building() + v1.layer_progress() + layer_finish())
    inner = re.sub(r'\bid="([^"]+)"', r'id="cl-\1"', inner)
    left, right = iso(x0, y0 + d, 0)[0] - 8, iso(x0 + w, y0, 0)[0] + 8
    top, bottom = iso(BX, BY, TOPZ + 1.2)[1] - 12, iso(x0 + w, y0 + d, -1.2)[1] + 8
    return tidy(f'<svg class="close-site" viewBox="{left:.0f} {top:.0f} {right - left:.0f} {bottom - top:.0f}" xmlns="http://www.w3.org/2000/svg" '
                f'focusable="false" aria-hidden="true">{inner}</svg>')


def tidy(svg):
    geo = re.compile(r'\b(points|d|x|y|x1|y1|x2|y2|cx|cy|r|rx|ry|width|height|transform)="([^"]*)"')
    svg = geo.sub(lambda m: f'{m.group(1)}="' + re.sub(r"-?\d+\.\d{2,}", lambda n: f"{float(n.group(0)):.1f}", m.group(2)) + '"', svg)
    return re.sub(r'stroke-width="([0-9.]+)"',
                  lambda m: f'stroke-width="{float(m.group(1)) * v1.STROKE_SCALE:g}"' if float(m.group(1)) <= 4 else m.group(0), svg)


def main():
    MACHINES.parent.mkdir(exist_ok=True)
    MACHINES.write_text('<svg xmlns="http://www.w3.org/2000/svg"><!-- Generated by scripts/hoyluv2-site.py from '
                        'scripts/hoylu-art/machine-*.svg: do not edit by hand. --><defs>' + v1.machine_symbols() + '</defs></svg>')
    html = PAGE.read_text()
    html, n = re.subn(r'<svg class="site" viewBox.*?</svg>', lambda m: build_site(), html, count=1, flags=re.S)
    assert n == 1, 'no <svg class="site"> in the V2 page'
    close = build_closing()
    if '<svg class="close-site"' in html:
        html = re.sub(r'<svg class="close-site".*?</svg>', lambda m: close, html, count=1, flags=re.S)
    else:
        html = html.replace('<svg class="close-mark"', close + '\n        <svg class="close-mark"', 1)
    PAGE.write_text(html)
    print(f"Updated {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
