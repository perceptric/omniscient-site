# tryomniscient.com

Static site for Omniscient. Plain HTML: no WordPress, no build step.

The app itself lives at app.tryomniscient.com. This repo is only the marketing site: the home page, the product, integration, developer and team pages, Pricing, Security, the blog, Privacy and Terms. More pages follow `docs/site-architecture.md`.

## How it's laid out

| Path | What |
|---|---|
| `index.html`, `product/`, `solutions/`, `for/`, `integrations/`, `developers/`, `security/`, `pricing/` | The home page and every landing page. Written by `tools/site/build.py`, so edit the source, never the built file. |
| `tools/site/pages/<path>.html` | The source of each landing page: a `title:` and a `description:` line, a line of `---`, then the page's HTML. The file path is the URL (`product/meetings.html` becomes `/product/meetings/`, `index.html` is the home page). |
| `tools/site/nav.html`, `tools/site/footer.html`, `tools/site/icons.html` | The menu, the footer and the icons of the landing pages. Each page gets only the icons it uses. The blog and legal pages use `partials/` instead, so change a menu link in both places. |
| `tools/site/wrap.py` | Keeps short phrases such as "close more deals" on one line. `build.py` runs it on every landing page, so write pages with ordinary spaces. Add a phrase to `PHRASES` to keep it together. |
| `tools/site/i18n.py`, `tools/site/i18n/<code>.json` | The landing pages in German, French, Portuguese and Spanish, at `/de/`, `/fr/`, `/pt/` and `/es/`. Each file maps an English text to its translation. The blog, the legal pages, the product pictures and the sample app stay in English. |
| `assets/web.css`, `assets/web-scenes.css`, `assets/web.js` | The landing pages' styles and motion: menus, the pinned walk-through (each stage plays its product scene), the people around the globe, the line figures, the pause button and the home page form, which opens the app's sign-up page with the email filled in. |
| `assets/web-ext.css`, `assets/web-ext.js` | The Chrome extension page: the browser visitors can click through, the history and the LinkedIn to-do list. The page's install buttons come from `STORE` in `tools/site/build.py`: paste the Chrome Web Store link there and they say "Add to Chrome". |
| `assets/web-figures.js`, `assets/web-hairline.js`, `assets/web-globe.js` | The Hairline line figures and the globe the landing pages load. |
| `assets/web-cosmos.js`, `assets/img/web/cosmos.webp` | The logo in space on `/product/omniscience/`: its 21 squares as polished tiles with stardust around them, drawn with WebGL2, the stories that run through it and the "One brain" tabs. The picture is the same logo, for the menu card, the closing banner and browsers without WebGL2. |
| `assets/app-demo.html`, `assets/app-demo.css`, `assets/app-demo.js` | The clickable sample app (Northwind) in the home page hero and near the top of most pages, shown in an iframe. The part after `#` opens a screen: `#companies`, `#deals`, `#mt:m1`, `#co:stripe`, `#wf:w1` or `#ask=<question>`. |
| `assets/img/web/`, `assets/logos/web/` | Photos (Unsplash and Pexels, free to use) and logos for the landing pages. |
| `tools/pages/` | The old landing page builder, retired in December 2026 and kept for reference. |
| `privacy/index.html`, `terms/index.html` | Privacy and Terms. One folder per page. The URL is the folder path. |
| `404.html` | Page not found. |
| `partials/head.html` | Icons, fonts and the shared CSS. |
| `partials/header.html`, `partials/footer.html` | The site header and footer. |
| `assets/base.css` | Brand tokens, reset, type, tags, buttons, the header with the Product and Resources menus, the phone menu, footer, reading pages. |
| `assets/home4.css`, `assets/home4.js` | The home page (`docs/home-v4.md`): the agentic hero with a live Scout search, the four-tools scene, the four parts (Prospect, Unify, Close, Sign and renew) and the Omniscience band. |
| `assets/home.css`, `assets/home.js` | The old home page's styles, still used by `pricing/`, `security/` and the product pages' shots. |
| `assets/img/founders/` | Founder photos for the home page's lead list, from Wikimedia Commons (credited under the list). |
| `assets/img/people/` | Portraits used in the product shots, from Unsplash (free to use, credited in the footer). |
| `assets/site.js` | Opens and closes the menus, the phone menu, the header line on scroll and scroll reveals. |
| `assets/scenes.js`, `assets/scenes.css` | Scenes: small product screens in HTML and CSS that play step by step. A part with `data-at="n"` comes in at step n and one with `data-off="n"` leaves; `data-t` lists the wait before each step. The Product and Resources menus' scenes (written in `partials/header.html`; the product ones are shown again on the product pages' other-product cards) play while the menu is open and loop on the hovered card; product page scenes and the home page's four security scenes play once in view and again on hover or tap. Transform and opacity only; reduced motion shows the last frame. |
| `assets/feature-demo.css`, `assets/feature-demo.js` | The feature demo near the top of each product page, Integrations and Developers (after Arrowsterr's feature rows): a label, a two-tone headline, three points and one bar per scene on the left, an app window that plays 3 to 5 scenes on the right. The bars fill on their own, a click jumps to a scene, hover pauses it, it starts once in view, and reduced motion shows the last scene finished. Also the closing CTA banner every built page ends with (it replaced Keep exploring and the finale). Markup in `tools/pages/demo.py`, the scenes for each page in `tools/pages/content_demos.py`. |
| `assets/logos/` | Logos of the tools Omniscient works with. |
| `assets/brand/` | favicon.ico, icon.svg, apple-icon.png, share image, and `omniscient-brand.css` (the brand stylesheet for embeds, emails and decks). |
| `tools/layout.mjs` | Copies the partials into every page, stamps the CSS and JS links and rebuilds `sitemap.xml`. |
| `blog/_src/<slug>.md` | Blog posts in Markdown. `tools/blog.mjs` writes `blog/<slug>/index.html` and `blog/index.html`. A file whose name starts with `_` is a draft (`_sample.md` uses every block). |
| `assets/blog-banner.js`, `tools/blog/banner.mjs` | The Omniscient banner in posts and its moving line figures. |
| `assets/blog.css`, `assets/blog.js` | Blog posts and the index: contents that follow the reading position, the topic filter, shots that play once. |
| `assets/blog/<slug>/` | A post's pictures, plus the `cover.svg` and `og.png` share image the build writes. |
| `assets/blog/product/` | Screenshots of the real Omniscient app, shared by every post. The company in them is Northwind. |
| `assets/blog/vendors/` | Other tools' own product pictures that aren't tied to one post. Their captions name the source. |
| `.htaccess` | 404 page, https/www redirects, icon redirects, unknown paths to the app. |

## Editing

- **A landing page:** edit its file in `tools/site/pages/`, then run `python3 tools/site/build.py` and `node tools/layout.mjs`.
- **After changing English text on a landing page:** `build.py` says how many texts have no translation yet; they show in English until then. List them with `python3 tools/site/i18n.py de`, add them to each file in `tools/site/i18n/` (keep the numbered tags such as `<1>`), and build again. German speaks to the reader as "Sie", the same as the app. Text written by `assets/web.js` or `assets/consent.js` also goes in `SCRIPT` in `i18n.py`.
- **A legal page:** edit its `index.html` between `<!-- header:end -->` and `<!-- footer:start -->`.
- **Header, footer, icons or fonts:** edit the file in `partials/`, then run `node tools/layout.mjs`.
- **CSS or JS:** edit the file in `assets/`, then run `node tools/layout.mjs`. It adds `?v=<hash>` to each CSS and JS
  link, so browsers fetch the new file.
- **New landing page:** add a file under `tools/site/pages/`, link it in `tools/site/nav.html` and `tools/site/footer.html`, then run both commands.
- **New legal page:** copy a page folder, change the content and the tags under `<!-- head:end -->`
  (title, description, canonical, og tags), then run `node tools/layout.mjs`. It adds the page to `sitemap.xml`.
- **Blog post:** write `blog/_src/<slug>.md` and build it. See "Blog" below.
- **Privacy or Terms:** edit the text in `privacy/index.html` or `terms/index.html` and change the
  "Last updated" date. Google's OAuth review reads these pages, so keep the URLs `/privacy` and `/terms`.
- **Footer year:** it is plain text in `partials/footer.html`. Change it each January.
- **Brand:** follow `docs/brand.md` in the app repo (black and white, December 2026). White pages, black ink, gray
  hairlines, cards lifted by soft ring shadows, pill buttons, Inter for every word and black (#0A0A0A) as the one accent.
  Color only means status or object type. Headings are one tone. On the home page and the built pages every picture (the
  hero globe and app window, product shots, drawings, the solar system) sits in a rounded black panel with faint stars and
  soft starlight from above, and the app windows inside it use the app's light theme (`body.cosmic` in `index.html`'s CSS). The logo is the Checker: a 7 by 7 checkerboard cut to
  a circle. Blog covers sit on the Checker field (square cells that fill in toward the edges) with one black hero.
- **Site plan:** `docs/site-architecture.md` (menus, sitemap, page template, build order). Hidden from visitors.

Preview locally: `python3 -m http.server 8000`, then open http://localhost:8000.
The server rules (`Caddyfile`) only run in the Docker image; to try them, `docker build -t site . && docker run -p 8080:8080 site`.

Push to `main` and GitHub Actions deploys it to the OVH server (`.github/workflows/build-images.yml`, Hosting below).

## Blog

Posts are Markdown files in `blog/_src/`. `tools/blog.mjs` (Node 22, no npm packages) turns each one into
`blog/<slug>/index.html` with the site's header and footer, and writes `blog/index.html` with every post.

### Add a post

1. Write `blog/_src/<slug>.md`: the frontmatter, then one `#` title line, then the post.
2. Put its pictures in `assets/blog/<slug>/`: SVG charts and diagrams, and product
   pictures from the vendor, credited in the caption. For Omniscient, use the real screenshots in
   `assets/blog/product/` instead of drawing the app. At least 3 per post. Charts follow the calm style: a white
   ground with no outer frame (the page rounds it and adds the shadow), a small gray Inter label over a one-tone
   title, light #EBEBEB lines, rounded boxes, dark gray (#333333) for marks and bars, and black (#0A0A0A) only for
   Omniscient or the one thing that matters. No green.
3. Draw charts from a spec: write `tools/charts/<slug>.json` (types and fields are listed at the top of `tools/charts.mjs`) and run `node tools/charts.mjs <slug>`. Every chart gets the same look: a light canvas, one white card, icons, logos and black as the one accent. Then run `node tools/blog.mjs <slug>` and fix what it prints. Preview at http://localhost:8000/blog/<slug>/.
4. Run `node tools/blog.mjs --all`, so the index, the related posts on other pages and `sitemap.xml` pick it up.
5. Commit the `.md` file, `blog/<slug>/`, `blog/index.html`, `sitemap.xml` and `assets/blog/<slug>/` (with the
   `cover.svg` and `og.png` the build writes).

Covers (the featured image and `og.png`) are pictures with no words, drawn by `tools/covers.mjs` on an off-white dot
grid: one ring around a center tile. Alternatives put the replaced tool in the center and the alternatives on the
ring, Omniscient at the top; list posts put Omniscient in the center and the tools on the ring; versus posts show two
overlapping rings with a logo in each; reviews and pricing posts put the tool in the center with feature icons or
plan cards on the ring; guides put Omniscient in the center with the steps of the job as icons. Logos come from `tools/cover-logos.json`: add a new tool's logo there (or let
`tools/shot-tools.mjs` save it to `assets/blog/logos/`) so it shows on covers.

