"""Draw the illustrations for Hoylu V5 (laur3n.net/hoyluv5).

WHAT THIS MAKES
    V5's journey uses V2's site drawing as is (scripts/hoyluv2-site.py, which
    builds on V1's scripts/hoylu-site.py): one project from the first sketch to
    the finished building. This script writes V5's own copy of it, plus:

        svg.close-site   the finished building, for the closing section
        svg.vg-gc / vg-trade / vg-owner / vg-design
                         four small scenes for "What Hoylu does for
                         your team." (general contractors, trade partners,
                         owners, design teams), in the same line style

    It writes only V5 files: public/hoyluv5/index.html (the SVGs, and the
    FAQPage structured data, rebuilt from the visible FAQ so the two can't
    drift apart). V5 leaves out V1's track loader and excavator (QUIET below), so it
    has no img/machines.svg.

HOW TO RUN (from the repo root)
    python3 scripts/hoyluv5-site.py              drawings + FAQ structured data
    python3 scripts/hoyluv5-site.py --faq-only   FAQ structured data only (run
                                                 it after editing the FAQ)
    python3 scripts/hoyluv5-site.py --og         the link-preview image,
                                                 public/hoyluv5/og.jpg (1200x630),
                                                 rendered from the live hero (run
                                                 it after changing the hero's
                                                 headline, proof or drawing)
"""
import html as htmllib
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "public" / "hoyluv5" / "index.html"

spec = importlib.util.spec_from_file_location("v2", ROOT / "scripts" / "hoyluv2-site.py")
v2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v2)                 # V2's builder (and, through it, V1's); writes nothing on import
v1 = v2.v1
iso, box, poly, line, g, figure = v1.iso, v1.box, v1.poly, v1.line, v1.g, v1.figure
TOP, LEFT, RIGHT, EDGE, EDGE_SOFT, GLASS = v1.TOP, v1.LEFT, v1.RIGHT, v1.EDGE, v1.EDGE_SOFT, v1.GLASS
YELLOW, CORAL, MINT, BLUE, LAVENDER = v1.YELLOW, v1.CORAL, v1.MINT, v1.BLUE, v1.LAVENDER


# =============================================================================
# Team vignettes: a small plot each, drawn at the site's own scale
# =============================================================================
def plot(w, d):
    p = [poly([(0, 0, 0), (w, 0, 0), (w, d, 0), (0, d, 0)], fill=v1.GROUND, stroke=EDGE_SOFT, sw=1),
         poly([(0, d, 0), (w, d, 0), (w, d, -.8), (0, d, -.8)], fill=v1.GROUND_L),
         poly([(w, 0, 0), (w, d, 0), (w, d, -.8), (w, 0, -.8)], fill=v1.GROUND_R)]
    p += [line((i, 0, 0), (i, d, 0), stroke=v1.GRID, sw=.6) for i in range(2, int(w), 2)]
    p += [line((0, j, 0), (w, j, 0), stroke=v1.GRID, sw=.6) for j in range(2, int(d), 2)]
    return "".join(p)


def vignette(cls, w, d, body, top_z):
    """An SVG of a w × d plot with `body` on it, framed to fit."""
    pts = [iso(0, d, -.8), iso(w, 0, -.8), iso(w, d, -.8), iso(0, 0, top_z)]
    x0, x1 = min(p[0] for p in pts) - 6, max(p[0] for p in pts) + 6
    y0, y1 = min(p[1] for p in pts) - 6, max(p[1] for p in pts) + 6
    inner = re.sub(r'\bid="[^"]+"', "", plot(w, d) + body)   # vignettes carry no ids
    return v2.tidy(f'<svg class="vg {cls}" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}" '
                   f'xmlns="http://www.w3.org/2000/svg" focusable="false" aria-hidden="true">{inner}</svg>')


