"""Restyle the Hoylu V2 lifecycle drawing (laur3n.net/hoyluv2) in V1's line style.

WHAT THIS DOES
    /hoylu/ (V1) draws its site as navy solids with one thin, bright blue
    outline weight and blue figures (see scripts/hoylu-site.py, "The dark line
    style"). /hoyluv2/ first shipped with pale steel-blue blocks, a yellow
    crane and excavator, skin-toned workers in hard hats, and a filled card
    behind the whole drawing. This script recolours the V2 drawing in place
    so the two versions share one visual language:

      * every neutral solid is mapped by lightness onto V1's navy ramp, so
        shading is kept but the palette matches (TOP / LEFT / RIGHT / GLASS)
      * neutral outlines become V1's EDGE / EDGE_SOFT at one thin weight
      * machines (crane, excavator, mixer, pallets) become navy line art
      * workers become V1-style blue figures
      * the concept-plan zones and the coordinated shaft become soft brand
        tints with a matching outline, like V1's status tints
      * the outer card fill, border and grid are removed so the drawing and
        its panels float on the page, as V1's drawing does
      * brand accents that carry meaning (status green, yellow, coral and the
        dashed concept outlines) are kept

    Only the drawing changes: the lifecycle stepper, labels, planning panels,
    copy and chapter logic are untouched.

HOW TO RUN (from the repo root)
    python3 scripts/hoyluv2-restyle.py
    It edits public/hoyluv2/index.html and marks the SVG so it won't run twice.
"""
import colorsys
import pathlib
import re

PAGE = pathlib.Path("public/hoyluv2/index.html")
MARK = 'data-style="v1-line"'

# V1 palette (scripts/hoylu-site.py)
BLUE, MINT, CORAL, YELLOW, LAVENDER = "#6082fa", "#5fd3b5", "#fa607b", "#ffd000", "#a3b5fc"
EDGE, EDGE_SOFT, GRID = "#86a0ff", "#6a82d8", "#4b5a8c"
GROUND, GROUND_L = "#323c62", "#1f263b"
LW = 0.8          # V1's 1-unit outline, scaled to V2's 720-wide viewBox

# Lightness → navy ramp (V1's RIGHT, LEFT, TOP, GLASS and a lifted top)
RAMP = [(0.10, "#181e30"), (0.22, "#222a45"), (0.36, "#2d375a"),
        (0.52, "#3e4a76"), (0.68, "#4a5c99"), (0.88, "#5a6db3")]

KEEP = {"#8ea5fc", "#56de93", "#fa7188", "#ffd45b", "#e8ce80"}   # brand accents with meaning

EXPLICIT_FILL = {
    "#1c2c43": GROUND,            # site plate
    "#3a4960": GROUND_L,          # road
    "#2b405a": "#2a3352",         # building plot
    "#263e5a": "#2a3352",
}
EXPLICIT_STROKE = {
    "#a2b1c5": GRID,              # road centre dashes
    "#56729d": EDGE_SOFT, "#60748c": EDGE_SOFT, "#7994bc": EDGE_SOFT,
}
# Concept-plan zones (chapter 1) → soft brand tints
ZONES = {"#344f73": BLUE, "#405b75": LAVENDER, "#385e63": MINT, "#4c5273": CORAL}


def rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hexc(t):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(v))) for v in t)


def lightness(h):
    r, g, b = rgb(h)
    return (0.3 * r + 0.59 * g + 0.11 * b) / 255


def ramp(h):
    v = lightness(h)
    if v <= RAMP[0][0]:
        return RAMP[0][1]
    for (a, ca), (b, cb) in zip(RAMP, RAMP[1:]):
        if v <= b:
            t = (v - a) / (b - a)
            A, B = rgb(ca), rgb(cb)
            return hexc(tuple(A[i] + (B[i] - A[i]) * t for i in range(3)))
    return RAMP[-1][1]


def edge(h):
    return EDGE if lightness(h) > 0.45 else EDGE_SOFT


def is_yellowish(h):
    r, g, b = (v / 255 for v in rgb(h))
    hue, lig, sat = colorsys.rgb_to_hls(r, g, b)
    return 0.08 < hue < 0.17 and sat > 0.3


# --- element-level rewriting -------------------------------------------------
TAG = re.compile(r"<(polygon|path|rect|circle|ellipse|line|polyline)\b([^>]*?)(/?)>")


def attr(a, name):
    m = re.search(rf'\b{name}="([^"]*)"', a)
    return m.group(1) if m else None


def set_attr(a, name, value):
    if re.search(rf'\b{name}="', a):
        return re.sub(rf'\b{name}="[^"]*"', f'{name}="{value}"', a)
    return a + f' {name}="{value}"'


