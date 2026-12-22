/* =============================================================================
   HOYLU WEBSITE CONCEPT V3 — script.js
   laur3n.net/hoyluv5 · an unofficial concept by Laur3n (not the official Hoylu site)

   V3 tells the journey in ten chapters (index.html .j-step[data-step="0…9"]).
   The drawing and its states are V2's: CHAPTERS below describes V2's SCENE
   states (0-6, with beats 0-2 on data-sub), and SCENES maps each V3 chapter
   to the scene state(s) it shows. A chapter with two scenes plays them one
   after the other (PART_MS apart) when you scroll into it from above, and
   shows its last scene when you come back to it from below. Every chapter is
   one scroll: no chapter holds its words still while the drawing changes.
   The lifecycle rail (.lc-rail) follows PHASES, per chapter.

   What this file does
     1. The gradient scrollbar on the right edge (fill + click/drag)
     2. The MENU button on narrow screens
     3. The story: works out which chapter is being read, and for that chapter
          • writes data-step="N" on the stage, so styles.css (§11) can show,
            hide and move parts of the drawing
          • moves the camera (zooms and pans the drawing)
          • arranges the six task cards and draws the lines between them
          • shows the labels that name things in the drawing (desktop)
          • plays the short sequences in chapters 3 and 5
     4. The closing: builds the Hoylu mark when it scrolls into view

   Most edits only touch the CHAPTERS list below. Everything there is plain
   data: change a number or a sentence, reload, and look.

   Good to know
     • Drawing units: the drawing (svg.site, made by scripts/hoylu-site.py) is
       1000 × 820 units. Camera frames, note spots and label offsets use these
       units, not pixels: x grows to the right, y grows downward.
     • Named points ("foreman", "board", …) and card layouts ("sched", "zones",
       …) come from the drawing itself: hoylu-site.py stores them on the SVG
       in data-blueprint (its ANCHORS and LAYOUTS tables).
     • Nothing here scrolls the page or moves it to a position. Scrolling back
       up simply replays the earlier chapter.
     • Motion itself lives in styles.css; this file mostly sets classes,
       data attributes and transforms. Reduced-motion users get instant changes.
   ============================================================================= */


/* -----------------------------------------------------------------------------
   THE CHAPTERS — one entry per chapter, in page order (0 is the hero).
   The words of each chapter are in index.html (.j-step[data-step="N"]).

     camera   Which part of the drawing to frame: [x, y, width, height] in
              drawing units. "desktop" and "phone" framings; phones zoom in
              closer so people and cards stay readable.
     cards    Layout of the six task cards (a name from the drawing's LAYOUTS table)
     status   Card status, shown as Hoylu's status notch: c1…c6 → "committed"
              (yellow), "complete" (green), "incomplete" (red), or "clash"
              (a planned task in a conflict, coral outline). Cards not listed
              are "plan" (blue).
     links    true draws the dependency lines between cards.
     labels   Desktop labels: [named point, text, colour, [dx, dy] offset].
     pulse    true sends the dashed pulse from the foreman's phone to the board.
   ----------------------------------------------------------------------------- */
const CHAPTERS = [
  { // 0 · Hero — "Visual Construction Collaboration"
    camera: { desktop: [40, 20, 900, 760], phone: [150, 10, 700, 720] },
    cards: "sched", status: { c1: "committed", c2: "committed" }, links: false,
    labels: [["board", "The plan, in the site trailer", "blue", [0, -18]]],
    pulse: true,
  },
  { // 1 · Visualize where work happens — the building lifts apart into its floors
    camera: { desktop: [300, -60, 640, 600], phone: [438, 150, 384, 400] },
    beats: { 0: { desktop: [250, 150, 620, 500], phone: [330, 230, 440, 420] } },   // pre-design: close on the plot
    cards: "zones", status: { c1: "committed", c2: "committed" }, links: false,   // pins on the rooms instead of links
    labels: [
      ["sketch", "Concept sketches", "yellow", [-150, -60], 0],
      ["boundary", "Site boundary", "coral", [70, -20], 0],
      ["plans", "Floor plans align", "blue", [90, -20], 1],
      ["lv1", "Level 2 floor plan", "blue", [-150, -10], 2],
    ],
  },
  { // 2 · One set of tasks, every way you plan — four boards, same six tasks
    camera: { desktop: [-50, -70, 790, 590], phone: [10, 10, 400, 420] },          // the workspace, tender and bid, and the design model
    beats: { 2: { desktop: [-50, -70, 790, 590], phone: [10, 26, 360, 290] } },
    cards: "pull", status: { c1: "committed", c2: "committed" }, links: false,
    labels: [
      ["tender", "Tender: one package, every bidder", "yellow", [40, -18], 0],
      ["mass", "Schematic massing", "blue", [80, -10], 0],
      ["gcbid", "GC bid: the proposal comes back", "green", [0, -22], 1],
      ["mep", "Detailed design model", "blue", [110, 0], 1],
    ],
  },
  { // 3 · Mark it done, the next crew moves in — see SEQUENCES[3]
    camera: { desktop: [190, 170, 620, 500], phone: [260, 250, 500, 470] },
    cards: "sched", status: { c1: "committed", c2: "committed" }, links: false,
    labels: [
      ["foreman", "Marked done", "green", [-72, -36]],                 // just left of the foreman
      ["lv2face", "Level 2 ready", "green", [124, -10]],               // on Level 2's green band, right of the phone
      ["crew", "Next crew moves in", "green", [2, -100]],           // left of the crew where they end up (styles.css walks them in)
    ],
    pulse: true,
  },
  { // 4 · Rain stops the pour — the reason goes on the task
    camera: { desktop: [190, 40, 690, 620], phone: [230, 60, 640, 700] },   // wide enough to keep the plan board in view
    cards: "shift", status: { c1: "complete", c2: "incomplete", c5: "committed" }, links: true,
    labels: [
      ["foreman", "Weather logged", "coral", [0, -64]],
      ["pour", "Pour stopped", "coral", [10, 30]],
    ],
  },
  { // 5 · Every trade, one floor — they settle the order together; see SEQUENCES[5]
    camera: { desktop: [-115, -45, 750, 614], phone: [4, 0, 480, 410] },
    cards: "conflict", status: { c1: "complete", c2: "complete", c3: "clash", c4: "clash", c5: "committed" }, links: true,
    labels: [["conflict", "Trades collide here", "coral", [60, -10]]],
  },
  { // 6 · Daily planning becomes clear reporting — the board becomes reports
    camera: { desktop: [-60, -40, 640, 500], phone: [4, 0, 380, 312] },   // close on the board so the reports are readable
    beats: {                                                               // handover: the finished building and the issue board
      1: { desktop: [-150, -70, 1000, 800], phone: [0, 0, 720, 600] },
      2: { desktop: [-150, -70, 1000, 800], phone: [0, 0, 720, 600] },
    },
    cards: "reports", status: { c1: "complete", c2: "complete", c3: "complete", c4: "complete", c5: "committed", c6: "incomplete" }, links: false,
    labels: [
      ["pins", "Final inspections", "coral", [70, -10], 1],
      ["handover", "Issues move to Done", "green", [0, -16], 1],
      ["walk", "Owner and GC walk it through", "green", [0, -40], 2],
      ["handover", "One handover plan", "green", [0, -16], 2],
    ],
  },
];



