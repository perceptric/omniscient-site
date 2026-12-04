// Charts: draws a post's charts (assets/blog/<slug>/*.svg) from a spec in tools/charts/<slug>.json.
// One look for every chart: a light gray canvas with a faint dot grid, one white card with slight padding on top and
// the sides and none below, a small gray label over a 24px title, 14-17px body type, icons on small chips, logos on
// tiles, gray hairlines, and black as the one accent (Omniscient, or the step that matters).
//
//   node tools/charts.mjs <slug> [<slug> ...]     draw every chart in those specs
//   node tools/charts.mjs --all                   draw every spec in tools/charts
//
// A spec is a list of charts. Every chart has: file, type, label, title, desc (the screen reader text), and the
// fields of its type:
//   steps    items [{icon, name, text, out ("Dropped": a check that can end the path)}], cols (1 to 3, default 2), hero (index, default last), prefix ("Step")
//   flow     items [{icon, name, text}], hero: a row of 3 to 5 steps joined left to right
//   plans    rows [{name, logo, price, unit, note, tag}], head [3 column names], hero (index), foot
//   adds     rows [{name, logo, sub, items: [..]}], hero (index, default last), foot
//   bars     rows [{label, logo, value, display, hero, group}], foot, max
//   compare  cols [{name, logo, sub, items: [string | {name, text}], hero, numbered, mark ("dash" for a column of things left out)}], foot
//   cards    items [{icon, name, text, tag or logos [domains], hero}], cols (2 or 3), foot
//   map      from {name, logo}, to {name, logo}, rows [{from, fromText, to, toText}], left {title, items}
//   matrix   head [{name, logo}], rows [{name, logo, hero, cells: [true | false | string]}], hero (column index), foot
// A logo is a domain (hubspot.com); tryomniscient.com draws the Checker on black.
// The file is marked data-skin="3" so tools/chart-skin.mjs leaves it alone.

import { createRequire } from "node:module";
import { readFileSync, writeFileSync, readdirSync, existsSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("..", import.meta.url));
const LOGOS = JSON.parse(readFileSync(new URL("./cover-logos.json", import.meta.url), "utf8"));

const W = 960, P = 14, X = P + 32, CW = W - 2 * P - 64;
const INK = "#171717", HEAD = "#0f0f0f", MUTED = "#737373", FAINT = "#a3a3a3", LINE = "#ececea", TINT = "#f5f5f4", BLACK = "#0a0a0a";

