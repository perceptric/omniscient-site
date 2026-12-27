import FIGS from "/assets/web-figures.js?v=1d5e54e7";
import HL from "/assets/web-hairline.js?v=01470e1e";

const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
const icon = (n) => `<svg class="i" aria-hidden="true"><use href="#i-${n}"/></svg>`;
let still = calm; // the pause button and reduced motion both stop everything that moves by itself
const onStill = [];

// stars for every black panel
{
  const c = document.createElement("canvas"); c.width = c.height = 520;
  const g = c.getContext("2d"); let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(255,255,255,${.15 + r() * .6})`; g.beginPath(); g.arc(r() * 520, r() * 520, .4 + r() * .8, 0, 7); g.fill(); }
  document.documentElement.style.setProperty("--stars", `url(${c.toDataURL()})`);
}

// people riding around the globe
if ($("#horizon")) {
  const box = $("#horizon"), ride = $("#ride");
  const PEOPLE = [
    ["curls", "Meeting booked", "Calendar", "60% 20%"], ["suitphone", "Account sourced", "Search", "50% 10%"], ["pink", "Sequence live", "Send", "62% 20%"], ["bar", "Call logged", "NotebookPen", "48% 20%"], ["bob", "Buyer replied", "Reply", "50% 20%"], ["beard", "Closed won", "Trophy", "56% 20%"],
  ];
  ride.innerHTML = PEOPLE.map(([p, t, i, at]) => `<figure><img src="/assets/img/web/${p}.webp" alt="" style="object-position:${at || "50% 20%"}"><figcaption>${icon(i)}${t}</figcaption></figure>`).join("");
  const figs = $$("figure", ride), N = figs.length;
  let top = 300, R = 800, rim = 300, ch = 240, cw = 190, turn = 0, last = 0, seen = true, hover = false, speed = 1;
  const size = () => {
    if (!box.clientWidth) return;
    cw = figs[0].offsetWidth; ch = figs[0].offsetHeight;
    rim = Math.round(ch + 34); box.style.setProperty("--rim", rim);
    R = Math.max(380, Math.min(box.clientWidth * .56, 900));
    top = $("#app").offsetTop; place();
  };
  const place = () => {
    const rad = R + ch / 2 + 6, gap = Math.max((cw * 1.6) / rad, 1.9 / N), span = gap * N, cy = rim + R;
    figs.forEach((f, i) => {
      const a = ((i * gap + turn) % span + span) % span - span / 2;
      const y = cy - Math.cos(a) * rad - ch / 2;
      f.style.transform = `translate(${Math.sin(a) * rad}px,${y}px) rotate(${a}rad)`;
      f.style.opacity = Math.max(0, Math.min(1, (top - y - ch * 1.02) / 34)); // gone before the window covers a face
    });
  };
  size(); addEventListener("resize", size);
  new IntersectionObserver(([e]) => (seen = e.isIntersecting)).observe(box);
  
  const loop = (t) => {
    const dt = Math.min(50, t - last); last = t;
    speed += ((still || hover ? 0 : 1) - speed) * (1 - Math.exp(-dt / 160));
    if (seen && speed > .02) { turn -= dt * .000034 * speed; place(); }
    requestAnimationFrame(loop);
  };
  if (!calm) requestAnimationFrame(loop);
}

// tools
if ($("#mq")) {
  const T = ["Gmail", "Outlook.png", "Google Calendar", "Slack", "Zoom", "Google Meet", "Teams.png", "WhatsApp", "HubSpot", "Salesforce", "Pipedrive.png", "Attio.png", "Claude.png", "ChatGPT.png"];
  const li = (t, copy) => { const [n, x] = t.split("."); return `<li${copy ? ' aria-hidden="true"' : ""}><img src="/assets/logos/web/${n.toLowerCase().replace(/ /g, "-")}.${x || "svg"}" alt="">${n}</li>`; };
  $("#mq").innerHTML = T.map((t) => li(t)).join("") + T.map((t) => li(t, 1)).join("");
}

// line figures: each loads near the screen, plays by itself, and answers the pointer
HL.inject(document);
const near = new IntersectionObserver((es) => es.forEach((e) => {
  if (!e.isIntersecting) return; near.unobserve(e.target);
  const el = e.target, f = FIGS[el.dataset.fig]; el.dataset.hairline = f.name; el.setAttribute("aria-hidden", "true");
  const svg = HL.mk("svg", { viewBox: "0 0 400 320", focusable: "false" }, el);
  el.hl = f.mount({ stage: el, svg, read: { textContent: "" } }, +(el.dataset.value ?? f.range[1]));
  let tour = null; const set = () => { el.hl.still?.(still); if (!f.tour.length) return; if (still || !el.isConnected) { tour?.stop(); tour = null; } else tour ??= HL.tour(el, f.tour); };
  set(); onStill.push(set);
}), { rootMargin: "300px" });

// close-up demos: each one starts over when its stage opens
function play(p) {
  const me = (p.run = (p.run || 0) + 1), sc = $(".fd-sc", p), wait = (ms, f) => setTimeout(() => me === p.run && f(), ms), type = $("[data-type]", p);
  if (sc) { sc.classList.remove("is-on"); sc.offsetWidth; sc.classList.add("is-on"); }
  if (calm) return;
  if (type) { const s = type.dataset.type; let i = 0; type.textContent = ""; type.classList.add("car"); const step = () => { if (me !== p.run) return; type.textContent = s.slice(0, (i += 2)); i < s.length ? setTimeout(step, 34) : type.classList.remove("car"); }; wait(250, step); }
  $$("[data-n]", p).forEach((el) => { const to = +el.dataset.n, u = el.dataset.u, t0 = performance.now(); const f = (t) => { if (me !== p.run) return; const k = Math.min(1, (t - t0) / 1200), v = Math.round(to * (1 - (1 - k) ** 4)); el.textContent = u ? "$" + v + u : v; if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); });
  const seg = $("[data-seg]", p); if (seg) { page(seg, 0); wait(3000, () => still || page(seg, 1)); wait(6200, () => still || page(seg, 2)); }
  const go = $("[data-done]", p); if (go) { undo(go); wait(go.dataset.accept !== undefined ? 3600 : 5200, () => { if (still) return; go.classList.add("tap"); wait(180, () => { go.classList.remove("tap"); done(go); }); }); }
}
function page(seg, n) { $$("button", seg).forEach((b, i) => b.setAttribute("aria-pressed", i === n)); [...seg.nextElementSibling.children].forEach((c, i) => c.classList.toggle("on", i === n)); }
function done(b) { b.innerHTML = icon("Check") + b.dataset.done; if (b.dataset.accept !== undefined) $("[data-stage]").classList.add("ok"); }
function undo(b) { b.textContent = b.dataset.was ??= b.textContent; if (b.dataset.accept !== undefined) $("[data-stage]").classList.remove("ok"); }
// the platform walk-through: scrolling moves through the stages, and a tab jumps to its stage
function walk(use, signal) {
  const pin = $(".pin", use), tabs = $$("[role=tab]", use), panels = $$("[role=tabpanel]", use), N = tabs.length;
  const wide = matchMedia("(min-width: 1000px) and (min-height: 690px)"); let at = -1, due = false;
  use.style.setProperty("--steps", N); const on = { signal };
  const track = () => ({ top: use.getBoundingClientRect().top - 64, run: use.offsetHeight - pin.offsetHeight });
  const show = (n) => {
    if (n === at) return; at = n;
    tabs.forEach((t, i) => { t.setAttribute("aria-selected", i === n); t.tabIndex = i === n ? 0 : -1; });
    panels.forEach((p, i) => { p.classList.toggle("on", i === n && !calm); p.classList.toggle("past", i < n); });
    const l = tabs[n].parentNode; l.scrollTo({ left: tabs[n].offsetLeft - l.offsetLeft - l.clientWidth / 2 + tabs[n].offsetWidth / 2, behavior: calm ? "auto" : "smooth" });
  };
  const read = () => {
    due = false; if (!use.offsetHeight) return; let n, part, near; const was = at;
    if (wide.matches) { const { top, run } = track(), x = Math.max(0, Math.min(N - .001, (-top / run) * N)); n = Math.floor(x); part = x - n; near = top < innerHeight * .6 && top > -run - innerHeight * .8; }
    else { const mid = innerHeight * .45; n = Math.max(0, panels.findLastIndex((p) => p.getBoundingClientRect().top < mid)); const b = panels[n].getBoundingClientRect(); part = Math.max(0, Math.min(1, (mid - b.top) / b.height)); near = b.top < innerHeight && b.bottom > 0; }
    show(n); panels.forEach((p, i) => (p.inert = wide.matches && i !== n));
    tabs.forEach((t, i) => t.style.setProperty("--p", i === n ? part.toFixed(3) : 0));
    if (near && (n !== was || !use.live)) play(panels[n]); use.live = near;
  };
  const ask = () => { if (!due) { due = true; requestAnimationFrame(read); } };
  addEventListener("scroll", ask, { passive: true, signal }); addEventListener("resize", ask, on); wide.addEventListener("change", ask, on); read();
  const jump = (n) => { const how = calm ? "auto" : "smooth"; if (wide.matches) { const { top, run } = track(); scrollTo({ top: scrollY + top + ((n + .12) / N) * run, behavior: how }); } else panels[n].scrollIntoView({ behavior: how, block: "start" }); };
  tabs.forEach((t, i) => {
    t.onclick = () => jump(i);
    t.onkeydown = (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); const k = (i + d + N) % N; tabs[k].focus({ preventScroll: true }); jump(k); } };
  });
}

// every pause button stops and starts all the motion
function sync() { document.body.classList.toggle("still", still); $$(".ps").forEach((b) => { b.innerHTML = icon(still ? "Play" : "Pause"); b.setAttribute("aria-label", still ? "Play motion" : "Pause motion"); }); }

// start everything inside one page
function mount(root, signal) {
  $$("[data-fig]", root).forEach((el) => el.closest(".mm") || near.observe(el));
  $$("[data-seg]", root).forEach((s) => $$("button", s).forEach((b, i) => (b.onclick = () => { s.closest(".out-p").run++; page(s, i); })));
  $$("[data-done]", root).forEach((b) => (b.onclick = () => done(b)));
  $$(".ps", root).forEach((b) => (b.onclick = () => { still = !still; sync(); onStill.forEach((f) => f()); }));
  $$("[data-bill]", root).forEach((b) => (b.onclick = () => { $$("[data-bill]", root).forEach((x) => x.setAttribute("aria-pressed", x === b)); $$("[data-y]", root).forEach((p) => (p.textContent = p.dataset[b.dataset.bill])); }));
  // a plan's tips: Escape closes the open one until the pointer or focus leaves it
  $$(".tp", root).forEach((l) => { l.onkeydown = (e) => e.key === "Escape" && l.classList.add("off"); l.onmouseleave = l.onfocusout = () => l.classList.remove("off"); });
  // the contact packs: the slider picks one, and the numbers and both figures follow it. It slides across once, then rests at the first pack. Each plan card adds the pack to its own contacts and price (monthTotal() in the app).
  $$("[data-packs]", root).forEach((box) => {
    const packs = box.dataset.packs.split("|").map((x) => x.split(",").map(Number)), last = packs.length - 1, r = $("input", box), knob = $(".pk-k", box);
    const put = (k, v) => $$(`[data-k="${k}"]`, box).forEach((n) => n.textContent !== v && (n.textContent = v)), n = (x) => x.toLocaleString("en-US");
    let at = +r.value, was = -1, move = 0, taken = false;
    const sums = () => {
      const [p, c] = packs[Math.max(0, was)], yearly = $('[data-bill="y"]', root)?.getAttribute("aria-pressed") !== "false";
      $$("[data-plan]", root).forEach((card) => { const [y, m, has] = card.dataset.plan.split(",").map(Number); $('[data-tot="n"]', card).textContent = n(has + c); $('[data-tot="sum"]', card).textContent = "$" + ((yearly ? y : m) + p); });
    };
    $$("[data-bill]", root).forEach((b) => b.addEventListener("click", sums, { signal }));
    const show = (v) => {
      at = Math.max(0, Math.min(last, v)); r.value = at; box.style.setProperty("--at", at / last);
      $$("[data-fig]", box).forEach((el) => { el.dataset.value = at; el.hl?.set(at); });
      const i = Math.round(at), [p, c] = packs[i];
      if (i === was) return; was = i;
      put("price", "$" + p); put("n", n(c)); put("m", n(c / 10)); put("each", "$" + (p / c).toFixed(3).replace(/0$/, "") + " a contact");
      sums();
      r.setAttribute("aria-valuetext", `$${p} for ${n(c)} contacts`); $$(".pk-s li", box).forEach((l, k) => l.classList.toggle("on", k === i));
    };
    const glide = (stops, then) => { // [where, ms] one after another
      cancelAnimationFrame(move); if (calm) { show(stops.at(-1)[0]); return then?.(); }
      let k = 0, from = at, t0 = performance.now();
      const f = (t) => { const [to, ms] = stops[k], q = Math.min(1, Math.max(0, (t - t0) / ms)); show(from + (to - from) * (q < .5 ? 4 * q ** 3 : 1 - (-2 * q + 2) ** 3 / 2)); if (q === 1) { if (++k === stops.length) return then?.(); from = to; t0 = t; } move = requestAnimationFrame(f); };
      move = requestAnimationFrame(f);
    };
    const take = () => { if (!taken) { taken = true; box.classList.add("held"); } cancelAnimationFrame(move); };
    r.step = "any"; show(at);
    r.addEventListener("pointerdown", take, { signal }); r.addEventListener("input", () => { take(); show(+r.value); }, { signal });
    r.addEventListener("change", () => glide([[Math.round(at), 260]]), { signal });
    r.addEventListener("keydown", (e) => { const d = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1, PageUp: 1, PageDown: -1, Home: -9, End: 9 }[e.key]; if (d) { e.preventDefault(); take(); glide([[Math.max(0, Math.min(last, Math.round(at) + d)), 260]]); } }, { signal });
    $$(".pk-s li", box).forEach((l, i) => (l.onclick = () => { take(); glide([[i, 420]]); }));
    const eye = new IntersectionObserver(([e]) => { if (!e.isIntersecting || box.shown || taken || still) return; box.shown = true; eye.disconnect(); setTimeout(() => taken || still || glide([[last, 1700], [last, 350], [0, 1300]]), 500); }, { threshold: .6 });
    eye.observe(r); signal.addEventListener("abort", () => { eye.disconnect(); cancelAnimationFrame(move); });
    onStill.push(() => { if (still && !taken) glide([[0, 200]]); });
  });
  const fit = () => $$(".fd-sc", root).forEach((s) => { s.style.zoom = 1; const st = s.parentNode; if (!st.offsetHeight || !matchMedia("(min-width: 1000px) and (min-height: 690px)").matches) return; const pad = parseFloat(getComputedStyle(s).paddingTop) * 2, need = [...s.children].reduce((a, c) => a + c.offsetHeight + 10, pad - 10); s.style.zoom = Math.max(.7, Math.min(st.clientWidth > 560 ? 1.18 : 1, st.clientHeight / need)).toFixed(3); });
  fit(); document.fonts.ready.then(fit); addEventListener("resize", fit, { signal });
  $$(".use", root).forEach((u) => walk(u, signal)); sync();
}
// the home form: a work email opens the sign-up page with the address filled in
if ($("#join")) $("#join").onsubmit = (e) => {
  e.preventDefault(); const i = $("#email");
  if (i.checkValidity()) location.href = "https://app.tryomniscient.com/signup?email=" + encodeURIComponent(i.value.trim());
  else { $("#sure").innerHTML = "<li>Enter your work email, such as you@company.com.</li>"; i.focus(); }
};

// menus: hover or click on a computer, a sheet with sections on a phone
{
  const nav = $(".nav"), items = $$(".mi", nav), burger = $(".burger"), small = matchMedia("(max-width: 1080px)"), fine = matchMedia("(hover: hover) and (pointer: fine)"); let t = 0;
  const open = (m) => { clearTimeout(t); items.forEach((x) => { x.classList.toggle("open", x === m); $("button", x).setAttribute("aria-expanded", x === m); }); if (m) $$("[data-fig]", m).forEach((el) => el.dataset.hairline || near.observe(el)); };
  const sheet = (on) => { document.body.classList.toggle("menu", on); burger.setAttribute("aria-expanded", on); if (!on) open(null); };
  items.forEach((m) => {
    $("button", m).onclick = () => open(m.classList.contains("open") && (small.matches || !m.hover) ? null : m);
    m.onpointerenter = (e) => { if (e.pointerType === "mouse" && fine.matches && !small.matches) { m.hover = true; open(m); } };
    m.onpointerleave = (e) => { if (e.pointerType === "mouse" && !small.matches) { m.hover = false; t = setTimeout(() => open(null), 160); } };
  });
  burger.onclick = () => sheet(!document.body.classList.contains("menu"));
  document.addEventListener("click", (e) => { if (!small.matches && !e.target.closest(".mi")) open(null); if (e.target.closest(".nav a")) sheet(false); });
  document.addEventListener("keydown", (e) => { if (e.key !== "Escape") return; const m = $(".mi.open"); if (document.body.classList.contains("menu")) { sheet(false); burger.focus(); } else if (m) { open(null); $("button", m).focus(); } });
  small.addEventListener("change", () => sheet(false));
  nav.addEventListener("focusout", (e) => { if (!small.matches && e.relatedTarget && !e.relatedTarget.closest(".mi.open")) open(null); });
}

mount(document, new AbortController().signal);

// a link to a section from another page (/#teams): go straight there, and again once fonts and pictures have their size
if (location.hash.length > 1) {
  const el = document.getElementById(location.hash.slice(1)); let moved = false;
  for (const x of ["wheel", "touchstart", "keydown", "pointerdown"]) addEventListener(x, () => (moved = true), { once: true, passive: true });
  const go = () => el && !moved && el.scrollIntoView({ behavior: "instant" });
  go(); document.fonts.ready.then(go); document.readyState === "complete" ? go() : addEventListener("load", go);
}