def vg_gc():
    """General contractors: the site trailer with its plan, a tower crane, a supervisor."""
    b = [v1.crane("", 9, 1.5, 10, 5, 2.5, trolley=.7)]
    b.append(box(1, 4.5, .3, 6.5, 2.8, 2.6))
    for i in range(3):
        x0 = 1.6 + i * 2
        b.append(poly([(x0, 7.31, 1.3), (x0 + 1.4, 7.31, 1.3), (x0 + 1.4, 7.31, 2.4), (x0, 7.31, 2.4)], fill=GLASS, stroke=EDGE, sw=.8))
    b.append(figure("tablet", 8.6, 8.4, height=58))
    b.append(figure("tablet", 10, 9.2, height=58, flip=True))
    return vignette("vg-gc", 13, 11, "".join(b), 13)


def vg_trade():
    """Trade partners: a floor going up, a crew with a barrow, materials staged."""
    b = [box(1, 1, 0, 7, 5, .4, top="#46538a", left="#323d66", right="#283152")]
    for cx in (0, 3.3, 6.55):
        for cy in (0, 4.55):
            b.append(box(1 + cx, 1 + cy, .4, .45, .45, 3, top="#56649e", left="#3e4a7a", right="#323d66", sw=.7))
    b.append(box(1, 1, 3.4, 7, 5, .4, top="#46538a", left="#323d66", right="#283152"))
    b.append(box(9, 2, 0, 1.6, 1.4, .25, top=TOP) + box(9.1, 2.1, .25, 1.4, 1.2, .8))
    b.append(figure("wheelbarrow", 6.5, 8.6, height=58))
    b.append(figure("tablet", 9.6, 6.8, height=58, flip=True))
    return vignette("vg-trade", 12, 10, "".join(b), 6)


def vg_owner():
    """Owners: the finished building, and the owner walking it with the contractor."""
    bx, by, bw, bd, fh = 1.5, 1.5, 6, 4.5, 2.4
    b = [box(bx, by, 0, bw, bd, 3 * fh + .3, top="#46538a", left=GLASS, right="#3d4d85")]
    for lv in range(1, 3):
        z = lv * fh
        b.append(line((bx, by + bd, z), (bx + bw, by + bd, z), stroke=EDGE, sw=1))
        b.append(line((bx + bw, by, z), (bx + bw, by + bd, z), stroke=EDGE, sw=1))
    b += [line((bx + x, by + bd + .01, 0), (bx + x, by + bd + .01, 3 * fh), stroke=EDGE, sw=.6) for x in (1.5, 3, 4.5)]
    b += [line((bx + bw + .01, by + y, 0), (bx + bw + .01, by + y, 3 * fh), stroke=EDGE, sw=.6) for y in (1.5, 3)]
    b.append(box(bx + 1, by + 1, 3 * fh + .3, 1.8, 1.4, .6))
    b.append(v2.tree(9.6, 2.2))
    b.append(figure("tablet", 4, 8.6, height=58))
    b.append(figure("tablet", 5.4, 9.3, height=58, flip=True))
    return vignette("vg-owner", 11, 10.5, "".join(b), 3 * fh + 1.2)


def vg_design():
    """Design and design-build teams: a drawing on the table, the massing model, two designers."""
    x0, y0, w, h = 1, 1, 7, 5
    b = [poly([(x0, y0, .03), (x0 + w, y0, .03), (x0 + w, y0 + h, .03), (x0, y0 + h, .03)], fill="#3a4f9c", stroke="#c9d4ff", sw=1.6)]
    b.append(poly([(x0 + .8, y0 + .8, .05), (x0 + 4.2, y0 + .8, .05), (x0 + 4.2, y0 + 3.4, .05), (x0 + .8, y0 + 3.4, .05)], fill="#46589f", stroke="#eef1ff", sw=2))
    b.append(line((x0 + 2.5, y0 + .8, .05), (x0 + 2.5, y0 + 3.4, .05), stroke="#eef1ff", sw=1.4))
    for (nx, ny, c) in ((x0 + 4.8, y0 + .8, YELLOW), (x0 + 5.6, y0 + 1.2, CORAL), (x0 + 4.9, y0 + 2.2, MINT)):
        b.append(poly([(nx, ny, .07), (nx + .7, ny, .07), (nx + .7, ny + .7, .07), (nx, ny + .7, .07)], fill=c))
    b.append(box(x0 + 1, y0 + 3.6, .05, 2.2, 1.6, 2.6, top="#56649e", left="#3e4a7a", right="#323d66", sw=.8))
    b.append(figure("tablet", 9.2, 4.6, height=58, flip=True))
    b.append(figure("tablet", 6.4, 8.4, height=58))
    return vignette("vg-design", 11, 9.5, "".join(b), 4)


