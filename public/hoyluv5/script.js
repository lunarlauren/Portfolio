/* =============================================================================
   HOYLU WEBSITE CONCEPT V3 — script.js
   laur3n.net/hoyluv5 · an unofficial concept by Laur3n (not the official Hoylu site)

   V5 tells the journey in ten chapters (index.html .j-step[data-step="0…9"]).
   The drawing and its states are V2's: CHAPTERS below describes V2's scene
   states (0-6; scenes 2 and 6 have a second look, beat 2, on data-sub), and
   SCENES maps each chapter to the one scene it shows: the picture changes
   only when you scroll to another chapter, never while you read
   (TRAJECTORY.md, pass 2). The lifecycle rail (.lc-rail) follows PHASES.

   What this file does
     1. The gradient scrollbar on the right edge (fill + click/drag)
     2. The MENU button on narrow screens
     3. The story: works out which chapter is being read, and for that chapter
          • writes data-step="N" on the stage, so styles.css (§11) can show,
            hide and move parts of the drawing
          • moves the camera (zooms and pans the drawing)
          • arranges the six task cards and draws the lines between them
          • shows the one label that names what changed (desktop)
          • plays the one short move in scenes 3 and 5 (mark it done,
            every trade), then holds still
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

/* script.js loaded and parsed. The inline script in index.html's <head> sets
   html.js straight away, so the pinned story layout shows from the first
   frame; at DOMContentLoaded it takes .js off again unless this flag is set,
   so if this file is blocked, fails to load or doesn't parse, the page falls
   back to the one-column no-JavaScript layout (styles.css, html:not(.js))
   instead of chapter words scrolling over a pinned drawing. */
window.hoyluV5Script = true;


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
     beats    Scenes 2 and 6 only: the camera for their second look (beat 2).
     labels   Desktop labels: [named point, text, colour, [dx, dy] offset, beat].
              At most one per chapter, naming the one thing that changed
              (TRAJECTORY.md, pass 4).
     phoneLabel  true also shows the label on phones; an [dx, dy] array
              shows it there at that offset instead. Scene 1 (pre-design,
              Dec 27: the sketches on the plot are too small to name
              themselves) and scenes 3 and 4
              ("mark it done", "rain stops the pour"): they share the wide
              site frame (pass 8), so their one change is too small to read
              on a phone without it. Every other phone frame is already
              close on its subject.
     phoneChapters  with phoneLabel: the chapters (SCENES keys) whose phone
              frame shows the label; others hide it on phones. Scene 0 names
              the trailer's plan in chapter 4 (the wide site frame), not in
              the phone hero.
     pulse    true sends the dashed pulse from the foreman's phone to the board.
   ----------------------------------------------------------------------------- */
