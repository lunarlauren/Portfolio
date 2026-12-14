// Hoylu concept: responsive navigation, the pinned evolving hero, and reveals.
// Motion lives in styles.css; this file only toggles state classes.
// (index.html adds the "js" class inline in <head> so nothing flashes.)
document.documentElement.classList.add("js");

// Gradient scrollbar: the bar on the right edge replaces the browser's.
// CSS fills it from the scroll timeline; this fills it where that is
// unsupported (or switched off by reduced motion) and makes it draggable.
const bar = document.querySelector(".read-progress");
if (bar) {
  const fill = bar.querySelector("span");
  const max = () => Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
  const scriptFill = !CSS.supports("animation-timeline: scroll()") || matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (scriptFill && fill) {
    let queued = false;
    const paint = () => { queued = false; fill.style.transform = `scaleY(${Math.min(1, window.scrollY / max())})`; };
    const queue = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };
    window.addEventListener("scroll", queue, { passive: true });
    window.addEventListener("resize", queue);
    paint();
  }
  const seek = event => window.scrollTo({ top: (event.clientY / window.innerHeight) * max(), behavior: "instant" });
  bar.addEventListener("pointerdown", event => {
    if (event.button !== 0) return;
    event.preventDefault();
    bar.setPointerCapture(event.pointerId);
    bar.classList.add("dragging");
    seek(event);
  });
  bar.addEventListener("pointermove", event => { if (bar.hasPointerCapture(event.pointerId)) seek(event); });
  const release = () => bar.classList.remove("dragging");
  bar.addEventListener("pointerup", release);
  bar.addEventListener("pointercancel", release);
}

const toggle = document.querySelector(".nav-toggle");
const nav = document.getElementById("site-nav");
if (toggle && nav) {
  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", String(open));
  });
  nav.addEventListener("click", event => {
    if (event.target.closest("a")) {
      nav.classList.remove("open");
      toggle.setAttribute("aria-expanded", "false");
    }
  });
}

// ===== The Living Blueprint =====
// One construction site (svg.site) stays pinned while the story scrolls past.
// The step nearest the reading spot sets data-step on the stage; styles.css
// reveals, recolours and moves the site's own groups for that step, and this
// script moves the camera (the SVG viewBox), rearranges the task cards, draws
// their dependency lines, runs the short sequences inside a step (a pulse
// from the phone, cursors reordering work) and pins readable HTML labels to
// points in the drawing. Everything is reversible: scrolling back replays the
// earlier state. Nothing pulls the page to a scroll position.
const stage = document.querySelector("[data-stage]");
const steps = [...document.querySelectorAll(".j-step[data-step]")];
const narrow = window.matchMedia("(max-width: 960px)");
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
const site = stage && stage.querySelector("svg.site");
const tagLayer = stage && stage.querySelector(".art-tags");
const data = site ? JSON.parse(site.dataset.blueprint) : null;
let current = null;

