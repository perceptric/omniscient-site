/* The Omniscient banner in blog posts (tools/blog/banner.mjs): a line figure drawn on the Hairline engine, https://github.com/lucasmarkes/hairline, MIT.
   The figures load only when a banner is near the screen. They play while they're in view, answer the pointer, and hold still for people who ask for less motion. */
const src = document.querySelector("script[data-src*='web-figures.js']")?.dataset.src || "/assets/web-figures.js";
const less = matchMedia("(prefers-reduced-motion: reduce)");
let load;

async function draw(el) {
  const { default: FIGS, HL } = await (load ||= import(src));
  const f = FIGS[el.dataset.figure];
  if (!f) return null;
  HL.inject(document);
  el.dataset.hairline = f.name;
  const svg = HL.mk("svg", { viewBox: "0 0 400 320", focusable: "false" }, el);
  const fig = f.mount({ stage: el, svg, read: { textContent: "" } }, f.range[1]);
  let tour = null;
  return (on) => {
    fig.still?.(!on);
    if (!on) { tour?.stop(); tour = null; } else if (f.tour.length) tour ??= HL.tour(el, f.tour);
  };
}

const plays = new Map(); // figure -> a promise of its play switch
const seen = new Map();
const set = async (el) => (await plays.get(el))?.(seen.get(el) && !less.matches);
const io = new IntersectionObserver((es) => es.forEach(({ target: el, isIntersecting }) => {
  seen.set(el, isIntersecting);
  if (isIntersecting && !plays.has(el)) plays.set(el, draw(el));
  if (plays.has(el)) set(el);
}), { rootMargin: "120px" });
document.querySelectorAll(".bl-ban__fig").forEach((el) => io.observe(el));
less.addEventListener("change", () => plays.forEach((_, el) => set(el)));
