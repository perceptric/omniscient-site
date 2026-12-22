// Puts the shared head, header and footer into every page, stamps the CSS and JS links, then writes sitemap.xml.
// Edit partials/*.html or assets/*.css, then run: node tools/layout.mjs
// tools/blog.mjs imports applyLayout() so a single blog post comes out finished without touching other pages.
import { readFileSync, writeFileSync, readdirSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = fileURLToPath(new URL("..", import.meta.url));
const read = (f) => readFileSync(join(root, "partials", f), "utf8").trim();
const parts = { head: read("head.html"), header: read("header.html"), footer: read("footer.html") };

// Each CSS and JS link gets ?v=<hash of the file>, so a changed file skips the browser cache.
const version = (name) => createHash("sha1").update(readFileSync(join(root, "assets", name))).digest("hex").slice(0, 8);

// Fills the partials markers and stamps the asset links of one page.
export function applyLayout(html) {
  for (const [name, content] of Object.entries(parts)) {
    const re = new RegExp(`<!-- ${name}:start -->[\\s\\S]*?<!-- ${name}:end -->`);
    html = html.replace(re, () => `<!-- ${name}:start -->\n${content}\n<!-- ${name}:end -->`);
  }
  // Every page gets the Hairline layer: the figures in the menus and the figure band under each hero.
  // data-src names the library, so it gets the same ?v= stamp and the module can import it lazily.
  // The pages from tools/site/build.py bring their own figures (assets/web.js).
  if (!html.includes("/assets/hairline-site.js") && !html.includes("/assets/web.js") && html.includes("</head>")) {
    html = html.replace("</head>", `<link rel="stylesheet" href="/assets/hairline-site.css">\n<script type="module" src="/assets/hairline-site.js" data-src="/assets/hairline.js"></script>\n</head>`);
  }
  return html
    .replace(/(href|src)="\/assets\/([\w.-]+\.(?:css|js))(\?v=\w+)?"/g, (_, attr, name) => `${attr}="/assets/${name}?v=${version(name)}"`)
    // The site icons are served with a year-long cache, so they get the same stamp: a new icon reaches browsers at once.
    .replace(/href="\/assets\/(brand\/(?:favicon\.ico|icon\.svg|apple-icon\.png))(\?v=\w+)?"/g, (_, name) => `href="/assets/${name}?v=${version(name)}"`);
}

// Folders that hold no pages. blog/_src holds the blog's Markdown sources.
const skip = new Set(["node_modules", ".git", ".claude", "partials", "tools", "assets", "_src"]);
function pages(dir) {
  return readdirSync(dir).flatMap((name) => {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) return skip.has(name) ? [] : pages(p);
    return name.endsWith(".html") ? [p] : [];
  });
}

function main() {
  const today = new Date().toISOString().slice(0, 10);
  const urls = new Map();
  const files = pages(root);
  for (const file of files) {
    const html = applyLayout(readFileSync(file, "utf8"));
    writeFileSync(file, html);
    const canonical = html.match(/<link rel="canonical" href="([^"]+)"/)?.[1];
    const noindex = /<meta name="robots" content="[^"]*noindex/.test(html);
    // Blog posts carry their own date; every other page gets today.
    const modified = html.match(/<meta property="article:modified_time" content="(\d{4}-\d{2}-\d{2})/)?.[1];
    if (canonical && !noindex) urls.set(canonical, modified || today);
  }

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${[...urls.keys()].sort().map((u) => `  <url><loc>${u}</loc><lastmod>${urls.get(u)}</lastmod></url>`).join("\n")}
</urlset>
`;
  writeFileSync(join(root, "sitemap.xml"), xml);
  console.log(`Updated ${files.length} pages, ${urls.size} URLs in sitemap.xml`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main();