// Camera framings (viewBox x, y, w, h) per step: the whole site, or a close-up
// of the part the step is about. Phones get tighter framings.
const CAM = {
  wide:   { 0: [40, 20, 900, 760], 1: [330, -70, 660, 620], 2: [4, 20, 372, 360], 3: [190, 170, 620, 500], 4: [300, 60, 600, 560],
            5: [0, 20, 560, 470], 6: [0, 10, 780, 600], 7: [40, 20, 900, 760], 8: [0, 10, 980, 800], 9: [250, -10, 620, 620] },
  // Phones: each chapter zooms into its subject so people, cards and the
  // building read at a phone's size.
  narrow: { 0: [150, 10, 700, 720], 1: [350, -75, 400, 640], 2: [14, 28, 352, 350], 3: [260, 250, 500, 470], 4: [360, 60, 520, 600],
            5: [10, 50, 470, 360], 6: [10, 32, 360, 280], 7: [0, 20, 840, 740], 8: [0, 30, 940, 740], 9: [260, 0, 600, 600] },
};
// Card layout and statuses per step (layouts and anchors come from the drawing).
const PLAN = {
  0: { layout: "sched", st: { c1: "wip", c2: "wip" } },
  1: { layout: "zones", st: { c1: "wip", c2: "wip" }, deps: true },
  2: { layout: "pull", st: { c1: "wip", c2: "wip" } },
  3: { layout: "sched", st: { c1: "wip", c2: "wip" } },
  4: { layout: "shift", st: { c1: "done", c2: "block", c5: "ready" }, deps: true },
  5: { layout: "conflict", st: { c1: "done", c2: "done", c3: "block", c4: "block", c5: "ready" }, deps: true },
  6: { layout: "reports", st: { c1: "done", c2: "done", c3: "done", c4: "done", c5: "wip" } },
  7: { layout: "sched", st: { c1: "done", c2: "done", c3: "done", c4: "done", c5: "done" } },
  8: { layout: "sched", st: { c1: "done", c2: "done", c3: "done", c4: "done", c5: "done" } },
  9: { layout: "sched", st: { c1: "done", c2: "done", c3: "done", c4: "done", c5: "done", c6: "done" } },
};
// Each chapter has one colour, used by its headline, the hexagon and the note
// (the brief's language: blue planning, yellow work in progress, green done,
// coral delays and conflicts).
const TONE = { 0: "blue", 1: "blue", 2: "yellow", 3: "green", 4: "coral", 5: "coral", 6: "blue", 7: "green", 8: "blue", 9: "blue" };
// The sticky note's stop on the site for each chapter, and what it says.
const NOTES = {
  0: [[330, 640], "A foreman's update reaches the plan."],
  1: [[400, 150], "Every task lives on the room it's for."],
  2: [[300, 336], "Same tasks, four ways to plan."],
  3: [[610, 440], "Done on site: the next crew is ready."],
  4: [[760, 430], "Rain stops the pour. Weather goes on the task."],
  5: [[110, 385], "Every trade agrees the order, together."],
  6: [[430, 300], "Reports come straight from the plan."],
  7: [[700, 690], "Real projects, real results."],
};
const FORMATS = { pull: "Pull plan", weekly: "Weekly work plan", huddle: "Daily huddle", retro: "Retrospective" };
const DEPS = [["c1", "c3"], ["c1", "c5"], ["c3", "c5"], ["c4", "c5"], ["c2", "c6"], ["c5", "c6"]];
// Labels pinned to the drawing: [anchor or [x, y], text, colour, steps]
const TAGS = [
  ["board", "The plan, in the site trailer", "var(--blue)", [0], [0, -18]],
  ["lv1", "Level 2 floor plan", "var(--blue)", [1], [-150, -10]],
  ["foreman", "Marked done", "var(--green)", [3], [0, -64]],
  ["lv2face", "Level 2 ready", "var(--green)", [3], [-40, 0]],
  ["crew", "Drywall crew moves in", "var(--green)", [3], [0, 18]],
  ["foreman", "Weather logged", "var(--coral)", [4], [0, -64]],
  ["pour", "Pour stopped", "var(--coral)", [4], [10, 30]],
  ["conflict", "Trades collide here", "var(--coral)", [5], [60, -10]],
  ["mark1", "2 months won back · Chandos", "#fff", [7]],
  ["mark2", "$1.2B hospital · EllisDon", "#fff", [7]],
  ["mark3", "Owner + trades in sync · Walbridge", "#fff", [7]],
];

