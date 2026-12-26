// The ```graphic block: a titled picture made of real page text, so it stays sharp and reflows on phones.
//
//   kind: table | rows | cards | cols | flow | quote
//   # Title            > Subtitle            steps: One | Two | Three            note: Example data
//
//   table   first line is the header:  Who asks | What Otto does | You
//   rows    Name | [+ Pick] | short reason
//   cards   icon | Title | text | [= footer pill]
//   cols    col: Title | [+ pill]   then lines of  + good item  or  - bad item
//   flow    from: Source | Emails, Calls, Notes      then: icon | Title | text   (two of these)
//   quote   who: Name, role | where and when      say: words with ==the part that matters==      set: Field | old | new
//
// Pills in any cell: [+ green] [- red] [~ yellow] [= gray]. {hubspot.com} is a logo and {otto} is the owl.

const OTTO = '<svg class="bl-gfx__otto" viewBox="0 0 64 64" aria-hidden="true"><path d="M10 26V6A20 20 0 0 1 30 26Z"/><path d="M54 26V6A20 20 0 0 0 34 26Z"/><rect x="8" y="16" width="48" height="44" rx="18"/><g fill="#fff"><circle cx="22.5" cy="33" r="9.5"/><circle cx="41.5" cy="33" r="9.5"/></g><circle cx="22.5" cy="33" r="4.4"/><circle cx="41.5" cy="33" r="4.4"/><g fill="#fff"><circle cx="24.2" cy="31.2" r="1.4"/><circle cx="43.2" cy="31.2" r="1.4"/><path d="M32 43l3.2 3.6L32 50l-3.2-3.4z"/></g></svg>';
const P = {
  mail: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
  call: '<rect x="2" y="6" width="13" height="12" rx="2"/><path d="m15 11 7-4v10l-7-4"/>',
  phone: '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
  doc: '<path d="M14 3H6v18h12V7zM14 3v4h4M9 12h6M9 16h6"/>',
  person: '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
  team: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 5a3.5 3.5 0 0 1 0 6.5M18 14.500a6.500 6.500 0 0 1 3.500 5.500"/>',
  chart: '<path d="M4 20V10M10 20V4M16 20v-7M21 20H3"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  money: '<circle cx="12" cy="12" r="9"/><path d="M15 9c-.5-1-1.600-1.500-3-1.500-1.700 0-3 .8-3 2.200 0 3 6 1.600 6 4.600 0 1.400-1.300 2.200-3 2.200-1.400 0-2.500-.5-3-1.500M12 6v1.500M12 16.500V18"/>',
  gear: '<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/>',
  check: '<path d="m5 12.500 4.500 4.500L19 7.500"/>',
  spark: '<path d="M12 3l1.800 5.200L19 10l-5.200 1.800L12 17l-1.800-5.200L5 10l5.200-1.800zM19 16v4M17 18h4"/>',
  lock: '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
};
const icon = (n) => (n === "otto" ? OTTO : `<svg class="bl-gfx__i" viewBox="0 0 24 24" aria-hidden="true">${P[n] || P.check}</svg>`);
const TONE = { "+": "ok", "-": "no", "~": "wait", "=": "plain" };

