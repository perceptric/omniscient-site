// Puts finished drafts live at their time in docs/blog-queue.csv. .github/workflows/publish-blog.yml runs it all day.
//
//   node tools/blog-publish.mjs           what's due, what's coming up and which drafts are missing (changes nothing)
//   node tools/blog-publish.mjs --due     prints the slug that would go live now, or nothing (changes nothing)
//   node tools/blog-publish.mjs --wait    when nothing is due, waits for a ready post due in the next 62 minutes
//   node tools/blog-publish.mjs --go      publishes that one post: at most one a run, so late posts never bunch up
//
// A finished draft is blog/_src/_<slug>.md with `slug: <slug>` in its frontmatter, its pictures in assets/blog/<slug>/
// and its claim log in docs/blog-claims/<slug>.json. A draft that isn't there, or whose facts were checked more than
// 14 days ago (90 when the log says "prices": false), waits and the next due post goes instead. Times are UTC.
import { readFileSync, writeFileSync, existsSync, renameSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { join } from "node:path";

const root = fileURLToPath(new URL("..", import.meta.url));
const QUEUE = join(root, "docs", "blog-queue.csv");
const MAX_AGE = 14;
const MAX_AGE_NO_PRICES = 90; // claim logs with "prices": false: no price or plan limit anywhere in the post
const now = process.env.BLOG_NOW ? new Date(process.env.BLOG_NOW) : new Date();
const today = now.toISOString().slice(0, 10);

function parse(text) {
  const rows = [[""]];
  let quoted = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    const row = rows[rows.length - 1];
    if (quoted) {
      if (ch !== '"') row[row.length - 1] += ch;
      else if (text[i + 1] === '"') { row[row.length - 1] += '"'; i++; }
      else quoted = false;
    } else if (ch === '"') quoted = true;
    else if (ch === ",") row.push("");
    else if (ch === "\n") rows.push([""]);
    else if (ch !== "\r") row[row.length - 1] += ch;
  }
  if (rows.at(-1).length === 1 && rows.at(-1)[0] === "") rows.pop();
  const head = rows.shift();
  return { head, rows: rows.map((r) => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ""]))) };
}
const cell = (v) => (/[",\n]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v);
const format = ({ head, rows }) => `${[head, ...rows.map((r) => head.map((h) => r[h]))].map((r) => r.map(cell).join(",")).join("\n")}\n`;

const src = (slug) => join(root, "blog", "_src", `${slug}.md`);
const log = (slug) => join(root, "docs", "blog-claims", `${slug}.json`);

// Why a post can't go live yet, or "" when it can.
function waiting(slug) {
  if (!existsSync(src(`_${slug}`))) return "no draft yet";
  if (!existsSync(log(slug))) return "no claim log";
  let checked, prices;
  try { ({ checked, prices } = JSON.parse(readFileSync(log(slug), "utf8"))); } catch { return "claim log can't be read"; }
  const age = (now - new Date(`${checked}T00:00:00Z`)) / 864e5;
  if (!(age <= (prices === false ? MAX_AGE_NO_PRICES : MAX_AGE))) return `facts last checked ${checked}: check them again`;
  return "";
}

function run(cmd, args) {
  const r = spawnSync(cmd, args, { cwd: root, stdio: ["ignore", 2, 2] });
  if (r.status !== 0) throw new Error(`${cmd} ${args.join(" ")} failed`);
}

const queue = parse(readFileSync(QUEUE, "utf8"));
const planned = queue.rows.filter((r) => r.status === "queued" && r.publish_at).sort((a, b) => a.publish_at.localeCompare(b.publish_at));
const due = planned.filter((r) => new Date(r.publish_at) <= now);
const next = due.find((r) => !waiting(r.slug));
const mode = process.argv[2] || "";

if (mode === "--due") {
  if (next) console.log(next.slug);
} else if (mode === "--wait") {
  const soon = next ? null : planned.find((r) => new Date(r.publish_at) > now && new Date(r.publish_at) - now <= 62 * 60e3 && !waiting(r.slug));
  if (soon) {
    console.log(`Waiting for ${soon.slug} at ${soon.publish_at}`);
    if (!process.env.BLOG_NOW) await new Promise((done) => setTimeout(done, new Date(soon.publish_at) - now + 1000));
  } else console.log(next ? `${next.slug} is due` : "Nothing in the next hour");
} else if (mode === "--go") {
  if (!next) { console.log("Nothing to publish."); process.exit(0); }
  const { slug } = next;
  const refresh = existsSync(src(slug));
  run("python3", [".claude/skills/blog-fact-check/scripts/check_claims.py", `blog/_src/_${slug}.md`, `docs/blog-claims/${slug}.json`]);
  const text = readFileSync(src(`_${slug}`), "utf8");
  const end = text.indexOf("\n---", 3);
  if (!text.startsWith("---\n") || end < 0) throw new Error(`_${slug}.md has no frontmatter`);
  let front = text.slice(0, end).replace(/\nupdated:.*/g, "");
  if (!new RegExp(`\\nslug:\\s*"?${slug}"?\\s*(\\n|$)`).test(front)) throw new Error(`_${slug}.md needs "slug: ${slug}"`);
  // A refresh keeps the day it first went live.
  const live = refresh ? readFileSync(src(slug), "utf8") : "";
  const first = live.match(/^published:\s*"?([\d-]{10})/m)?.[1] || live.match(/^updated:\s*"?([\d-]{10})/m)?.[1] || today;
  front = `${front.replace(/\npublished:.*/g, "")}\npublished: ${first}`;
  writeFileSync(src(`_${slug}`), `${front}\nupdated: ${today}${text.slice(end)}`);
  renameSync(src(`_${slug}`), src(slug));
  run(process.execPath, ["tools/blog.mjs", "--all"]);
  if (!existsSync(join(root, "blog", slug, "index.html"))) throw new Error(`blog/${slug}/ wasn't built`);
  next.status = "published";
  next.publish_on = today;
  next.published_url = `https://tryomniscient.com/blog/${slug}/`;
  writeFileSync(QUEUE, format(queue));
  console.log(slug);
} else {
  const line = (r) => `  ${r.publish_at}  ${r.slug} (${r.type})  ${waiting(r.slug) || "ready"}`;
  console.log(`Due now (${due.length}):`);
  due.forEach((r) => console.log(line(r)));
  console.log("Coming up:");
  planned.filter((r) => !due.includes(r)).slice(0, 20).forEach((r) => console.log(line(r)));
}