VIGNETTES = {"gc": vg_gc, "trade": vg_trade, "owner": vg_owner, "design": vg_design}


# =============================================================================
# Product stand-ins for the platform section (until real screenshots arrive)
# Drawn from the same planning interfaces the story uses, framed as
# illustrations and labelled as such on the page.
# =============================================================================
DEPENDENCIES = [("c1", "c3"), ("c1", "c5"), ("c3", "c5"), ("c4", "c5"), ("c2", "c6"), ("c5", "c6")]
STATUS_FILL = {"plan": "#b4caf6", "committed": "#fcf037", "complete": "#9af371", "incomplete": "#ee825e", "clash": "#b4caf6"}


def layout_of(layout):
    """A layout is a name in V1's LAYOUTS or a dict of card positions (V5's own, below)."""
    return layout if isinstance(layout, dict) else v1.LAYOUTS[layout]


# The platform section's "Coordinate execution" still: electrical and plumbing
# both claim Level 2 in the same days. V1's "conflict" layout drops plumbing
# straight onto electrical, which works in chapter 7 while it animates, but in
# a still picture the electrical card is hidden and its name can't be read.
# Here plumbing keeps its own row and overlaps electrical's days instead, so
# both names show and the coral links still show the clash.
SHOT_CLASH = {**v1.rows([0, 40, 84, 96, 150, 196])}


def cards(layout, status, prefix):
    out = v1.layer_cards()
    for cid in ("c1", "c2", "c3", "c4", "c5", "c6"):
        x, y = layout_of(layout)[cid]
        st = status.get(cid, "plan")
        out = re.sub(rf'<g class="card" id="{cid}" transform="translate\([^)]*\)">',
                     f'<g class="card" data-st="{st}" transform="translate({x} {y})">', out, count=1)
    return out


def deps(layout, clash=()):
    pos, (w, h) = layout_of(layout), (v1.CARD_W, v1.CARD_H)
    out = []
    for a, b in DEPENDENCIES:
        (ax, ay), (bx, by) = pos[a], pos[b]
        x1, y1, x2, y2 = ax + w, ay + h / 2, bx, by + h / 2
        bend = max(24, abs(x2 - x1) / 2)
        col = CORAL if (a, b) in clash else "#8aa2ff"
        out.append(f'<path d="M{x1} {y1} C{x1 + bend} {y1} {x2 - bend} {y2} {x2} {y2}" fill="none" stroke="{col}" stroke-width="{2.4 if col == CORAL else 1.6}"/>')
    return "".join(out)


def sheet(keep):
    """V1's look-ahead sheet with only the parts named in `keep`."""
    s = v1.layer_sheet()
    for part in ("formats", "reports", "head-formats", "head-lookahead"):
        if part not in keep:
            s = drop_group(s, part)
    return s


def drop_group(svg, cls):
    i = svg.find(f'<g class="{cls}"')
    if i < 0:
        return svg
    depth, j = 0, i
    for m in re.finditer(r"<g\b|</g>", svg[i:]):
        depth += 1 if m.group(0) == "<g" else -1
        if depth == 0:
            j = i + m.end()
            break
    return svg[:i] + svg[j:]