```
---
title: "Best CRMs for Startups in 2026"
slug: best-crm-for-startups
target_keyword: "best crm for startups"
meta_description: "150 to 160 characters for search results."
type: best-of
topic: crm
updated: 2026-11-03
read_minutes: 9
summary: "One sentence for the index card."
---
```

| Key | What |
|---|---|
| `title` | The page title, the index card and the cover. |
| `slug` | The URL, `/blog/<slug>/`. Keep it the same as the file name. |
| `topic` | `crm`. The tag on the card and the filter on the index. |
| `type` | `best-of`, `alternatives`, `versus`, `review`, `pricing` or `how-to`. Sets the length the build checks for. |
| `updated` | YYYY-MM-DD. Shown on the post, orders the index and is the post's date in `sitemap.xml`. |
| `meta_description` | 150 to 160 characters. The search snippet and the share text. |
| `summary` | One sentence for the index card. |
| `target_keyword` | The search phrase the post is written for. |
| `read_minutes` | Shown on the post and the card. Left out, the build counts it from the words. |
| `published` | Optional. The first publish date (defaults to `updated`). |

### Blocks

Plain Markdown works: `##` and `###` headings (they fill the contents list), paragraphs, `-` and `1.` lists,
`**bold**`, `[links](/product/crm/)`, `>` quotes, `|` tables (wide ones scroll inside their frame on a phone),
code and `---`. These fenced blocks render in the brand:

| Block | Write | Renders |
|---|---|---|
| ` ```tools ` | One line per tool: `Name \| domain.com \| what it is \| starting price \| best for`. | A framed comparison table. Each tool gets its logo from `assets/blog/logos/`, else `assets/logos/`, else its site's favicon. |
| ` ```rating ` | One line: `4.8 \| G2 \| https://www.g2.com/products/<tool>/reviews`. Only a rating read on that site. | Right under a numbered tool heading, above its screenshot: five stars filled to the score, "4.8/5" and the source's name, linked in a new tab with `rel="nofollow noopener"`. No JSON-LD, since Google doesn't allow review markup for ratings gathered from other sites. |
| ` ```try ` | One line: `Try Omniscient free \| https://app.tryomniscient.com/signup?utm_source=article&utm_medium=<slug>&start=crm`. `start=crm` makes a new workspace start with the CRM (`start=content` or `both` for the others). | A dark gray primary button with the arrow, in the text where you put it. Omniscient's own sign-up link renders as the Omniscient banner. Links off tryomniscient.com get `rel="nofollow noopener"`. |
| ` ```callout ` | One or two sentences. | A note on a white card with a black dot. |
| ` ```cta ` | One line of text. | The Omniscient banner: that line, the "Start free" button and a moving line figure picked from the post's address. |
| ` ```banner ` | One line: `figure \| Title \| One line`. The figure is `leads`, `outbox`, `bubbles` or `capture`; alone, it brings its own words (`tools/blog/banner.mjs`). | The same banner anywhere in a post. |
| ` ```faq ` | `Q:` and `A:` lines. A blank line starts a second paragraph in an answer. No heading above it. | A "FAQs" heading (in the contents list), questions that open and close, plus FAQPage JSON-LD. |
| ` ```steps ` | `1. Title: text` lines. | A numbered step list on a white card. |
| ` ```graphic ` | A titled picture made of page text: `kind: table`, `rows`, `cards`, `cols`, `flow` or `quote`, then `# Title`, an optional `> subtitle` and its lines. `[+ green]`, `[- red]`, `[~ yellow]` and `[= gray]` make pills, `{hubspot.com}` a logo, `{otto}` the owl and `==words==` a highlight. Every kind is listed at the top of `tools/blog/graphic.mjs`. | A white card on the starry panel. It stays sharp and stacks on a phone. Use it for worked examples, side by side choices and before and after. |
| ` ```tree ` | A decision tree: `# Title`, then one question, then its branches indented under it as `Label: answer`. An answer ending in `?` is a further question with its own branches; any other answer ends the path with 1 to 4 tools split by commas, plus `\| a short note` if needed. See below. | A tree on the gray band: the question on top, labeled branches joined by lines, and tool cards with each tool's logo, linked to its numbered `###` section. Steps rise in once in view. |
| ` ```verdict ` | One line per job: `Job \| us, them or even \| why`. `us` is Omniscient, `them` the other tool in ` ```tools `. | A list of jobs with the stronger tool beside each. Used in every "Omniscient vs" post. |
| ` ```matrix ` | `## Group`, then `Feature \| + Omniscient \| ~ the other tool`. A cell starts with `+` (every paid plan), `~` (a bigger plan or an add-on), `-` (not included) or `=` (plain text). | A full feature table with a header that stays in view and a button that hides matching rows. Each feature is a small card on a phone. |
| ` ```cost ` | `us: Plan \| $69 base, $20 agent \| what it covers`, `them: ...`, `note: ...`. Every part of a price is listed at the top of `tools/blog/compare.mjs`. | A price calculator with sliders for the team and for the people who use the AI. |

A ` ```tree ` replaces a "reason → tools" picture. Put the most decisive question first, give each question 2 to 4
branches, and end every path in the 1 to 4 tools that truly fit it:

````
```tree
# Where to look first when leaving Dripify
Who are you sending for?
  Client accounts: HeyReach, GetSales, Skylead, Closely
  Your team: What's missing in Dripify?
    Replies on your CRM record: Omniscient
    Calls or X steps: Which one?
      Calls: La Growth Machine, lemlist
      X: Meet Alfred, La Growth Machine
  Just you: Waalaxy, Kanbox, Linked Helper | A smaller bill
```
````

Tool names come from the post's tools block (logo and link to the tool's numbered heading); a longer name like
`Skylead Agency` finds Skylead and keeps its own wording. Write `Attio (attio.com)` for a tool outside the list, such
as the one the post replaces: it gets its logo and no link. On a desktop, a question whose branches fit the reading
column draws them side by side; the rest stack under their question on a rail, as the whole tree does below 784px.
The build warns about a line it can't read, a question without 2 to 4 branches, a path with more than 4 tools and a
tool with no heading to link to. A tree counts as a picture, and its words don't count toward the post's length.

Pictures sit in the gray grain band:

- `![alt](chart.svg "caption")` shows an image. A bare file name looks in `assets/blog/<slug>/`. The caption is
  optional.
- `![alt](name.shot.html)` inlines that HTML snippet, styled by `assets/home.css`, and plays it once in view.
- `![Name homepage](tool:domain.com)` shows that tool's homepage screenshot in a browser frame.

