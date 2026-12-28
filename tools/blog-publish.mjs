// The blog's timetable. Finished drafts go live at their time in docs/blog-queue.csv, and the server does that itself.
//
//   node tools/blog-publish.mjs                  what's due, what's coming up and which drafts are missing (changes nothing)
//   node tools/blog-publish.mjs --check          fails when a post due in the next 48 hours can't go live (build-images.yml)
//   node tools/blog-publish.mjs --releases DIR   run by Dockerfile on a copy, after --catch-up: writes one folder per post of the
//                                                next 30 days, DIR/<unix time>-<slug>/, with the files that change when it goes
//                                                live. deploy/serve.sh on the server copies each in at its time
//   node tools/blog-publish.mjs --catch-up       records the posts that have gone live in this repo: renames their drafts,
//                                                builds their pages and marks them published in the queue. Commit the result
//
// A finished draft is blog/_src/_<slug>.md with `slug: <slug>` in its frontmatter, its pictures in assets/blog/<slug>/
// and its claim log in docs/blog-claims/<slug>.json. A draft that isn't there, or whose facts are more than 14 days old
// on its day (90 when the log says "prices": false), stays out. Times are UTC. BLOG_NOW pretends it's another moment.
import { readFileSync, writeFileSync, existsSync, rmSync, mkdirSync, copyFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const root = fileURLToPath(new URL("..", import.meta.url));
const QUEUE = join(root, "docs", "blog-queue.csv");
const MAX_AGE = 14;
const MAX_AGE_NO_PRICES = 90; // claim logs with "prices": false: no price or plan limit anywhere in the post
const AHEAD = 30; // days of posts packed into each site build
const now = process.env.BLOG_NOW ? new Date(process.env.BLOG_NOW) : new Date();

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

// Why a post can't go live at its time, or "" when it can.
function waiting({ slug, publish_at }) {
  if (!existsSync(src(`_${slug}`))) return "no draft yet";
  if (!existsSync(log(slug))) return "no claim log";
  let checked, prices;
  try { ({ checked, prices } = JSON.parse(readFileSync(log(slug), "utf8"))); } catch { return "claim log can't be read"; }
  const age = (new Date(publish_at) - new Date(`${checked}T00:00:00Z`)) / 864e5;
  if (!(age <= (prices === false ? MAX_AGE_NO_PRICES : MAX_AGE))) return `facts last checked ${checked}, too old by then: check them again`;
  return "";
}

// True when it worked. Its output shows only when it didn't.
function run(cmd, args) {
  const r = spawnSync(cmd, args, { cwd: root, encoding: "utf8", maxBuffer: 1 << 26 });
  if (r.status !== 0) console.error(`${cmd} ${args.join(" ")} failed\n${r.stdout || ""}${r.stderr || r.error || ""}`);
  return r.status === 0;
}

const queue = parse(readFileSync(QUEUE, "utf8"));
const planned = queue.rows.filter((r) => r.status === "queued" && r.publish_at).sort((a, b) => a.publish_at.localeCompare(b.publish_at));
const isDue = (r) => new Date(r.publish_at) <= now;
const mode = process.argv[2] || "";

const factsPass = (slug) => run("python3", [".claude/skills/blog-fact-check/scripts/check_claims.py", `blog/_src/_${slug}.md`, `docs/blog-claims/${slug}.json`]);
// The same as waiting(), with the fact check that decides whether a site build takes the post.
const blocked = (row) => waiting(row) || (factsPass(row.slug) ? "" : "the fact check fails (above): the site build leaves it out");

// Turns drafts into live sources, marks their rows and builds the blog. Each is dated the day it goes live. One with a
// problem is put back as it was and listed, so a bad post never holds up the rest. Returns the rows that are live.
function goLive(rows, problems, build = buildAll) {
  const done = [];
  for (const row of rows) {
    const { slug } = row;
    const why = waiting(row);
    if (why) { problems.push(`${slug}: ${why}`); continue; }
    const draft = readFileSync(src(`_${slug}`), "utf8");
    const live = existsSync(src(slug)) ? readFileSync(src(slug), "utf8") : "";
    const day = row.publish_at.slice(0, 10);
    const end = draft.indexOf("\n---", 3);
    if (!draft.startsWith("---\n") || end < 0) { problems.push(`${slug}: the draft has no frontmatter`); continue; }
    if (!new RegExp(`\\nslug:\\s*"?${slug}"?\\s*(\\n|$)`).test(draft.slice(0, end))) { problems.push(`${slug}: the draft needs "slug: ${slug}"`); continue; }
    if (!factsPass(slug)) { problems.push(`${slug}: the fact check failed`); continue; }
    // A refresh keeps the day it first went live.
    const first = live.match(/^published:\s*"?([\d-]{10})/m)?.[1] || live.match(/^updated:\s*"?([\d-]{10})/m)?.[1] || day;
    const front = draft.slice(0, end).replace(/\n(updated|published):.*/g, "");
    writeFileSync(src(slug), `${front}\npublished: ${first}\nupdated: ${day}${draft.slice(end)}`);
    rmSync(src(`_${slug}`));
    done.push({ row, draft, live, was: { ...row } });
    Object.assign(row, { status: "published", publish_on: day, published_url: `https://tryomniscient.com/blog/${slug}/` });
  }
  if (!done.length) return [];
  build(done.map((d) => d.row.slug));
  const pages = readFileSync(join(root, "sitemap.xml"), "utf8");
  // A page dated today in its own data was built from the new source, so a refresh that failed can't pass as its old page.
  const failed = done.filter(({ row }) => !existsSync(page(row.slug)) || !pages.includes(`/blog/${row.slug}/<`) || !readFileSync(page(row.slug), "utf8").includes(`"dateModified":"${row.publish_on}`));
  for (const { row, draft, live, was } of failed) {
    problems.push(`${row.slug}: its page didn't build`);
    writeFileSync(src(`_${row.slug}`), draft);
    if (live) writeFileSync(src(row.slug), live); else rmSync(src(row.slug), { force: true });
    Object.assign(row, was);
  }
  if (failed.length) buildAll();
  return done.filter((d) => !failed.includes(d)).map((d) => d.row);
}
const page = (slug) => join(root, "blog", slug, "index.html");
const node = (...args) => { if (!run(process.execPath, args)) throw new Error(`${args.join(" ")} failed`); };
const buildAll = () => node("tools/blog.mjs", "--all");
// Only the new pages, the blog page and the sitemap: about four times faster.
const buildNew = (slugs) => { run(process.execPath, ["tools/blog.mjs", ...slugs]); node("tools/blog.mjs", "--index"); node("tools/layout.mjs"); };

const problems = [];
if (mode === "--catch-up") {
  const out = goLive(planned.filter(isDue), problems);
  if (out.length) writeFileSync(QUEUE, format(queue));
  console.log(out.length ? `Live: ${out.map((r) => r.slug).join(", ")}` : "No new posts have gone live.");
  problems.forEach((p) => console.log(`  ! not live, ${p}`));
} else if (mode === "--releases") {
  const dir = process.argv[3];
  if (!dir) throw new Error("--releases needs a folder");
  let count = 0;
  for (const row of planned.filter((r) => new Date(r.publish_at) - now < AHEAD * 864e5)) {
    if (!goLive([row], problems, buildNew).length) continue;
    const to = join(dir, `${Math.floor(new Date(row.publish_at) / 1000)}-${row.slug}`);
    // "Keep reading" on older posts catches up with the next site build.
    for (const f of [`blog/${row.slug}/index.html`, `assets/blog/${row.slug}/cover.svg`, "assets/blog/cover.svg", "blog/index.html", "sitemap.xml"]) {
      if (!existsSync(join(root, f))) continue;
      mkdirSync(dirname(join(to, f)), { recursive: true });
      copyFileSync(join(root, f), join(to, f));
    }
    count++;
  }
  console.log(`${count} posts packed for later, ${problems.length} left out.`);
  problems.forEach((p) => console.log(`  ! ${p}`));
} else if (mode === "--check") {
  const soon = planned.filter((r) => new Date(r.publish_at) - now < 48 * 36e5);
  const bad = soon.map((r) => [r, blocked(r)]).filter(([, why]) => why);
  for (const [r, why] of bad) console.log(`${process.env.GITHUB_ACTIONS ? "::error::" : "  ! "}${r.slug} won't go live at ${r.publish_at}: ${why}`);
  console.log(`${soon.length - bad.length} of ${soon.length} posts due in the next 48 hours can go live.`);
  if (bad.length) process.exitCode = 1;
} else {
  const line = (r) => `  ${r.publish_at}  ${r.slug} (${r.type})  ${blocked(r) || (isDue(r) ? "live, not recorded here yet (--catch-up)" : "ready")}`;
  const due = planned.filter(isDue);
  console.log(`Due (${due.length}):`);
  due.forEach((r) => console.log(line(r)));
  console.log("Coming up:");
  planned.filter((r) => !isDue(r)).slice(0, 20).forEach((r) => console.log(line(r)));
}