/* Which task depends on which (drawn as lines from the first card's right
   edge to the second card's left edge when a chapter has links: true). */
const DEPENDENCIES = [["c1", "c3"], ["c1", "c5"], ["c3", "c5"], ["c4", "c5"], ["c2", "c6"], ["c5", "c6"]];

/* V2 · Which chapters have three beats, and where each beat sits on the
   lifecycle rail: [phase, branch]. Phases: pre, schem, detail, build, hand
   ("all" lights the whole rail); branches: tender, bid. */
/* V3 · Each chapter's scene state(s) in the drawing: [scene, beat]. */
const SCENES = {
  0: [[0, 0]],              // hero: the whole project at once
  1: [[1, 0]],              // pre-design: sketches on the plot
  2: [[1, 1], [2, 0]],      // schematic: floor plans align, then massing, the planning board and tender
  3: [[2, 1], [2, 2]],      // detailed design: the exploded model, services and the GC bid; then production views
  4: [[0, 0]],              // construction: the live site
  5: [[3, 0]],              // mark it done
  6: [[4, 0]],              // rain stops the pour
  7: [[5, 0]],              // every trade, one floor
  8: [[6, 0]],              // daily planning becomes reporting
  9: [[6, 1], [6, 2]],      // handover: inspections, then the walkthrough
};
const BEATS = {};          // no scroll beats: multi-scene chapters play in time (PART_MS)
const PART_MS = 2400;
/* Where each chapter (and part) sits on the lifecycle rail: [phase, branch]. */
const PHASES = {
  0: [["all", ""]], 1: [["pre", ""]],
  2: [["schem", ""], ["schem", "tender"]],
  3: [["detail", "bid"], ["detail", ""]],
  4: [["build", ""]], 5: [["build", ""]], 6: [["build", ""]], 7: [["build", ""]], 8: [["build", ""]],
  9: [["hand", ""], ["hand", ""]],
};


/* =============================================================================
   1. GRADIENT SCROLLBAR
   CSS fills the bar from the page's scroll position where the browser supports
   scroll timelines. Here we fill it ourselves where it doesn't (or where
   reduced motion turns that animation off), and make it clickable/draggable.
   ============================================================================= */
const bar = document.querySelector(".read-progress");
if (bar) {
  const fill = bar.querySelector("span");
  // The page's scrollable height, cached: reading scrollHeight on every frame
  // forces a layout. It is re-measured only when the page or window changes size.
  let maxScroll = 1;
  const measure = () => { maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight); };
  const scrollable = () => maxScroll;
  measure();

  // On phones script.js fills it: the browser bars sliding in and out, iOS
  // rubber-band scrolling and the menu's scroll lock made the CSS version jump.
  // One write per frame, only when the value changes; the fill eases toward
  // the scroll position, so a jump in page height glides instead of snapping.
  const cssCanFill = CSS.supports("animation-timeline: scroll()") && matchMedia("(hover: hover)").matches
    && !matchMedia("(prefers-reduced-motion: reduce)").matches;
  let queue = () => {};
  if (!cssCanFill && fill) {
    const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    let shown = -1, queued = false, written = "";
    const paint = () => {
      queued = false;
      const goal = Math.min(1, Math.max(0, window.scrollY / maxScroll));
      shown = shown < 0 || still ? goal : shown + (goal - shown) * .35;
      if (Math.abs(goal - shown) < .0015) shown = goal;
      const value = `scaleY(${shown.toFixed(4)})`;
      if (value !== written) { fill.style.transform = value; written = value; }
      if (shown !== goal) queue();
    };
    queue = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };   // at most once per frame
    window.addEventListener("scroll", queue, { passive: true });
    paint();
  }
  const remeasure = () => { measure(); queue(); };
  window.addEventListener("resize", remeasure);
  new ResizeObserver(remeasure).observe(document.body);   // the page growing or shrinking

  // Click or drag: the pointer's height on screen maps to the same fraction of the page.
  // (scroll-behavior is switched off for the jump: some browsers don't accept "instant")
  const seek = event => {
    const root = document.documentElement, before = root.style.scrollBehavior;
    root.style.scrollBehavior = "auto";
    window.scrollTo(0, (event.clientY / window.innerHeight) * scrollable());
    root.style.scrollBehavior = before;
  };
  bar.addEventListener("pointerdown", event => {
    if (event.button !== 0) return;               // left button only
    event.preventDefault();
    bar.setPointerCapture(event.pointerId);       // keep receiving moves while dragging off the bar
    bar.classList.add("dragging");
    seek(event);
  });
  bar.addEventListener("pointermove", event => { if (bar.hasPointerCapture(event.pointerId)) seek(event); });
  const release = () => bar.classList.remove("dragging");
  bar.addEventListener("pointerup", release);
  bar.addEventListener("pointercancel", release);
}


/* =============================================================================
   2. MENU (narrow screens)
   ============================================================================= */
const toggle = document.querySelector(".nav-toggle");
const nav = document.getElementById("site-nav");
if (toggle && nav) {
  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", String(open));   // tells screen readers the menu's state
  });
  // Choosing a link closes the menu.
  nav.addEventListener("click", event => {
    if (event.target.closest("a")) {
      nav.classList.remove("open");
      toggle.setAttribute("aria-expanded", "false");
    }
  });
  // A tap or click mustn't move focus to the button: it sits in the sticky
  // header, and focusing it made some browsers scroll the page to it.
  toggle.addEventListener("pointerdown", event => event.preventDefault());
  // Escape or a tap outside closes it too, and focus goes back to the button.
  const closeMenu = (refocus = false) => {
    if (!nav.classList.contains("open")) return;
    nav.classList.remove("open");
    toggle.setAttribute("aria-expanded", "false");
    if (refocus) toggle.focus();
  };
  document.addEventListener("keydown", event => { if (event.key === "Escape") closeMenu(true); });
  document.addEventListener("click", event => { if (!nav.contains(event.target) && !toggle.contains(event.target)) closeMenu(); });
}