Prices: in the tools block and in any table, a cell that reads `check`, `See pricing` or (in the tools block's price
column) nothing shows "See pricing", linked to `https://<domain>/pricing` for that row's tool (the row's first cell
names a tool from the tools block, or links to its site). When the pricing page lives elsewhere, write
`[See pricing](https://vendor.com/en/pricing)`. Write `Custom` for tools sold only by quote. The word "check" never
reaches the page.

### Tools: numbered headings, screenshots and logos

A numbered `###` heading whose name is in the post's `tools` block (`### 3. HeyReach` or `### 3. HeyReach: for
agencies`) shows the number in a square tag, the tool's logo and the name, with its homepage screenshot right under
it. Capture screenshots and logos first:

```
node tools/shot-tools.mjs heyreach.io expandi.io [--force] [--wait 8000]
```

It opens each homepage at 1440x900 through Playwright, accepts or hides cookie, chat and popup layers, and saves
`assets/blog/tools/<domain>.webp` (1200px wide) and `assets/blog/logos/<domain>.png`. It keeps files that exist
unless `--force`, and prints ok or the reason it failed for each domain. A bot wall or blank page fails: try once
with `--wait 8000`, else leave that tool without a screenshot.

A ` ```rating ` block (only when you read the rating today) goes right under the heading. The ` ```try ` block goes
under Omniscient only. How a tool section reads is up to the samples in `.claude/skills/blog-voice/SKILL.md`.

Inside a numbered tool, `####` headings are plain 16px semibold, their lists sit tight, and the lists under Pros
and Cons get a small rounded + (black) or − (gray) in place of the bullet. Their ids start with the tool's
(`#3-salesflare-pros`). On a desktop, the contents list shows a list's 3 to 15 numbered tools under its `##`
while you read that section; the phone contents keep the `##` headings only.