def restyle_solid(a, accents=True):
    """Generic rule for the building, vehicles, trees, crane and ground."""
    f, s = attr(a, "fill"), attr(a, "stroke")
    w = attr(a, "stroke-width")
    w = float(w) if w not in (None, "") else (1.0 if s and s != "none" else 0)

    if f and f.startswith("#"):
        fl = f.lower()
        if fl in ZONES:
            a = set_attr(a, "fill", ZONES[fl]); a = set_attr(a, "fill-opacity", ".2")
            a = set_attr(a, "stroke", ZONES[fl]); s = None
        elif fl in EXPLICIT_FILL:
            a = set_attr(a, "fill", EXPLICIT_FILL[fl])
        elif not (accents and fl in KEEP):
            a = set_attr(a, "fill", ramp(fl))

    if s and s.startswith("#"):
        sl = s.lower()
        if sl in EXPLICIT_STROKE:
            a = set_attr(a, "stroke", EXPLICIT_STROKE[sl])
        elif accents and sl in KEEP and (not is_yellowish(sl) or w >= 2.9):
            pass                                  # meaningful accent lines stay
        elif w > 2.2:                             # heavy machine arms / masts → solid navy bar
            a = set_attr(a, "stroke", "#4a5c99"); a = set_attr(a, "stroke-width", "2.4")
        else:
            a = set_attr(a, "stroke", edge(sl))
            if 0 < w <= 1.6:
                a = set_attr(a, "stroke-width", str(LW))
            elif w > 1.6:
                a = set_attr(a, "stroke-width", "1.1")
    return a


def rewrite(fragment, fn):
    return TAG.sub(lambda m: f"<{m.group(1)}{fn(m.group(2))}{m.group(3)}>", fragment)


# --- workers → V1 blue figures ------------------------------------------------
WORKER = re.compile(r'<g transform="translate\([^)]*\)" stroke-linecap="round">.*?</g>', re.S)


def figure(a):
    f, s = attr(a, "fill"), attr(a, "stroke")
    w = attr(a, "stroke-width")
    if f and f.startswith("#"):
        fl = f.lower()
        if fl == "#d8b59a":                      # head
            a = set_attr(a, "fill", LAVENDER)
        elif "a5 5" in (attr(a, "d") or ""):      # hard hat (the dome path)
            a = set_attr(a, "fill", "#c9d4ff")
        else:                                    # torso / vest
            a = set_attr(a, "fill", BLUE)
    if s and s.startswith("#"):
        if w and float(w) >= 2:                  # arms, legs, vest stripe
            a = set_attr(a, "stroke", "#4f6fe6" if float(w) < 2.6 else "#3f5bd0")
        else:
            a = set_attr(a, "stroke", EDGE); a = set_attr(a, "stroke-width", ".6")
    return a


def is_worker(g):
    return "#d8b59a" in g


# --- the shaft in chapter 4 (gold block) → yellow tint -----------------------
SHAFT = {"#796d49", "#ad995d", "#d1bb76"}


def shaft(a):
    f = (attr(a, "fill") or "").lower()
    if f in SHAFT:
        a = set_attr(a, "fill", YELLOW); a = set_attr(a, "fill-opacity", ".16")
        a = set_attr(a, "stroke", YELLOW); a = set_attr(a, "stroke-width", str(LW))
    return a


def main():
    html = PAGE.read_text()
    start = html.index('<svg class="lifecycle-art"')
    end = html.index("</svg>", start) + len("</svg>")
    svg = html[start:end]
    if MARK in svg:
        print("Already restyled; nothing to do.")
        return

    svg = svg.replace('<svg class="lifecycle-art"', f'<svg class="lifecycle-art" {MARK}', 1)

    # Outer card: no fill, border or grid, so the drawing floats like V1's.
    svg = svg.replace('<rect x="12" y="12" width="696" height="566" rx="14" fill="#222e46" stroke="#425778"/>',
                      '<rect x="12" y="12" width="696" height="566" rx="14" fill="none" stroke="none"/>')
    svg = svg.replace('<rect x="12" y="12" width="696" height="566" rx="14" fill="url(#life-grid)"/>', "")
    svg = svg.replace('stroke="#58729a" stroke-opacity=".18"', f'stroke="{GRID}" stroke-opacity=".55"')   # site-plate grid

    m0 = svg.index('<g id="life-model"')
    # the model ends where the first annotation/state group begins
    m1 = min(i for i in (svg.find('<g class="life-annotations"', m0), svg.find('<g class="life-state"', m0)) if i > 0)
    model = svg[m0:m1]

    # 1) workers first, so the generic pass doesn't touch them
    model = WORKER.sub(lambda m: rewrite(m.group(0), figure) if is_worker(m.group(0)) else m.group(0), model)
    # 2) gold shaft in the detail layer
    model = rewrite(model, shaft)

    # 3) everything else; the detail layer keeps its coordination lines,
    #    every other layer turns yellow machines into navy line art
    def generic(a):
        if 'fill-opacity=".16"' in a or "#c9d4ff" in a or f'fill="{BLUE}"' in a or f'fill="{LAVENDER}"' in a:
            return a                              # already handled (shaft / figure)
        return restyle_solid(a)

    model = rewrite(model, generic)

    # Machines outside the detail layer: neutralise any remaining yellow accents
    def machines(a):
        for name in ("fill", "stroke"):
            v = attr(a, name)
            if v and v.startswith("#") and is_yellowish(v) and 'fill-opacity=".16"' not in a and "#c9d4ff" not in a:
                a = set_attr(a, name, ramp("#8a95a8") if name == "fill" else EDGE)
        return a

    segs = re.split(r'(<g class="model-layer model-detail">.*?<g class="model-layer model-construction">)', model, flags=re.S)
    model = "".join(s if s.startswith('<g class="model-layer model-detail">') else rewrite(s, machines) for s in segs)

    svg = svg[:m0] + model + svg[m1:]
    PAGE.write_text(html[:start] + svg + html[end:])
    print("Restyled", PAGE)


if __name__ == "__main__":
    main()
