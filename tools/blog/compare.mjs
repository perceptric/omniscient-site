// Three blocks for the "Omniscient vs X" pages. In each, {us} is Omniscient and {them} is the other tool, which comes
// from the post's ```tools block.
//
//   ```verdict   Job | us, them or even | why                         One line per job, who is stronger and the reason.
//
//   ```matrix    ## Group                                             A full feature table in groups.
//                Feature | + Omniscient's cell | ~ the other's cell
//                A cell starts with its mark: + on every paid plan, ~ needs a bigger plan or an add-on,
//                - not included, = plain text (a limit, a price).
//
//   ```cost      us: Plan | $69 base, $20 agent | what it covers      A calculator by team size. Without JavaScript it
//                them: Plan | $90 each, $1,500 once | what it covers  shows a team of five.
//                note: one line under it
//                Parts of a price: "$40 base", "$35 each" (a person), "$20 agent" (a person who uses the AI),
//                "1 included" (people in the base), "up to 10" (people), "$1,500 once". "ask each" puts a box there for
//                a price the vendor doesn't publish to us, a person each month; "ask team" is the same for the team.

const ICON = {
  "+": '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="8" fill="currentColor"/><path d="m4.8 8.2 2.2 2.2 4.2-4.6" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  "~": '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7.2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M8 3.2a4.8 4.8 0 0 1 0 9.6z" fill="currentColor"/></svg>',
  "-": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 8h8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
};
const SAYS = { "+": "On every paid plan", "~": "Needs a bigger plan or an add-on", "-": "Not included" };
const KIND = { "+": "yes", "~": "part", "-": "no", "=": "text" };
const split = (l) => l.split("|").map((c) => c.trim());

// The tool a post compares Omniscient with: the other row of its ```tools block.
function pair(ctx) {
  const them = [...(ctx.tools?.values() || [])].find((t) => t.domain !== "tryomniscient.com");
  if (!them) ctx.warn("a verdict, matrix or cost block needs a ```tools block with the other tool");
  return { us: { name: "Omniscient", domain: "tryomniscient.com" }, them: them || { name: "", domain: "" } };
}
const logo = (t, { esc, logoFor }) => `<img src="${esc(logoFor(t.name, t.domain) || "")}" alt="" width="20" height="20" loading="lazy" decoding="async">`;

export function verdict(body, h) {
  const { inline, esc, ctx } = h, p = pair(ctx);
  const rows = body.filter((l) => l.trim()).map((l) => {
    const [job, who, why] = split(l);
    if (!["us", "them", "even"].includes(who) || !why) ctx.warn(`verdict line needs "Job | us, them or even | why": ${l.trim()}`);
    const pick = who === "even" ? '<span class="bl-vd__pick">Even</span>' : `<span class="bl-vd__pick is-${who}">${logo(p[who] || p.us, h)}${esc((p[who] || p.us).name)}</span>`;
    return `<li><b>${inline(job, ctx)}</b>${pick}<span class="bl-vd__why">${inline(why || "", ctx)}</span></li>`;
  });
  return `<ul class="bl-vd" aria-label="Which one is stronger at each job">${rows.join("\n")}</ul>`;
}

export function matrix(body, h) {
  const { inline, esc, ctx } = h, p = pair(ctx);
  const cell = (raw, name) => {
    const [, mark, text] = (raw || "").match(/^([+~=-])\s+(.+)$/) || [];
    if (!mark) { ctx.warn(`matrix cell needs a mark (+ ~ - =) and text: ${raw}`); return `<td data-h="${esc(name)}">${inline(raw || "", ctx)}</td>`; }
    const icon = ICON[mark] ? `<span class="bl-mx__m" title="${SAYS[mark]}">${ICON[mark]}<span class="sr-only">${SAYS[mark]}: </span></span>` : "";
    return `<td class="is-${KIND[mark]}" data-h="${esc(name)}"><div>${icon}<span>${inline(text, ctx)}</span></div></td>`;
  };
  const groups = [];
  for (const l of body.map((x) => x.trim()).filter(Boolean)) {
    if (l.startsWith("## ")) { groups.push({ name: l.slice(3), rows: [] }); continue; }
    const c = split(l);
    if (c.length !== 3 || !groups.length) { ctx.warn(`matrix line needs "Feature | Omniscient | other" under a ## group: ${l}`); continue; }
    // rows where both sides have the same mark can be hidden with the button
    const same = c[1][0] === c[2][0] && c[1][0] !== "=";
    groups[groups.length - 1].rows.push(`<tr${same ? " data-same" : ""}><th scope="row">${inline(c[0], ctx)}</th>${cell(c[1], p.us.name)}${cell(c[2], p.them.name)}</tr>`);
  }
  const head = (t) => `<th scope="col"><span>${logo(t, h)}${esc(t.name)}</span></th>`;
  return `<div class="bl-mx"><div class="bl-mx__bar"><p>${["+", "~", "-"].map((m) => `<span class="is-${KIND[m]}"><span class="bl-mx__m">${ICON[m]}</span>${SAYS[m]}</span>`).join("")}</p><button type="button" class="bl-mx__diff" aria-pressed="false" hidden>Hide matching rows</button></div>
<table><thead><tr><th scope="col"><span class="sr-only">Feature</span></th>${head(p.us)}${head(p.them)}</tr></thead>
${groups.map((g) => `<tbody><tr class="bl-mx__g"><th scope="rowgroup" colspan="3">${esc(g.name)}</th></tr>\n${g.rows.join("\n")}</tbody>`).join("\n")}
</table></div>`;
}