/* =============================================================================
   3. THE STORY
   ============================================================================= */
const stage = document.querySelector("[data-stage]");                 // figure.journey-stage
const chapters = [...document.querySelectorAll(".j-step[data-step]")]; // the chapter texts, in order
// Long chapters: as tall as their beats need (styles.css §16 reads --beats).
chapters.forEach(chapter => {
  const n = BEATS[chapter.dataset.step];
  if (n) chapter.style.setProperty("--beats", n);
});
const site = stage && stage.querySelector("svg.site");                 // the drawing
const labelLayer = stage && stage.querySelector(".art-tags");          // where labels and the note live
const blueprint = site ? JSON.parse(site.dataset.blueprint) : null;    // named points and card layouts from the drawing

const isPhone = window.matchMedia("(max-width: 960px)");               // same breakpoint as styles.css
const isTouch = window.matchMedia("(hover: none) and (pointer: coarse)");
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

if (stage && site && chapters.length) {
  const art = stage.querySelector(".stage-art");                       // the box the drawing is shown in
  const cards = Object.fromEntries([...site.querySelectorAll(".card")].map(card => [card.id, card]));   // { c1: <g>, …, c6: <g> }
  const linkLayer = site.querySelector("#deps");
  const [CARD_W, CARD_H] = blueprint.card;
  const SVG_NS = "http://www.w3.org/2000/svg";
  const DRAWING = [0, 0, 1000, 820];                                   // the drawing's own viewBox

  /* ---------------------------------------------------------------------------
     Timers for the short sequences inside a chapter. Leaving a chapter cancels
     whatever it still had scheduled; with reduced motion everything is instant.
     --------------------------------------------------------------------------- */
  let timers = [];
  const later = (ms, fn) => timers.push(setTimeout(fn, reduceMotion.matches ? 0 : ms));
  const cancelLater = () => { timers.forEach(clearTimeout); timers = []; };


  /* ---------------------------------------------------------------------------
     Camera
     The drawing never changes size; a CSS transform (scale + move) frames the
     part a chapter is about. Phones animate transforms smoothly, unlike
     changes to the SVG itself. will-change is set only while moving, so the
     drawing re-renders crisp once it lands.

     `cam` remembers where the drawing WILL be when the camera arrives, as
     "screen position = cam.x/y + cam.s × drawing point". Labels and the note
     are placed with it, so they fly to the right spot while the camera moves.
     --------------------------------------------------------------------------- */
  let cam = null;
  let camTimer = 0;
  let camWritten = "";    // the transform last written, so an identical move is never restarted
  let artW = 0, artH = 0; // the drawing box's size, cached (measureLayout below)
  let beat = "0";        // the scene's beat (data-sub)
  let part = "0";        // V3: which of a chapter's scenes is showing
  let sceneStep = null;  // V3: the scene state on screen
  const frameFor = (n, b = beat) => {
    const c = CHAPTERS[n], frame = (c.beats && c.beats[b]) || c.camera;
    return frame[isPhone.matches ? "phone" : "desktop"];
  };
  const camMs = () => (isPhone.matches ? 400 : 800);  // styles.css §11: .site transition (.4s on phones)

  const moveCamera = (frame, instant = false) => {
    const boxW = artW, boxH = artH;
    if (!boxW || !boxH) return;
    // How the browser fits the whole drawing in the box (no transform)…
    const fitScale = Math.min(boxW / DRAWING[2], boxH / DRAWING[3]);
    const fitX = (boxW - DRAWING[2] * fitScale) / 2, fitY = (boxH - DRAWING[3] * fitScale) / 2;
    // …and the scale and shift that centre `frame` in the box instead.
    const scale = Math.min(boxW / frame[2], boxH / frame[3]);
    const zoom = scale / fitScale;
    const moveX = boxW / 2 - scale * (frame[0] + frame[2] / 2) - zoom * fitX;
    const moveY = boxH / 2 - scale * (frame[1] + frame[3] / 2) - zoom * fitY;

    const transform = `translate(${moveX.toFixed(1)}px, ${moveY.toFixed(1)}px) scale(${zoom.toFixed(4)})`;
    cam = { x: moveX + zoom * fitX, y: moveY + zoom * fitY, s: scale, w: boxW, h: boxH };
    if (transform === camWritten) return;            // already there (or on its way): don't restart the move
    camWritten = transform;
    // A new move simply retargets the one in progress (CSS transitions start
    // from wherever the drawing is), so moves never queue up behind each other.
    const still = instant || reduceMotion.matches;
    site.classList.toggle("cam-moving", !still);
    site.style.transition = still ? "none" : "";
    site.style.transform = transform;
    placeLabels();
    clearTimeout(camTimer);
    camTimer = setTimeout(() => site.classList.remove("cam-moving"), still ? 0 : camMs() + 50);    // just after the move ends
  };


  /* ---------------------------------------------------------------------------
     Labels (desktop) — HTML pills pinned to named points in the drawing.
     Created once, here; each chapter switches its own on (.is-on).
     --------------------------------------------------------------------------- */
  const labels = CHAPTERS.flatMap((chapter, n) => chapter.labels.map(([point, text, colour, [dx, dy] = [0, 0], sub]) => {
    const el = document.createElement("span");
    el.className = "art-tag";
    el.textContent = text;
    el.style.setProperty("--tag", `var(--${colour})`);
    el.dataset.chapter = n;
    el.dataset.sub = sub === undefined ? "" : String(sub);
    const [x, y] = blueprint.anchors[point];
    el.dataset.at = `${x + dx},${y + dy}`;          // in drawing units
    labelLayer.append(el);
    return el;
  }));

  // Each pill's size, measured once (and again when fonts load or the window
  // resizes), so placing them while the camera moves never forces a layout.
  const labelSize = new Map();
  const measureLabels = () => labels.forEach(label => labelSize.set(label, [label.offsetWidth || 120, label.offsetHeight || 28]));
  function placeLabels() {
    if (!cam) return;
    labels.forEach(label => {
      const [x, y] = label.dataset.at.split(",").map(Number);
      // Keep the whole pill on screen: inside the frame, clear of the chapter
      // picker on the right edge, and below the top / above the bottom.
      const [w, h] = labelSize.get(label) || [120, 28];
      const half = w / 2 + 8, halfH = h / 2 + 8;
      label.style.left = `${Math.max(half, Math.min(cam.w - half - 64, cam.x + cam.s * x)).toFixed(1)}px`;
      label.style.top = `${Math.max(halfH, Math.min(cam.h - halfH, cam.y + cam.s * y)).toFixed(1)}px`;
    });
  }


  /* ---------------------------------------------------------------------------
     Task cards — one set of six (c1…c6), moved between layouts.
     --------------------------------------------------------------------------- */
  let cardPos = { ...blueprint.layouts.sched };       // where each card is now, in drawing units

  /** Move every card to layout `name` and colour it by `status` (see CHAPTERS). */
  const arrangeCards = (name, status = {}) => {
    cardPos = { ...blueprint.layouts[name] };
    Object.entries(cards).forEach(([id, card]) => {
      const [x, y] = cardPos[id];
      card.style.transform = `translate(${x}px, ${y}px)`;
      card.dataset.st = status[id] || "plan";
    });
  };

  /** Redraw the dependency lines. With `clash`, the two lines into the
      clashing card (c5) are drawn in coral. */
  let linkPaths = [];                                 // [path, from, to] for the lines on screen
  const linkD = (from, to) => {
    const [ax, ay] = cardPos[from], [bx, by] = cardPos[to];
    const x1 = ax + CARD_W, y1 = ay + CARD_H / 2, x2 = bx, y2 = by + CARD_H / 2;
    const bend = Math.max(24, Math.abs(x2 - x1) / 2);
    return `M${x1} ${y1} C${x1 + bend} ${y1} ${x2 - bend} ${y2} ${x2} ${y2}`;   // a soft S-curve
  };
  /** Re-route the lines on screen to where the cards are now (no redraw animation). */
  const followLinks = () => linkPaths.forEach(([path, from, to]) => path.setAttribute("d", linkD(from, to)));
  const drawLinks = (on, clash = false) => {
    linkLayer.replaceChildren();
    linkPaths = [];
    if (!on) return;
    DEPENDENCIES.forEach(([from, to], i) => {
      const path = document.createElementNS(SVG_NS, "path");
      path.setAttribute("d", linkD(from, to));
      linkPaths.push([path, from, to]);
      const isClash = clash && to === "c5" && (from === "c3" || from === "c4");
      path.setAttribute("class", isClash ? "dep dep-clash" : "dep");
      path.style.setProperty("--i", i);              // stagger: lines draw in one after another
      linkLayer.append(path);
    });
  };


  /* ---------------------------------------------------------------------------
     Short sequences inside a chapter, played after it starts.
     --------------------------------------------------------------------------- */
  const cursorPM = site.querySelector("#cur-pm"), cursorElec = site.querySelector("#cur-elec"), cursorDry = site.querySelector("#cur-dry");
  const cursorAt = new Map();                         // where each cursor is, in drawing units
  const moveCursor = (el, x, y) => { cursorAt.set(el, [x, y]); el.style.transform = `translate(${x}px, ${y}px)`; };

  /* Collaborators dragging cards (chapter 5). glide() moves a cursor, and
     optionally a card with it, frame by frame, so the dependency lines can
     follow the card the whole way. Each glide stops if the chapter changes. */
  let glideRun = 0;                                    // bumped on every chapter change to stop running glides
  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  const glide = (cursor, to, ms, cardId = null) => new Promise(done => {
    const run = glideRun, from = cursorAt.get(cursor) || to, start = performance.now();
    const card = cardId && cards[cardId], cardFrom = cardId && [...cardPos[cardId]];
    const offset = cardId && [cardFrom[0] - from[0], cardFrom[1] - from[1]];   // the grip stays put on the card
    cursor.style.transition = "none"; if (card) card.style.transition = "none";
    let tick = 0;
    const linkEvery = isPhone.matches ? 4 : 1;       // phones: re-route the lines every 4th frame, not every frame
    const frame = now => {
      if (run !== glideRun) return done(false);
      const t = Math.min(1, (now - start) / ms), k = ease(t);
      const x = from[0] + (to[0] - from[0]) * k, y = from[1] + (to[1] - from[1]) * k;
      moveCursor(cursor, x, y);
      if (card) {
        cardPos[cardId] = [x + offset[0], y + offset[1]];
        card.style.transform = `translate(${cardPos[cardId][0]}px, ${cardPos[cardId][1]}px)`;
        if (t >= 1 || ++tick % linkEvery === 0) followLinks();
      }
      if (t < 1) requestAnimationFrame(frame);
      else { cursor.style.transition = ""; if (card) card.style.transition = ""; done(true); }
    };
    requestAnimationFrame(frame);
  });
  const pause = ms => new Promise(done => later(ms, () => done(true)));
  const grip = id => [cardPos[id][0] + CARD_W - 22, cardPos[id][1] + 14];   // where a cursor holds a card (its right end, so the name tag hangs outside)

  /** One collaborator picks up a card and drags it by (dx, dy), then lets go. */
  const drag = async (cursor, id, dx, dy) => {
    const run = glideRun;
    if (!(await glide(cursor, grip(id), 900)) || run !== glideRun) return false;
    await pause(250);
    if (run !== glideRun) return false;
    const [gx, gy] = grip(id);
    return glide(cursor, [gx + dx, gy + dy], 1300, id);
  };

  /** Chapter 5 after the clash is settled: the three collaborators keep
      fine-tuning the plan, in a slow loop, until the chapter changes. On
      phones they make one round of moves and stop, to spare the battery. */
  const collaborate = async () => {
    const run = glideRun;
    const moves = [
      [cursorElec, "c3", 18, 0], [cursorDry, "c5", 16, 0], [cursorPM, "c6", -14, 0],
      [cursorElec, "c3", -18, 0], [cursorDry, "c5", -16, 0], [cursorPM, "c6", 14, 0],
    ];
    const once = isPhone.matches;
    for (let i = 0; run === glideRun; i = (i + 1) % moves.length) {
      if (!(await drag(...moves[i]))) return;
      if (once && i === 2) return;                     // phones: one round
      await pause(900);
    }
  };

  const SEQUENCES = {
    // Chapter 3: once the pulse reaches the board, framing is done (green) and
    // drywall is ready (green outline); styles.css turns Level 2 green and walks
    // the next crew in on .seq-done.
    3: () => later(1000, () => {
      cards.c1.dataset.st = "complete";
      cards.c5.dataset.st = "committed";
      stage.classList.add("seq-done");
    }),
    // Chapter 5: the project manager drags plumbing after electrical while the
    // electrical and drywall leads watch; the lines turn from coral to calm.
    // Then all three keep
    // fine-tuning the plan in a slow loop (collaborate) while you read.
    5: async status => {
      const run = glideRun;
      const [ex, ey] = cardPos.c3, [dx, dy] = cardPos.c5;
      moveCursor(cursorPM, cardPos.c4[0] - 30, cardPos.c4[1] + 60);
      moveCursor(cursorElec, ex + 70, ey - 20);
      moveCursor(cursorDry, dx + 80, dy + 50);
      if (reduceMotion.matches) {                     // no dragging: show the settled plan
        arrangeCards("resolved", { ...status, c3: "plan", c4: "plan" });
        drawLinks(true, false); stage.classList.add("seq-done");
        return;
      }
      await pause(700);
      if (run !== glideRun) return;
      const target = blueprint.layouts.resolved.c4;
      if (!(await glide(cursorPM, grip("c4"), 800))) return;
      await pause(250);
      const [gx, gy] = grip("c4");
      if (!(await glide(cursorPM, [gx + target[0] - cardPos.c4[0], gy + target[1] - cardPos.c4[1]], 1500, "c4"))) return;
      cards.c3.dataset.st = "plan"; cards.c4.dataset.st = "plan";
      drawLinks(true, false); stage.classList.add("seq-done");
      await pause(1600);
      collaborate();
    },
  };


  /* ---------------------------------------------------------------------------
     V2 · Beats. How far the reader is through a long chapter picks its beat
     (0, 1, 2); the stage gets data-sub, the camera, labels and rail follow.
     --------------------------------------------------------------------------- */
  const rail = stage.querySelector(".lc-rail");
  const beatFor = n => {                              // V3: which part of chapter n is being read
    if (!BEATS[n]) return "0";
    const st = L.steps.find(s => s.step === String(n));
    if (!st) return "0";
    const y = window.scrollY, top = st.top - y, h = Math.max(1, st.bottom - st.top);
    const at = isPhone.matches ? L.vh - top - L.vh * .25 : L.vh * .5 - top;   // phones: the pinned card's position in the track
    const f = Math.min(.999, Math.max(0, at / (isPhone.matches ? h - L.vh * .5 : h)));
    // A small dead zone at each boundary, so a beat never flickers back and
    // forth when the reader stops right on the line between two beats.
    const now = Number(part), next = Math.floor(f * BEATS[n]);
    if (next !== now && String(n) === String(shown)) {
      const edge = (next > now ? next : now) / BEATS[n];
      if (Math.abs(f - edge) < .035) return String(now);
    }
    return String(next);
  };
  const applyBeat = (n, instant = false) => {
    stage.dataset.sub = beat;
    moveCamera(frameFor(n), instant);
    labels.forEach(label => label.classList.toggle("is-on",
      label.dataset.chapter === String(n) && (label.dataset.sub === "" || label.dataset.sub === beat)));
  };
  const setRail = (n, p) => {
    if (!rail) return;
    const [phase, branch] = (PHASES[n][Number(p)] || PHASES[n][0]);
    rail.dataset.phase = phase; rail.dataset.branch = branch;
    const el = chapters.find(c => c.dataset.step === String(n));
    rail.dataset.tone = (el && el.dataset.tone) || "";   // the current stage takes the chapter's colour
  };

  /* ---------------------------------------------------------------------------
     Show chapter n in the drawing.
     --------------------------------------------------------------------------- */
  /* V3: show part p of chapter n. Only the beat changes when the scene
     state stays the same; a new scene state replays V2's chapter set-up. */
  const showPart = (n, p, force = false) => {
    const [sc, b] = (SCENES[n] || SCENES[0])[Number(p)] || SCENES[n][0];
    part = String(p);
    setRail(n, p);
    beat = String(b);
    if (sc === sceneStep && !force) { applyBeat(sc); return; }
    sceneStep = sc;
    const chapter = CHAPTERS[sc];
    cancelLater();
    stage.dataset.step = String(sc);                 // styles.css §11 and §16 do the rest
    stage.classList.remove("seq-done");
    arrangeCards(chapter.cards, chapter.status);
    drawLinks(chapter.links, sc === 5);              // scene 5 starts with the clash in coral
    applyBeat(sc);
    stage.classList.toggle("pulse-on", Boolean(chapter.pulse));
    glideRun++;                                       // stop any collaborators still dragging
    SEQUENCES[sc]?.(chapter.status);
  };
  // A chapter with several scenes plays them in turn; coming back to it from
  // a later chapter shows its last scene, so scrolling back reverses the story.
  let partTimers = [], lastChapter = null;
  const showChapter = n => {
    partTimers.forEach(clearTimeout); partTimers = [];
    const parts = SCENES[n] || SCENES[0];
    const back = lastChapter !== null && n < lastChapter;
    lastChapter = n;
    if (parts.length === 1) return showPart(n, 0, true);
    if (back || reduceMotion.matches) return showPart(n, parts.length - 1, true);
    showPart(n, 0, true);
    for (let k = 1; k < parts.length; k++) partTimers.push(setTimeout(() => showPart(n, k), k * PART_MS));
  };


  /* ---------------------------------------------------------------------------
     Which chapter is being read?
       Desktop: the chapter at the middle of the screen.
       Phones:  the chapter whose text card is pinned to the bottom edge.
     The text's state (.is-active / .is-past) changes at once. On touch
     screens the drawing follows a moment later: as soon as the scroll pauses
     (100ms), and at most 220ms after the chapter changed even if the swipe is
     still going, so a fast flick never leaves the drawing behind.
     --------------------------------------------------------------------------- */
  let reading = null;     // chapter whose text is active
  let shown = null;       // chapter the drawing shows
  let restTimer = 0;      // fires when the scroll pauses
  let catchUpTimer = 0;   // fires at the latest 220ms after the chapter changed

  // The chapter picker (index.html nav.chapter-nav): one circle per chapter.
  const picker = document.querySelector(".chapter-nav");
  const pickerLinks = picker ? [...picker.querySelectorAll("a[data-step]")] : [];
  const updatePicker = number => {
    const n = Number(number);
    pickerLinks.forEach(link => {
      const step = Number(link.dataset.step);
      if (step === n) link.setAttribute("aria-current", "step"); else link.removeAttribute("aria-current");
      link.classList.toggle("is-read", step < n);
    });
  };

  const setChapter = number => {
    if (number !== reading) {
      reading = number;
      updatePicker(number);
      chapters.forEach(chapter => {
        chapter.classList.toggle("is-active", chapter.dataset.step === number);
        chapter.classList.toggle("is-past", Number(chapter.dataset.step) < Number(number));
      });
    }
    const show = () => {
      clearTimeout(restTimer); clearTimeout(catchUpTimer); catchUpTimer = 0;
      if (shown !== reading) { shown = reading; showChapter(Number(reading)); }
    };
    if (!isTouch.matches || shown === null) return show();
    clearTimeout(restTimer);
    restTimer = setTimeout(show, 100);
    if (shown !== reading && !catchUpTimer) catchUpTimer = setTimeout(show, 220);
  };

  const heroLines = [...document.querySelectorAll(".hero-copy > *")];
  const stories = document.querySelector("#platform");   // the customer stories, right after the story

  /* ---------------------------------------------------------------------------
     Layout cache. Everything the scroll handler needs to know about where
     things are is measured here, in one batch of reads, and only when the
     layout can have changed: the page or a chapter resizing, the window's
     width changing, the web font arriving. Scrolling itself then reads only
     window.scrollY, and writes only what changed.
     Positions are page coordinates (distance from the top of the page).
     --------------------------------------------------------------------------- */
  const L = { vh: 0, steps: [], lines: [], artEdge: 0, stories: Infinity };
  const pageTop = el => el.getBoundingClientRect().top + window.scrollY;
  const measureLayout = () => {
    L.vh = window.innerHeight;
    artW = art.clientWidth; artH = art.clientHeight;
    L.steps = chapters.map(chapter => {
      const top = pageTop(chapter), card = chapter.querySelector(".j-card");
      return { el: chapter, card, step: chapter.dataset.step, top, bottom: top + chapter.offsetHeight, cardH: card ? card.offsetHeight : 0,
               pad: card ? parseFloat(getComputedStyle(card).paddingTop) || 0 : 0, o: null };
    });
    // Hero lines are measured without their entrance animation's offset.
    L.lines = heroLines.map(line => {
      let top = 0;
      for (let node = line; node; node = node.offsetParent) top += node.offsetTop;
      return { el: line, top, h: line.offsetHeight, o: null };
    });
    // The drawing's lower edge on screen while it is pinned: the stage's sticky
    // top + the drawing box's bottom inside it, less the faded band the hero
    // text starts over.
    L.artEdge = (parseFloat(getComputedStyle(stage).top) || 0) + art.offsetTop + artH - 48;
    L.stories = stories ? pageTop(stories) : Infinity;
  };

  const CARD_FADE = 110;   // px of scroll over which a leaving phone card fades out
  // Reading state, so each write happens only when its value changes.
  const S = { done: null, pickerOn: null };
  const nearest = y => {
    // Desktop: the chapter at the middle of the screen. Phones: the chapter
    // whose text card is pinned to the bottom edge (the card is sticky, so its
    // bottom sits at the screen's bottom while its chapter's track passes).
    const phone = isPhone.matches, vh = L.vh, mid = vh * .5;
    let best = L.steps[0], bestDistance = Infinity;
    for (const st of L.steps) {
      const top = st.top - y, bottom = st.bottom - y;
      let distance;
      if (phone) {
        const edge = st.cardH ? Math.min(Math.max(vh, top + st.cardH), bottom) : bottom;   // the hero has no card
        distance = Math.abs(edge - vh);
      } else distance = top <= mid && bottom >= mid ? 0 : Math.min(Math.abs(top - mid), Math.abs(bottom - mid));
      if (distance < bestDistance) { best = st; bestDistance = distance; }
    }
    // Phones: once a card is half faded on its way up (fadeCards), the next
    // chapter takes over, so its words turn white as the old ones go.
    const i = L.steps.indexOf(best);
    if (phone && best && best.o !== null && best.o < .5 && L.steps[i + 1]) best = L.steps[i + 1];
    return best ? best.step : "0";
  };

  // Phones: chapter cards fade like the hero lines once their chapter's track
  // has passed: the card stops being pinned and scrolls up, and instead of
  // its words sliding over the drawing (a quote over the board, the headline
  // over the building) they fade out across CARD_FADE px. A card that is
  // still pinned is never faded, even on a short phone where it reaches higher.
  const fadeCards = y => {
    for (const st of L.steps) {
      if (!st.cardH || st === L.steps[L.steps.length - 1]) continue;   // the hero's lines fade in onScroll; the last card leaves with the drawing
      const top = st.top - y, bottom = st.bottom - y;
      if (top > L.vh && st.o === 1) continue;                    // not on screen yet
      const cardBottom = Math.min(Math.max(L.vh, top + st.cardH), bottom);
      const textTop = cardBottom - st.cardH + st.pad;
      const edge = Math.min(L.artEdge, L.vh - st.cardH + st.pad);
      const o = Math.round(Math.min(1, Math.max(0, (textTop - edge + CARD_FADE) / CARD_FADE)) * 50) / 50;
      if (o !== st.o) {
        st.o = o;
        st.card.style.setProperty("--card-fade", String(o));
        st.card.style.pointerEvents = o < .02 ? "none" : "";    // invisible links can't be tapped, but stay in the reading and Tab order
        st.el.classList.toggle("is-rising", o < 1);
      }
    }
  };

  const onScroll = () => {
    ticking = false;
    const y = window.scrollY;                         // the only read
    if (isPhone.matches) fadeCards(y);
    setChapter(nearest(y));
    if (shown !== null && BEATS[shown]) {              // V3: a long chapter moves to its next scene
      const p = beatFor(Number(shown));
      if (p !== part) showPart(Number(shown), p);
    }

    if (isPhone.matches) {
      // Hero lines fade gradually as they slide up under the drawing: fully
      // visible until they reach its edge, gone once it is 56px or 70% of its height under it…
      for (const line of L.lines) {
        if (line.top - y > L.vh + 40 && line.o === 1) continue;   // far below: nothing to do
        const span = Math.max(56, line.h * .7);
        const o = Math.round(Math.min(1, Math.max(0, (line.top - y - L.artEdge + span) / span)) * 50) / 50;
        if (o !== line.o) {
          line.o = o;
          line.el.style.opacity = String(o);
          line.el.style.pointerEvents = o < .02 ? "none" : "";   // not visibility: the h1 and demo button stay reachable
        }
      }
      // …and the drawing bows out as the customer stories arrive.
      const done = L.stories - y < L.vh * 0.92;
      if (done !== S.done) { S.done = done; stage.classList.toggle("is-done", done); }
    } else if (S.done !== false) {
      S.done = false;
      stage.classList.remove("is-done");
      L.lines.forEach(line => { line.o = null; line.el.style.opacity = ""; line.el.style.pointerEvents = ""; });
      L.steps.forEach(st => { if (!st.card) return; st.o = null; st.card.style.removeProperty("--card-fade"); st.card.style.pointerEvents = ""; st.el.classList.remove("is-rising"); });
    }
    // The chapter picker leaves once the customer stories reach the middle of the screen.
    if (picker) {
      const on = !stage.classList.contains("is-offscreen") && !(L.stories - y < L.vh * 0.6);
      if (on !== S.pickerOn) { S.pickerOn = on; picker.classList.toggle("is-on", on); }
    }
  };
  // Phones: faded hero lines and chapter cards stay in the reading and Tab
  // order (they're only untappable), so when keyboard or switch focus lands
  // in one, scroll back to where it is fully shown: just below the drawing
  // for a hero line, the start of its chapter for a card.
  document.addEventListener("focusin", event => {
    if (!isPhone.matches) return;
    const t = event.target;
    let top = null;
    const line = L.lines.find(l => l.o !== null && l.o < 1 && l.el.contains(t));
    if (line) top = Math.max(0, line.top - L.artEdge);          // the line sits just below the drawing, fully shown
    else {
      const st = L.steps.find(s => s.card && s.o !== null && s.o < 1 && s.card.contains(t));
      if (st) top = st.top;
    }
    if (top !== null) window.scrollTo({ top, behavior: "instant" });
  });
  let ticking = false;    // at most one check per frame
  const requestScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } };
  window.addEventListener("scroll", requestScroll, { passive: true });

  // Re-measure when the layout changes, then re-check the chapter. The camera
  // re-frames only if the drawing box itself changed size: Safari's address
  // bar sliding in and out changes the window's height, but not the drawing
  // box (it is sized in svh), so it never triggers a re-frame. Resizes are
  // debounced; the cheap height update for the chapter check happens at once.
  const shownChapter = () => Number(shown ?? reading) || 0;
  let relayoutTimer = 0;
  const relayout = () => {
    const w = artW, h = artH;
    measureLayout();
    measureLabels();
    if (artW !== w || artH !== h) moveCamera(frameFor(sceneStep ?? 0), true);
    else placeLabels();
    requestScroll();
  };
  const relayoutSoon = () => { clearTimeout(relayoutTimer); relayoutTimer = setTimeout(relayout, 150); };
  window.addEventListener("resize", () => { L.vh = window.innerHeight; requestScroll(); relayoutSoon(); });
  new ResizeObserver(relayoutSoon).observe(document.querySelector(".journey-grid") || document.body);
  isPhone.addEventListener("change", () => { camWritten = ""; S.done = null; measureLayout(); moveCamera(frameFor(sceneStep ?? 0), true); requestScroll(); });
  if (document.fonts) document.fonts.ready.then(relayout);   // text heights and label widths change once the web font loads
  heroLines.forEach(line => line.addEventListener("animationend", () => { line.classList.add("is-entered"); relayoutSoon(); }, { once: true }));

  // Start: measure, frame the whole site, then find the chapter in view.
  measureLayout();
  measureLabels();
  moveCamera(frameFor(0), true);
  onScroll();

  // The scroll position that centres a chapter below the header (used by the
  // chapter picker). Resting near a chapter eases it to the centre: that's CSS
  // scroll snapping (styles.css §8 "Gentle snap"), not script, so visitors keep
  // full control of their pace.
  const header = document.querySelector(".site-header");
  const centredAt = el => {
    const box = el.getBoundingClientRect(), top = header ? header.offsetHeight : 68;
    return Math.round(box.top + scrollY + box.height / 2 - (top + (innerHeight - top) / 2));
  };

  /* ---------------------------------------------------------------------------
     Hover the drawing (desktop with a mouse or trackpad): parts of the site
     light up and a small tip says what they are. Only parts that are showing
     in the current chapter react. Edit the words in TIPS.
     --------------------------------------------------------------------------- */
  const TIPS = {
    "#trailer-board": ["The plan", "One live plan the whole site works from."],
    "#trailer": ["Site trailer", "Where the team meets to plan around the board."],
    "#sheet": ["Hoylu workspace", "One workspace for Level 2 that holds every board and view of the work."],
    "#sheet .fmt:nth-child(1)": ["Pull plan", "Trades work back from a milestone together and agree their hand-offs."],
    "#sheet .fmt:nth-child(2)": ["Look-ahead", "The next few weeks, so crews can line up what they need."],
    "#sheet .fmt:nth-child(3)": ["Daily huddle", "A quick check-in on today's tasks; ticks show what's done."],
    "#sheet .fmt:nth-child(4)": ["Takt plan", "Trades move through the zones in a steady rhythm, one after another."],
    "#sheet .reports": ["Insights", "PPC, task states and why work slipped, straight from the plan."],
    "#sheet .head-lookahead": ["Master schedule", "Milestones from P6 that the look-ahead works toward."],
    "#phone-ui": ["Hoylu on a phone", "The task list in the field: mark work done, log why it slipped."],
    "#foreman": ["Foreman", "Updates tasks from the floor, on a phone or tablet."],
    "#pm": ["Project manager", "Runs the plan and sorts out clashes between trades."],
    "#lead": ["Trade lead", "Commits to the work their crew can get done."],
    "#pour-1": ["Concrete crew", "Their pour is a task on the plan, linked to what depends on it."],
    "#pour-2": ["Concrete crew", "Their pour is a task on the plan, linked to what depends on it."],
    "#next-crew": ["Next crew", "Contractors checking their area is ready before they start."],
    "#building": ["The building", "Each floor and room is a place tasks are mapped to."],
    "#crane-a": ["Tower crane", "Lifts go on the plan like any other task."],
    "#crane-b": ["Tower crane", "Lifts go on the plan like any other task."],
    "#mixer": ["Concrete mixer truck", "Deliveries timed to the pour on the plan."],
    "#pickup": ["Flatbed truck", "Materials arriving for the work that needs them next."],
    "#loader": ["Track loader", "Site equipment, working to the same plan as the crews."],
    "#excavator": ["Excavator", "Groundwork for the next phase, on the same plan."],
    ".card": ["Task card", "Trade, task, days and crew."],
  };
  const canHover = window.matchMedia("(hover: hover) and (pointer: fine) and (min-width: 961px)");
  // Set up only on screens with a mouse or trackpad (and the first time one
  // appears, e.g. a window widened past the phone breakpoint): phones skip it.
  let hoverReady = false;
  const initHover = () => {
  if (hoverReady || !canHover.matches) return;
  hoverReady = true;
  const tip = document.createElement("div");
  tip.className = "art-tip";
  tip.setAttribute("aria-hidden", "true");             // decorative: the chapter text carries the story
  tip.innerHTML = "<strong></strong><span></span>";
  document.body.append(tip);
  const parts = Object.entries(TIPS).flatMap(([selector, words]) =>
    [...site.querySelectorAll(selector)].map(el => ({ el, words })));
  const isShowing = el => {                            // hidden parts (opacity 0) still take the mouse, so check
    for (let node = el; node && node !== site; node = node.parentElement) {
      const style = getComputedStyle(node);
      if (Number(style.opacity) < 0.2 || style.visibility === "hidden" || style.display === "none") return false;
    }
    return true;
  };
  // Parts can sit inside other parts (a board inside the look-ahead sheet), so
  // keep a stack: the innermost part under the pointer is the one that shows.
  const hotStack = [];
  const showTop = () => {
    parts.forEach(({ el }) => el.classList.remove("is-hot"));
    const top = hotStack[hotStack.length - 1];
    if (!top) { tip.classList.remove("is-on"); return; }
    top.el.classList.add("is-hot");
    tip.querySelector("strong").textContent = top.words[0];
    tip.querySelector("span").textContent = top.words[1];
    tip.classList.add("is-on");
  };
  const cool = () => { hotStack.length = 0; showTop(); };
  parts.forEach(part => {
    const { el } = part;
    el.classList.add("hoverable");
    el.addEventListener("pointerenter", () => {
      if (!canHover.matches || !isShowing(el)) return;
      if (!hotStack.includes(part)) hotStack.push(part);
      hotStack.sort((a, b) => (a.el.contains(b.el) ? -1 : b.el.contains(a.el) ? 1 : 0));   // outer first, innermost last
      showTop();
    });
    el.addEventListener("pointerleave", () => {
      const i = hotStack.indexOf(part);
      if (i >= 0) { hotStack.splice(i, 1); showTop(); }
    });
  });
  site.addEventListener("pointermove", event => {
    if (!tip.classList.contains("is-on")) return;
    const x = Math.min(event.clientX + 16, innerWidth - tip.offsetWidth - 12);
    tip.style.transform = `translate(${x}px, ${event.clientY + 18}px)`;
  });
  window.addEventListener("scroll", () => { if (hotStack.length) cool(); }, { passive: true });
  };
  initHover();
  canHover.addEventListener("change", initHover);

  // Clicking a circle in the chapter picker glides to that chapter, centred.
  pickerLinks.forEach(link => link.addEventListener("click", event => {
    const chapter = chapters.find(c => c.dataset.step === link.dataset.step);
    if (!chapter) return;
    event.preventDefault();
    const smooth = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.scrollTo({ top: centredAt(chapter), behavior: smooth ? "smooth" : "auto" });
    history.replaceState(null, "", link.hash);
  }));

  // Pause looping motion while nobody can see it: CSS loops (rain, the pulse)
  // pause on .is-offscreen; the chapter 5 collaborators stop when the drawing
  // leaves the screen or the tab is hidden, and pick up again on return.
  const halt = () => { glideRun++; cancelLater(); };
  const resume = () => {
    const n = sceneStep;
    if (shown === null || !SEQUENCES[n] || reduceMotion.matches) return;
    if (!stage.classList.contains("seq-done")) showPart(Number(shown), part, true);  // interrupted mid-way: replay it
    else if (n === 5 && !isPhone.matches) collaborate();        // desktop: the collaborators carry on
  };
  document.addEventListener("visibilitychange", () => (document.hidden ? halt() : resume()));
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(([entry]) => {
      const off = !entry.isIntersecting;
      if (off === stage.classList.contains("is-offscreen")) return;
      stage.classList.toggle("is-offscreen", off);
      S.pickerOn = null; requestScroll();                       // the picker hides with the drawing
      if (off) halt(); else resume();
    }, { rootMargin: "60px 0px" }).observe(stage);
  }
}


