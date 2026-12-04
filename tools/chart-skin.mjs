// Chart skin: puts an in-post chart (assets/blog/<slug>/*.svg) in the brand's cover style.
// - The chart becomes a white card on a light gray canvas with a faint dot grid, with slight padding on top and the
//   sides and none below.
// - White boxes become raised cards: a soft ring shadow and no gray border.
// - A tool's name at the start of a label gets that tool's logo on a small tile, where there is room.
// It runs in Chromium, so it can measure text. It marks the file with data-skin and skips skinned files.
//
//   node tools/chart-skin.mjs <slug> [<slug> ...]     skin every chart in those posts
//   node tools/chart-skin.mjs --all                   skin every chart on the blog

import { createRequire } from "node:module";
import { readFileSync, writeFileSync, readdirSync, existsSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("..", import.meta.url));
const LOGOS = JSON.parse(readFileSync(new URL("./cover-logos.json", import.meta.url), "utf8"));
const NAMES = [
  ["Omniscient", "tryomniscient.com"], ["HubSpot", "hubspot.com"], ["Attio", "attio.com"], ["folk", "folk.app"],
  ["Pipedrive", "pipedrive.com"], ["Salesforce", "salesforce.com"], ["Close", "close.com"], ["Copper", "copper.com"],
  ["Zoho", "zoho.com"], ["monday", "monday.com"], ["Salesflare", "salesflare.com"], ["Twenty", "twenty.com"],
  ["Day AI", "day.ai"], ["Lightfield", "lightfield.com"], ["Clarify", "clarify.ai"], ["Affinity", "affinity.co"],
  ["Streak", "streak.com"], ["Folk", "folk.app"],
];

const mime = (p) => ({ svg: "image/svg+xml", png: "image/png", webp: "image/webp", jpg: "image/jpeg" })[p.split(".").pop()];
const dataUri = (p) => { const f = join(root, p); return existsSync(f) ? `data:${mime(p)};base64,${readFileSync(f).toString("base64")}` : null; };
const logoFor = {};
for (const [, dom] of NAMES) {
  if (dom === "tryomniscient.com") continue;
  const lg = LOGOS[dom] || (existsSync(join(root, "assets/blog/logos", `${dom}.png`)) ? { mode: "inset", src: `/assets/blog/logos/${dom}.png` } : null);
  if (lg) { const uri = dataUri(lg.src); if (uri) logoFor[dom] = { mode: lg.mode, uri }; }
}

const args = process.argv.slice(2);
const slugs = args[0] === "--all" ? readdirSync(join(root, "assets/blog"), { withFileTypes: true }).filter((d) => d.isDirectory() && !["logos", "marks", "tools", "_sample"].includes(d.name)).map((d) => d.name) : args;
const files = slugs.flatMap((s) => { const dir = join(root, "assets/blog", s); return existsSync(dir) ? readdirSync(dir).filter((f) => f.endsWith(".svg") && f !== "cover.svg").map((f) => join(dir, f)) : []; });