const PARTS = [["base", /\$([\d,.]+) base/], ["each", /\$([\d,.]+) each/], ["agent", /\$([\d,.]+) agent/], ["once", /\$([\d,.]+) once/], ["incl", /(\d+) included/], ["max", /up to (\d+)/]];
const money = (n) => "$" + Math.round(n).toLocaleString("en-US");
// The same sum as assets/blog.js.
const monthly = (d, people, agents) => (d.base || 0) + (d.each || 0) * Math.max(0, people - (d.incl || 0)) + (d.agent || 0) * agents;

export function cost(body, h) {
  const { inline, esc, ctx } = h, p = pair(ctx), plans = [];
  let note = "", agents = "People who use the AI agent";
  for (const l of body.map((x) => x.trim()).filter(Boolean)) {
    const [, k, v] = l.match(/^(us|them|note|agents):\s*(.+)$/) || [];
    if (k === "note") note = v;
    else if (k === "agents") agents = v;
    else if (k) {
      const [name, price = "", what = ""] = split(v), d = {};
      for (const [key, re] of PARTS) { const m = price.match(re); if (m) d[key] = Number(m[1].replace(/,/g, "")); }
      const ask = price.match(/ask (each|team)/)?.[1];
      if (!ask && d.base === undefined && d.each === undefined && d.agent === undefined) ctx.warn(`cost line has no price it can read: ${l}`);
      plans.push({ who: k, name, what, d, ask });
    } else ctx.warn(`cost line needs "us:", "them:", "agents:" or "note:": ${l}`);
  }
  const fits = (x) => !x.ask && !(x.d.max && x.d.max < 5), top = Math.max(...plans.filter(fits).map((x) => monthly(x.d, 5, 5)), 1);
  const rows = plans.map((x) => {
    const t = p[x.who], m = monthly(x.d, 5, 5), ok = fits(x);
    const data = Object.entries(x.d).map(([k, v]) => ` data-${k}="${v}"`).join("") + (x.ask ? ` data-ask="${x.ask}"` : "");
    const box = x.ask ? `<label class="bl-cost__ask">${x.ask === "each" ? "Price a person each month" : "Price for the team each month"}<span>$<input type="number" min="0" step="1" inputmode="decimal" placeholder="0"></span></label>` : "";
    return `<li class="is-${x.who}${ok ? "" : " is-off"}"${data}><div class="bl-cost__n">${logo(t, h)}<b>${esc(t.name)} ${inline(x.name, ctx)}</b><small>${inline(x.what, ctx)}</small>${box}</div><p class="bl-cost__p"><b>${ok ? money(m) : x.ask ? "Add a price" : `Up to ${x.d.max} ${x.d.max === 1 ? "person" : "people"}`}</b><small>${ok ? `a month, ${money(m * 12 + (x.d.once || 0))} in year one` : ""}</small></p><i class="bl-cost__b"><i style="width:${ok ? Math.max(1, (m / top) * 100).toFixed(1) : 0}%"></i></i></li>`;
  });
  const range = (id, label, min, max) => `<label>${esc(label)}<output>5</output><input type="range" data-${id} min="${min}" max="${max}" value="5"></label>`;
  return `<div class="bl-cost"><div class="bl-cost__in" hidden>${range("people", "People on your team", 1, 30)}${range("agents", agents, 0, 5)}</div>
<p class="bl-cost__for">A team of <b>5</b></p>
<ul>${rows.join("\n")}</ul>${note ? `<p class="bl-cost__note">${inline(note, ctx)}</p>` : ""}</div>`;
}