def drop_id(svg, id_):
    """Remove the <g id="id_"> element (and everything in it) from svg."""
    k = svg.find(f'<g id="{id_}"')
    assert k >= 0, f'no <g id="{id_}"> in the drawing'
    depth = 0
    for m in re.finditer(r"<g\b|</g>", svg[k:]):
        depth += 1 if m.group(0) == "<g" else -1
        if depth == 0:
            return svg[:k] + svg[k + m.end():]
    raise ValueError(id_)


# TRAJECTORY.md pass 5, a quieter cast: props no chapter's story uses. The
# one crane (crane-a), the mixer (the rained-out pour), the trailer, the
# foreman, the next crew and the pour crew stay; these go. Without the loader
# and excavator the page no longer needs img/machines.svg.
QUIET = ("crane-b", "loader", "excavator", "pickup", "pm", "lead")


# TRAJECTORY.md pass 7, one board style. Every board in the journey uses one
# card: a tinted block, one bold title, a status stripe along the bottom. No
# trade tabs, no "3 days · 6 crew" detail lines, no placeholder text bars, no
# counts beside the legend: those were 4-7px words that only made the boards
# busier (and, since pass 6, vanished on phones anyway).
CARD_TITLE = ('<text x="30" y="10.5" font-size="9" font-weight="700"', '<text x="8" y="16.5" font-size="10.5" font-weight="700"')


def simplify_cards(svg):
    """V1's task cards with only their title (bigger) and status notch."""
    svg, n = re.subn(r'<path d="M0 4 a4 4 0 0 1 4 -4 H26 V9\.5 a3 3 0 0 1 -3 3 H0 Z" fill="[^"]+"/>'
                     r'<text x="13" y="9" text-anchor="middle" font-size="7"[^>]*>[^<]*</text>', "", svg)
    assert n >= 6, "card tabs not found"
    svg, n = re.subn(r'<text x="30" y="20" font-size="6\.5"[^>]*>[^<]*</text>', "", svg)
    assert n >= 6, "card detail lines not found"
    assert CARD_TITLE[0] in svg
    return svg.replace(*CARD_TITLE)


