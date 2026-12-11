// Hoylu concept: responsive navigation and scroll-linked infographic scenes.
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

const visual = document.querySelector("[data-story-visual]");
const steps = [...document.querySelectorAll("[data-story-step]")];
const setScene = step => {
  if (!visual || !step) return;
  const number = step.dataset.storyStep;
  visual.dataset.current = number;
  const counter = visual.querySelector("[data-counter]");
  if (counter) counter.textContent = number.padStart(2, "0");
};
if (visual && steps.length && "IntersectionObserver" in window) {
  const observer = new IntersectionObserver(entries => {
    const visible = entries.filter(entry => entry.isIntersecting)
      .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
    if (visible) setScene(visible.target);
  }, { rootMargin: "-30% 0px -42% 0px", threshold: [0, 0.2, 0.5, 0.8] });
  steps.forEach(step => observer.observe(step));
}