const CHAPTERS = [
  { // 0 · Hero — "Visual Construction Collaboration"
    camera: { desktop: [40, 20, 900, 740], phone: [150, 10, 700, 720] },   // desktop (Dec 31): framed below the stage rail (CLEAR_RAIL), 740 tall (was 760: the 20 units cut sit under the mixer, empty plaza)
    cards: "sched", status: { c1: "committed", c2: "committed" }, links: false,
    labels: [["board", "The plan, in the site trailer", "blue", [0, -18]]],
    phoneLabel: [0, -40], phoneChapters: [4],   // Jan 1 2027: chapter 4 ("Keep every trade moving together") shares this scene in the wide site frame, where the trailer's plan is ~50px wide on a phone and was unnamed; the pill names it there, not in the phone hero (its words already say it)
    pulse: true,
  },
  { // 1 · Visualize where work happens — pre-design: sketches on the empty plot
    camera: { desktop: [250, 150, 620, 500], phone: [330, 230, 440, 420] },   // pre-design: close on the plot
    cards: "zones", status: { c1: "committed", c2: "committed" }, links: false,
    labels: [["sketch", "Concept sketches", "yellow", [-150, -60]]],
    phoneLabel: [-20, -64],   // Dec 27: on phones the plot alone read as people on an empty lot; the pill names the sketches, just above them (the desktop offset ran it into the left margin)
  },
  { // 2 · One set of tasks, every way you plan — four boards, same six tasks
    camera: { desktop: [-50, -70, 790, 590], phone: [12, 292, 258, 170], short: [12, 290, 258, 112, 1.26], narrow: [-31, -45, 480, 540] },   // narrow (Dec 31): small laptops and landscape tablets (NARROW_MAX_W) frame the planning board and the tender package, so the six views' names and the bidders read (1024x768: median 5.9 → 9.7px); the model stays out of frame, its pill hidden. 540 tall so landscape phones (short boxes) keep the desktop frame: a shorter one pushed the board title under their stage rail   // short (Dec 27): an iPhone in Safari (390x664) and 375x667 zoom to 1.26 on the package and its bidders, so "Bidder A-C" (7.6 units) land at 9.6px instead of hidden
            // phones: the tender package and its three bidders, close enough that "Bidder A-C" read, with room under Bidder C so the fade above the words leaves it alone
    beats: { 2: { desktop: [-50, -70, 790, 590], narrow: [-31, -45, 480, 540], phone: [10, 26, 360, 290], short: [21, 42, 336, 130, 1.12, 304] } },   // short (Dec 27): detailed design; the six views' names (8.6 units) landed at 7-9px on phones (hidden), a board of shapes; at zoom 1.12 on the board alone they read at 9.6px+, the lower row cut by the fade where room is short
    cards: "pull", status: { c1: "committed", c2: "committed" }, links: false,
    labels: [
      ["tender", "Tender: one package, every bidder", "blue", [65, 119], 0],  // schematic design (beat 0): a caption under the package and its bidders, clear of "Bidder A"
      ["mep", "Detailed design model", "blue", [110, 0], 2],                  // detailed design
    ],
  },
  { // 3 · Mark it done, the next crew moves in — see SEQUENCES[3]
    camera: { desktop: [190, 170, 620, 500], phone: [260, 250, 500, 470] },
    cards: "sched", status: { c1: "committed", c2: "committed" }, links: false,
    labels: [["lv2face", "Level 2 ready", "green", [124, -10]]],     // on Level 2's green band, right of the phone
    phoneLabel: true,
    pulse: true,
  },
  { // 4 · Rain stops the pour — the reason goes on the task
    camera: { desktop: [190, 40, 690, 620], phone: [230, 60, 640, 700] },   // wide enough to keep the plan board in view
    cards: "shift", status: { c1: "complete", c2: "incomplete", c5: "committed" }, links: true,
    labels: [["foreman", "Weather logged", "coral", [0, -64]]],
    phoneLabel: true,
  },
  { // 5 · Every trade, one floor — they settle the order together; see SEQUENCES[5]
    camera: { desktop: [-115, -45, 750, 614], phone: [26, 80, 348, 230], short: [26, 94, 348, 150, 0.92] },   // short (Dec 31): 150 units at least (was 174; centre 4 units higher, so the top card clears the stage rail), so a 375x667 phone (146px of room) also reaches zoom 0.92 and names the cards instead of six nameless bars; 390x664 and taller crop as before   // short (Dec 27): the quote under the words leaves 160-193px even on a 390x844 phone, so the full frame put the card titles at 7-8px (hidden); at zoom 0.92 they land at 9.7px
            // phones: the six cards, titles at 10px (pass 6)
    cards: "conflict", status: { c1: "complete", c2: "complete", c3: "clash", c4: "clash", c5: "committed" }, links: true,
    labels: [["conflict", "Trades collide here", "coral", [60, -10]]],
    doneLabel: "Order agreed",   // Jan 2 2027: once the board settles (.seq-done) the clash on Level 2 fades, so the pill says what the chapter ends on instead of naming a collision that is no longer drawn
  },
  { // 6 · Daily planning becomes clear reporting — the board becomes reports
    camera: { desktop: [-60, -40, 640, 500], phone: [182, 82, 196, 230], short: [182, 84, 196, 177, 1.06] },   // phone and short (Dec 31): from the card's top edge (y 82, was 76 and 78), with the card 12 units shorter (hoyluv5-site.py, simplify_insights), so "Crew", its last row, ends above the fade instead of inside it (390x844: Crew dimmed to a ghost)   // short (Dec 27): with 188-204px of room (390x664, 390x844) the full frame put PPC and "Why work slipped" at 7-8px (hidden); at zoom 1.06 they land at 9.5px
      // close on the board so the reports are readable; phones: Insights only (pass 6)
    beats: { 2: { desktop: [-110, -80, 850, 740], phone: [244, 102, 112, 186], tablet: [16, 32, 346, 266], short: [244, 100, 112, 96], narrow: [-20, -40, 472, 584] } },   // narrow (Dec 30): the board frame of chapters 7-8 (SHARED_FRAMES), so on small laptops and landscape tablets the camera holds still from 7 to 9 and the issue board reads   // short: phones with less room than the phone frame is tall (an iPhone in Safari, 375x667, 360x740) crop it from the bottom to that room, never under 96 units, so the closed issues keep ~10px names instead of three nameless grey bars (Dec 27)   // desktop (Dec 31, V5): 850 wide, from x -110 (was 810 from -120): from 1440px up the frame's right edge lands on the window's edge, where the chapter picker floats over its last ~50px, so the finished building's right face (x 673) ran under the picker and off-screen (1440x900: to 1422px, picker at 1391). Now it ends 19-85px left of the picker at 1280-2560px; the board keeps its place clear of the oval fade (shifting the frame instead faded "Handover" and "Open"), about 5% smaller   // desktop (Dec 26): the board and the finished building only, no empty plaza, so the board reads ~1.2x larger (at 1440x900 "Open" 7.9 → 9.5px, issue titles ~8.6 → 10.6px)   // tablet: portrait tablets (phone layout, box ≥ 560px wide) see the whole board, its title and the Open / In progress / Done headers, instead of the Done column with two nameless grey columns beside it (Dec 26)   // handover: the finished building and the issue board; phones: the board's Done column, its three closed issues just under the stage rail, clear of the fade above the tall final card (Dec 26: y 98 → 102, so the first card starts ~8px under the rail)
    cards: "reports", status: { c1: "complete", c2: "complete", c3: "complete", c4: "complete", c5: "committed", c6: "incomplete" }, links: false,
    labels: [["handover", "One handover plan", "green", [0, -16], 2]],     // handover
  },
];



/* Pass 8 · Calmer camera (TRAJECTORY.md). Neighbouring chapters that tell
   one part of the story hold one frame, so the camera stays still between
   them and only the drawing's one change moves. Keyed by chapter number (not
   scene); a device left out keeps each chapter's own frame. Phones keep
   their own frames for 7-8, because pass 6 framed each on its one subject. */
const SHARED_FRAMES = {
  site:  { desktop: [190, 40, 690, 620], phone: [230, 60, 640, 700] },   // 4-6: the trailer board, the building, the foreman
  board: { desktop: [-115, -45, 750, 614], narrow: [-20, -40, 472, 584] },   // 7-8: the look-ahead board becomes the reports; narrow: see NARROW_MAX_W
};
const FRAME_OF_CHAPTER = { 4: "site", 5: "site", 6: "site", 7: "board", 8: "board" };

/* Which task depends on which (drawn as lines from the first card's right
   edge to the second card's left edge when a chapter has links: true). */
const DEPENDENCIES = [["c1", "c3"], ["c1", "c5"], ["c3", "c5"], ["c4", "c5"], ["c2", "c6"], ["c5", "c6"]];

/* Each chapter's scene in the drawing: [scene, beat]. */
const SCENES = {
  0: [0, 0],                // hero: the whole project at once
  1: [1, 0],                // pre-design: sketches on the plot
  2: [2, 0],                // schematic: the massing model, the planning board and the tender package
  3: [2, 2],                // detailed design: the design model beside the full planning board
  4: [0, 0],                // construction: the live site
  5: [3, 0],                // mark it done
  6: [4, 0],                // rain stops the pour
  7: [5, 0],                // every trade, one floor
  8: [6, 0],                // daily planning becomes reporting
  9: [6, 2],                // handover: issues done, the owner and GC walk it through
};
/* Where each chapter sits on the lifecycle rail. Phases: pre, schem, detail,
   build, hand ("all" lights the whole rail). */
