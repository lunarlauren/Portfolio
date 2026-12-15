/* =============================================================================
   HOYLU WEBSITE CONCEPT — script.js
   laur3n.net/hoylu · an unofficial concept by Laur3n (not the official Hoylu site)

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
    cards: "zones", status: { c1: "committed", c2: "committed" }, links: false,   // pins on the rooms instead of links
    labels: [["lv1", "Level 2 floor plan", "blue", [-150, -10]]],
  },
  { // 2 · One set of tasks, every way you plan — four boards, same six tasks
    camera: { desktop: [-70, -25, 520, 430], phone: [14, 28, 352, 350] },
    cards: "pull", status: { c1: "committed", c2: "committed" }, links: false,
    labels: [],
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
  { // 5 · Four trades, one floor — they settle the order together; see SEQUENCES[5]
    camera: { desktop: [-115, -45, 750, 614], phone: [4, 0, 480, 410] },
    cards: "conflict", status: { c1: "complete", c2: "complete", c3: "clash", c4: "clash", c5: "committed" }, links: true,
    labels: [["conflict", "Trades collide here", "coral", [60, -10]]],
  },
  { // 6 · Daily planning becomes clear reporting — the board becomes reports
    camera: { desktop: [-60, -40, 640, 500], phone: [4, 0, 380, 312] },   // close on the board so the reports are readable
    cards: "reports", status: { c1: "complete", c2: "complete", c3: "complete", c4: "complete", c5: "committed", c6: "incomplete" }, links: false,
    labels: [],
  },
];



/* Which task depends on which (drawn as lines from the first card's right
   edge to the second card's left edge when a chapter has links: true). */
const DEPENDENCIES = [["c1", "c3"], ["c1", "c5"], ["c3", "c5"], ["c4", "c5"], ["c2", "c6"], ["c5", "c6"]];


/* =============================================================================
   1. GRADIENT SCROLLBAR
   CSS fills the bar from the page's scroll position where the browser supports
   scroll timelines. Here we fill it ourselves where it doesn't (or where
   reduced motion turns that animation off), and make it clickable/draggable.
   ============================================================================= */
const bar = document.querySelector(".read-progress");
if (bar) {
  const fill = bar.querySelector("span");
  const scrollable = () => Math.max(1, document.documentElement.scrollHeight - window.innerHeight);

  // On phones script.js fills it: the browser bars sliding in and out, iOS
  // rubber-band scrolling and the menu's scroll lock made the CSS version jump.
  // The fill eases toward the scroll position, so a jump in page or screen
  // height glides instead of snapping.
  const cssCanFill = CSS.supports("animation-timeline: scroll()") && matchMedia("(hover: hover)").matches
    && !matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!cssCanFill && fill) {
    const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    let shown = -1, queued = false;
    const target = () => Math.min(1, Math.max(0, window.scrollY / scrollable()));
    const paint = () => {
      queued = false;
      const goal = target();
      shown = shown < 0 || still ? goal : shown + (goal - shown) * .35;
      if (Math.abs(goal - shown) < .0015) shown = goal;
      fill.style.transform = `scaleY(${shown.toFixed(4)})`;
      if (shown !== goal) queue();
    };
    const queue = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };   // at most once per frame
    window.addEventListener("scroll", queue, { passive: true });
    window.addEventListener("resize", queue);
    if (window.visualViewport) visualViewport.addEventListener("resize", queue);
    new ResizeObserver(queue).observe(document.body);   // the page growing or shrinking
    paint();
  }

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
}


/* =============================================================================
   3. THE STORY
   ============================================================================= */
