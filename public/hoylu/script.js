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

// Journey: the hero illustration pins beside the copy. The step nearest the
// middle of the viewport picks the scene. The backdrop hexagon changes colour
// and position per step (it never rotates: Hoylu's hexagons stay upright).
const stage = document.querySelector("[data-stage]");
const steps = [...document.querySelectorAll(".j-step[data-step]")];
const scenes = stage ? [...stage.querySelectorAll(".stage-scene")] : [];
const counter = stage && stage.querySelector("[data-count]");
let current = null;
const narrow = window.matchMedia("(max-width: 960px)");
// All scenes and the backdrop retain one common coordinate system. Allow
// extra headroom on narrow screens so the top hexagon never gets cut off.
const stageSvgs = stage ? [...stage.querySelectorAll(".stage-art svg.iso")] : [];
const desktopBoxes = stageSvgs.map(svg => svg.getAttribute("viewBox"));
const fitStage = () => stageSvgs.forEach((svg, i) => svg.setAttribute("viewBox", narrow.matches ? "65 -80 745 695" : desktopBoxes[i]));
fitStage();
narrow.addEventListener("change", fitStage);

const setStep = number => {
  if (!stage || number === current) return;
  const first = current === null;
  current = number;
  const chapter = steps.find(step => step.dataset.step === number);
  const illustration = chapter?.dataset.illustration ?? number;
  stage.dataset.step = illustration;
  stage.style.setProperty("--step-progress", String(Number(number) / (steps.length - 1)));
  scenes.forEach(scene => scene.classList.toggle("is-active", scene.dataset.scene === illustration));
  steps.forEach(step => step.classList.toggle("is-active", step.dataset.step === number));
  if (counter) {
    counter.textContent = number.padStart(2, "0");
    if (!first) {
      counter.classList.remove("tick");
      void counter.offsetWidth; // restart the tick animation
      counter.classList.add("tick");
    }
  }
};

if (stage && steps.length) {
  // A frame-throttled midpoint check never skips a step on fast scrolls,
  // unlike threshold-based observers.
  let ticking = false;
  const pick = () => {
    ticking = false;
    // On narrow screens the stage pins across the top, so measure the steps
    // against the middle of the space left below it.
    const sr = stage.getBoundingClientRect();
    const headerBottom = document.querySelector(".site-header")?.getBoundingClientRect().bottom ?? 69;
    const pinnedTop = narrow.matches && sr.top <= headerBottom + 2;
    if (narrow.matches && !pinnedTop) { setStep("0"); return; }
    const mid = pinnedTop ? (Math.max(headerBottom, sr.bottom) + window.innerHeight) / 2 : window.innerHeight * 0.5;
    let best = steps[0], bestDistance = Infinity;
    for (const step of steps) {
      const rect = step.getBoundingClientRect();
      const distance = rect.top <= mid && rect.bottom >= mid ? 0 : Math.min(Math.abs(rect.top - mid), Math.abs(rect.bottom - mid));
      if (distance < bestDistance) { best = step; bestDistance = distance; }
    }
    setStep(best.dataset.step);
  };
  // Phones: switch scenes once the scroll comes to rest. A new scene's entrance
  // repaints the whole drawing every frame, and doing that during a swipe is
  // what made scrolling choppy; while still, nothing else competes with it.
  const restful = window.matchMedia("(hover: none) and (pointer: coarse)");
  let restTimer = 0;
  const onScroll = () => {
    if (narrow.matches || restful.matches) {
      clearTimeout(restTimer);
      // No pausing class here: toggling one on the stage restyles every part of
      // the drawing at the start and end of each swipe, which cost more than it saved.
      restTimer = setTimeout(() => requestAnimationFrame(pick), 100);
      return;
    }
    if (!ticking) { ticking = true; requestAnimationFrame(pick); }
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  pick();
}

// Native scrolling on all screen sizes: the canvas changes with the reader,
 // never pulls the document to a different scroll position.
 
// Reveal sections and cards once, with a short stagger inside each group.
const revealGroups = [
  [".proof .eyebrow", ".proof .section-heading > *", ".proof-grid article"],
  [".teams .eyebrow", ".teams .section-heading > *", ".team-grid article"],
  [".closing-inner"],
];
const revealTargets = [];
revealGroups.forEach(group => {
  let index = 0;
  group.forEach(selector => document.querySelectorAll(selector).forEach(el => {
    el.setAttribute("data-reveal", "");
    el.style.setProperty("--d", `${Math.min(index++, 6) * 0.07}s`);
    revealTargets.push(el);
  }));
});
document.querySelectorAll(".teams, .closing-inner").forEach(el => {
  if (el.querySelector(".hex-field")) {
    el.setAttribute("data-reveal-hex", "");
    revealTargets.push(el);
  }
});

if ("IntersectionObserver" in window) {
  // Freeze looping illustration motion while it is off-screen.
  const pauser = new IntersectionObserver(entries => {
    entries.forEach(entry => entry.target.classList.toggle("iso-paused", !entry.isIntersecting));
  }, { rootMargin: "80px 0px" });
  if (stage) pauser.observe(stage);

  const revealer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        revealer.unobserve(entry.target);
      }
    });
  }, { rootMargin: "0px 0px -12% 0px", threshold: 0.12 });
  revealTargets.forEach(el => revealer.observe(el));
} else {
  revealTargets.forEach(el => el.classList.add("is-visible"));
}