const PHASES = { 0: "all", 1: "pre", 2: "schem", 3: "detail", 4: "build", 5: "build", 6: "build", 7: "build", 8: "build", 9: "hand" };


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
    // A tap on the dimmed page below the panel (the nav's ::after) closes it.
    if (event.target === nav && event.clientY > nav.getBoundingClientRect().bottom) {
      nav.classList.remove("open");
      toggle.setAttribute("aria-expanded", "false");
      return;
    }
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
  // V5 · Dec 30 2026: focus moving on to the page closes it as well (Tab or
  // Shift+Tab out of the header, or Tab after opening it with a tap while
  // focus was in the page). The open panel covers most of a phone screen,
  // so that focus went to links hidden behind it (WCAG 2.4.11), with the
  // menu still open. Focus in the header (the Demo button, the logo) keeps it open.
  const header = toggle.closest(".site-header") || nav;
  document.addEventListener("focusin", event => {
    if (!header.contains(event.target)) closeMenu();
  });
}


/* =============================================================================
   3. THE STORY
   ============================================================================= */
const stage = document.querySelector("[data-stage]");                 // figure.journey-stage
const chapters = [...document.querySelectorAll(".j-step[data-step]")]; // the chapter texts, in order
const site = stage && stage.querySelector("svg.site");                 // the drawing
const labelLayer = stage && stage.querySelector(".art-tags");          // where labels and the note live
const blueprint = site ? JSON.parse(site.dataset.blueprint) : null;    // named points and card layouts from the drawing