const stage = document.querySelector("[data-stage]");                 // figure.journey-stage
const chapters = [...document.querySelectorAll(".j-step[data-step]")]; // the chapter texts, in order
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
  const frameFor = n => CHAPTERS[n].camera[isPhone.matches ? "phone" : "desktop"];

  const moveCamera = (frame, instant = false) => {
    const boxW = art.clientWidth, boxH = art.clientHeight;
    if (!boxW || !boxH) return;
    // How the browser fits the whole drawing in the box (no transform)…
    const fitScale = Math.min(boxW / DRAWING[2], boxH / DRAWING[3]);
    const fitX = (boxW - DRAWING[2] * fitScale) / 2, fitY = (boxH - DRAWING[3] * fitScale) / 2;
    // …and the scale and shift that centre `frame` in the box instead.
    const scale = Math.min(boxW / frame[2], boxH / frame[3]);
    const zoom = scale / fitScale;
    const moveX = boxW / 2 - scale * (frame[0] + frame[2] / 2) - zoom * fitX;
    const moveY = boxH / 2 - scale * (frame[1] + frame[3] / 2) - zoom * fitY;

    const still = instant || reduceMotion.matches;
    site.classList.toggle("cam-moving", !still);
    site.style.transition = still ? "none" : "";
    site.style.transform = `translate(${moveX.toFixed(1)}px, ${moveY.toFixed(1)}px) scale(${zoom.toFixed(4)})`;
    cam = { x: moveX + zoom * fitX, y: moveY + zoom * fitY, s: scale, w: boxW, h: boxH };
    placeLabels();
    clearTimeout(camTimer);
    camTimer = setTimeout(() => site.classList.remove("cam-moving"), still ? 0 : 850);    // just after the .8s move (styles.css §11)
  };


  /* ---------------------------------------------------------------------------
     Labels (desktop) — HTML pills pinned to named points in the drawing.
     Created once, here; each chapter switches its own on (.is-on).
     --------------------------------------------------------------------------- */
  const labels = CHAPTERS.flatMap((chapter, n) => chapter.labels.map(([point, text, colour, [dx, dy] = [0, 0]]) => {
    const el = document.createElement("span");
    el.className = "art-tag";
    el.textContent = text;
    el.style.setProperty("--tag", `var(--${colour})`);
    el.dataset.chapter = n;
    const [x, y] = blueprint.anchors[point];
    el.dataset.at = `${x + dx},${y + dy}`;          // in drawing units
    labelLayer.append(el);
    return el;
  }));

  function placeLabels() {
    if (!cam) return;
    labels.forEach(label => {
      const [x, y] = label.dataset.at.split(",").map(Number);
      // Keep the whole pill on screen: inside the frame, clear of the chapter
      // picker on the right edge, and below the top / above the bottom.
      const half = (label.offsetWidth || 120) / 2 + 8, halfH = (label.offsetHeight || 28) / 2 + 8;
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
    const frame = now => {
      if (run !== glideRun) return done(false);
      const t = Math.min(1, (now - start) / ms), k = ease(t);
      const x = from[0] + (to[0] - from[0]) * k, y = from[1] + (to[1] - from[1]) * k;
      moveCursor(cursor, x, y);
      if (card) {
        cardPos[cardId] = [x + offset[0], y + offset[1]];
        card.style.transform = `translate(${cardPos[cardId][0]}px, ${cardPos[cardId][1]}px)`;
        followLinks();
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
      fine-tuning the plan, in a slow loop, until the chapter changes. */
  const collaborate = async () => {
    const run = glideRun;
    const moves = [
      [cursorElec, "c3", 18, 0], [cursorDry, "c5", 16, 0], [cursorPM, "c6", -14, 0],
      [cursorElec, "c3", -18, 0], [cursorDry, "c5", -16, 0], [cursorPM, "c6", 14, 0],
    ];
    for (let i = 0; run === glideRun; i = (i + 1) % moves.length) {
      if (!(await drag(...moves[i]))) return;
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
     Show chapter n in the drawing.
     --------------------------------------------------------------------------- */
  const showChapter = n => {
    const chapter = CHAPTERS[n];
    cancelLater();
    stage.dataset.step = String(n);                  // styles.css §11 does the rest
    stage.classList.remove("seq-done");
    arrangeCards(chapter.cards, chapter.status);
    drawLinks(chapter.links, n === 5);               // chapter 5 starts with the clash in coral
    moveCamera(frameFor(n));
    labels.forEach(label => label.classList.toggle("is-on", label.dataset.chapter === String(n)));
    stage.classList.toggle("pulse-on", Boolean(chapter.pulse));
    glideRun++;                                       // stop any collaborators still dragging
    SEQUENCES[n]?.(chapter.status);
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
  // Once a hero line's entrance animation ends, drop it so the scroll fade
  // below can set the line's opacity.
  heroLines.forEach(line => line.addEventListener("animationend", () => line.classList.add("is-entered"), { once: true }));
  const stories = document.querySelector("#proof");   // the customer stories, right after the story

  const onScroll = () => {
    ticking = false;
    const mid = window.innerHeight * 0.5;
    let best = chapters[0], bestDistance = Infinity;
    for (const chapter of chapters) {
      const box = chapter.getBoundingClientRect();
      const card = isPhone.matches && chapter.querySelector(".j-card");
      const distance = card ? Math.abs(card.getBoundingClientRect().bottom - window.innerHeight)
        : isPhone.matches ? Math.abs(box.bottom - window.innerHeight)        // the hero has no card
        : box.top <= mid && box.bottom >= mid ? 0 : Math.min(Math.abs(box.top - mid), Math.abs(box.bottom - mid));
      if (distance < bestDistance) { best = chapter; bestDistance = distance; }
    }
    setChapter(best.dataset.step);

    if (isPhone.matches) {
      // Hero lines fade gradually as they slide up under the drawing: fully
      // visible until they reach its edge, gone once it is 56px or 70% of its height under it…
      const artBottom = art.getBoundingClientRect().bottom - 48;   // the hero starts over the drawing's faded bottom
      heroLines.forEach(line => {
        const r = line.getBoundingClientRect(), span = Math.max(56, r.height * .7);
        const o = Math.min(1, Math.max(0, (r.top - artBottom + span) / span));
        line.style.opacity = o.toFixed(3);
        line.style.visibility = o < .02 ? "hidden" : "";
      });
      // …and the drawing bows out as the customer stories arrive.
      if (stories) stage.classList.toggle("is-done", stories.getBoundingClientRect().top < window.innerHeight * 0.92);
    } else {
      stage.classList.remove("is-done");
      heroLines.forEach(line => { line.style.opacity = ""; line.style.visibility = ""; });
    }
    // The chapter picker leaves once the customer stories reach the middle of the screen.
    if (picker) picker.classList.toggle("is-on", !stage.classList.contains("is-offscreen")
      && !(stories && stories.getBoundingClientRect().top < window.innerHeight * 0.6));
  };
  let ticking = false;    // at most one check per frame
  window.addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });

  // Re-frame instantly when the window changes size or crosses the phone breakpoint.
  const shownChapter = () => Number(shown ?? reading) || 0;
  window.addEventListener("resize", () => { moveCamera(frameFor(shownChapter()), true); onScroll(); });
  isPhone.addEventListener("change", () => moveCamera(frameFor(shownChapter()), true));
  if (document.fonts) document.fonts.ready.then(placeLabels);   // label widths change once the web font loads

  // Start: frame the whole site, then find the chapter in view.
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
  window.addEventListener("scroll", cool, { passive: true });

  // Clicking a circle in the chapter picker glides to that chapter, centred.
  pickerLinks.forEach(link => link.addEventListener("click", event => {
    const chapter = chapters.find(c => c.dataset.step === link.dataset.step);
    if (!chapter) return;
    event.preventDefault();
    const smooth = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.scrollTo({ top: centredAt(chapter), behavior: smooth ? "smooth" : "auto" });
    history.replaceState(null, "", link.hash);
  }));

  // Pause looping motion (rain, the pulse) while the drawing is off screen.
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(([entry]) => {
      stage.classList.toggle("is-offscreen", !entry.isIntersecting);
      updatePicker(reading);                                   // the picker hides with the drawing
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