const ICON = {
  target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
  signal: '<path d="M2 20h.01M7 20v-4M12 20v-8M17 20V8M22 4v16"/>',
  send: '<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
  mic: '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/>',
  kanban: '<rect x="3" y="3" width="5" height="18" rx="1.5"/><rect x="10" y="3" width="5" height="12" rx="1.5"/><rect x="17" y="3" width="5" height="7" rx="1.5"/>',
  chat: '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
  mail: '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
  user: '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
  users: '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M16 3.5a4 4 0 0 1 0 9M22 21a7 7 0 0 0-4-6.3"/>',
  building: '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/>',
  database: '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5M3 12a9 3 0 0 0 18 0"/>',
  sparkles: '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 3v4M21 5h-4M5 17v4M7 19H3"/>',
  bot: '<rect x="3" y="8" width="18" height="12" rx="2"/><path d="M12 8V4M8 4h8M9 13v2M15 13v2"/>',
  check: '<path d="M20 6 9 17l-5-5"/>',
  x: '<path d="M18 6 6 18M6 6l12 12"/>',
  calendar: '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
  phone: '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
  chart: '<path d="M3 3v18h18"/><path d="M8 17v-5M13 17V8M18 17v-9"/>',
  dollar: '<path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
  card: '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
  layers: '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
  plug: '<path d="M12 22v-5M9 8V2M15 8V2M18 8v5a6 6 0 0 1-12 0V8z"/>',
  upload: '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M17 8l-5-5-5 5M12 3v12"/>',
  download: '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/>',
  search: '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
  filter: '<path d="M22 3H2l8 9.5V19l4 2v-8.5z"/>',
  zap: '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
  shield: '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
  clock: '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
  file: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
  list: '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
  star: '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8-6.2-3.2L5.8 21 7 14.2 2 9.3l6.9-1z"/>',
  lock: '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
  globe: '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
  inbox: '<path d="M22 12h-6l-2 3h-4l-2-3H2"/><path d="M5.5 5.1 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.5-6.9A2 2 0 0 0 16.8 4H7.2a2 2 0 0 0-1.7 1.1z"/>',
  link: '<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
  settings: '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
  rocket: '<path d="M4.5 16.5c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2.1-.1-2.9a2.2 2.2 0 0 0-2.9-.1z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.9A12.9 12.9 0 0 1 22 2c0 2.7-.8 7.5-6 11a22.4 22.4 0 0 1-4 2z"/><path d="M9 12H4s.6-3 2-4c1.6-1.1 5 0 5 0M12 15v5s3-.6 4-2c1.1-1.6 0-5 0-5"/>',
  eye: '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  pencil: '<path d="M17 3a2.8 2.8 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5z"/>',
  refresh: '<path d="M21 12a9 9 0 0 1-15 6.7L3 16M3 12a9 9 0 0 1 15-6.7L21 8"/><path d="M21 3v5h-5M3 21v-5h5"/>',
  trending: '<path d="m22 7-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
  briefcase: '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
  tag: '<path d="M12.6 2.6A2 2 0 0 0 11.2 2H4a2 2 0 0 0-2 2v7.2a2 2 0 0 0 .6 1.4l8.7 8.7a2.4 2.4 0 0 0 3.4 0l6.6-6.6a2.4 2.4 0 0 0 0-3.4z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
  gauge: '<path d="m12 14 4-4"/><path d="M3.3 19a10 10 0 1 1 17.4 0"/>',
  gift: '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
  route: '<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
  box: '<path d="M21 8a2 2 0 0 0-1-1.7l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.7l7 4a2 2 0 0 0 2 0l7-4a2 2 0 0 0 1-1.7z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/>',
  pointer: '<path d="m4 4 7 17 2.5-7.5L21 11z"/>',
  key: '<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6M15.5 7.5l3 3L22 7l-3-3"/>',
  wand: '<path d="m15 4 5 5M3 21l12-12M14 3v2M20 9h2M19 5l1-1"/>',
  hand: '<path d="M18 11V6a2 2 0 0 0-4 0v5M14 10V4a2 2 0 0 0-4 0v6M10 10.5V6a2 2 0 0 0-4 0v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.9-6-2.4l-3.6-3.6a2 2 0 0 1 2.8-2.8L7 15"/>',
  merge: '<circle cx="18" cy="18" r="3"/><circle cx="6" cy="6" r="3"/><path d="M6 21V9a9 9 0 0 0 9 9"/>',
  pie: '<path d="M21.2 15.9A10 10 0 1 1 8 2.8"/><path d="M22 12A10 10 0 0 0 12 2v10z"/>',
  activity: '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
  flag: '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1zM4 22v-7"/>',
  cpu: '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/>',
};
const CHECKER = '<rect x="8" y="22" width="6" height="6"/><rect x="8" y="36" width="6" height="6"/><rect x="15" y="15" width="6" height="6"/><rect x="15" y="29" width="6" height="6"/><rect x="15" y="43" width="6" height="6"/><rect x="22" y="8" width="6" height="6"/><rect x="22" y="22" width="6" height="6"/><rect x="22" y="36" width="6" height="6"/><rect x="22" y="50" width="6" height="6"/><rect x="29" y="15" width="6" height="6"/><rect x="29" y="43" width="6" height="6"/><rect x="36" y="8" width="6" height="6"/><rect x="36" y="22" width="6" height="6"/><rect x="36" y="36" width="6" height="6"/><rect x="36" y="50" width="6" height="6"/><rect x="43" y="15" width="6" height="6"/><rect x="43" y="29" width="6" height="6"/><rect x="43" y="43" width="6" height="6"/><rect x="50" y="22" width="6" height="6"/><rect x="50" y="36" width="6" height="6"/><rect x="29" y="29" width="6" height="6"/>';

const NAMES = { "tryomniscient.com": "Omniscient", "hubspot.com": "HubSpot", "attio.com": "Attio", "salesforce.com": "Salesforce", "day.ai": "Day AI", "lightfield.com": "Lightfield", "folk.app": "folk", "pipedrive.com": "Pipedrive", "close.com": "Close", "clarify.ai": "Clarify", "monaco.com": "Monaco", "zoho.com": "Zoho", "twenty.com": "Twenty" };
const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const mime = (p) => ({ svg: "image/svg+xml", png: "image/png", webp: "image/webp", jpg: "image/jpeg" })[p.split(".").pop()];
function logoUri(dom) {
  const lg = LOGOS[dom] || (existsSync(join(root, "assets/blog/logos", `${dom}.png`)) ? { mode: "inset", src: `/assets/blog/logos/${dom}.png` } : null);
  if (!lg) return null;
  const f = join(root, lg.src);
  return existsSync(f) ? { mode: lg.mode, uri: `data:${mime(lg.src)};base64,${readFileSync(f).toString("base64")}` } : null;
}