// Same breakpoint as styles.css: the phone layout (drawing on top, pinned
// text card below) is for screens up to 960px wide AND over 500px tall.
// Phones held sideways (≤500px tall) get the side-by-side layout instead: a
// pinned card under a 200px drawing had only ~120px left and cut chapters off.
// Tall portrait tablets up to 1100px wide (a 12.9-13" iPad held upright,
// 1024x1366) get the phone layout too: side by side, their drawing was a
// 500px-wide strip with half the screen empty above and below it.
const isPhone = window.matchMedia("(max-width: 960px) and (min-height: 501px), (min-width: 961px) and (max-width: 1100px) and (max-aspect-ratio: 4/5)");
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
  let sceneStep = null;  // the scene on screen
  let chapterNow = null;  // the chapter being read (pass 8: some share a frame)
  const NARROW_MAX_W = 760;   // side-by-side layout with a drawing box narrower than this (1024-1194px windows: landscape tablets, small laptops): a frame's optional "narrow" framing wins
  const NARROW_FRAMES = new Set([...Object.values(SHARED_FRAMES), ...CHAPTERS.flatMap(c => [c.camera, ...Object.values(c.beats || {})])].map(f => f.narrow).filter(Boolean));
  // Only where it really zooms in: a box this narrow and tall enough that the narrow frame lands
  // at least 15% larger (landscape phones, short and wide, keep the desktop frame).
  const zoomOf = f => Math.min(artW / f[2], artH / f[3]);
  const narrowWins = f => Boolean(f.narrow) && artW < NARROW_MAX_W && zoomOf(f.narrow) > 1.15 * zoomOf(f.desktop);
  /* V5 · Desktop frames centred in the part of the box below the stage rail,
     not the whole box: the rail sits over the box's top ~40px, so the hero's
     crane (drawing y 26) ran 6-33px up under the stage names at 1280x720,
     1366x768, 1536x864 and 1920x1080 while 60-110px of empty plaza showed
     under the ground. Only the hero: later chapters frame their own subject. */
  const CLEAR_RAIL = new Set([CHAPTERS[0].camera.desktop]);
  const RAIL_GAP = 12;        // px between the rail's stage names and the framed drawing
  let camNarrow = false;      // the camera is on a narrow frame (placeLabels hides pills whose point is out of it)
  const TABLET_MIN_W = 560;   // phone layout this wide or wider: a frame's optional "tablet" framing wins
  const frameFor = (n, b = beat) => {
    const device = isPhone.matches ? "phone" : "desktop";
    const shared = SHARED_FRAMES[FRAME_OF_CHAPTER[chapterNow]];
    if (shared && shared[device]) return device === "desktop" && narrowWins(shared) ? shared.narrow : shared[device];
    const c = CHAPTERS[n], frame = (c.beats && c.beats[b]) || c.camera;
    if (device === "desktop" && narrowWins(frame)) return frame.narrow;
    if (device === "phone" && frame.tablet && artW >= TABLET_MIN_W) return frame.tablet;
    if (device === "phone" && frame.short) {
      // Short phones: when the phone frame would land below the short frame's zoom (5th value,
      // px per drawing unit, default 1), crop it to the room there is at that zoom (never below
      // the short frame's height), so its words keep their size instead of falling under MIN_TEXT_PX.
      // Without a zoom the crop keeps the short frame's top (handover); with one it stays centred
      // on the short frame, so a board's first and last rows are cut evenly, if at all, but never
      // reaches above the phone frame's top (where a neighbouring board's half-cut words would show).
      // A 6th value lets a narrow phone crop the right edge too, down to that width, keeping the
      // left edge (detailed design on a 360px Android: the board is wider than the screen at zoom).
      const room = roomFor(chapterNow), full = frame.phone, [sx, sy, sw, sh, z, minW] = frame.short, zoom = z || 1;
      if (Math.min(artW / full[2], room / full[3]) < zoom) {
        const h = Math.max(sh, room / zoom);
        const w = minW ? Math.min(sw, Math.max(minW, artW / zoom)) : sw;
        return [sx, z ? Math.max(full[1], sy + sh / 2 - h / 2) : sy, w, h];
      }
    }
    return frame[device];
  };
  const camMs = () => (isPhone.matches ? 400 : 800);  // styles.css §11: .site transition (.4s on phones)

  /* Phones: words in the drawing that the frame would show below MIN_TEXT_PX
     are hidden (.too-small), so a chapter shows its boards as shapes rather
     than as unreadable 3-7px text (TRAJECTORY.md, pass 6). Each word's size in
     drawing units is measured once; the camera's scale says how big it lands. */
  const MIN_TEXT_PX = 9.5;
  let wordUnits = null, wordScale = -1;
  const sizeWords = scale => {
    const limit = isPhone.matches ? MIN_TEXT_PX / scale : 0;   // desktop: show every word
    if (limit === wordScale) return;
    wordScale = limit;
    if (!wordUnits) {
      const root = site.getScreenCTM();
      if (!root) return;
      const inv = root.inverse();
      wordUnits = [...site.querySelectorAll("text")].map(t => {
        const own = t.getScreenCTM(), m = own ? inv.multiply(own) : { a: 1, b: 0 };   // no matrix: count it unscaled
        return [t, parseFloat(getComputedStyle(t).fontSize) * Math.hypot(m.a, m.b)];
      });
    }
    wordUnits.forEach(([t, u]) => t.classList.toggle("too-small", u < limit));
  };

  /* Phones: the room the drawing really has above the chapter's words.
     A pinned card taller than the space under the drawing (a quote on a
     short phone, or any iPhone in Safari with its bars showing) reaches up
     over the drawing's lower part. Instead of the words sitting on the
     board, the camera frames the chapter's subject in the part above them,
     and the drawing below fades into the page there (styles.css, --fit-h).
     Measured against the small viewport (the stage is sized in svh), so
     Safari's bars sliding never re-frame. Chapters that share a frame
     (SHARED_FRAMES) share the smallest room, so their camera stays still. */
  const CARD_OVERLAP = 20;   // px the label normally sits over the drawing's faded edge
  const MIN_ROOM = 96;       // never frame into less than this
  const roomFor = n => {
    if (!isPhone.matches || n === null || !L.steps.length) return artH;
    const group = FRAME_OF_CHAPTER[n] && SHARED_FRAMES[FRAME_OF_CHAPTER[n]].phone
      ? Object.keys(FRAME_OF_CHAPTER).filter(k => FRAME_OF_CHAPTER[k] === FRAME_OF_CHAPTER[n]) : [String(n)];
    let room = artH;
    for (const st of L.steps) {
      if (!st.cardH || !group.includes(st.step)) continue;
      room = Math.min(room, L.stageBottom - st.cardH + st.pad - L.artTop + CARD_OVERLAP);
    }
    if (room >= artH) return artH;
    // Fitted: the subject ends just above the label, not on the faded edge it would normally share with it.
    return Math.round(Math.max(Math.min(MIN_ROOM, artH), room - CARD_OVERLAP - 6));
  };
  let fitWritten = -1;

  const moveCamera = (frame, instant = false) => {
    const boxW = artW, boxH = artH;
    if (!boxW || !boxH) return;
    camNarrow = NARROW_FRAMES.has(frame);
    stage.classList.toggle("cam-narrow", camNarrow);   // styles.css: the handover board keeps its corners
    const fitH = roomFor(chapterNow);   // phones: the part of the box above the pinned words
    if (fitH !== fitWritten) {
      fitWritten = fitH;
      stage.style.setProperty("--fit-h", fitH < boxH ? `${fitH}px` : "");
      stage.style.setProperty("--fit-cut", fitH < boxH ? `${boxH - fitH}px` : "");
    }
    // How the browser fits the whole drawing in the box (no transform)…
    const fitScale = Math.min(boxW / DRAWING[2], boxH / DRAWING[3]);
    const fitX = (boxW - DRAWING[2] * fitScale) / 2, fitY = (boxH - DRAWING[3] * fitScale) / 2;
    // …and the scale and shift that centre `frame` in the box (on phones, in
    // the part of it above the chapter's words) instead.
    const top = !isPhone.matches && CLEAR_RAIL.has(frame) ? Math.max(0, Math.min(boxH / 4, Math.round((L.railBottom || 0) - (L.artTop || 0) + RAIL_GAP) || 0)) : 0;
    const scale = Math.min(boxW / frame[2], (fitH - top) / frame[3]);
    const zoom = scale / fitScale;
    const moveX = boxW / 2 - scale * (frame[0] + frame[2] / 2) - zoom * fitX;
    const moveY = top + (fitH - top) / 2 - scale * (frame[1] + frame[3] / 2) - zoom * fitY;

    const transform = `translate(${moveX.toFixed(1)}px, ${moveY.toFixed(1)}px) scale(${zoom.toFixed(4)})`;
    cam = { x: moveX + zoom * fitX, y: moveY + zoom * fitY, s: scale, w: boxW, h: boxH };
    sizeWords(scale);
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
    if (chapter.doneLabel) { el.dataset.text = text; el.dataset.done = chapter.doneLabel; }
    if (chapter.phoneLabel) el.classList.add("on-phone");
    if (chapter.phoneChapters) el.dataset.phoneChapters = chapter.phoneChapters.join(" ");
    el.dataset.sub = sub === undefined ? "" : String(sub);
    const [x, y] = blueprint.anchors[point];
    el.dataset.at = `${x + dx},${y + dy}`;          // in drawing units
    const [pdx, pdy] = Array.isArray(chapter.phoneLabel) ? chapter.phoneLabel : [dx, dy];
    el.dataset.atPhone = `${x + pdx},${y + pdy}`;   // where it sits on phones
    el.dataset.point = `${x},${y}`;                 // what it names
    labelLayer.append(el);
    return el;
  }));

  // Each pill's size, measured once (and again when fonts load or the window
  // resizes), so placing them while the camera moves never forces a layout.
  const labelSize = new Map();
  const measureLabels = () => labels.forEach(label => labelSize.set(label, [label.offsetWidth || 120, label.offsetHeight || 28]));
  /** The scene's move has finished (or reduced motion skipped it): styles.css
      shows the settled picture on .seq-done, and a label with a doneLabel says
      so. off: back to the opening state when a chapter (re)starts. */
  const setDone = (on = true) => {
    stage.classList.toggle("seq-done", on);
    labels.forEach(label => {
      if (!label.dataset.done) return;
      const text = on && label.dataset.chapter === String(sceneStep) ? label.dataset.done : label.dataset.text;
      if (label.textContent === text) return;
      label.textContent = text;
      labelSize.set(label, [label.offsetWidth || 120, label.offsetHeight || 28]);
    });
    placeLabels();
  };
  function placeLabels() {
    if (!cam) return;
    labels.forEach(label => {
      const phone = isPhone.matches;
      const [x, y] = (phone ? label.dataset.atPhone : label.dataset.at).split(",").map(Number);
      // Keep the whole pill on screen: inside the frame, clear of the chapter
      // picker on the right edge, and below the top / above the bottom.
      // Phones have no picker there, and the drawing fades into the page from
      // 72% of the room above the words (styles.css), so the pill stays above that.
      const [w, h] = labelSize.get(label) || [120, 28];
      const half = w / 2 + 8, halfH = h / 2 + 8;
      // Narrow drawing boxes (NARROW_MAX_W) frame the board alone: a pill whose point is
      // out of frame is hidden, not pushed to the edge where it would name something else
      // (chapter 7's "Trades collide here" landed on the site trailer).
      const sx = cam.x + cam.s * x, sy = cam.y + cam.s * y;
      label.style.visibility = !phone && camNarrow && (sx < 0 || sx > cam.w - 64 || sy < 0 || sy > cam.h) ? "hidden" : "";
      const bottom = phone ? Math.min(cam.h, fitWritten > 0 ? fitWritten : cam.h) * .72 : cam.h;
      const top = Math.max(halfH, Math.min(bottom - halfH, cam.y + cam.s * y));
      label.style.left = `${Math.max(half, Math.min(cam.w - half - (phone ? 0 : 64), cam.x + cam.s * x)).toFixed(1)}px`;
      label.style.top = `${top.toFixed(1)}px`;
      // Phones, labels limited to some chapters (phoneChapters): where the room is
      // so short that the pill is pushed down onto the thing it names (375x667:
      // onto the trailer's plan), it stays hidden rather than cover it.
      if (phone && label.dataset.phoneChapters) {
        const py = cam.y + cam.s * Number(label.dataset.point.split(",")[1]);
        label.classList.toggle("covers", top + h / 2 > py + 6);   // the point is the plan's top edge
      }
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
  /** Linked tasks move together: slide cards `ids` to their spots in `layout`
      at once, re-routing the lines as they go; `rider` (a cursor) keeps its
      place on the first card. Stops, like glide(), if the chapter changes. */
  const follow = (ids, layout, ms, rider = null) => new Promise(done => {
    const run = glideRun, start = performance.now();
    const from = Object.fromEntries(ids.map(id => [id, [...cardPos[id]]]));
    const riderFrom = rider && cursorAt.get(rider);
    ids.forEach(id => { cards[id].style.transition = "none"; });
    if (rider) rider.style.transition = "none";
    const frame = now => {
      if (run !== glideRun) return done(false);
      const t = Math.min(1, (now - start) / ms), k = ease(t);
      ids.forEach(id => {
        const [fx, fy] = from[id], [tx, ty] = layout[id];
        cardPos[id] = [fx + (tx - fx) * k, fy + (ty - fy) * k];
        cards[id].style.transform = `translate(${cardPos[id][0]}px, ${cardPos[id][1]}px)`;
      });
      if (riderFrom) {
        const [fx, fy] = from[ids[0]];
        moveCursor(rider, riderFrom[0] + cardPos[ids[0]][0] - fx, riderFrom[1] + cardPos[ids[0]][1] - fy);
      }
      followLinks();
      if (t < 1) requestAnimationFrame(frame);
      else { ids.forEach(id => { cards[id].style.transition = ""; }); if (rider) rider.style.transition = ""; done(true); }
    };
    requestAnimationFrame(frame);
  });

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
    // Then everything holds still while you read (TRAJECTORY.md, pass 1).
    5: async status => {
      const run = glideRun;
      const [ex, ey] = cardPos.c3, [dx, dy] = cardPos.c5;
      moveCursor(cursorPM, cardPos.c4[0] - 30, cardPos.c4[1] + 60);
      moveCursor(cursorElec, ex + 70, ey - 20);
      moveCursor(cursorDry, dx + 80, dy + 50);
      if (reduceMotion.matches) {                     // no dragging: show the settled plan
        arrangeCards("resolved", { ...status, c3: "plan", c4: "plan" });
        // Cursors end where the animated version leaves them (Dec 31): the
        // project manager holds plumbing, the drywall lead rides drywall,
        // instead of pointing at empty board where the cards used to be.
        moveCursor(cursorPM, ...grip("c4"));
        moveCursor(cursorDry, cardPos.c5[0] + 80, cardPos.c5[1] + 50);
        drawLinks(true, false); setDone();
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
      drawLinks(true, false);
      // The linked tasks follow (Dec 26): drywall and inspection slide right
      // to start after plumbing, so the settled board is the same agreed
      // sequence reduced motion shows, not drywall starting before the
      // plumbing it depends on.
      if (!(await pause(200))) return;
      if (run !== glideRun) return;
      if (!(await follow(["c5", "c6"], blueprint.layouts.resolved, 700, cursorDry))) return;
      setDone();
    },
  };


  /* ---------------------------------------------------------------------------
     The scene's beat (data-sub) picks its camera and label; the rail follows
     the chapter.
     --------------------------------------------------------------------------- */
  const rail = stage.querySelector(".lc-rail");
  const applyBeat = (n, instant = false) => {
    stage.dataset.sub = beat;
    moveCamera(frameFor(n), instant);
    labels.forEach(label => {
      label.classList.toggle("is-on",
        label.dataset.chapter === String(n) && (label.dataset.sub === "" || label.dataset.sub === beat));
      // phones: a label limited to some chapters (phoneChapters) stays off in the others
      if (label.dataset.phoneChapters) label.classList.toggle("phone-off", !label.dataset.phoneChapters.split(" ").includes(String(chapterNow)));
    });
  };
  const setRail = n => {
    if (!rail) return;
    rail.dataset.phase = PHASES[n] || "all";
    const el = chapters.find(c => c.dataset.step === String(n));
    rail.dataset.tone = (el && el.dataset.tone) || "";   // the current stage takes the chapter's colour
  };

  /* ---------------------------------------------------------------------------
     Show chapter n in the drawing.
     --------------------------------------------------------------------------- */
  /* Each chapter shows one scene, the same whichever way you scroll into it.
     Arriving replays the scene's set-up (cards, lines, its one short move). */
  const showChapter = n => {
    const [sc, b] = SCENES[n] || SCENES[0];
    chapterNow = n;
    setRail(n);
    beat = String(b);
    sceneStep = sc;
    const chapter = CHAPTERS[sc];
    cancelLater();
    stage.dataset.step = String(sc);                 // styles.css §11 and §16 do the rest
    setDone(false);
    arrangeCards(chapter.cards, chapter.status);
    drawLinks(chapter.links, sc === 5);              // scene 5 starts with the clash in coral
    applyBeat(sc);
    stage.classList.toggle("pulse-on", Boolean(chapter.pulse));
    glideRun++;                                       // stop any collaborators still dragging
    SEQUENCES[sc]?.(chapter.status);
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
    const stickyTop = parseFloat(getComputedStyle(stage).top) || 0;
    L.artEdge = stickyTop + art.offsetTop + artH - 48;
    L.artTop = stickyTop + art.offsetTop;                  // the drawing box's top on screen, while pinned
    L.stageBottom = stickyTop + stage.offsetHeight;        // the screen's bottom with Safari's bars showing (the stage is svh tall)
    L.stories = stories ? pageTop(stories) : Infinity;
    // V5 · Short phones (an iPhone SE in Safari with its bars showing, a small
    // Android): a chapter whose words are taller than the room under the stage
    // rail (or nearly so) reaches up over the drawing while it is pinned, so its
    // headline sat on the drawing's lines and labels, or on the rail's stage name.
    // Such a card (.is-tall) gets the page colour behind its words instead
    // (styles.css, §9), so they read as a clean text screen. Measured against
    // the small viewport (L.stageBottom), so Safari's bars sliding don't flip it.
    // Also a card that leaves the drawing less than TALL_ROOM px under the rail:
    // there the drawing's subject can't show, only lines and a label behind the headline.
    const TALL_ROOM = 72;
    const stageRect = stage.getBoundingClientRect();
    const railLis = rail ? [...rail.querySelectorAll("li")] : [];   // the dots and stage name, not the rail's taller box
    L.railBottom = railLis.length ? stickyTop + Math.max(...railLis.map(li => li.getBoundingClientRect().bottom)) - stageRect.top : 0;
    for (const st of L.steps) {
      if (!st.card) continue;
      st.card.classList.toggle("is-tall", isPhone.matches && st.cardH - st.pad > L.stageBottom - L.railBottom - TALL_ROOM);
    }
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
          line.el.style.setProperty("--line-fade", String(o));   // reduced motion's !important opacity reads this (styles.css §15)
          line.el.style.pointerEvents = o < .02 ? "none" : "";   // not visibility: the h1 and demo button stay reachable
        }
      }
      // …and the drawing bows out as the customer stories arrive.
      const done = L.stories - y < L.vh * 0.92;
      if (done !== S.done) { S.done = done; stage.classList.toggle("is-done", done); }
    } else if (S.done !== false) {
      S.done = false;
      stage.classList.remove("is-done");
      L.lines.forEach(line => { line.o = null; line.el.style.opacity = ""; line.el.style.removeProperty("--line-fade"); line.el.style.pointerEvents = ""; });
      L.steps.forEach(st => { if (!st.card) return; st.o = null; st.card.style.removeProperty("--card-fade"); st.card.style.pointerEvents = ""; st.el.classList.remove("is-rising"); });
    }
    // The chapter picker arrives with the first chapter (V5, Dec 26: at the hero
    // it was nine empty, unnamed circles beside the demo button, with no chapter
    // current; the stage rail above the drawing already shows where the story
    // goes) and leaves once the customer stories reach the middle of the screen.
    if (picker) {
      const on = !stage.classList.contains("is-offscreen") && reading !== "0" && !(L.stories - y < L.vh * 0.6);
      if (on !== S.pickerOn) { S.pickerOn = on; picker.classList.toggle("is-on", on); }
    }
  };
  // Phones: faded hero lines and chapter cards stay in the reading and Tab
  // order (they're only untappable), so when keyboard or switch focus lands
  // in one, scroll back to where it is fully shown: just below the drawing
  // for a hero line; for a card, the start of its chapter, or a little before
  // if the chapter's track is shorter than the screen.
  // V5 · The check waits two frames: focusin fires before the browser scrolls
  // the focused link into view, so the fade read at that moment was stale and
  // Tab or Shift+Tab could leave a "Read the story" link at 0-88% opacity.
  // After the browser's own scroll, the fades are recomputed for where the
  // page now is, and only then is the focused text moved fully into view.
  let focusCheck = 0;
  document.addEventListener("focusin", event => {
    if (!isPhone.matches) return;
    const t = event.target;
    cancelAnimationFrame(focusCheck);
    focusCheck = requestAnimationFrame(() => { focusCheck = requestAnimationFrame(() => {
      if (document.activeElement !== t) return;
      const y = window.scrollY;
      fadeCards(y);
      let top = null;
      const line = L.lines.find(l => l.el.contains(t));
      if (line) {
        const span = Math.max(56, line.h * .7);
        if (line.top - y - L.artEdge + span < span) top = Math.max(0, line.top - L.artEdge);   // the line sits just below the drawing, fully shown
      } else {
        const st = L.steps.find(s => s.card && s.card.contains(t));
        if (st && st.o !== null && st.o < 1) top = Math.max(0, Math.min(st.top, st.bottom - L.vh));   // its card pinned to the screen's bottom, even when the chapter's track is shorter than the screen
      }
      if (top === null || Math.abs(top - y) <= 1) return;
      // Land fully shown at once: no .35s fade-in on the card being focused.
      const card = t.closest(".j-card");
      if (card) card.style.transition = "none";
      window.scrollTo({ top, behavior: "instant" });
      onScroll();
      if (card) requestAnimationFrame(() => requestAnimationFrame(() => card.style.removeProperty("transition")));
    }); });
  });
  let ticking = false;    // at most one check per frame
  const requestScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } };
  window.addEventListener("scroll", requestScroll, { passive: true });

  // Re-measure when the layout changes, then re-check the chapter. The camera
  // re-frames only if the drawing box itself changed size: Safari's address
  // bar sliding in and out changes the window's height, but not the drawing
  // box (it is sized in svh), so it never triggers a re-frame. Resizes are
  // debounced; the cheap height update for the chapter check happens at once.
  let relayoutTimer = 0;
  const relayout = () => {
    const w = artW, h = artH;
    measureLayout();
    measureLabels();
    if (artW !== w || artH !== h || roomFor(chapterNow) !== fitWritten) moveCamera(frameFor(sceneStep ?? 0), true);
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
  // chapter picker). Scroll snapping is off (styles.css §16), so visitors keep
  // full control of their pace.
  const header = document.querySelector(".site-header");
  const centredAt = el => {
    const box = el.getBoundingClientRect(), top = header ? header.offsetHeight : 68;
    return Math.round(box.top + scrollY + box.height / 2 - (top + (innerHeight - top) / 2));
  };

  // Clicking a circle in the chapter picker glides to that chapter, centred.
  pickerLinks.forEach(link => link.addEventListener("click", event => {
    const chapter = chapters.find(c => c.dataset.step === link.dataset.step);
    if (!chapter) return;
    event.preventDefault();
    // Neighbouring chapters glide; a jump of more than 1.5 screens lands at
    // once, like the page's other in-page links (see LONG JUMPS LAND AT ONCE).
    const top = centredAt(chapter);
    const smooth = !window.matchMedia("(prefers-reduced-motion: reduce)").matches
      && Math.abs(top - window.scrollY) <= window.innerHeight * 1.5;
    if (smooth) window.scrollTo({ top, behavior: "smooth" });
    else {
      // "auto" follows the CSS glide, so switch it off for the jump
      // (some browsers don't accept "instant").
      const root = document.documentElement;
      root.style.scrollBehavior = "auto";
      window.scrollTo(0, top);
      root.style.removeProperty("scroll-behavior");
    }
    history.replaceState(null, "", link.hash);
    // Focus follows the jump, so the next Tab continues inside that chapter
    // instead of going back to the picker's neighbours and chapter 1.
    if (!chapter.hasAttribute("tabindex")) chapter.setAttribute("tabindex", "-1");
    chapter.focus({ preventScroll: true });
  }));

  // A short move interrupted mid-way (the drawing left the screen or the tab
  // was hidden) stops, and replays on return; CSS motion pauses on .is-offscreen.
  const halt = () => { glideRun++; cancelLater(); };
  const resume = () => {
    const n = sceneStep;
    if (shown === null || !SEQUENCES[n] || reduceMotion.matches) return;
    if (!stage.classList.contains("seq-done")) showChapter(Number(shown));  // interrupted mid-way: replay it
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
   4. CLOSING — the finished building and the Hoylu mark build themselves
   above the call to action (styles.css §14 animates them).
   V5: they start as soon as the drawing's top edge is a little way onto the
   screen. Waiting for a third of the (very tall) section left the drawing's
   slot as a blank band of 330-480px, which reads like the end of the page.
   ============================================================================= */
const closing = document.querySelector(".closing-hoylu");
if (closing && "IntersectionObserver" in window) {
  const art = closing.querySelector(".close-site");
  const target = art && art.getClientRects().length ? art : closing;   // drawing hidden? watch the section
  const watcher = new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting) { closing.classList.add("is-in"); watcher.disconnect(); }
  }, { rootMargin: "0px 0px -12% 0px" });
  watcher.observe(target);
} else if (closing) closing.classList.add("is-in");