Every image needs alt text, and every SVG a `<title>`.

### Build

| Command | What it does |
|---|---|
| `node tools/blog.mjs <slug> [<slug> ...]` | Builds those posts and their covers. Touches nothing else. |
| `node tools/blog.mjs --all` | Builds every post and `blog/index.html`, then runs `tools/layout.mjs` (header, footer, `sitemap.xml`). |
| `node tools/blog.mjs --index` | Rebuilds `blog/index.html` only. |

- **What the build checks:** missing pictures or alt text, links to pages that don't exist here (the server would
  send them to the app), links to posts with no source yet, the
  `meta_description` length, fewer than 3 pictures, prices left as `check` or empty, a `rating` or `try` line it
  can't read, a rating away from its tool heading. It prints each one under the post. A post it can't read is skipped, and the rest still build.
- **Share images:** `og.png` (1200x630) needs Playwright. Without it, posts use the site's default share image.
- **Drafts:** a file whose name starts with `_` builds only when named, with `noindex`, and never shows in the index,
  related posts or the sitemap. `_sample.md` uses most blocks: build it with `node tools/blog.mjs _sample` to check
  the layout after changing the builder or `assets/blog.css`, then delete `blog/_sample/` and the `cover.svg` and
  `og.png` it writes. To check `rating`, `try` and a tool's `####` sections, add a numbered tool with them to a
  copy named `_something.md`, build it the same way and delete the copy and its output after.
- **Not served:** `Caddyfile` answers 403 for any path with a part that starts with `_` (so `blog/_src/`) and for
  `*.shot.html`; the `Dockerfile` keeps sources, docs and tools out of the finished image.
- **Publishing on a schedule:** the server does it by itself. `docs/blog-queue.csv` gives each queued post a random time
  (`publish_at`, UTC), 4 or 5 a day: best-CRM lists first, plus one beginner (TOFU) article a day. No "vs" or pricing
  posts. A finished draft is `blog/_src/_<slug>.md` with `slug: <slug>`, its pictures in
  `assets/blog/<slug>/` and its claim log in `docs/blog-claims/`. Each site build packs the next 30 days of finished posts
  into the image, and `deploy/serve.sh` on the server puts each one live within 20 seconds of its time, even if GitHub is
  down. A post whose facts will be over 14 days old by then stays out until they're checked again (90 days for a post with
  no prices). Don't commit `blog/<slug>/` for a draft.
  - `node tools/blog-publish.mjs` shows what's due, what's coming up and what's missing.
  - `node tools/blog-publish.mjs --check` fails when a post due in the next 48 hours can't go live. Every site build runs it,
    so a post left out shows as a red run. After changing a price in a draft, change its claim log too: a figure that isn't
    logged keeps the post out.
  - `node tools/blog-publish.mjs --catch-up` records the posts that went live in this repo. Run it now and then, and commit.
  - `https://tryomniscient.com/version.json` shows the last post the server put up and how many are waiting.
  - The daily writing run makes sure every post due in the next 48 hours says "ready", whichever writer it belongs to: when
    one waits on old facts, reread its sources, fix every price or limit that changed, then set the log's `checked` to that
    day (`"prices": false` marks a post with no prices). Never change the date without rereading. The `writer` column
    splits the unwritten posts between writing sessions.
  - To move or stop a post, change its `publish_at` or `status` in the queue and push before its time. To pause them all,
    do that for every row.
- **Removing a post:** delete its `.md`, `blog/<slug>/` and `assets/blog/<slug>/`, add its path to the "Removed pages" redirect in `Caddyfile` (else the server sends it to the app), then run `--all`.

## Where the words come from

