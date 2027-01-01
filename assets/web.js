import FIGS from "/assets/web-figures.js?v=e1e21221";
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

// on a translated page, build.py puts the words this script writes in window.omniWords
const T = (s, n) => ((window.omniWords || {})[s] || s).replace("{n}", n);
const num = (n) => n.toLocaleString(window.omniLocale || "en-US", { useGrouping: "always" });

// people riding around the globe
if ($("#horizon")) {
  const box = $("#horizon"), ride = $("#ride");
  const PEOPLE = [
    ["curls", "Meeting booked", "Calendar", "60% 20%"], ["suitphone", "Account sourced", "Search", "50% 10%"], ["pink", "Sequence live", "Send", "62% 20%"], ["bar", "Call logged", "NotebookPen", "48% 20%"], ["bob", "Buyer replied", "Reply", "50% 20%"], ["beard", "Closed won", "Trophy", "56% 20%"],
  ];
  ride.innerHTML = PEOPLE.map(([p, t, i, at]) => `<figure><img src="/assets/img/web/${p}.webp" alt="" style="object-position:${at || "50% 20%"}"><figcaption>${icon(i)}${T(t)}</figcaption></figure>`).join("");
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

// the platform's scenes. Each is a list of steps, [ms, what happens], from its first frame to the page as it's written. Pausing jumps to the end.
const usd = (n) => "$" + n.toLocaleString("en-US");
const tally = (bd) => $$("[data-col]", bd).forEach((c) => { const d = $$(".dl", c); $("[data-q]", c).textContent = d.length; $("[data-sum]", c).textContent = usd(d.reduce((a, x) => a + +x.dataset.v, 0)); });
const press = (b, f) => { b.classList.add("tap"); setTimeout(() => b.classList.remove("tap"), 180); f(); };
const SCENES = {
  scout(p) {
    const rows = $$(".sc-r", p), n = $("[data-count]", p), line = $("[data-line]", p), go = $("[data-done]", p), at = (v) => { n.textContent = v; line.style.transform = `scaleX(${v / 300})`; };
    rows.forEach((r) => { r.classList.add("off", "no"); r.classList.remove("in"); }); undo(go); go.hidden = true; at(0);
    const S = [], N = [38, 91, 146, 191, 225, 247]; let was = 0;
    N.forEach((v, i) => { const from = was, t = 700 + i * 1000; for (let k = 1; k <= 8; k++) S.push([t + k * 120, () => at(Math.round(from + ((v - from) * k) / 8))]); S.push([t, () => { rows[i].classList.remove("off"); rows[i].classList.add("in"); }]); was = v; });
    rows.forEach((r, i) => S.push([7300 + i * 170, () => { r.classList.remove("no"); go.hidden = false; }]));
    S.push([9400, () => press(go, () => done(go))]); return S;
  },
  signals(p) {
    const C = $$(".sg-c", p), L = $$(".sg-w i", p), H = $$(".heat i", p), r = $(".sg-r", p), says = $("[data-heat]", p), go = $("[data-done]", p), W = ["Looking around", "Getting warmer", "Reach out now"];
    C.forEach((c) => { c.classList.add("off"); c.classList.remove("go"); }); L.forEach((l) => l.classList.add("off")); H.forEach((h) => h.classList.remove("on")); r.classList.add("cold"); says.textContent = "Watching for signals"; undo(go); go.hidden = true;
    return C.flatMap((c, i) => [[500 + i * 1900, () => { c.classList.remove("off"); c.classList.add("go"); }], [1600 + i * 1900, () => { L[i].classList.remove("off"); H[i].classList.add("on"); says.textContent = W[i]; if (i === 2) { r.classList.remove("cold"); go.hidden = false; } }]]).concat([[8200, () => press(go, () => done(go))]]);
  },
  calls(p) {
    const U = $$(".cl-u li", p), F = $$(".cl-d li", p), left = $("[data-left]", p), say = () => (left.textContent = U.filter((u) => !u.classList.contains("ok")).length);
    const take = (i) => { if (U[i].classList.contains("ok")) return; U[i].classList.remove("now"); U[i].classList.add("ok"); F[i].classList.add("ok", "hit"); say(); };
    U.forEach((u, i) => { u.classList.remove("ok", "now"); F[i].classList.remove("ok", "hit"); $(".ic", u).onclick = (e) => press(e.currentTarget, () => take(i)); }); say();
    return U.flatMap((u, i) => [[900 + i * 2200, () => u.classList.contains("ok") || u.classList.add("now")], [2300 + i * 2200, () => press($(".ic", u), () => take(i))]]);
  },
  deals(p) {
    const bd = $(".bd", p), cur = $(".bd-c", p), col = (n) => $(`[data-col="${n}"]>div`, bd), card = (n) => $$(".dl", bd).find((d) => $("strong", d).textContent === n), S = [];
    const box = (e) => { const a = e.getBoundingClientRect(), b = bd.getBoundingClientRect(); return { x: a.left - b.left, y: a.top - b.top, w: a.width }; };
    const put = (c, to) => { col(to).prepend(c); c.style.transform = ""; c.classList.remove("up", "fly"); $$(".over", bd).forEach((x) => x.classList.remove("over")); tally(bd); };
    const point = (x, y) => (cur.style.transform = `translate(${x}px,${y}px)`), T = [["Northwind Health", "Discovery", "Proposal"], ["Harbor & Pine", "Negotiation", "Won"]].filter(([, , to]) => col(to).offsetParent);
    T.forEach(([n, from]) => put(card(n), from)); cur.classList.remove("on"); point(bd.clientWidth * .5, bd.clientHeight * .8);
    T.forEach(([n, , to], i) => {
      const t = 600 + i * 3900, c = card(n);
      S.push([t, () => { const b = box(c); cur.classList.add("on"); point(b.x + b.w * .6, b.y + 26); }],
        [t + 1300, () => c.classList.add("up")],
        [t + 1600, () => { const b = box(c), d = box(col(to)); c.classList.add("fly"); c.style.transform = `translate(${d.x + 8 - b.x}px,${d.y - b.y}px)`; point(d.x + 8 + b.w * .6, d.y + 26); }],
        [t + 2200, () => col(to).parentNode.classList.add("over")],
        [t + 2900, () => { put(c, to); c.classList.add("land"); setTimeout(() => c.classList.remove("land"), 500); }]);
    });
    S.push([600 + T.length * 3900, () => cur.classList.remove("on")]); return S;
  },
  outbound(p) {
    const N = $$(".nodes li", p), M = $$(".ob-m", p), hot = $("[data-hot]", p), bk = $(".ob-b", p), book = N[3], all = [...N, ...M, hot, bk]; all.forEach((x) => x.classList.add("off")); N.forEach((n) => n.classList.remove("first"));
    const show = (x) => () => x.classList.remove("off");
    return [...N.slice(0, 3).map((n, i) => [400 + i * 700, show(n)]), [2900, show(M[0])], [3900, show(hot)], [4600, () => { show(book)(); book.classList.add("first"); }], [5900, show(M[1])], [7600, show(bk)]];
  },
  inboxes(p) {
    const go = $("[data-done]", p), T = $$("[data-st]", p), st = (t, on) => { t.textContent = on ? "Ready" : "Setting up"; t.classList.toggle("g", on); t.classList.toggle("o", !on); };
    undo(go); inboxCount(p, 3); T.forEach((t) => st(t, false)); $$(".ib-r li", p).forEach((l) => l.classList.add("off"));
    const L = $$(".ib-r li", p), more = $("[data-more]", p);
    return [[1000, () => press(more, () => inboxCount(p, 6))], [1700, () => press(more, () => inboxCount(p, 9))], [2700, () => press(go, () => { done(go); })], ...L.map((l, i) => [3000 + i * 250, () => l.classList.remove("off")]), ...T.map((t, i) => [4300 + i * 600, () => st(t, true)])];
  },
  ext(p) {
    const go = $("[data-done]", p), L = $$(".ex-s li", p), tag = $(".ex-w .t", p); undo(go); L.forEach((l) => l.classList.add("off")); tag.classList.add("off");
    return [[1400, () => press(go, () => { done(go); tag.classList.remove("off"); })], ...L.map((l, i) => [2000 + i * 320, () => l.classList.remove("off")])];
  },
};
// more inboxes: 3 on a domain, 15 emails a day and $5 a month each
function inboxCount(p, n) {
  n = Math.min(15, Math.max(3, n)); $("[data-num]", p).textContent = n; $("[data-day]", p).textContent = n * 15; $("[data-dom]", p).textContent = n / 3; $("[data-cost]", p).textContent = usd(n * 5) + "/mo";
  $$(".ib-r li", p).forEach((l, i) => (l.hidden = i >= n / 3)); $("[data-less]", p).disabled = n <= 3; $("[data-more]", p).disabled = n >= 15;
}
function scene(p) {
  if (calm) return; clearTimeout(p.next); const S = SCENES[p.dataset.scene](p).sort((a, b) => a[0] - b[0]); let i = 0, t = 0;
  p.finish = () => { clearTimeout(p.next); while (i < S.length) S[i++][1](); };
  const step = () => { while (i < S.length && S[i][0] <= t) S[i++][1](); if (i < S.length) { p.next = setTimeout(step, S[i][0] - t); t = S[i][0]; } };
  still ? p.finish() : step();
}
// a deal can be dragged with the mouse too
function board(bd) {
  $$(".dl", bd).forEach((c) => (c.onpointerdown = (e) => {
    if (e.pointerType !== "mouse" || e.button) return; e.preventDefault(); bd.closest("[data-scene]").finish?.(); c.setPointerCapture(e.pointerId);
    const x = e.clientX, y = e.clientY, over = (m) => $$("[data-col]", bd).find((s) => { const r = s.getBoundingClientRect(); return m.clientX > r.left && m.clientX < r.right; }); c.classList.add("up");
    c.onpointermove = (m) => { c.style.transform = `translate(${m.clientX - x}px,${m.clientY - y}px)`; const o = over(m); $$("[data-col]", bd).forEach((s) => s.classList.toggle("over", s === o)); };
    c.onpointerup = c.onpointercancel = (m) => { c.onpointermove = c.onpointerup = c.onpointercancel = null; const o = m.type === "pointerup" && over(m); c.classList.remove("up"); c.style.transform = ""; $$(".over", bd).forEach((s) => s.classList.remove("over")); if (o && !o.contains(c)) $("div", o).prepend(c); tally(bd); };
  }));
}

// close-up demos: each one starts over when its stage opens
function play(p) {
  const me = (p.run = (p.run || 0) + 1), sc = $(".fd-sc", p), wait = (ms, f) => setTimeout(() => me === p.run && f(), ms), type = $("[data-type]", p);
  if (sc) { sc.classList.remove("is-on"); sc.offsetWidth; sc.classList.add("is-on"); }
  if (calm) return;
  if (p.dataset.scene) return scene(p);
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
function sync() { document.body.classList.toggle("still", still); $$(".ps").forEach((b) => { b.innerHTML = icon(still ? "Play" : "Pause"); b.setAttribute("aria-label", T(still ? "Play motion" : "Pause motion")); }); }

// start everything inside one page
function mount(root, signal) {
  $$("[data-fig]", root).forEach((el) => el.closest(".mm") || near.observe(el));
  $$("[data-seg]", root).forEach((s) => $$("button", s).forEach((b, i) => (b.onclick = () => { (s.closest(".out-p") || s).run++; page(s, i); })));
  $$("[data-done]", root).forEach((b) => (b.onclick = () => { b.closest("[data-scene]")?.finish?.(); done(b); }));
  $$(".ps", root).forEach((b) => (b.onclick = () => { still = !still; sync(); onStill.forEach((f) => f()); }));
  $$("[data-bill]", root).forEach((b) => (b.onclick = () => { $$("[data-bill]", root).forEach((x) => x.setAttribute("aria-pressed", x === b)); $$("[data-y]", root).forEach((p) => (p.textContent = p.dataset[b.dataset.bill])); }));
  // a plan's tips: Escape closes the open one until the pointer or focus leaves it
  $$(".tp", root).forEach((l) => { l.onkeydown = (e) => e.key === "Escape" && l.classList.add("off"); l.onmouseleave = l.onfocusout = () => l.classList.remove("off"); });
  // the contacts on each plan card: the plan's own are in the price, minus and plus move by the step on the button (hold to go faster), and the tip and the price show what more of them add
  $$("[data-packs] [data-plan]", root).forEach((card) => {
    const [y, m, cents, inc, has] = card.dataset.plan.split(",").map(Number), top = 25000, f = (x) => x.toLocaleString("en-US");
    let n = inc, on = has, acc = 1, timer = 0;
    const show = () => {
      const yearly = $('[data-bill="y"]', root)?.getAttribute("aria-pressed") !== "false", more = n - inc, usd = more * cents / 100;
      $("[data-leads]", card).textContent = f(n);
      $("[data-tot]", card).textContent = "$" + f((yearly ? y : m) + usd + (on * acc - has) * 25);
      $("[data-xt]", card).textContent = yearly ? "Billed yearly" : "Billed monthly";
      $("[data-t1]", card).textContent = more ? `+${f(more)} for $${f(usd)}/mo` : `$${(cents / 100).toFixed(2)} per extra contact`;
      $("[data-li]", card).setAttribute("aria-checked", !!on); card.classList.toggle("nolk", !on);
      const add = acc - has; $("[data-lp]", card).hidden = !!on; $("[data-ac]", card).hidden = !on; $("[data-an]", card).textContent = acc;
      $("[data-lt]", card).textContent = !on ? "$25/mo per account" : add ? (has ? "+" : "") + `${add} for $${add * 25}/mo` : "1 account included";
      $$("[data-as]", card).forEach((b) => b.setAttribute("aria-disabled", b.dataset.as < 0 ? acc <= 1 : acc >= 20));
      $$("[data-step]", card).forEach((b) => b.setAttribute("aria-disabled", b.dataset.step < 0 ? n <= inc : n >= top));
    };
    const set = (x) => { n = Math.min(top, Math.max(inc, x)); show(); }, stop = () => { clearTimeout(timer); timer = 0; };
    $$("[data-step]", card).forEach((b) => {
      let held = false; const by = +b.dataset.step, go = (wait) => { timer = setTimeout(() => { held = true; set(n + by); go(90); }, wait); };
      b.onpointerdown = () => { held = false; stop(); go(400); }; b.onpointerup = b.onpointerleave = b.onpointercancel = stop;
      b.onclick = () => { if (!held) set(n + by); held = false; };
    });
    $("[data-li]", card).onclick = () => { on = on ? 0 : 1; acc = 1; show(); };
    $$("[data-as]", card).forEach((b) => (b.onclick = () => { acc = Math.min(20, Math.max(1, acc + +b.dataset.as)); show(); }));
    signal?.addEventListener("abort", stop);
    $$("[data-bill]", root).forEach((b) => b.addEventListener("click", show, { signal })); show();
  });
  // Starter and Growth: one price per team, and each slider adds its extra. Keep the prices in step with src/lib/plans.ts in the app
  $$("[data-two]", root).forEach((box) => {
    const f = num, inp = (k) => $(`[data-in="${k}"]`, box), packs = [0, 1, 2, 4, 9, 19];
    const plans = {
      starter: { name: "Starter", price: 19, contacts: 100, mail: T("Email automation from 1 inbox"), line: T("Keep track of your deals and email people") },
      growth: { name: "Growth", price: 69, contacts: 1000, mail: T("Email automation from 3 inboxes"), line: T("Find new customers by email and LinkedIn") },
    };
    let pick = "growth";
    const put = (k, out, left, usd, none) => {
      const i = inp(k); i.style.setProperty("--f", ((i.value - i.min) / (i.max - i.min)) * 100 + "%"); i.setAttribute("aria-valuetext", out + (usd ? T(", adds ${n} a month", f(usd)) : ""));
      $(`[data-out="${k}"]`, box).textContent = out; $(`[data-hint="${k}"]`, box).innerHTML = `<span>${left}</span><b>${usd ? `+$${f(usd)}` : none}</b>`;
    };
    const show = () => {
      const p = plans[pick], grow = pick === "growth", pack = packs[+inp("c").value], n = f(p.contacts + pack * 1000), li = +inp("l").value, people = +inp("o").value, lk = grow ? (li - 1) * 50 : 0;
      $("[data-name]", box).textContent = p.name; $("[data-for]", box).textContent = p.line; $("[data-tot]", box).textContent = "$" + f(p.price + pack * 30 + lk + people * 20);
      $("[data-xt]", box).textContent = T("For your whole team, billed monthly"); $('[data-row="l"]', box).hidden = !grow;
      put("c", n, T("$30 for 1,000 more"), pack * 30, T("Included")); put("l", String(li), T("$50 for each extra one"), lk, T("Included"));
      put("o", people ? T(people === 1 ? "{n} person" : "{n} people", people) : T("Off"), T("$20 for each person who uses it"), people * 20, T("Optional"));
      $("[data-mb]", box).textContent = p.mail; $("[data-ct]", box).textContent = T("{n} new contacts a month", n);
      const tag = $("[data-ot]", box); tag.textContent = T(people ? "Added" : "Add-on"); tag.classList.toggle("on", !!people);
      $$("li.gw", box).forEach((l) => l.classList.toggle("dim", !grow)); $$("li.ot", box).forEach((l) => l.classList.toggle("dim", !people));
      $$("[data-pick]", root).forEach((b) => b.setAttribute("aria-pressed", b.dataset.pick === pick));
    };
    $$("[data-pick]", root).forEach((b) => (b.onclick = () => { pick = b.dataset.pick; show(); })); $$("[data-in]", box).forEach((i) => (i.oninput = show)); show();
  });
  const fit = () => $$(".fd-sc", root).forEach((s) => { s.style.zoom = 1; const st = s.parentNode; if (!st.offsetHeight || !matchMedia("(min-width: 1000px) and (min-height: 690px)").matches) return; const pad = parseFloat(getComputedStyle(s).paddingTop) * 2, need = [...s.children].reduce((a, c) => a + c.offsetHeight + 10, pad - 10); s.style.zoom = Math.max(.7, Math.min(st.clientWidth > 560 ? 1.18 : 1, st.clientHeight / need)).toFixed(3); });
  fit(); document.fonts.ready.then(fit); addEventListener("resize", fit, { signal });
  $$('[data-scene="inboxes"]', root).forEach((p) => [["less", -3], ["more", 3]].forEach(([k, d]) => ($(`[data-${k}]`, p).onclick = () => { p.finish?.(); undo($("[data-done]", p)); inboxCount(p, +$("[data-num]", p).textContent + d); })));
  $$(".bd", root).forEach(board); onStill.push(() => still && $$("[data-scene]", root).forEach((p) => p.finish?.()));
  // a scene on its own plays when it's reached
  const own = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { own.unobserve(e.target); play(e.target); } }), { threshold: .35 }); $$("[data-scene]:not(.out-p)", root).forEach((p) => own.observe(p));
  $$(".use", root).forEach((u) => walk(u, signal)); sync();
}
// the home form: a work email opens the sign-up page with the address filled in
if ($("#join")) $("#join").onsubmit = (e) => {
  e.preventDefault(); const i = $("#email");
  if (i.checkValidity()) location.href = "https://app.tryomniscient.com/signup?" + (window.omniLocale ? "lang=" + window.omniLocale.slice(0, 2) + "&" : "") + "email=" + encodeURIComponent(i.value.trim());
  else { $("#sure").innerHTML = `<li>${T("Enter your work email, such as you@company.com.")}</li>`; i.focus(); }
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

// the language menu closes on a click elsewhere or Escape
{
  const m = $(".lang");
  if (m) { addEventListener("click", (e) => m.contains(e.target) || (m.open = false)); addEventListener("keydown", (e) => { if (e.key === "Escape" && m.open) { m.open = false; $("summary", m).focus(); } }); }
}