/* =============================================================================
   V3 · PRODUCT SHOWCASE TABS (section#platform)
   Four capabilities; one panel shows at a time. Arrow keys, Home and End move
   between tabs, as WAI-ARIA tabs do.
   V5 · On phones (700px and narrower) the tabs give way to all four panels in
   a stack: once panel 1 is read the tabs have scrolled off-screen, so the
   other three capabilities went unseen. Stacked, each panel shows its number
   and name (.show-kicker) and drops its tabpanel role; wider screens get the
   tabs back on the panel last chosen.
   ============================================================================= */
(() => {
  const tabs = [...document.querySelectorAll('.show-tabs [role="tab"]')];
  if (!tabs.length) return;
  const grid = tabs[0].closest(".showcase-grid");
  const list = tabs[0].parentElement;
  const panelOf = t => document.getElementById(t.getAttribute("aria-controls"));
  const narrow = window.matchMedia("(max-width: 700px)");
  let current = tabs.find(t => t.getAttribute("aria-selected") === "true") || tabs[0];
  const select = (tab, focus = true) => {
    current = tab;
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute("aria-selected", String(on));
      t.tabIndex = on ? 0 : -1;
      if (!narrow.matches) panelOf(t).hidden = !on;
    });
    if (focus) tab.focus();
  };
  const layout = () => {
    const stack = narrow.matches;
    grid.classList.toggle("is-stacked", stack);
    list.hidden = stack;
    tabs.forEach(t => {
      const panel = panelOf(t);
      if (stack) {
        panel.removeAttribute("role");
        panel.removeAttribute("aria-labelledby");
        panel.hidden = false;
      } else {
        panel.setAttribute("role", "tabpanel");
        panel.setAttribute("aria-labelledby", t.id);
      }
    });
    if (!stack) select(current, false);
  };
  layout();
  narrow.addEventListener("change", layout);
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
   The journey and the closing scene have no header link, so nothing is
   marked there.
   V5 · No layout reads while scrolling: the check used to measure the header
   and every section on each scroll frame, right after the journey had written
   its styles, so the browser had to lay out the whole page again mid-frame
   (a forced reflow, about 3ms a frame on a laptop and 4x that on a slow
   phone). The sections' page positions are now measured once, and again only
   when the page or window changes size; on scroll it is arithmetic on scrollY,
   read in the scroll event itself (browsers fire it once a frame, before the
   journey's animation-frame writes), so even that read never lands on styles
   the journey has just changed.
   ============================================================================= */
(() => {
  const links = [...document.querySelectorAll('#site-nav a[href^="#"]')];
  const pairs = links.map(a => [a, document.querySelector(a.getAttribute("href"))]).filter(([, s]) => s);
  if (!pairs.length) return;
  const header = document.querySelector(".site-header");
  const above = document.querySelector(".draft-bar");   // scrolls away; the header then sticks at the top
  let current = null, spans = [], headTop = 0, headH = 0;
  const measure = () => {
    const y = window.scrollY;
    headH = header ? header.offsetHeight : 0;
    headTop = above ? above.getBoundingClientRect().bottom + y : 0;
    spans = pairs.map(([a, s]) => { const r = s.getBoundingClientRect(); return [a, r.top + y, r.bottom + y]; });
  };
  const update = () => {
    const y = window.scrollY;
    // The section that holds a line a third of the way down the screen below the header.
    const top = header ? Math.max(headH, headTop + headH - y) : 0;
    const probe = y + top + (innerHeight - top) / 3;
    let hit = null;
    for (const [a, t, b] of spans) {
      if (t <= probe && b > probe) { hit = a; break; }
    }
    if (hit === current) return;
    if (current) current.removeAttribute("aria-current");
    if (hit) hit.setAttribute("aria-current", "location");
    current = hit;
  };
  const remeasure = () => { measure(); update(); };
  window.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", remeasure);
  if ("ResizeObserver" in window) new ResizeObserver(remeasure).observe(document.body);   // FAQ answers, tabs, fonts
  measure();
  update();
})();


/* =============================================================================
   V5 · TAB LANDS AT ONCE — the page scrolls smoothly (styles.css §2), and the
   browser used that same ~1s glide to bring a Tab-focused link into view, so
   for a moment the focused link sat below the fold (WCAG 2.4.11, focus not
   obscured). While Tab is pressed the glide is switched off, so focus and the
   scroll arrive together; clicks and in-page links still glide.
   ============================================================================= */
(() => {
  const root = document.documentElement;
  let restore = 0;
  document.addEventListener("keydown", event => {
    if (event.key !== "Tab") return;
    root.style.scrollBehavior = "auto";
    cancelAnimationFrame(restore);
    restore = requestAnimationFrame(() => { restore = requestAnimationFrame(() => root.style.removeProperty("scroll-behavior")); });
  }, true);
})();


/* =============================================================================
   V5 · LONG JUMPS LAND AT ONCE (Dec 26 2026) — desktop scrolls smoothly
   (styles.css §2). From the top, the header's Platform, Customers and FAQ
   links glided 7,000-12,000px for about 1.5s, through the whole journey: the
   drawing switched chapter six to nine times on the way, and the visitor
   waited to reach what they asked for. An in-page link whose target is more
   than 1.5 screens away now jumps straight there; shorter moves ("Follow a
   project", neighbouring chapters) still glide. Phones already jump.
   ============================================================================= */
(() => {
  const root = document.documentElement;
  let restore = 0;
  document.addEventListener("click", event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const link = event.target.closest && event.target.closest('a[href^="#"]');
    if (!link || link.hash.length < 2) return;
    let target = null;
    try { target = document.getElementById(decodeURIComponent(link.hash.slice(1))); } catch (e) { return; }
    if (!target) return;
    if (Math.abs(target.getBoundingClientRect().top) <= window.innerHeight * 1.5) return;
    root.style.scrollBehavior = "auto";       // the browser's own jump follows this click
    cancelAnimationFrame(restore);
    restore = requestAnimationFrame(() => { restore = requestAnimationFrame(() => root.style.removeProperty("scroll-behavior")); });
  });
})();