export function graphic(body, { inline, esc, logoFor, ctx }) {
  const g = { kind: "", title: "", sub: "", steps: [], note: "", rows: [], cols: [], from: null, who: "", say: "", set: [] };
  const cells = (s) => s.replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
  const rich = (s) => {
    const held = [];
    const hold = (h) => `\u0001${held.push(h) - 1}\u0002`;
    let t = s.replace(/\[([+\-~=])\s+([^\]]+)\]/g, (_, k, w) => hold(`<span class="bl-gfx__pill bl-gfx__pill--${TONE[k]}">${esc(w)}</span>`))
      .replace(/\{(otto|[\w.-]+\.\w+)\}/g, (_, d) => hold(d === "otto" ? OTTO : `<img class="bl-gfx__logo" src="${esc(logoFor("", d))}" alt="" width="18" height="18" loading="lazy">`))
      .replace(/==(.+?)==/g, (_, w) => hold(`<mark>${esc(w)}</mark>`));
    return inline(t, ctx).replace(/\u0001(\d+)\u0002/g, (_, i) => held[i]);
  };
  for (const raw of body) {
    const l = raw.trim();
    if (!l) continue;
    const m = l.match(/^(kind|steps|note|col|from|who|say|set):\s*(.+)$/);
    if (m) {
      const [, k, v] = m;
      if (k === "steps") g.steps = cells(v);
      else if (k === "col") g.cols.push({ head: cells(v), items: [] });
      else if (k === "from") g.from = cells(v);
      else if (k === "set") g.set.push(cells(v));
      else g[k] = v;
    } else if (/^# /.test(l)) g.title = l.slice(2);
    else if (/^> /.test(l)) g.sub = l.slice(2);
    else if (g.cols.length && /^[+\-~] /.test(l)) g.cols[g.cols.length - 1].items.push([l[0], l.slice(2)]);
    else g.rows.push(cells(l));
  }
  const cell = (s) => rich(s || "");
  let h = "";
  if (g.kind === "table") {
    const [head, ...rows] = g.rows;
    h = `<table class="bl-gfx__table"><thead><tr>${head.map((c) => `<th scope="col">${cell(c)}</th>`).join("")}</tr></thead><tbody>${rows.map((r) => `<tr>${r.map((c, i) => `<td data-h="${esc((head[i] || "").replace(/\{[^}]*\}\s*/g, ""))}"><span>${cell(c)}</span></td>`).join("")}</tr>`).join("")}</tbody></table>`;
  } else if (g.kind === "rows") {
    const tone = (r) => ({ "+": "ok", "-": "no", "~": "wait" })[(r[1] || "").match(/\[([+\-~=])/)?.[1]] || "plain";
    h = `<ul class="bl-gfx__rows">${g.rows.map((r) => `<li class="is-${tone(r)}"><b>${cell(r[0])}</b>${cell(r[1])}<span>${cell(r[2])}</span></li>`).join("")}</ul>`;
  } else if (g.kind === "cards") {
    h = `<ul class="bl-gfx__cards">${g.rows.map((r) => `<li><span class="bl-gfx__dot">${/\./.test(r[0]) ? cell(`{${r[0]}}`) : icon(r[0])}</span><b>${cell(r[1])}</b><p>${cell(r[2])}</p>${cell(r[3])}</li>`).join("")}</ul>`;
  } else if (g.kind === "cols") {
    h = `<div class="bl-gfx__cols">${g.cols.map((c) => `<div><p class="bl-gfx__colh"><b>${cell(c.head[0])}</b>${cell(c.head[1])}</p><ul>${c.items.map(([k, t]) => `<li class="is-${TONE[k]}">${cell(t)}</li>`).join("")}</ul></div>`).join("")}</div>`;
  } else if (g.kind === "flow") {
    const [a, b] = g.rows;
    const box = (r) => `<div class="bl-gfx__box"><span class="bl-gfx__dot">${icon(r[0])}</span><b>${cell(r[1])}</b><p>${cell(r[2])}</p></div>`;
    h = `<div class="bl-gfx__flow"><div class="bl-gfx__from"><b>${cell(g.from[0])}</b><ul>${g.from[1].split(",").map((s) => `<li>${cell(s.trim())}</li>`).join("")}</ul></div>${box(a)}${box(b)}</div>`;
  } else if (g.kind === "quote") {
    const [name, where] = cells(g.who);
    h = `<div class="bl-gfx__quote"><blockquote><p class="bl-gfx__who"><b>${cell(name)}</b><span>${cell(where)}</span></p><p>${cell(g.say)}</p></blockquote><div class="bl-gfx__sug"><p class="bl-gfx__who">${OTTO}<b>Otto suggests</b></p><dl>${g.set.map((s) => `<div><dt>${cell(s[0])}</dt><dd>${s[1] && s[1] !== "-" ? `<s>${cell(s[1])}</s> ` : ""}<b>${cell(s[2])}</b></dd></div>`).join("")}</dl><p class="bl-gfx__btns"><span>Accept</span><span>Skip</span></p></div></div>`;
  } else ctx.warn(`graphic block: unknown kind "${g.kind}"`);
  ctx.visuals++;
  const steps = g.steps.length ? `<ol class="bl-gfx__steps">${g.steps.map((s, i) => `<li><i>${i + 1}</i>${cell(s)}</li>`).join("")}</ol>` : "";
  const note = g.note ? `<p class="bl-gfx__note">${cell(g.note)}</p>` : "";
  return `<figure class="bl-fig bl-gfxfig"><div class="bl-band bl-stage"><div class="bl-gfx"><p class="bl-gfx__t">${cell(g.title)}</p>${g.sub ? `<p class="bl-gfx__s">${cell(g.sub)}</p>` : ""}${steps}${h}${note}</div></div></figure>`;
}
