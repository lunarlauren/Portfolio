// Hoylu concept: responsive navigation, scroll-linked story scenes and reveals.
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

// Story: the step nearest the middle of the viewport drives the sticky visual.
const visual = document.querySelector("[data-story-visual]");
const steps = [...document.querySelectorAll("[data-story-step]")];
const scenes = visual ? [...visual.querySelectorAll("[data-visual-scene]")] : [];
const counter = visual && visual.querySelector("[data-counter]");
let current = null;

const setScene = number => {
  if (!visual || number === current) return;
  const first = current === null;
  current = number;
  visual.dataset.current = number;
  visual.style.setProperty("--story-progress", String(Number(number) / steps.length));
  scenes.forEach(scene => scene.classList.toggle("is-active", scene.dataset.visualScene === number));
  steps.forEach(step => step.classList.toggle("is-active", step.dataset.storyStep === number));
  if (counter) {
    counter.textContent = number.padStart(2, "0");
    if (!first) {
      counter.classList.remove("tick");
      void counter.offsetWidth; // restart the tick animation
      counter.classList.add("tick");
    }
  }
};

if (visual && steps.length) {
  // Scene 1 is marked active in the HTML for no-JS visitors; with JS, scenes
  // start only once the story is on screen so their motion is actually seen.
  scenes.forEach(scene => scene.classList.remove("is-active"));
  steps.forEach(step => step.classList.remove("is-active"));
  const story = visual.closest(".scrolly") || visual;
  // A frame-throttled midpoint check never skips a step on fast scrolls,
  // unlike threshold-based observers.
  let ticking = false;
  const pick = () => {
    ticking = false;
    const box = story.getBoundingClientRect();
    if (box.top > window.innerHeight * 0.8 || box.bottom < 0) return;
    const mid = window.innerHeight * 0.5;
    let best = steps[0], bestDistance = Infinity;
    for (const step of steps) {
      const rect = step.getBoundingClientRect();
      const distance = rect.top <= mid && rect.bottom >= mid ? 0 : Math.min(Math.abs(rect.top - mid), Math.abs(rect.bottom - mid));
      if (distance < bestDistance) { best = step; bestDistance = distance; }
    }
    setScene(best.dataset.storyStep);
  };
  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(pick); } };
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  pick();
}

// Reveal sections and cards once, with a short stagger inside each group.
const revealGroups = [
  [".story-intro > *"],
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
  document.querySelectorAll(".hero-art, .story-visual").forEach(el => pauser.observe(el));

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