// Text widths come from Inter itself, measured once in Chromium, so lines wrap where they will on the page.
let WID = null;
async function loadWidths() {
  const { chromium } = createRequire(import.meta.url)("playwright");
  const browser = await chromium.launch();
  const page = await browser.newPage();
  WID = await page.evaluate(() => {
    const c = document.createElement("canvas").getContext("2d");
    const out = {};
    const chars = [];
    for (let i = 32; i < 127; i++) chars.push(String.fromCharCode(i));
    chars.push("’", "‘", "“", "”", "—", "–", "€", "£", "×", "→", "é", "ü", "…", "≥", "≤", "✓");
    for (const w of [400, 500, 600]) {
      c.font = `${w} 100px Inter`;
      out[w] = {};
      for (const ch of chars) out[w][ch] = c.measureText(ch).width / 100;
    }
    return out;
  });
  await browser.close();
}
const tw = (s, size, weight = 400) => [...String(s)].reduce((a, ch) => a + (WID[weight][ch] ?? 0.6), 0) * size * 1.02;
function wrap(s, size, max, weight = 400) {
  const out = [];
  let line = "";
  for (const word of String(s).split(/\s+/).filter(Boolean)) {
    const t = line ? `${line} ${word}` : word;
    if (line && tw(t, size, weight) > max) { out.push(line); line = word; } else line = t;
  }
  if (line) out.push(line);
  return out.length ? out : [""];
}
function text(x, y, s, size, { weight = 400, fill = INK, anchor, ls } = {}) {
  return `<text x="${r(x)}" y="${r(y)}" font-size="${size}"${weight !== 400 ? ` font-weight="${weight}"` : ""}${ls ? ` letter-spacing="${ls}"` : ""}${anchor ? ` text-anchor="${anchor}"` : ""} fill="${fill}">${esc(s)}</text>`;
}
// Wrapped lines; returns [svg, height used].
function para(x, y, s, size, max, opt = {}) {
  const lh = opt.lh ?? Math.round(size * 1.45);
  const lines = wrap(s, size, max, opt.weight);
  return [lines.map((l, i) => text(x, y + i * lh, l, size, opt)).join(""), lines.length * lh];
}
const r = (n) => Math.round(n * 10) / 10;

let clipN = 0;
function logo(dom, x, y, s) {
  const rad = r(s * 0.28);
  if (dom === "tryomniscient.com") {
    const k = (s * 0.66) / 64;
    return `<rect x="${r(x)}" y="${r(y)}" width="${s}" height="${s}" rx="${rad}" fill="${BLACK}"/><g fill="#fff" transform="translate(${r(x + s * 0.17)} ${r(y + s * 0.17)}) scale(${r(k * 1000) / 1000})">${CHECKER}</g>`;
  }
  const lg = logoUri(dom);
  if (!lg) return "";
  const id = `lc${clipN++}`;
  const p = lg.mode === "fill" ? 0 : s * 0.18;
  return `<clipPath id="${id}"><rect x="${r(x)}" y="${r(y)}" width="${s}" height="${s}" rx="${rad}"/></clipPath><rect x="${r(x)}" y="${r(y)}" width="${s}" height="${s}" rx="${rad}" fill="#fff" stroke="#000" stroke-opacity=".08" filter="url(#chip)"/><image href="${lg.uri}" x="${r(x + p)}" y="${r(y + p)}" width="${r(s - 2 * p)}" height="${r(s - 2 * p)}" preserveAspectRatio="${lg.mode === "fill" ? "xMidYMid slice" : "xMidYMid meet"}" clip-path="url(#${id})"/>`;
}
function chip(icon, x, y, s = 44, hero = false) {
  const k = (s * 0.5) / 24;
  return `<rect x="${r(x)}" y="${r(y)}" width="${s}" height="${s}" rx="${r(s * 0.27)}" fill="${hero ? BLACK : "#fff"}" stroke="#000" stroke-opacity="${hero ? 0 : 0.08}" filter="url(#chip)"/><g transform="translate(${r(x + s * 0.25)} ${r(y + s * 0.25)}) scale(${r(k * 1000) / 1000})" fill="none" stroke="${hero ? "#fff" : INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${ICON[icon] || ICON.sparkles}</g>`;
}
const tick = (x, y, on, hero) =>
  on
    ? `<circle cx="${r(x)}" cy="${r(y)}" r="9" fill="${hero ? BLACK : TINT}"/><path d="M${r(x - 4)} ${r(y)}l2.8 2.8 5.2-5.4" fill="none" stroke="${hero ? "#fff" : INK}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>`
    : `<path d="M${r(x - 4)} ${r(y)}h8" stroke="#d4d4d2" stroke-width="1.8" stroke-linecap="round"/>`;