def simplify_insights(svg):
    """Insights keeps its donut (78% PPC), the four state names and why work
    slipped; the header's task count and the legend's counts go."""
    svg, n = re.subn(r'<text x="[^"]+" y="[^"]+" text-anchor="end" fill="#a3a2b3" font-size="8\.5" font-weight="600">Tasks <tspan.*?</text>', "", svg)
    assert n >= 1, "Insights header counts not found"
    svg, n = re.subn(r'(font-size=")8(" font-weight="600">(?:Complete|Committed|Planned|Incomplete)) <tspan fill="#a3a2b3">\d+</tspan>', r"\g<1>9\2", svg)
    assert n >= 4, "Insights legend not found"
    # Phones hide words that land under 9.5px (script.js, sizeWords). The
    # bar names (8.5) and "PPC" (6.5) fell under it while the heading above
    # them (9) stayed, so phones showed "Why work slipped" over three nameless
    # bars. They go up to the legend's 9, with the bars nudged right to make
    # room for "Materials", and the card says its figures are example data.
    svg, n = re.subn(r'<text x="192" y="(230|248|266)" fill="#a3a2b3" font-size="8\.5"',
                     r'<text x="192" y="\1" fill="#a3a2b3" font-size="9"', svg)
    assert n >= 3, "Why-work-slipped labels not found"
    for w_old, w_new in ((92, 87), (52, 49), (30, 28)):
        svg, n = re.subn(rf'(<rect x=")244(" y="\d+" width=")114(" height="9" rx="2" fill="#454452"/><rect class="rep-fill" x=")244(" y="\d+" width="){w_old}"',
                         rf'\g<1>252\g<2>106\g<3>252\g<4>{w_new}"', svg)
        assert n >= 1, f"Why-work-slipped bar ({w_old}) not found"
    svg, n = re.subn(r'<text y="2" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">78%</text>'
                     r'<text y="11" text-anchor="middle" fill="#a3a2b3" font-size="6\.5" font-weight="700">PPC</text>',
                     '<text y="1" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">78%</text>'
                     '<text y="12" text-anchor="middle" fill="#a3a2b3" font-size="9" font-weight="700">PPC</text>', svg)
    assert n >= 1, "donut PPC caption not found"
    svg, n = re.subn(r'(<text x="192" y="98" fill="#fff" font-size="10" font-weight="700">Insights</text>)',
                     r'\1<text class="rep-example" x="360" y="98" text-anchor="end" fill="#a3a2b3" font-size="9" font-weight="600">Example data</text>', svg)
    assert n >= 1, "Insights header not found"
    # Dec 31 · Phones frame chapter 8 on this card alone, at the zoom that keeps
    # its 9-unit words at 9.5px or more; on a 390x844 phone that leaves ~190
    # units above the chapter's words, and the last ~26 fade into the page.
    # The card was 198 tall, so "Crew" (y 266) sat in the fade and read as a
    # ghost. The card closes up instead: the donut and legend move up 5, "Why
    # work slipped" up 11 and its bars up 12 (taken from the spare gaps above
    # and below the donut), and the card ends 12 units sooner. Nothing is
    # resized or removed; script.js frames the card from its top edge.
    svg, n = re.subn(r'(<rect x="184" y="84" width="184" height=")198(")', r"\g<1>186\2", svg)
    assert n >= 1, "Insights card not found"
    svg, n = re.subn(r'<g class="rep rep-donut" transform="translate\(232 156\)">',
                     '<g class="rep rep-donut" transform="translate(232 151)">', svg)
    assert n >= 1, "Insights donut not found"
    for cy, ty in ((135, 138), (148, 151), (161, 164), (174, 177)):
        svg, n = re.subn(rf'<circle cx="284" cy="{cy}" r="3" (fill="#[0-9a-f]+"/>)<text x="291" y="{ty}" ',
                         rf'<circle cx="284" cy="{cy - 5}" r="3" \1<text x="291" y="{ty - 5}" ', svg)
        assert n >= 1, f"Insights legend row {cy} not found"
    svg, n = re.subn(r'<text class="rep" x="192" y="212" ', '<text class="rep" x="192" y="201" ', svg)
    assert n >= 1, "Why-work-slipped heading not found"
    for ty, ry in ((230, 222), (248, 240), (266, 258)):
        svg, n = re.subn(rf'<text x="192" y="{ty}" (fill="#a3a2b3" font-size="9" font-weight="600">\w+</text>)'
                         rf'<rect x="252" y="{ry}" (width="106" height="9" rx="2" fill="#454452"/>)<rect class="rep-fill" x="252" y="{ry}" ',
                         rf'<text x="192" y="{ty - 12}" \1<rect x="252" y="{ry - 12}" \2<rect class="rep-fill" x="252" y="{ry - 12}" ', svg)
        assert n >= 1, f"Why-work-slipped row {ty} not found"
    return svg


# The handover board: three issues instead of five, each a card in the same
# style as the task cards (title, status stripe along the bottom).
ISSUES = [("Fire alarm test", 0), ("Commissioning", 1), ("Lift inspection", 2)]