const { chromium } = createRequire(import.meta.url)("playwright");
const browser = await chromium.launch();
const page = await browser.newPage();
let done = 0;
for (const file of files) {
  const src = readFileSync(file, "utf8");
  if (/data-skin="[23]"/.test(src)) continue;
  await page.setContent(`<html><body style="margin:0">${src}</body></html>`, { waitUntil: "load" });
  if (src.includes('data-skin="1"')) {
    // An older skin: drop its Checker field, unwrap the chart and re-stage it.
    const out = await page.evaluate(() => {
      const NS = "http://www.w3.org/2000/svg";
      const svg = document.querySelector("svg");
      const defs = svg.querySelector("defs");
      const kids = [...svg.children].filter((n) => n !== defs && n.tagName !== "title" && n.tagName !== "desc");
      const field = kids[0], body = kids[1];
      const [, , VW, VH] = svg.getAttribute("viewBox").split(/\s+/).map(Number);
      const W = VW - 72, H = VH - 72, PAD = 14;
      field.remove();
      body.setAttribute("transform", `translate(${PAD} ${PAD})`);
      const el = (tag, at = {}) => { const e = document.createElementNS(NS, tag); for (const [k, v] of Object.entries(at)) e.setAttribute(k, v); return e; };
      let a = 7; const rnd = () => { a = (a * 1103515245 + 12345) >>> 0; return (a >>> 8) / 16777216; };
      const g = el("g");
      const gr = el("radialGradient", { id: "sk-sky", cx: "50%", cy: "-10%", r: "120%" });
      gr.innerHTML = '<stop offset="0" stop-color="#0b0c14"/><stop offset=".45" stop-color="#05050a"/><stop offset="1" stop-color="#020203"/>';
      defs.appendChild(gr);
      g.appendChild(el("rect", { width: W + 2 * PAD, height: H + PAD, rx: 18, fill: "url(#sk-sky)" }));
      for (let i = 0; i < 40; i++) {
        const x = rnd() * (W + 2 * PAD), y = rnd() * (H + PAD);
        if (x > PAD - 2 && x < W + PAD + 2 && y > PAD - 2) continue;
        g.appendChild(el("circle", { cx: x.toFixed(1), cy: y.toFixed(1), r: (0.5 + rnd() * 0.7).toFixed(2), fill: "#fff", opacity: (0.4 + rnd() * 0.5).toFixed(2) }));
      }
      const r = 12;
      g.appendChild(el("path", { d: `M${PAD} ${PAD + r}a${r} ${r} 0 0 1 ${r} -${r}h${W - 2 * r}a${r} ${r} 0 0 1 ${r} ${r}v${H - r}h-${W}z`, fill: "#fff" }));
      svg.insertBefore(g, body);
      svg.setAttribute("viewBox", `0 0 ${W + 2 * PAD} ${H + PAD}`);
      svg.setAttribute("width", W + 2 * PAD); svg.setAttribute("height", H + PAD);
      svg.setAttribute("data-skin", "2");
      return svg.outerHTML;
    });
    writeFileSync(file, out + "\n");
    done++;
    console.log(`re-staged ${file.replace(root, "")}`);
    continue;
  }
  const out = await page.evaluate(({ NAMES, logoFor, seed }) => {
    const NS = "http://www.w3.org/2000/svg";
    const svg = document.querySelector("svg");
    const vb = (svg.getAttribute("viewBox") || `0 0 ${svg.getAttribute("width")} ${svg.getAttribute("height")}`).split(/\s+/).map(Number);
    const [, , W, H] = vb;
    const P = 36, PAD = 14;
    // A light gray canvas with a faint dot grid, and the white card the chart sits on (brand: never a dark frame).
    const stage = (w, h) => {
      const g = el("g");
      const pat = el("pattern", { id: "sk-dots", width: 16, height: 16, patternUnits: "userSpaceOnUse" });
      pat.innerHTML = '<circle cx="2" cy="2" r="1" fill="#000" fill-opacity=".09"/>';
      defs.appendChild(pat);
      const card = el("filter", { id: "sk-card", x: "-5%", y: "-10%", width: "110%", height: "130%", "color-interpolation-filters": "sRGB" });
      card.innerHTML = '<feDropShadow dx="0" dy="1" stdDeviation="1" flood-opacity=".06"/><feDropShadow dx="0" dy="10" stdDeviation="14" flood-opacity=".07"/>';
      defs.appendChild(card);
      g.appendChild(el("rect", { width: w + 2 * PAD, height: h + PAD, rx: 18, fill: "#f5f5f4" }));
      g.appendChild(el("rect", { width: w + 2 * PAD, height: h + PAD, rx: 18, fill: "url(#sk-dots)" }));
      const r = 12;
      g.appendChild(el("path", { d: `M${PAD} ${PAD + r}a${r} ${r} 0 0 1 ${r} -${r}h${w - 2 * r}a${r} ${r} 0 0 1 ${r} ${r}v${h - r}h-${w}z`, fill: "#fff", filter: "url(#sk-card)" }));
      return g;
    };
    let a = 0; for (const ch of seed) a = (a * 31 + ch.charCodeAt(0)) >>> 0;
    const rnd = () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    const el = (tag, at = {}) => { const e = document.createElementNS(NS, tag); for (const [k, v] of Object.entries(at)) e.setAttribute(k, v); return e; };

    // Drop the old white ground.
    for (const r of [...svg.querySelectorAll(":scope > rect")]) {
      const w = +r.getAttribute("width"), h = +r.getAttribute("height");
      if ((!r.getAttribute("x") || +r.getAttribute("x") === 0) && w >= W - 1 && h >= H - 1) { r.remove(); break; }
    }
    // White boxes become raised cards.
    const defs = svg.querySelector("defs") || svg.insertBefore(el("defs"), svg.firstChild);
    const sh = el("filter", { id: "sk-s", x: "-10%", y: "-20%", width: "120%", height: "150%", "color-interpolation-filters": "sRGB" });
    sh.innerHTML = '<feDropShadow dx="0" dy="1" stdDeviation="0.8" flood-color="#000" flood-opacity=".08"/><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity=".06"/>';
    defs.appendChild(sh);
    for (const r of svg.querySelectorAll("rect")) {
      const f = (r.getAttribute("fill") || "").toLowerCase();
      const s = (r.getAttribute("stroke") || "").toLowerCase();
      if ((f === "#fff" || f === "#ffffff") && s) {
        r.setAttribute("filter", "url(#sk-s)"); r.setAttribute("stroke", "#000"); r.setAttribute("stroke-opacity", "0.06");
        if (!r.getAttribute("rx")) r.setAttribute("rx", "12");
      } else if ((f === "#f5f5f5" || f === "#f4f4f2") && s) { r.setAttribute("stroke", "#000"); r.setAttribute("stroke-opacity", "0.05"); if (!r.getAttribute("rx")) r.setAttribute("rx", "10"); }
    }
    // Lines that divide rows inside a card stay; table headers in light gray keep their fill.

    // Logos before tool names, where they fit.
    const texts = [...svg.querySelectorAll("text")];
    const boxes = [...svg.querySelectorAll("rect, text, path, circle, line")].map((e) => ({ e, b: e.getBBox() }));
    const hit = (r, self) => boxes.some(({ e, b }) => {
      if (e === self || e.closest("defs")) return false;
      const inside = b.x <= r.x && b.y <= r.y && b.x + b.width >= r.x + r.w && b.y + b.height >= r.y + r.h;
      if (inside) return false; // a container
      return b.x < r.x + r.w && b.x + b.width > r.x && b.y < r.y + r.h && b.y + b.height > r.y;
    });
    const CHECKER = '<rect x="8" y="22" width="6" height="6"/><rect x="8" y="36" width="6" height="6"/><rect x="15" y="15" width="6" height="6"/><rect x="15" y="29" width="6" height="6"/><rect x="15" y="43" width="6" height="6"/><rect x="22" y="8" width="6" height="6"/><rect x="22" y="22" width="6" height="6"/><rect x="22" y="36" width="6" height="6"/><rect x="22" y="50" width="6" height="6"/><rect x="29" y="15" width="6" height="6"/><rect x="29" y="43" width="6" height="6"/><rect x="36" y="8" width="6" height="6"/><rect x="36" y="22" width="6" height="6"/><rect x="36" y="36" width="6" height="6"/><rect x="36" y="50" width="6" height="6"/><rect x="43" y="15" width="6" height="6"/><rect x="43" y="29" width="6" height="6"/><rect x="43" y="43" width="6" height="6"/><rect x="50" y="22" width="6" height="6"/><rect x="50" y="36" width="6" height="6"/><rect x="29" y="29" width="6" height="6"/>';
    let logos = 0;
    for (const t of texts) {
      if ((t.getAttribute("text-anchor") || "start") !== "start" || t.querySelector("tspan")) continue;
      const txt = t.textContent.trim();
      const fs = parseFloat(t.getAttribute("font-size") || "16");
      if (fs < 16 || fs > 24) continue;
      const m = NAMES.find(([n]) => txt === n || txt.startsWith(n + " ") || txt.startsWith(n + ","));
      if (!m) continue;
      const dom = m[1];
      if (dom !== "tryomniscient.com" && !logoFor[dom]) continue;
      const b = t.getBBox();
      const s = Math.round(fs * 1.35), gap = 8, shift = s + gap;
      const cy = b.y + b.height / 2;
      const need = { x: b.x, y: cy - s / 2, w: b.width + shift, h: s };
      if (hit(need, t)) continue;
      t.setAttribute("x", String(+t.getAttribute("x") + shift));
      const g = el("g");
      const x = b.x, y = cy - s / 2, r = s * 0.26;
      if (dom === "tryomniscient.com") {
        g.appendChild(el("rect", { x, y, width: s, height: s, rx: r, fill: "#0a0a0a" }));
        const k = (s * 0.66) / 64; const gg = el("g", { fill: "#fff", transform: `translate(${x + s * 0.17} ${y + s * 0.17}) scale(${k})` }); gg.innerHTML = CHECKER; g.appendChild(gg);
      } else {
        const lg = logoFor[dom];
        g.appendChild(el("rect", { x, y, width: s, height: s, rx: r, fill: "#fff", stroke: "#000", "stroke-opacity": "0.08", filter: "url(#sk-s)" }));
        const id = `sk-c${logos}`;
        const cp = el("clipPath", { id }); cp.appendChild(el("rect", { x, y, width: s, height: s, rx: r })); defs.appendChild(cp);
        const p = lg.mode === "fill" ? 0 : s * 0.18;
        g.appendChild(el("image", { href: lg.uri, x: x + p, y: y + p, width: s - 2 * p, height: s - 2 * p, preserveAspectRatio: lg.mode === "fill" ? "xMidYMid slice" : "xMidYMid meet", "clip-path": `url(#${id})` }));
      }
      t.parentNode.insertBefore(g, t);
      boxes.push({ e: g, b: { x: need.x, y: need.y, width: need.w, height: need.h } });
      logos++;
    }

    // The stage: the chart becomes a white card on a starry black stage, as the product shots and screenshots are,
    // with slight padding on top and the sides and none at the bottom.
    const body = el("g", { transform: `translate(${PAD} ${PAD})` });
    for (const n of [...svg.childNodes]) if (n !== defs && !(n.tagName === "title" || n.tagName === "desc")) body.appendChild(n);
    svg.appendChild(stage(W, H));
    svg.appendChild(body);
    svg.setAttribute("viewBox", `0 0 ${W + 2 * PAD} ${H + PAD}`);
    svg.setAttribute("width", W + 2 * PAD); svg.setAttribute("height", H + PAD);
    svg.setAttribute("data-skin", "3");
    return { svg: svg.outerHTML, logos };
  }, { NAMES, logoFor, seed: file });
  writeFileSync(file, out.svg.replace(/^<svg /, '<svg ') + "\n");
  done++;
  console.log(`skinned ${file.replace(root, "")} (${out.logos} logos)`);
}
await browser.close();
console.log(`Done: ${done} charts.`);