// A check that can end the path: "Yes" and where it goes, on a gray pill with an arrow.
const outW = (s) => tw("Yes", 12, 500) + tw(s, 12) + 44;
const outPill = (x, y, s) =>
  `<rect x="${r(x)}" y="${r(y)}" width="${r(outW(s))}" height="22" rx="11" fill="${TINT}"/>` +
  text(x + 10, y + 15, "Yes", 12, { weight: 500 }) +
  `<path d="M${r(x + 16 + tw("Yes", 12, 500))} ${r(y + 11)}h9m-3 -3 3 3 -3 3" fill="none" stroke="${MUTED}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>` +
  text(x + 34 + tw("Yes", 12, 500), y + 15, s, 12, { fill: MUTED });
const hair = (x1, y, x2) => `<path d="M${r(x1)} ${r(y)}H${r(x2)}" stroke="${LINE}"/>`;
const pill = (x, y, s, dark) => {
  const w = tw(s, 12, 500) + 16;
  return [`<rect x="${r(x)}" y="${r(y)}" width="${r(w)}" height="20" rx="10" fill="${dark ? BLACK : TINT}"/>` + text(x + 8, y + 14, s, 12, { weight: 500, fill: dark ? "#fff" : INK }), w];
};
// Name with an optional logo before it; returns [svg, width].
function named(x, y, name, dom, size = 17, weight = 500, fill = INK) {
  const s = Math.round(size * 1.4);
  const lg = dom ? logo(dom, x, y - size * 0.36 - s / 2, s) : "";
  const dx = lg ? s + 10 : 0;
  return [lg + text(x + dx, y, name, size, { weight, fill }), dx + tw(name, size, weight)];
}