def layer_kanban():
    SX, SY, SW, SH = v1.SX, v1.SY, v1.SW, v1.SH
    text, UI_COL, UI_BG, UI_LINE, UI_PANEL = v2.text, v1.UI_COL, v1.UI_BG, v1.UI_LINE, v1.UI_PANEL
    UI_CORAL, COMMITTED, UI_GREEN = v1.UI_CORAL, v1.COMMITTED, v1.UI_GREEN
    x0, y0 = SX, SY
    p = [f'<rect x="{x0}" y="{y0}" width="{SW}" height="{SH}" rx="6" fill="{UI_COL}" stroke="{UI_LINE}" stroke-width="1.2"/>',
         f'<path d="M{x0} {y0 + 30} V{y0 + 6} a6 6 0 0 1 6 -6 H{x0 + SW - 6} a6 6 0 0 1 6 6 V{y0 + 30} Z" fill="{UI_BG}"/>',
         text(x0 + 14, y0 + 20, "Handover · inspections and issues", 12)]
    cw = 102
    for c, (name, col) in enumerate([("Open", UI_CORAL), ("In progress", COMMITTED), ("Done", UI_GREEN)]):
        cx = x0 + 10 + c * (cw + 6)
        p.append(f'<rect x="{cx}" y="{y0 + 40}" width="{cw}" height="{SH - 50}" rx="4" fill="{UI_PANEL}"/>')
        p.append(f'<circle cx="{cx + 10}" cy="{y0 + 53}" r="3.2" fill="{col}"/>' + text(cx + 18, y0 + 56.5, name, 9))
    slot = {0: 0, 1: 0, 2: 0}
    h, gap, W = 36, 44, cw - 8
    for i, (name, c) in enumerate(ISSUES):
        k = slot[c]; slot[c] += 1
        x, y = x0 + 14 + c * (cw + 6), y0 + 66 + k * gap
        done_x, done_y = x0 + 14 + 2 * (cw + 6), y0 + 66 + i * gap
        st = (UI_CORAL, COMMITTED, UI_GREEN)[c]
        p.append(f'<g class="iss iss-{i}" style="--dx:{done_x - x}px;--dy:{done_y - y}px">'
                 f'<clipPath id="v5-iss-{i}"><rect x="{x}" y="{y}" width="{cw - 8}" height="{h}" rx="4"/></clipPath>'
                 f'<rect x="{x}" y="{y}" width="{cw - 8}" height="{h}" rx="4" fill="#f1f3fa"/>'
                 # Hoylu's status notch (as on the task cards, v1.layer_cards): the stripe rises at 45° into a
                 # block in the bottom-right corner; a done issue shows Hoylu's tick in it (Dec 31: on phones the
                 # Done column's header sits under the stage rail, so the cards themselves say they're closed)
                 f'<g clip-path="url(#v5-iss-{i})">'
                 f'<path d="M{x + W - 23.7} {y + h} L{x + W - 8.9} {y + h - 14.8}" stroke="#000" stroke-opacity=".16" stroke-width="3"/>'
                 f'<path class="iss-st" d="M{x} {y + h - 4} H{x + W - 21.2} L{x + W - 8} {y + h - 14.8} H{x + W} V{y + h} H{x} Z" fill="{st}"/></g>'
                 f'<path class="iss-tick" d="M{x + W - 8.6} {y + h - 6.4} l2 2.1 l3.8 -4.4" fill="none" stroke="{v1.NOTCH_INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
                 + text(x + 6, y + 19.5, name, 10, "#1b2134", 700) + '</g>')
    a = v1.iso(*v2.PINS[0][1])
    p.append(f'<path class="iss-link" d="M{x0 + 14 + cw - 8} {y0 + 84} C{x0 + 200} {y0 + 160} {a[0] - 80} {a[1] - 60} {a[0]} {a[1]}" fill="none" stroke="{v1.CORAL}" stroke-width="1.1" stroke-dasharray="3 3"/>')
    return v1.g("".join(p), id_="v2-kanban")


v2.layer_kanban = layer_kanban     # V5's board, used by v2.build_site() below


# TRAJECTORY.md pass 9, clean-up: parts no chapter shows any more. The room
# pins belonged to chapter 1's old third beat (rooms and tasks) and the
# formats board and its header to chapter 2's old pull-plan beat; since pass 2
# each chapter shows one scene, and none of those scenes shows them.
UNSHOWN = ("room-pins", "formats", "head-formats")


def build_site():
    svg = v2.build_site()
    for id_ in QUIET:
        svg = drop_id(svg, id_)
    for cls in UNSHOWN:
        before = len(svg)
        svg = drop_group(svg, cls)
        assert len(svg) < before, f'no <g class="{cls}"> in the drawing'
    assert "machines.svg" not in svg
    return simplify_insights(simplify_cards(svg))


