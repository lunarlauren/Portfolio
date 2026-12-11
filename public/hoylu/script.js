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
// middle of the viewport picks the scene; the whole section's scroll progress
// (--scroll, 0–1) gives the backdrop hexagon a slow continuous turn.
const stage = document.querySelector("[data-stage]");
const steps = [...document.querySelectorAll(".j-step[data-step]")];
const scenes = stage ? [...stage.querySelectorAll(".stage-scene")] : [];
const counter = stage && stage.querySelector("[data-count]");
const journey = stage && stage.closest(".journey");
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
    if (journey) {
      const box = journey.getBoundingClientRect();
      const range = Math.max(1, box.height - window.innerHeight);
      stage.style.setProperty("--scroll", Math.min(1, Math.max(0, -box.top / range)).toFixed(3));
    }
  };
  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(pick); } };
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  pick();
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