/* =============================================================================
   V5 · BACK TO THE PLATFORM (Dec 24 2026) — three platform panels link up
   into the journey ("See the trades plan it together ↑"). The jump lands a
   visitor 2,000-3,400px above where they were, with no visible way back but
   the browser's Back button or scrolling past several chapters. Following one
   of those links now shows a small "Back to the platform ↓" button; it
   returns to the panel the visitor came from (focus included) and goes away
   once the platform section is back on screen. NN/g, "Anchors OK?
   Re-Assessing In-Page Links" (Amy Schade): in-page jumps can disorient,
   and Back should return users to their previous spot.
   ============================================================================= */
(() => {
  const platform = document.getElementById("platform");
  const ups = platform ? [...platform.querySelectorAll('.show-copy a[href^="#"]')] : [];
  if (!ups.length || !("IntersectionObserver" in window)) return;
  const back = document.createElement("a");
  back.className = "back-to-platform";
  back.href = "#platform";
  back.hidden = true;
  back.innerHTML = 'Back to the platform <span aria-hidden="true">↓</span>';
  document.body.appendChild(back);
  const header = document.querySelector(".site-header");
  let from = null, away = false;
  const hide = () => { back.hidden = true; from = null; away = false; };
  ups.forEach(link => link.addEventListener("click", () => { from = link; away = false; back.hidden = false; }));
  new IntersectionObserver(([entry]) => {
    if (!from) return;
    if (!entry.isIntersecting) away = true;
    else if (away) hide();
  }, { rootMargin: "-20% 0px -20% 0px" }).observe(platform);
  back.addEventListener("click", event => {
    if (!from) return;
    event.preventDefault();
    const link = from;
    // Desktop: the tabs and the open panel; stacked phones: the panel itself.
    const grid = link.closest(".showcase-grid");
    const target = grid && !grid.classList.contains("is-stacked") ? grid : link.closest(".show-panel") || platform;
    const top = target.getBoundingClientRect().top + scrollY - (header ? header.offsetHeight : 68) - 24;
    hide();
    window.scrollTo({ top, behavior: "auto" });
    link.focus({ preventScroll: true });
  });
})();

