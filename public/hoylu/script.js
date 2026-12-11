// Hoylu concept: responsive navigation, the pinned evolving hero, and reveals.
// Motion lives in styles.css; this file only toggles state classes.
// (index.html adds the "js" class inline in <head> so nothing flashes.)
document.documentElement.classList.add("js");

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
  scenes.forEach(scene => scene.classList.toggle("is-active", scene.dataset.scene === number));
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
  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(pick); } };
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  pick();
}

// Scroll settle: when scrolling pauses inside the story, the page eases so the
// nearest step sits in the middle of the screen (on phones, just under the
// pinned illustration) and holds there. A small nudge springs back; scrolling
// a little further carries on to the next step. Below the story, scrolling is free.
const calm = window.matchMedia("(prefers-reduced-motion: reduce)");
if (stage && steps.length > 1) {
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
        ? y + r.top - (60 + stage.offsetHeight)       // top of step under the pinned art
        : y + r.top + r.height / 2 - (68 + vh) / 2;   // middle of step in middle of view
      return Math.max(0, Math.round(t));
    });
  };

  const settle = () => {
    if (touching || calm.matches) return;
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
  [".capabilities .section-heading > *", ".capability-card", ".proof-placeholder"],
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
document.querySelectorAll(".capabilities, .teams, .closing-inner").forEach(el => {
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