// Each type draws its body from y0 down and returns [svg, bottom y].
const TYPES = {
  steps(c, y0) {
    const cols = c.cols ?? 2, n = c.items.length, rows = Math.ceil(n / cols), hero = c.hero ?? n - 1;
    const gap = 32, colw = (CW - gap * (cols - 1)) / cols, tx = 60, tmax = colw - tx;
    let s = "", y = y0;
    const rowH = [];
    for (let row = 0; row < rows; row++) {
      let h = 64;
      for (let col = 0; col < cols; col++) {
        const it = c.items[col * rows + row];
        if (!it) continue;
        const tm = it.out ? tmax - outW(it.out) - 12 : tmax;
        const nl = wrap(it.name, 17, tm, 500).length, dl = it.text ? wrap(it.text, 14, tm).length : 0;
        h = Math.max(h, 26 + nl * 22 + dl * 20 + 6);
      }
      rowH.push(h + 18);
    }
    for (let i = 0; i < n; i++) {
      const it = c.items[i], col = Math.floor(i / rows), row = i % rows;
      const x = X + col * (colw + gap);
      const yy = y + rowH.slice(0, row).reduce((a, b) => a + b, 0);
      if (row < rows - 1 && c.items[i + 1] && Math.floor((i + 1) / rows) === col)
        s += `<path d="M${r(x + 22)} ${r(yy + 52)}V${r(yy + rowH[row] - 2)}" stroke="#d9d9d6" stroke-width="2" stroke-dasharray="2 5" stroke-linecap="round"/>`;
      s += chip(it.icon, x, yy + 2, 44, i === hero);
      s += text(x + tx, yy + 15, `${c.prefix ?? "Step"} ${i + 1}`, 12, { fill: FAINT });
      const tm = it.out ? tmax - outW(it.out) - 12 : tmax;
      if (it.out) s += outPill(x + colw - outW(it.out), yy + 22, it.out);
      const [nm, nh] = para(x + tx, yy + 36, it.name, 17, tm, { weight: 500, lh: 22 });
      s += nm;
      if (it.text) s += para(x + tx, yy + 36 + nh, it.text, 14, tm, { fill: MUTED, lh: 20 })[0];
    }
    return [s, y + rowH.reduce((a, b) => a + b, 0) + 6];
  },
  flow(c, y0) {
    const n = c.items.length, hero = c.hero ?? n - 1, gap = 24, colw = (CW - gap * (n - 1)) / n;
    let s = "", h = 0;
    s += `<path d="M${r(X + 52)} ${r(y0 + 24)}H${r(X + (n - 1) * (colw + gap) - 8)}" stroke="#d9d9d6" stroke-width="2" stroke-dasharray="2 5" stroke-linecap="round"/>`;
    c.items.forEach((it, i) => {
      const x = X + i * (colw + gap);
      s += `<rect x="${r(x - 4)}" y="${r(y0 - 2)}" width="56" height="56" fill="#fff"/>`;
      s += chip(it.icon, x, y0 + 2, 44, i === hero);
      s += text(x, y0 + 74, `${c.prefix ?? "Step"} ${i + 1}`, 12, { fill: FAINT });
      const [nm, nh] = para(x, y0 + 96, it.name, 17, colw - 8, { weight: 500, lh: 22 });
      const [d, dh] = it.text ? para(x, y0 + 96 + nh, it.text, 14, colw - 8, { fill: MUTED, lh: 20 }) : ["", 0];
      s += nm + d;
      h = Math.max(h, 96 + nh + dh);
    });
    return [s, y0 + h + 14];
  },
  plans(c, y0) {
    const head = c.head ?? ["Plan", "Price", "What you get"];
    const c1 = X, c2 = X + 260, c3 = X + 440, nmax = 250, w3 = CW - 440;
    let s = text(c1, y0 + 4, head[0], 12, { fill: FAINT }) + text(c2, y0 + 4, head[1], 12, { fill: FAINT }) + (head[2] ? text(c3, y0 + 4, head[2], 12, { fill: FAINT }) : "");
    let y = y0 + 20;
    s += hair(X, y, X + CW);
    c.rows.forEach((row, i) => {
      const lines = row.note ? wrap(row.note, 14, w3) : [];
      const tagH = row.tag ? 26 : 0;
      const h = Math.max(64, 30 + tagH + Math.max(lines.length * 20, 24) + 10);
      const hero = i === c.hero;
      const [nm, nw] = named(c1, y + 38, row.name, row.logo, 17, 500);
      s += nm;
      if (row.tag) s += pill(c1 + (row.logo ? 34 : 0), y + 50, row.tag, hero)[0];
      void nw;
      s += text(c2, y + 40, row.price, 24, { weight: 500, ls: -0.5, fill: HEAD });
      if (row.unit) s += text(c2 + tw(row.price, 24, 500) + 6, y + 40, row.unit, 13, { fill: MUTED });
      lines.forEach((l, k) => (s += text(c3, y + 34 + k * 20, l, 14, { fill: MUTED })));
      y += h;
      if (i < c.rows.length - 1) s += hair(X, y, X + CW);
    });
    void nmax;
    return [s, y + 6];
  },
  adds(c, y0) {
    const hero = c.hero ?? c.rows.length - 1, c2 = X + 220, w2 = CW - 220;
    let s = "", y = y0;
    c.rows.forEach((row, i) => {
      // Feature chips wrap across the right column.
      let cx = c2, cy = y, chips = "";
      const label = i === 0 ? "Includes" : `Adds over ${c.rows[i - 1].name}`;
      chips += text(c2, cy + 14, label, 12, { fill: FAINT });
      cy += 26;
      for (const it of row.items) {
        const w = tw(it, 14) + 36;
        if (cx > c2 && cx + w > c2 + w2) { cx = c2; cy += 38; }
        chips += `<rect x="${r(cx)}" y="${r(cy)}" width="${r(w)}" height="30" rx="15" fill="${i === hero ? BLACK : TINT}"/>`;
        chips += `<path d="M${r(cx + 12)} ${r(cy + 15)}l2.6 2.6 4.8-5" fill="none" stroke="${i === hero ? "#fff" : INK}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>`;
        chips += text(cx + 28, cy + 20, it, 14, { fill: i === hero ? "#fff" : INK });
        cx += w + 8;
      }
      const h = Math.max(cy + 30 - y, row.sub ? 58 : 40) + 22;
      s += named(X, y + 22, row.name, row.logo, 17, 500)[0];
      if (row.sub) s += text(X + (row.logo ? 34 : 0), y + 44, row.sub, 14, { fill: MUTED });
      s += chips;
      y += h;
      if (i < c.rows.length - 1) { s += hair(X, y - 10, X + CW); y += 12; }
    });
    return [s, y - 4];
  },
  bars(c, y0) {
    const lw = 280, bx = X + lw, bw = CW - lw - 90;
    const max = c.max ?? Math.max(...c.rows.map((d) => d.value ?? 0));
    let s = "", y = y0, last = c.rows[0]?.group;
    c.rows.forEach((d, i) => {
      if (d.group !== last) { s += hair(X, y + 2, X + CW); y += 16; last = d.group; }
      const hero = d.hero ?? d.logo === "tryomniscient.com";
      const lines = wrap(d.label, 15, lw - (d.logo ? 44 : 10), 500);
      const h = Math.max(44, lines.length * 20 + 24);
      const mid = y + h / 2;
      const lg = d.logo ? logo(d.logo, X, mid - 12, 24) : "";
      s += lg;
      lines.forEach((l, k) => (s += text(X + (lg ? 34 : 0), mid + 5 - ((lines.length - 1) * 20) / 2 + k * 20, l, 15, { weight: 500 })));
      s += `<rect x="${bx}" y="${r(mid - 12)}" width="${bw}" height="24" rx="6" fill="${TINT}"/>`;
      const v = d.value == null ? 0 : Math.max(6, (d.value / max) * bw);
      if (v) s += `<rect x="${bx}" y="${r(mid - 12)}" width="${r(v)}" height="24" rx="6" fill="${hero ? BLACK : "#d4d4d2"}"/>`;
      s += text(bx + bw + 16, mid + 6, d.display ?? d.value, 16, { weight: 500, fill: HEAD });
      y += h;
      void i;
    });
    return [s, y + 8];
  },
  compare(c, y0) {
    const n = c.cols.length, gap = 20, colw = (CW - gap * (n - 1)) / n;
    let s = "", bottom = 0;
    const tops = [];
    c.cols.forEach((col, i) => {
      const x = X + i * (colw + gap), hero = col.hero;
      let y = y0 + 20;
      let inner = named(x + 20, y + 18, col.name, col.logo, 17, 600)[0];
      y += 30;
      if (col.sub) { const [p, ph] = para(x + 20, y + 10, col.sub, 14, colw - 40, { fill: MUTED, lh: 20 }); inner += p; y += ph; }
      y += 14;
      inner += hair(x + 20, y, x + colw - 20);
      y += 8;
      for (const it of col.items) {
        const nm = typeof it === "string" ? it : it.name, tx = typeof it === "string" ? "" : it.text;
        y += 14;
        if (col.numbered) inner += `<circle cx="${r(x + 29)}" cy="${r(y + 7)}" r="9" fill="${hero ? BLACK : TINT}"/>` + text(x + 29, y + 11, col.items.indexOf(it) + 1, 11, { weight: 600, anchor: "middle", fill: hero ? "#fff" : INK });
        else inner += tick(x + 29, y + 7, col.mark !== "dash", hero);
        const [a, ah] = para(x + 48, y + 12, nm, 15, colw - 68, { weight: tx ? 500 : 400, lh: 21 });
        inner += a;
        y += ah;
        if (tx) { const [b, bh] = para(x + 48, y + 10, tx, 14, colw - 68, { fill: MUTED, lh: 20 }); inner += b; y += bh + 2; }
      }
      tops.push(inner);
      bottom = Math.max(bottom, y + 22);
    });
    c.cols.forEach((col, i) => {
      const x = X + i * (colw + gap);
      s += `<rect x="${r(x)}" y="${y0}" width="${r(colw)}" height="${r(bottom - y0)}" rx="12" fill="#fff" stroke="${col.hero ? BLACK : "#000"}" stroke-opacity="${col.hero ? 1 : 0.08}" stroke-width="${col.hero ? 1.5 : 1}" filter="url(#chip)"/>` + tops[i];
    });
    return [s, bottom + 8];
  },
  cards(c, y0) {
    const cols = c.cols ?? 3, gap = 16, colw = (CW - gap * (cols - 1)) / cols, rows = Math.ceil(c.items.length / cols);
    let s = "", y = y0;
    for (let row = 0; row < rows; row++) {
      const its = c.items.slice(row * cols, row * cols + cols);
      const hs = its.map((it) => 20 + 44 + 18 + wrap(it.name, 17, colw - 40, 500).length * 22 + (it.text ? wrap(it.text, 14, colw - 40).length * 20 : 0) + (it.tag || it.logos ? 38 : 0) + 18);
      const h = Math.max(...hs);
      its.forEach((it, k) => {
        const x = X + k * (colw + gap);
        s += `<rect x="${r(x)}" y="${r(y)}" width="${r(colw)}" height="${h}" rx="12" fill="#fff" stroke="${it.hero ? BLACK : "#000"}" stroke-opacity="${it.hero ? 1 : 0.08}" stroke-width="${it.hero ? 1.5 : 1}" filter="url(#chip)"/>`;
        s += chip(it.icon, x + 20, y + 20, 40, it.hero);
        const [nm, nh] = para(x + 20, y + 20 + 44 + 24, it.name, 17, colw - 40, { weight: 500, lh: 22 });
        s += nm;
        let yy = y + 20 + 44 + 24 + nh;
        if (it.text) { const [d, dh] = para(x + 20, yy, it.text, 14, colw - 40, { fill: MUTED, lh: 20 }); s += d; yy += dh; }
        if (it.logos) {
          let lx = x + 20;
          for (const d of it.logos) {
            const [g, gw] = named(lx, y + h - 22, NAMES[d] ?? d, d, 14, 500);
            s += g;
            lx += gw + 16;
          }
        } else if (it.tag) s += pill(x + 20, y + h - 38, it.tag, it.hero)[0];
      });
      y += h + gap;
    }
    return [s, y - gap + 8];
  },
  map(c, y0) {
    const aw = 56, colw = (CW - aw) / 2, rx = X + colw + aw;
    let s = named(X, y0 + 16, c.from.name, c.from.logo, 15, 600)[0] + named(rx + 16, y0 + 16, c.to.name, c.to.logo, 15, 600)[0];
    let y = y0 + 40;
    for (const row of c.rows) {
      const ah = 22 + (row.fromText ? wrap(row.fromText, 14, colw - 32).length * 20 : 0);
      const bh = 22 + (row.toText ? wrap(row.toText, 14, colw - 32).length * 20 : 0);
      const h = Math.max(ah, bh) + 24;
      s += `<rect x="${X}" y="${r(y)}" width="${r(colw)}" height="${r(h)}" rx="10" fill="#fff" stroke="#000" stroke-opacity=".08" filter="url(#chip)"/>`;
      s += `<rect x="${r(rx)}" y="${r(y)}" width="${r(colw)}" height="${r(h)}" rx="10" fill="${TINT}"/>`;
      s += text(X + 16, y + 28, row.from, 15, { weight: 500 });
      if (row.fromText) s += para(X + 16, y + 48, row.fromText, 14, colw - 32, { fill: MUTED, lh: 20 })[0];
      s += text(rx + 16, y + 28, row.to, 15, { weight: 500, fill: HEAD });
      if (row.toText) s += para(rx + 16, y + 48, row.toText, 14, colw - 32, { fill: MUTED, lh: 20 })[0];
      const my = y + h / 2, ax = X + colw + 12;
      s += `<path d="M${r(ax)} ${r(my)}h${aw - 24}m-5 -5 5 5 -5 5" fill="none" stroke="${INK}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>`;
      y += h + 10;
    }
    if (c.left) {
      y += 14;
      s += text(X, y + 4, c.left.title, 12, { fill: FAINT });
      y += 14;
      for (const it of c.left.items) {
        y += 12;
        s += tick(X + 9, y + 7, false);
        const [p, ph] = para(X + 28, y + 12, it, 14, CW - 28, { fill: MUTED, lh: 20 });
        s += p;
        y += ph;
      }
    }
    return [s, y + 10];
  },
  matrix(c, y0) {
    const n = c.head.length, lw = c.labelWidth ?? 300, cw = (CW - lw) / n;
    let s = "", y = y0;
    // Header: logos and names, centered over their columns.
    let hh = 0;
    c.head.forEach((h, i) => {
      const cx = X + lw + cw * i + cw / 2;
      const lines = wrap(h.name, 14, cw - 12, 500);
      if (h.logo) s += logo(h.logo, cx - 13, y, 26);
      lines.forEach((l, k) => (s += text(cx, y + (h.logo ? 46 : 14) + k * 18, l, 14, { weight: 500, anchor: "middle", fill: i === c.hero ? HEAD : INK })));
      hh = Math.max(hh, (h.logo ? 46 : 14) + (lines.length - 1) * 18);
    });
    y += hh + 16;
    if (c.hero != null) s = `<rect x="${r(X + lw + cw * c.hero + 4)}" y="${y0 - 8}" width="${r(cw - 8)}" height="__H__" rx="10" fill="${TINT}"/>` + s;
    s += hair(X, y, X + CW);
    c.rows.forEach((row, ri) => {
      const lines = wrap(row.name, 15, lw - 20 - (row.logo ? 34 : 0), row.hero ? 500 : 400);
      const cellLines = row.cells.map((v) => (typeof v === "string" ? wrap(v, 14, cw - 16) : []));
      const h = Math.max(46, lines.length * 20 + 26, ...cellLines.map((l) => l.length * 19 + 26));
      const mid = y + h / 2;
      if (row.hero) s += `<rect x="${X - 12}" y="${r(y + 4)}" width="${CW + 24}" height="${r(h - 8)}" rx="10" fill="${TINT}"/>`;
      if (row.logo) s += logo(row.logo, X, mid - 12, 24);
      lines.forEach((l, k) => (s += text(X + (row.logo ? 34 : 0), mid + 5 - ((lines.length - 1) * 20) / 2 + k * 20, l, 15, { weight: row.hero ? 500 : 400 })));
      row.cells.forEach((v, i) => {
        const cx = X + lw + cw * i + cw / 2;
        const strong = i === c.hero || row.hero;
        if (typeof v === "string") cellLines[i].forEach((l, k) => (s += text(cx, mid + 5 - ((cellLines[i].length - 1) * 19) / 2 + k * 19, l, 14, { anchor: "middle", fill: strong ? HEAD : MUTED, weight: strong ? 500 : 400 })));
        else s += tick(cx, mid, v, i === c.hero);
      });
      y += h;
      if (ri < c.rows.length - 1) s += hair(X, y, X + CW);
    });
    s = s.replace("__H__", r(y - y0 + 16));
    return [s, y + 14];
  },
};