/* =============================================================================
   4. CLOSING — the Hoylu mark builds itself above the call to action once a
   third of the section is on screen (styles.css §14 animates it).
   ============================================================================= */
const closing = document.querySelector(".closing-hoylu");
if (closing && "IntersectionObserver" in window) {
  const watcher = new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting) { closing.classList.add("is-in"); watcher.disconnect(); }
  }, { threshold: 0.35 });
  watcher.observe(closing);
} else if (closing) closing.classList.add("is-in");


/* =============================================================================
   V3 · PRODUCT SHOWCASE TABS (section#platform)
   Four capabilities; one panel shows at a time. Arrow keys, Home and End move
   between tabs, as WAI-ARIA tabs do.
   ============================================================================= */
(() => {
  const tabs = [...document.querySelectorAll('.show-tabs [role="tab"]')];
  if (!tabs.length) return;
  const select = (tab, focus = true) => {
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute("aria-selected", String(on));
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
    if (focus) tab.focus();
  };
  tabs.forEach((tab, i) => {
    tab.addEventListener("click", () => select(tab, false));
    tab.addEventListener("keydown", e => {
      const k = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (k) { e.preventDefault(); select(tabs[(i + k + tabs.length) % tabs.length]); }
      if (e.key === "Home") { e.preventDefault(); select(tabs[0]); }
      if (e.key === "End") { e.preventDefault(); select(tabs[tabs.length - 1]); }
    });
  });
})();


