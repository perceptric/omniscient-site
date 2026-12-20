/* Hairline figures across the site (https://github.com/lucasmarkes/hairline, MIT).
   1. The menus: every column opens with a small figure that plays while its menu is open.
   2. Every page in BANDS gets a figure band under its hero: a line of copy beside a live figure.
   The library (assets/hairline.js) loads only when a figure is about to be seen. */

const lib = document.querySelector("script[data-src*='hairline.js']")?.dataset.src || "/assets/hairline.js";
let load;
const hairline = () => (load ||= import(lib));
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

// path → [figure, eyebrow, heading, line]. A page with no heading gets the figure alone.
const BANDS = {
  "/": ["terrain", "Your pipeline", "Every account, at a glance", "Think of each pillar as a company you sell to. The ones that need you rise first, so you always know where to look next."],
  "/product/prospecting/": ["dish", "Prospecting", "Aim at the market you want", "Tell Otto who you sell to and it scans for buyers that fit, so your list starts with people worth an email."],
  "/product/find-leads/": ["loupe", "Find leads", "Look closer at every lead", "Otto reads each profile before it lands on your list, so you spend your time on the people who fit."],
  "/product/chrome-extension/": ["exploded", "Chrome extension", "Your CRM, layered on the page", "The extension sits on top of the profile you're viewing, so you can save someone without switching tabs."],
  "/product/outreach/": ["relay", "Outreach", "Every step, hop by hop", "A workflow moves each lead from one step to the next, and it stops the moment they reply."],
  "/product/workflows/": ["branches", "Workflows", "Paths that branch and merge", "A workflow splits when a lead does something new and joins back once that path is done."],
  "/product/agentic-crm/": ["hub", "Agentic CRM", "One hub for the whole deal", "Emails, calls and notes all link back to the record, and Otto keeps each link current for you."],
  "/product/omniscience/": ["settle", "Omniscience", "Scattered facts, put in order", "As conversations come in, each fact slides into its place, so the record makes sense at a glance."],
  "/product/ask-otto/": ["query", "Ask Otto", "Ask, and it turns to you", "Type a question in plain words. Otto looks across your CRM and comes back with the answer."],
  "/product/skills/": ["keyboard", "Skills", "Teach it how your team works", "A skill is a set of steps Otto repeats the way you'd do them, so the busywork gets done without you."],
  "/product/knowledge/": ["cabinet", "Knowledge", "Your playbook, close at hand", "Pricing, playbook and tone live in one place, and Otto pulls the right page whenever it writes."],
  "/product/data-model/": ["stack", "Data model", "Records shaped your way", "Add the objects and fields your team needs. Each layer builds on the one below it."],
  "/product/clean-data/": ["format", "Clean data", "Crooked data, snapped square", "Duplicates merge and blanks fill in as data arrives, so nobody has to tidy it by hand."],
  "/product/calls-email-intelligence/": ["phosphor", "Calls & Email Intelligence", "Every conversation leaves a trace", "Calls and emails turn into deal updates, so what was said stays on the record after it ends."],
  "/product/meetings/": ["laptop", "Meetings", "Open the call, and the notes follow", "Notes and next steps land on the deal while you talk, so you can close the lid and move on."],
  "/product/email-sync/": ["patch", "Email sync", "Every thread, plugged in", "Connect Gmail or Outlook once, and each thread lands on the right person and company."],
  "/product/whatsapp/": ["phone", "WhatsApp", "Chats that land on the record", "WhatsApp messages attach to the right contact, so the whole team can see the conversation."],
  "/product/mcp/": ["plug", "MCP", "Plug Omniscient into your AI app", "Connect over MCP, and Claude, ChatGPT or Cursor can work with your CRM data right where you are."],
  "/integrations/": ["router", "Apps", "Connections that reach every tool", "Think of each antenna as an app you already use. Connect it once and it keeps syncing."],
  "/developers/": ["terminal", "Developers", "Built for people who script", "Use API keys and webhooks to move data in and out of Omniscient from your own code."],
  "/security/": ["vault", "Security", "Your data, behind a vault door", "Omniscient sends only what you approve, encrypts your data and never trains AI on it."],
  "/pricing/": ["plot", "Pricing", "Pricing that grows with you", "You pay per seat, with Otto included, so the cost stays easy to predict as your team grows."],
  "/for/founders/": ["turntable", "Founders", "All of sales, in one turn", "Run sales from one place while you build the product, and let Otto pick up the busywork."],
  "/for/sales/": ["elevator", "Sales", "Move every deal up a floor", "Otto logs your calls and emails, so deals climb through your stages while you keep selling."],
  "/for/marketing/": ["sieve", "Marketing", "Sift out the leads that buy", "See which leads turn into revenue, so you can put more into the campaigns that work."],
  "/for/customer-success/": ["lockers", "Customer success", "Every account, ready when you are", "Open any account and its history is waiting, so a renewal never catches you off guard."],
  "/for/agencies/": ["drawer", "Agencies", "A drawer for every client", "Keep each client and pitch in its own place, with everything you need one pull away."],
  "/solutions/outbound/": ["slow", "Outbound", "From list to meeting, at a steady pace", "Leads move from your list through outreach to a booked meeting, one after another."],
  "/solutions/inbound/": ["basket", "Inbound", "Catch every inbound lead", "New leads land in one place and get an answer fast, so nobody waits long for a reply."],
  "/solutions/expansion/": ["rebuild", "Expansion", "Grow from the accounts you have", "Lift one account and see who else connects to it, so you know where to grow next."],
  "/blog/": ["riffle", "The blog", "Pick a card, learn something", "Guides for modern GTM teams. Try the arrow keys or your pointer to flip through the cards."],
  "/privacy/": ["padlock"],
  "/terms/": ["format"],
};