if (stage && site && steps.length) {
  const cards = Object.fromEntries([...site.querySelectorAll(".card")].map(c => [c.id, c]));
  const depLayer = site.querySelector("#deps");
  const [CW, CH] = data.card;
  const ns = "http://www.w3.org/2000/svg";
  let pos = { ...data.layouts.sched };
  let timers = [];
  const later = (ms, fn) => timers.push(setTimeout(fn, reduce.matches ? 0 : ms));
  const clearTimers = () => { timers.forEach(clearTimeout); timers = []; };

  // ---- labels
  const tags = TAGS.map(([anchor, text, colour, show, off = [0, 0], role]) => {
    const el = document.createElement("span");
    el.className = "art-tag";
    el.textContent = text;
    el.style.setProperty("--tag", colour);
    el.dataset.show = show.join(" ");
    if (show.some(n => n === 2 || n === 7 || n === 8)) el.classList.add("keep"); // content labels stay on phones
    if (role) el.dataset.role = role;
    const p = Array.isArray(anchor) ? anchor : data.anchors[anchor];
    el.dataset.at = `${p[0] + off[0]},${p[1] + off[1]}`;
    tagLayer.append(el);
    return el;
  });
  // Labels are placed where the camera is going (not where it is), so they
  // fade in already in position instead of jumping when the camera lands.
  const placeTags = () => {
    if (!cam) return;
    tags.forEach(tag => {
      const [x, y] = tag.dataset.at.split(",").map(Number);
      const half = (tag.offsetWidth || 120) / 2 + 6; // keep the whole label inside the frame
      tag.style.left = `${Math.max(half, Math.min(cam.w - half, cam.x + cam.s * x)).toFixed(1)}px`;
      tag.style.top = `${(cam.y + cam.s * y).toFixed(1)}px`;
    });
  };

  // ---- camera: the drawing keeps one viewBox; a CSS transform frames each
  // step (scaled and moved on the compositor, which phones handle smoothly).
  // will-change is set only while it moves, so the drawing re-renders sharp
  // once the camera settles. Labels are re-pinned when it arrives.
  const VB = [0, 0, 1000, 820];
  let cam = null; // where the drawing will be once the camera arrives: screen = cam.x/y + cam.s * point
  let camTimer = 0;
  const moveCamera = (to, instant) => {
    const bw = art.clientWidth, bh = art.clientHeight;
    if (!bw || !bh) return;
    const s0 = Math.min(bw / VB[2], bh / VB[3]), ox0 = (bw - VB[2] * s0) / 2, oy0 = (bh - VB[3] * s0) / 2;
    const s1 = Math.min(bw / to[2], bh / to[3]), k = s1 / s0;
    const tx = bw / 2 - s1 * (to[0] + to[2] / 2) - k * ox0, ty = bh / 2 - s1 * (to[1] + to[3] / 2) - k * oy0;
    const still = instant || reduce.matches;
    site.classList.toggle("cam-moving", !still);
    site.style.transition = still ? "none" : "";
    site.style.transform = `translate(${tx.toFixed(1)}px, ${ty.toFixed(1)}px) scale(${k.toFixed(4)})`;
    cam = { x: tx + k * ox0, y: ty + k * oy0, s: s1, w: bw, h: bh };
    placeTags();
    clearTimeout(camTimer);
    camTimer = setTimeout(() => site.classList.remove("cam-moving"), still ? 0 : 1150);
  };
  const art = stage.querySelector(".stage-art");

  // ---- cards
  const layout = (name, st = {}) => {
    pos = { ...data.layouts[name] };
    Object.entries(cards).forEach(([id, card]) => {
      const [x, y] = pos[id];
      card.style.transform = `translate(${x}px, ${y}px)`;
      card.dataset.st = st[id] || "plan";
    });
  };
  const drawDeps = (on, conflict = false) => {
    depLayer.replaceChildren();
    if (!on) return;
    DEPS.forEach(([a, b], i) => {
      const [ax, ay] = pos[a], [bx, by] = pos[b];
      const x1 = ax + CW, y1 = ay + CH / 2, x2 = bx, y2 = by + CH / 2;
      const dx = Math.max(24, Math.abs(x2 - x1) / 2);
      const p = document.createElementNS(ns, "path");
      p.setAttribute("d", `M${x1} ${y1} C${x1 + dx} ${y1} ${x2 - dx} ${y2} ${x2} ${y2}`);
      p.setAttribute("class", "dep" + (conflict && (b === "c5" && (a === "c3" || a === "c4")) ? " dep-clash" : ""));
      p.style.setProperty("--i", i);
      depLayer.append(p);
    });
  };

  // ---- cursors (step 5): two named collaborators move the clashing task
  const cursor = id => site.querySelector(id);
  const putCursor = (el, x, y) => { el.style.transform = `translate(${x}px, ${y}px)`; };

  // ---- the sticky note: one yellow note flies around the site, landing next
  // to what each chapter is about with a one-line explanation. It targets the
  // camera's destination, so it flies while the camera moves, and it is kept
  // inside the frame.
  const note = document.createElement("div");
  note.className = "sticky";
  note.setAttribute("aria-hidden", "true");
  note.innerHTML = '<div class="sticky-paper"><p></p></div>';
  tagLayer.append(note);
  const noteText = note.querySelector("p");
  const flyNote = n => {
    const target = NOTES[n];
    note.dataset.tone = TONE[n] || "blue";
    if (!target) { note.classList.remove("is-on"); return; }
    if (!cam) return;
    const [[px, py], text] = target;
    const nw = note.offsetWidth || 140, nh = note.offsetHeight || 140, m = Math.min(cam.w, cam.h) * 0.08; // a fixed square: same size every stop
    const x = Math.max(m, Math.min(cam.w - m - nw, cam.x + cam.s * px - nw / 2));
    let y = Math.max(m, Math.min(cam.h - m - nh, cam.y + cam.s * py - nh / 2));
    if (narrow.matches) {
      // Phones: keep the note clear of the pinned card that covers the drawing's lower edge.
      const card = steps.find(s => s.dataset.step === String(n))?.querySelector(".j-card");
      const artTop = art.getBoundingClientRect().top;
      const limit = card ? window.innerHeight - card.offsetHeight - artTop + 30 - nh - 8 : cam.h - m - nh;
      y = Math.max(m * 0.5, Math.min(y, limit));
    }
    const first = !note.classList.contains("is-on");
    note.classList.add("is-on");
    note.classList.remove("flying"); void note.offsetWidth;
    if (!first && !reduce.matches) note.classList.add("flying");
    note.style.transform = `translate(${x.toFixed(0)}px, ${y.toFixed(0)}px)`;
    note.style.setProperty("--tilt", `${n % 2 ? 2.5 : -2.5}deg`);
    later(first ? 0 : 450, () => { noteText.textContent = text; });
  };

  // ---- one step
  let cycle = 0;
  const enter = n => {
    clearTimers();
    clearInterval(cycle);
    const plan = PLAN[n] || PLAN[0];
    stage.dataset.step = String(n);
    stage.classList.remove("seq-done");
    layout(plan.layout, plan.st);
    drawDeps(plan.deps, n === 5);
    moveCamera(CAM[narrow.matches ? "narrow" : "wide"][n]);
    flyNote(n);
    tags.forEach(t => t.classList.toggle("is-on", t.dataset.show.split(" ").includes(String(n))));
    const ana = cursor("#cur-ana"), dev = cursor("#cur-dev");
    if (n === 0 || n === 3) {
      // A pulse travels from the foreman's phone to the plan in the trailer.
      stage.classList.add("pulse-on");
      if (n === 3) later(1300, () => { cards.c1.dataset.st = "done"; cards.c5.dataset.st = "ready"; stage.classList.add("seq-done"); });
    } else stage.classList.remove("pulse-on");
    if (n === 5) {
      const [cx, cy] = pos.c4, [dx, dy] = pos.c5;
      putCursor(ana, cx + 60, cy + 40); putCursor(dev, dx + 70, dy + 44);
      later(900, () => {
        // Together they move plumbing to after electrical; the clash clears.
        layout("resolved", { ...plan.st, c3: "plan", c4: "plan" });
        const [nx, ny] = pos.c4;
        putCursor(ana, nx + 60, ny + 14);
        later(800, () => { drawDeps(true, false); stage.classList.add("seq-done"); });
      });
    }
  };

  // Phones: the text switches at once; the drawing changes when the scroll
  // comes to rest, so its transitions never compete with a swipe.
  const touch = window.matchMedia("(hover: none) and (pointer: coarse)");
  let restTimer = 0, shown = null;
  const setStep = number => {
    if (number !== current) {
      current = number;
      steps.forEach(step => {
        step.classList.toggle("is-active", step.dataset.step === number);
        step.classList.toggle("is-past", Number(step.dataset.step) < Number(number));
      });
    }
    clearTimeout(restTimer);
    const show = () => { if (shown !== current) { shown = current; enter(Number(current)); } };
    if (touch.matches && shown !== null) restTimer = setTimeout(show, 140); else show();
  };

  // Which step is being read: the one nearest the reading spot (the middle of
  // the screen; on phones, the middle of the space under the drawing).
  let ticking = false;
  const pick = () => {
    ticking = false;
    const mid = window.innerHeight * 0.5;
    let best = steps[0], bestDistance = Infinity;
    for (const step of steps) {
      const r = step.getBoundingClientRect();
      // Phones: the chapter whose card is pinned to (or nearest) the bottom edge.
      const card = narrow.matches && step.querySelector(".j-card");
      const d = card ? Math.abs(card.getBoundingClientRect().bottom - window.innerHeight)
        : narrow.matches ? Math.abs(r.bottom - window.innerHeight)
        : r.top <= mid && r.bottom >= mid ? 0 : Math.min(Math.abs(r.top - mid), Math.abs(r.bottom - mid));
      if (d < bestDistance) { best = step; bestDistance = d; }
    }
    setStep(best.dataset.step);
    if (narrow.matches) {
      const artBottom = art.getBoundingClientRect().bottom;
      heroLines.forEach(el => el.classList.toggle("is-under", el.getBoundingClientRect().top < artBottom - 8));
      if (proof) stage.classList.toggle("is-done", proof.getBoundingClientRect().top < window.innerHeight * 0.92);
    } else stage.classList.remove("is-done");
  };
  const heroLines = [...document.querySelectorAll(".hero-copy > *")];
  const proof = document.querySelector("#proof");
  window.addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(pick); } }, { passive: true });
  window.addEventListener("resize", () => { moveCamera(CAM[narrow.matches ? "narrow" : "wide"][Number(shown ?? current) || 0], true); flyNote(Number(shown ?? current) || 0); pick(); });
  narrow.addEventListener("change", () => moveCamera(CAM[narrow.matches ? "narrow" : "wide"][Number(current) || 0], true));
  if (document.fonts) document.fonts.ready.then(placeTags);
  moveCamera(CAM[narrow.matches ? "narrow" : "wide"][0], true);
  pick();

  // Hold looping motion (crane, rain, flowing lines) while the site is off-screen.
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(([e]) => stage.classList.toggle("is-offscreen", !e.isIntersecting), { rootMargin: "60px 0px" }).observe(stage);
  }
}


// The closing: the Hoylu mark builds itself above the call to action once it
// scrolls into view.
const closing = document.querySelector(".closing-hoylu");
if (closing && "IntersectionObserver" in window) {
  const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { closing.classList.add("is-in"); io.disconnect(); } }, { threshold: 0.35 });
  io.observe(closing);
} else if (closing) closing.classList.add("is-in");