def shot(key, body, view, label):
    pre = f"ui-{key}"
    defs = f'<defs><clipPath id="{pre}-clip"><rect width="{v1.CARD_W}" height="{v1.CARD_H}" rx="4"/></clipPath></defs>'
    inner = re.sub(r'\bid="[^"]+"', "", body).replace("url(#card-clip)", f"url(#{pre}-clip)")
    x, y, w, h = view
    if "card-bg" in inner:
        inner = simplify_cards(inner)
    if "Insights" in inner:
        inner = simplify_insights(inner)
    return v2.tidy(f'<svg class="ui-shot ui-{key}" viewBox="{x} {y} {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
                   f'aria-label="{label}" font-family="Montserrat, system-ui, sans-serif">{defs}{inner}</svg>')


def build_shots():
    SX, SY, SW, SH = v1.SX, v1.SY, v1.SW, v1.SH
    view = (SX - 14, SY - 40, SW + 28, SH + 56)
    return {
        "visual": shot("visual", v2.layer_views(), (SX - 14, SY - 14, SW + 28, SH + 28),
                       "Illustration of a Hoylu workspace: whiteboard, kanban and planning boards holding the same tasks"),
        "plan": shot("plan", sheet({"head-lookahead"}) + cards("sched", {"c1": "committed", "c2": "committed"}, "plan"), view,
                     "Illustration of a Hoylu look-ahead: six trade tasks across four weeks under the master schedule’s milestones"),
        "coordinate": shot("coordinate", sheet({"head-lookahead"}) + deps(SHOT_CLASH, clash={("c3", "c5"), ("c4", "c5")})
                           + cards(SHOT_CLASH, {"c1": "complete", "c2": "complete", "c3": "clash", "c4": "clash", "c5": "committed"}, "co"), view,
                           "Illustration of linked tasks in Hoylu: electrical and plumbing are booked on Level 2 in the same days, and the links to drywall show the clash"),
        "insight": shot("insight", sheet({"head-lookahead", "reports"}) + cards("reports", {"c1": "complete", "c2": "complete", "c3": "complete", "c4": "complete", "c5": "committed", "c6": "incomplete"}, "in"), view,
                        "Illustration of Hoylu Insights: PPC, task states and why work slipped, with example data"),
    }


# =============================================================================
# FAQPage structured data, rebuilt from the visible <details> in section#faq.
# Search engines expect structured data to match what visitors can read, so
# the JSON-LD carries exactly the questions on the page, in the same order,
# with each answer's text minus its links and review notes.
# =============================================================================
def faq_schema(html):
    faq = re.search(r'<section class="section faq".*?</section>', html, flags=re.S)
    assert faq, "no FAQ section in the V5 page"
    items = []
    # An answer may run over several short paragraphs; they join with a space.
    for q, a in re.findall(r"<details(?: id=\"[^\"]*\")?><summary>(.*?)</summary>((?:<p>.*?</p>)+)</details>", faq.group(0), flags=re.S):
        a = re.sub(r"</p>\s*<p>", " ", a)[3:-4]
        a = re.sub(r"<a\b.*?</a>", "", a, flags=re.S)
        a = re.sub(r'<span class="review-note">.*?</span>', "", a, flags=re.S)
        a = re.sub(r"<[^>]+>", "", a)
        a = re.sub(r"(\s*·\s*)+$", "", htmllib.unescape(a).replace("\u00a0", " "))
        a = re.sub(r"\s+", " ", a).strip()
        q = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", q))).strip()
        items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    assert items, "no FAQ questions found"
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items}, ensure_ascii=False)


def sync_faq(html):
    html, n = re.subn(r'(<script type="application/ld\+json">).*?(</script>)',
                      lambda m: m.group(1) + faq_schema(html) + m.group(2), html, count=1, flags=re.S)
    assert n == 1, "no JSON-LD block in the V5 page"
    return html