const HINT = "Move your pointer over it";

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

// ---------- 2. the band under the hero ----------
const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

function band() {
  const path = location.pathname.replace(/index\.html$/, "").replace(/([^/])$/, "$1/");
  const is404 = document.title.toLowerCase().includes("not found") || /\/404(\.html)?\/?$/.test(location.pathname);
  const spec = BANDS[path] || (is404 ? ["query"] : null);
  if (!spec) return;
  const [name, eyebrow, heading, line] = spec;
  const solo = !heading;
  const sec = document.createElement("section");
  sec.className = "hlb" + (solo ? " hlb-solo" : "");
  sec.setAttribute("aria-label", heading || "An interactive figure");
  sec.innerHTML = `<div class="hlb-w">${solo ? "" : `<div class="hlb-t">
      <p class="hlb-e">${esc(eyebrow)}</p>
      <h2 class="hlb-h">${esc(heading)}</h2>
      <p class="hlb-p">${esc(line)}</p>
      <p class="hlb-r"><span class="hlb-dot" aria-hidden="true"></span><span class="hlb-hint">${HINT}</span><code class="hlb-v" aria-hidden="true"></code></p>
    </div>`}
    <div class="hlb-fig"><div class="hlb-sky" aria-hidden="true"></div><div class="hlb-m"></div></div>
  </div>`;

  const main = document.querySelector("main") || document.body;
  const hero = main.querySelector(":scope > .hero, :scope > .phero, :scope > .bl-hero, :scope > section");
  if (hero && !solo) hero.after(sec);
  else main.append(sec);

  const out = sec.querySelector(".hlb-v");
  const io = new IntersectionObserver(async ([e]) => {
    if (!e.isIntersecting) return;
    io.disconnect();
    sec.classList.add("is-in");
    const fig = await mount(sec.querySelector(".hlb-m"), name, {
      play: !reduce,
      intensity: 0.6,
      onRead: (t) => { if (out) out.textContent = t; },
    });
    if (fig) sec.classList.add("is-live");
  }, { rootMargin: "0px 0px -15% 0px" });
  io.observe(sec);
}

menus();
band();