/* =============================================================================
   PRINTING: OPEN THE FAQ ANSWERS
   A printed or PDF copy should carry the answers, not just the questions.
   Closed answers are opened for the print and closed again afterwards.
   ============================================================================= */
(() => {
  let opened = [];
  addEventListener("beforeprint", () => {
    opened = [...document.querySelectorAll("details:not([open])")];
    opened.forEach(d => { d.open = true; });
  });
  addEventListener("afterprint", () => { opened.forEach(d => { d.open = false; }); opened = []; });
})();

/* =============================================================================
   FAQ: EVERY ANSWER HAS ITS OWN LINK
   Each question (details#faq-…) can be linked to: a link or address ending in
   its id opens that answer, and opening a question puts its id in the address
   bar (replaceState: no history entry, no jump), so a visitor or a sales rep
   can copy the address and share exactly that answer. Closing it puts #faq
   back if the address still names it.
   ============================================================================= */
(() => {
  const list = document.querySelector(".faq-list");
  if (!list) return;
  const items = [...list.querySelectorAll("details[id]")];
  const openFromHash = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    const item = id && items.find(d => d.id === id);
    if (!item) return;
    items.forEach(d => d.classList.toggle("is-linked", d === item));   // marks the answer the link pointed to
    item.open = true;
  };
  openFromHash();
  addEventListener("hashchange", openFromHash);
  const setHash = hash => {
    try { history.replaceState(history.state, "", hash); } catch (e) { /* sandboxed or file:// */ }
  };
  items.forEach(d => d.addEventListener("toggle", () => {
    if (!d.classList.contains("is-linked")) items.forEach(o => o.classList.remove("is-linked"));
    if (!d.open) d.classList.remove("is-linked");
    if (d.open) { if (location.hash !== "#" + d.id) setHash("#" + d.id); }
    else if (location.hash === "#" + d.id) setHash("#faq");
  }));
})();