# --- The link-preview image (og.jpg) ------------------------------------------
# Chat apps and social sites show og.jpg when the page's link is shared, so it
# should match what the link opens. It is rendered from the page itself: the
# hero's eyebrow, headline, demo button and proof line beside the hero drawing,
# made larger for a preview shown at a fraction of its size (the lede is left
# out; the preview's own text carries og:description). The note bottom right
# keeps the image from passing as an official Hoylu asset out of context.
OG = ROOT / "public" / "hoyluv5" / "og.jpg"
OG_CSS = """
.draft-bar,.site-nav,.nav-toggle,.header-demo,.read-progress,.chapter-nav,.lc-rail,.art-tags,
.hero-scale,.hero-logos,.role-chips,.hero-methods,.skip-journey,.hero-actions .text-link,
.j-hero .lede,.hero-proof span,.j-step:not(.j-hero),main>section:not(.hero),footer{display:none!important}
*{transition:none!important;animation:none!important}
html{scroll-behavior:auto!important}
:root{--header-h:0px!important}
.journey-grid{grid-template-columns:540px 1fr!important}
.site-header{position:absolute!important;top:0;left:0;right:0;border:0!important;background:none!important;
  box-shadow:none!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
.site-header::before,.site-header::after{display:none!important}
.site-header .wrap{padding-top:22px}
.j-hero{min-height:630px!important;padding:128px 0 0!important;box-sizing:border-box}
.j-hero .eyebrow{font-size:14px!important}
.j-hero h1{font-size:58px!important;line-height:1.08!important}
.hero-actions{margin-top:34px!important}
.hero-actions .btn{font-size:15px!important;padding:18px 30px!important}
.hero-proof{font-size:19px!important;max-width:470px;margin-top:30px!important}
.journey-stage{top:0!important;height:630px!important}
body::after{content:"Website concept by Laur3n \\00b7  not an official Hoylu page";position:fixed;right:48px;bottom:26px;
  font:500 12px/1 Montserrat,sans-serif;letter-spacing:.02em;color:#8f9bc4;z-index:99}
"""


def render_og():
    import functools, http.server, os, threading
    from playwright.sync_api import sync_playwright
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=str(ROOT / "public"))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            chrome = os.environ.get("CHROME", "/usr/bin/google-chrome")
            browser = pw.chromium.launch(**({"executable_path": chrome} if os.path.exists(chrome) else {}))
            page = browser.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
            page.goto(f"http://127.0.0.1:{server.server_port}/hoyluv5/", wait_until="networkidle")
            page.add_style_tag(content=OG_CSS)
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(1200)
            page.screenshot(path=str(OG), type="jpeg", quality=88)
            browser.close()
    finally:
        server.shutdown()


def main():
    if "--og" in sys.argv:
        render_og()
        print(f"Updated {OG.relative_to(ROOT)}")
        return
    html = PAGE.read_text()
    if "--faq-only" in sys.argv:
        PAGE.write_text(sync_faq(html))
        print(f"Updated the FAQ structured data in {PAGE.relative_to(ROOT)}")
        return
    html = sync_faq(html)
    html, n = re.subn(r'<svg class="site" viewBox.*?</svg>', lambda m: build_site(), html, count=1, flags=re.S)
    assert n == 1, 'no <svg class="site"> in the V5 page'
    html = re.sub(r'<svg class="close-site".*?</svg>', lambda m: v2.build_closing(), html, count=1, flags=re.S)
    for key, fn in VIGNETTES.items():
        svg = fn()
        if f"<!--vignette:{key}-->" in html:
            html = html.replace(f"<!--vignette:{key}-->", svg, 1)
        else:
            html = re.sub(rf'<svg class="vg vg-{key}".*?</svg>', lambda m: svg, html, count=1, flags=re.S)
    for key, svg in build_shots().items():
        if f"<!--shot:{key}-->" in html:
            html = html.replace(f"<!--shot:{key}-->", svg, 1)
        else:
            html = re.sub(rf'<svg class="ui-shot ui-{key}".*?</svg>', lambda m: svg, html, count=1, flags=re.S)
    PAGE.write_text(html)
    print(f"Updated {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
