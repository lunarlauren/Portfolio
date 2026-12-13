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

const setStep = number => {
  if (!stage || number === current) return;
  const first = current === null;
  current = number;
  stage.dataset.step = number;
  stage.style.setProperty("--step-progress", String(Number(number) / (steps.length - 1)));
  scenes.forEach(scene => {
    // Keep visited mobile drawings in place; only the visible panel animates.
    if (narrow.matches && inlineStages.length) {
      if (scene.dataset.scene === number) scene.classList.add("is-active");
    } else scene.classList.toggle("is-active", scene.dataset.scene === number);
  });
  inlineStages.forEach(panel => panel.classList.toggle("iso-paused", panel.dataset.step !== number));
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

// Keep the shared desktop stage, but move (not duplicate) each scene into
// its own article on narrow screens. The backdrop is cloned with unique IDs.
const grid = stage?.parentElement;
const art = stage?.querySelector(".stage-art");
const backdrop = art?.querySelector(".stage-backdrop");
const inlineStages = [];
const originalBoxes = new Map(scenes.map(scene => {
  const svg = scene.querySelector("svg");
  return [svg, svg.getAttribute("viewBox")];
}));
const mobileBox = "65 -80 745 695";
function copyBackdrop(number) {
  const copy = backdrop.cloneNode(true);
  const prefix = "mobile-" + number + "-";
  const ids = new Map();
  copy.querySelectorAll("[id]").forEach(el => {
    const id = el.id;
    // The original backdrop uses bd-soft for both a filter and a mask.
    // Keep the mask reference distinct from the unused filter.
    const next = prefix + id + (el.tagName.toLowerCase() === "filter" ? "-filter" : "");
    if (el.tagName.toLowerCase() !== "filter" || !ids.has(id)) ids.set(id, next);
    el.id = next;
  });
  copy.querySelectorAll("*").forEach(el => {
    for (const attr of [...el.attributes]) {
      const value = attr.value.replace(/url\(#([^)]+)\)/g, (match, id) => ids.has(id) ? "url(#" + ids.get(id) + ")" : match);
      if (value !== attr.value) el.setAttribute(attr.name, value);
    }
  });
  copy.querySelector("svg").setAttribute("viewBox", mobileBox);
  return copy;
}
function layoutStory() {
  if (!grid || !art || !backdrop) return;
  if (narrow.matches && !inlineStages.length) {
    for (const step of steps) {
      const number = step.dataset.step;
      const scene = scenes.find(item => item.dataset.scene === number);
      if (!scene) continue;
      const panel = document.createElement("figure");
      panel.className = "journey-stage mobile-stage iso-paused";
      panel.dataset.step = number;
      panel.setAttribute("aria-hidden", "true");
      const panelArt = document.createElement("div");
      panelArt.className = "stage-art";
      scene.classList.remove("is-active");
      scene.querySelector("svg").setAttribute("viewBox", mobileBox);
      panelArt.append(copyBackdrop(number), scene);
      panel.append(panelArt);
      if (number !== "0") {
        const meter = stage.querySelector(".stage-meter").cloneNode(true);
        meter.querySelector("[data-count]").textContent = number.padStart(2, "0");
        meter.style.setProperty("--step-progress", String(Number(number) / (steps.length - 1)));
        panel.append(meter);
      }
      step.append(panel);
      inlineStages.push(panel);
    }
    grid.classList.add("mobile-layout");
    current = null;
  } else if (!narrow.matches && inlineStages.length) {
    for (const scene of scenes) {
      const svg = scene.querySelector("svg");
      svg.setAttribute("viewBox", originalBoxes.get(svg));
      art.append(scene);
    }
    inlineStages.splice(0).forEach(panel => panel.remove());
    grid.classList.remove("mobile-layout", "mobile-scrolling");
    current = null;
  }
}
layoutStory();

if (stage && steps.length) {
  // A frame-throttled midpoint check never skips a step on fast scrolls,
  // unlike threshold-based observers.
  let ticking = false;
  const pick = () => {
    ticking = false;
    // Mobile panels use their actual visible position, not a pinned overlay.
    if (narrow.matches && inlineStages.length) {
      const mid = (68 + window.innerHeight) / 2;
      let best = inlineStages[0], distance = Infinity;
      for (const panel of inlineStages) {
        const rect = panel.getBoundingClientRect();
        const d = Math.abs((rect.top + rect.bottom) / 2 - mid);
        if (d < distance) { best = panel; distance = d; }
      }
      const rect = best.getBoundingClientRect();
      if (rect.bottom <= 68 || rect.top >= window.innerHeight) {
        inlineStages.forEach(panel => panel.classList.add("iso-paused"));
        return;
      }
      setStep(best.dataset.step);
      inlineStages.forEach(panel => panel.classList.toggle("iso-paused", panel !== best));
      return;
    }
    const sr = stage.getBoundingClientRect();
    const pinnedTop = narrow.matches && sr.top < window.innerHeight * 0.3;
    const mid = pinnedTop ? (sr.bottom + window.innerHeight) / 2 : window.innerHeight * 0.5;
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
      if (narrow.matches) grid?.classList.add("mobile-scrolling");
      clearTimeout(restTimer);
      restTimer = setTimeout(() => requestAnimationFrame(() => {
        grid?.classList.remove("mobile-scrolling");
        pick();
      }), 120);
      return;
    }
    if (!ticking) { ticking = true; requestAnimationFrame(pick); }
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  narrow.addEventListener("change", () => { layoutStory(); pick(); });
  pick();
}

// Scroll settle: when scrolling pauses inside the story, the page eases so the
// nearest step sits in the middle of the screen (on phones, just under the
// pinned illustration) and holds there. A small nudge springs back; scrolling
// a little further carries on to the next step. Below the story, scrolling is free.
const calm = window.matchMedia("(prefers-reduced-motion: reduce)");
// Touch screens keep native momentum scrolling: easing the page to a step
// after a swipe fights the fling and reads as stutter on phones.
const touch = window.matchMedia("(hover: none) and (pointer: coarse)");
if (stage && steps.length > 1 && !touch.matches) {
  const HOLD = 90;          // px of drift that still springs back to the held step
  let anchor = null;        // index of the stop we last settled on
  let target = null;        // scrollY we are easing toward
  let startY = window.scrollY;
  let idle = 0, touching = false;

  const stops = () => {
    const y = window.scrollY, vh = window.innerHeight;
    return steps.map((step, i) => {
      if (i === 0) return 0; // hero: top of the page
      const r = step.getBoundingClientRect();
      const t = narrow.matches
        ? y + r.top - (parseFloat(getComputedStyle(stage).top) + stage.offsetHeight) // top of step under the pinned art
        : y + r.top + r.height / 2 - (68 + vh) / 2;   // middle of step in middle of view
      return Math.max(0, Math.round(t));
    });
  };

  const settle = () => {
    if (narrow.matches || touching || calm.matches || (bar && bar.classList.contains("dragging"))) return;
    const y = window.scrollY, vh = window.innerHeight;
    if (target !== null && Math.abs(y - target) < 4) { target = null; startY = y; return; }
    target = null;
    const list = stops();
    const last = list.length - 1;
    const dir = Math.sign(y - startY);
    startY = y;
    if (y > list[last] + vh * 0.6) { anchor = null; return; } // past the story
    let i = list.reduce((b, s, k) => Math.abs(s - y) < Math.abs(list[b] - y) ? k : b, 0);
    if (anchor !== null && i === anchor && Math.abs(y - list[anchor]) >= HOLD && dir) {
      i = anchor + dir;
      if (i > last) { anchor = null; return; }   // scrolling on past the last step
      if (i < 0) i = 0;
    }
    if (Math.abs(list[i] - y) > vh * 0.8) { anchor = null; return; }
    anchor = i;
    if (Math.abs(list[i] - y) < 4) return;
    target = list[i];
    window.scrollTo({ top: target, behavior: "smooth" });
  };

  window.addEventListener("scroll", () => {
    clearTimeout(idle);
    idle = setTimeout(settle, 160);
  }, { passive: true });
  window.addEventListener("touchstart", () => { touching = true; target = null; }, { passive: true });
  window.addEventListener("touchend", () => {
    touching = false;
    clearTimeout(idle);
    idle = setTimeout(settle, 160);
  }, { passive: true });
}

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