function draw(c) {
  clipN = 0;
  const top = P + 40;
  let body = text(X, top, c.label, 14, { fill: MUTED });
  const [tl, th] = para(X, top + 31, c.title, 24, CW, { weight: 500, ls: -0.5, fill: HEAD, lh: 31 });
  body += tl;
  const y0 = top + th + 34;
  const fn = TYPES[c.type];
  if (!fn) throw new Error(`unknown chart type ${c.type} in ${c.file}`);
  let [b, y] = fn(c, y0);
  body += b;
  if (c.foot) {
    y += 4;
    body += hair(X, y, X + CW);
    const [f, fh] = para(X, y + 26, c.foot, 13, CW, { fill: MUTED, lh: 19 });
    body += f;
    y += fh + 14;
  }
  const H = Math.ceil(y + 24);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-labelledby="t d" font-family="Inter, system-ui, sans-serif" data-skin="3">
<title id="t">${esc(c.svgTitle ?? c.title)}</title>
<desc id="d">${esc(c.desc)}</desc>
<defs><pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#000" fill-opacity=".09"/></pattern><filter id="sh" x="-5%" y="-10%" width="110%" height="130%" color-interpolation-filters="sRGB"><feDropShadow dx="0" dy="1" stdDeviation="1" flood-opacity=".06"/><feDropShadow dx="0" dy="10" stdDeviation="14" flood-opacity=".07"/></filter><filter id="chip" x="-20%" y="-20%" width="140%" height="160%" color-interpolation-filters="sRGB"><feDropShadow dx="0" dy="1" stdDeviation=".8" flood-opacity=".08"/></filter></defs>
<rect width="${W}" height="${H}" rx="18" fill="#f5f5f4"/><rect width="${W}" height="${H}" rx="18" fill="url(#dots)"/>
<path d="M${P} ${P + 12}a12 12 0 0 1 12 -12h${W - 2 * P - 24}a12 12 0 0 1 12 12v${H - P - 12}h-${W - 2 * P}z" fill="#fff" filter="url(#sh)"/>
${body}
</svg>
`;
  return svg;
}

const args = process.argv.slice(2);
const dir = join(root, "tools/charts");
const slugs = args[0] === "--all" ? readdirSync(dir).filter((f) => f.endsWith(".json")).map((f) => f.slice(0, -5)) : args;
if (!slugs.length) { console.error("usage: node tools/charts.mjs <slug> | --all"); process.exit(1); }
await loadWidths();
for (const slug of slugs) {
  const spec = JSON.parse(readFileSync(join(dir, `${slug}.json`), "utf8"));
  for (const c of spec) {
    const out = join(root, "assets/blog", slug, c.file);
    writeFileSync(out, draw(c));
    console.log(`drew ${slug}/${c.file}`);
  }
}