The site was ported from the Next.js marketing pages in the app repo. Keep them in step when either side changes.

| Here | In the app repo |
| --- | --- |
| `index.html` | Written here first (October 2026). The app's `src/app/page.tsx` still has the old home page. |
| `partials/header.html`, `partials/footer.html` | Written here first. The menus follow `docs/site-architecture.md`. |
| `privacy/index.html`, `terms/index.html` | `src/app/privacy/page.tsx`, `src/app/terms/page.tsx` |
| Company name, email, "Last updated" date | `src/lib/legal.ts` |
| Plan prices and features in `index.html` | `src/lib/plans.ts` (yearly prices) and `docs/pricing.md` |
| Tokens at the top of `assets/base.css`, the icons in `assets/brand/` | `src/app/globals.css`, `src/app/icon.svg` and `docs/brand.md` |

## Paths that go to the app

Like the app's `src/proxy.ts`, any path with no page here goes to the same path on the app. `/today` goes to
`https://app.tryomniscient.com/today`, and the query string comes along. Real files and folders are served here.
A missing file (a path that ends in `.png`, `.js` and so on) gets `404.html`.

## Hosting

The site runs on the OVH server (149.56.19.140), next to the app: Caddy serving this repo with the rules in `Caddyfile`
(the same as the old Hostinger `.htaccess`, kept for reference).

Every push to `main` runs `.github/workflows/build-images.yml`. It builds the image, publishes it as
`ghcr.io/perceptric/omniscient-site` (`latest` and the commit), and the server's autodeploy container pulls `latest`
within 5 minutes and restarts the site. The run then waits until
`https://tryomniscient.com/version.json` shows the new commit and fails if it doesn't, so a deploy that didn't happen shows up as a red run.

Once, on the server:
1. Copy `deploy/docker-compose.yml` to `/docker/omniscient-site/` and run
   `docker compose -f /docker/omniscient-site/docker-compose.yml up -d`. Traefik reads its labels and serves
   `tryomniscient.com` and `www.tryomniscient.com` with HTTPS. Autodeploy finds it because the file names a
   `ghcr.io/perceptric/` image.
2. Check it before DNS moves: `curl -sk --resolve tryomniscient.com:443:149.56.19.140 https://tryomniscient.com/version.json`.

Then point DNS at the server (below).

Check it after a deploy:
- `curl -I https://tryomniscient.com/` shows `200`.
- `/privacy` and `/terms` answer `308` to `/privacy/` and `/terms/`, which show `200`.
- `curl -I https://www.tryomniscient.com/` answers `301` to `https://tryomniscient.com/`; `http://` goes to `https://`.
- `curl -I https://tryomniscient.com/today` answers `301` to `https://app.tryomniscient.com/today`.
- `curl -I https://tryomniscient.com/missing.png` shows `404`.

## DNS

- DNS is at Namecheap (`dns1/dns2.registrar-servers.com`). `tryomniscient.com` and `www` point at the OVH server
  (A record `149.56.19.140`); until the move they point at Hostinger. `app.tryomniscient.com` already points at the server.
- Keep every email record as it is: MX, SPF (TXT), DMARC, and the Resend records (the `resend._domainkey` DKIM record
  and the `send` subdomain's MX and TXT records). The app sends digests from `digest@tryomniscient.com` through Resend.
- Google's OAuth consent screen links to `https://tryomniscient.com`, `/privacy` and `/terms`. Those keep working.

## Running cost

$0 more a month at every stage (Beta 50 reps, Growth 500 reps): it runs on the OVH server the app already uses, in
place of the Hostinger plan. It has no server code, no database and no paid service. The blog adds nothing: it builds on your machine (Node
and Playwright are free) and ships as static files.

## Comparison pages

`/compare/` (`tools/site/pages/compare.html`) lists every "Omniscient vs" post. When you add one, add its card and its table row there, and its link to the Compare column in `tools/site/footer.html` and `partials/footer.html`. When a price changes, update the post and the table on `/compare/`, in all five languages.
