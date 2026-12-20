/* Hairline figures across the site (https://github.com/lucasmarkes/hairline, MIT).
   Every menu column opens with a small figure that plays while its menu is open.
   The library (assets/hairline.js) loads only when a figure is about to be seen. */

const lib = document.querySelector("script[data-src*='hairline.js']")?.dataset.src || "/assets/hairline.js";
let load;
const hairline = () => (load ||= import(lib));
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

// ---------- one figure ----------
async function mount(el, name, opts) {
  const mod = await hairline();
  const make = mod[name];
  if (!make) return null;
  return make(el, { theme: "dark", ...opts });
}

// ---------- 1. menu columns ----------
function menus() {
  const figs = [...document.querySelectorAll(".mm-fig[data-hl]")];
  if (!figs.length) return;
  const live = new Map(); // element → figure
  const wake = async (menu) => {
    for (const el of menu.querySelectorAll(".mm-fig[data-hl]")) {
      if (!live.has(el)) {
        const box = document.createElement("div");
        box.className = "mm-fig-in";
        el.append(box);
        live.set(el, null);
        const f = await mount(box, el.dataset.hl, { play: !reduce, intensity: 0.6 });
        live.set(el, f);
        el.classList.add("is-on");
        const col = el.closest(".mm-col");
        // The column answers as a whole: hovering any of its links lifts the figure's intensity.
        col?.addEventListener("pointerenter", () => live.get(el)?.update({ intensity: 0.9 }));
        col?.addEventListener("pointerleave", () => live.get(el)?.update({ intensity: 0.6 }));
      }
      live.get(el)?.update({ play: !reduce });
    }
  };
  const sleep = (menu) => menu.querySelectorAll(".mm-fig[data-hl]").forEach((el) => live.get(el)?.update({ play: false }));
  // Warm the library as soon as someone reaches for the menu.
  document.querySelectorAll(".mm-t").forEach((t) => t.addEventListener("pointerenter", hairline, { once: true }));
  const watch = new MutationObserver((rs) => rs.forEach((r) => (r.target.classList.contains("on") ? wake(r.target) : sleep(r.target))));
  new Set(figs.map((f) => f.closest(".mm"))).forEach((m) => m && watch.observe(m, { attributes: true, attributeFilter: ["class"] }));
}

// ---------- 2. stages: a large figure inside a panel, such as the closing panel's ----------
function stages() {
  document.querySelectorAll("[data-hl-fig]").forEach((stage) => {
    const box = stage.querySelector(".axe-fig") || stage;
    const out = stage.querySelector("code");
    const io = new IntersectionObserver(async ([e]) => {
      if (!e.isIntersecting) return;
      io.disconnect();
      stage.classList.add("is-in");
      const fig = await mount(box, stage.dataset.hlFig, {
        play: !reduce,
        intensity: 0.8,
        onRead: (t) => { if (out) out.textContent = t; },
      });
      if (fig) stage.classList.add("is-live");
    }, { rootMargin: "0px 0px -20% 0px" });
    io.observe(stage);
    if (reduce) return;
    // The whole stage leans a little toward the pointer, on a spring.
    let tx = 0, ty = 0, x = 0, y = 0, raf = 0;
    const step = () => {
      x += (tx - x) * 0.08; y += (ty - y) * 0.08;
      stage.style.setProperty("--rx", (y * -6).toFixed(2) + "deg");
      stage.style.setProperty("--ry", (x * 8).toFixed(2) + "deg");
      stage.style.setProperty("--mx", (50 + x * 30).toFixed(1) + "%");
      raf = Math.abs(tx - x) + Math.abs(ty - y) > 0.001 ? requestAnimationFrame(step) : 0;
    };
    const kick = () => { if (!raf) raf = requestAnimationFrame(step); };
    const panel = stage.closest(".axe-in") || stage;
    panel.addEventListener("pointermove", (e) => {
      const r = stage.getBoundingClientRect();
      tx = Math.max(-1, Math.min(1, (e.clientX - r.left) / r.width * 2 - 1));
      ty = Math.max(-1, Math.min(1, (e.clientY - r.top) / r.height * 2 - 1));
      kick();
    });
    panel.addEventListener("pointerleave", () => { tx = 0; ty = 0; kick(); });
  });
}

menus();
stages();