/* =============================================================================
   V5 · REVIEW NOTES — internal notes (approvals, placeholders) stay hidden
   unless the footer switch is on; the choice is remembered on this device.
   ============================================================================= */
(() => {
  const box = document.getElementById("show-review");
  if (!box) return;
  const set = on => { document.body.classList.toggle("show-review", on); box.checked = on; };
  try { set(localStorage.getItem("hoylu-review-notes") === "1"); } catch (e) {}
  box.addEventListener("change", () => {
    set(box.checked);
    try { localStorage.setItem("hoylu-review-notes", box.checked ? "1" : "0"); } catch (e) {}
  });
})();


/* =============================================================================
   V5 · WHERE AM I — the header link for the section on screen is marked
   (aria-current="location" plus a visible underline), so a visitor deep in a
   15,000px page can see which part they're in and what the menu leads to.
   Integrations, the journey and the closing scene have no header link, so
   nothing is marked there.
   ============================================================================= */
(() => {
  const links = [...document.querySelectorAll('#site-nav a[href^="#"]')];
  const pairs = links.map(a => [a, document.querySelector(a.getAttribute("href"))]).filter(([, s]) => s);
  if (!pairs.length) return;
  const header = document.querySelector(".site-header");
  let current = null, queued = false;
  const update = () => {
    queued = false;
    // The section that holds a line a third of the way down the screen below the header.
    const top = header ? header.getBoundingClientRect().bottom : 0;
    const probe = top + (innerHeight - top) / 3;
    let hit = null;
    for (const [a, s] of pairs) {
      const r = s.getBoundingClientRect();
      if (r.top <= probe && r.bottom > probe) { hit = a; break; }
    }
    if (hit === current) return;
    if (current) current.removeAttribute("aria-current");
    if (hit) hit.setAttribute("aria-current", "location");
    current = hit;
  };
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  window.addEventListener("scroll", queue, { passive: true });
  window.addEventListener("resize", queue);
  update();
})();
