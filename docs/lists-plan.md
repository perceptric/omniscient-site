# Lists: content plan

Hidden from visitors (the server blocks `docs/`). Written December 16, 2026. It goes with `docs/country-pages-plan.md`.

---

## 1. What folk has

Taken from folk.app/sitemap.xml (2,219 URLs) on December 16, 2026. The full list of their list URLs is in the session
scratchpad as `folk-lists.txt`.

| Section | Pages | What a page is |
|---|---:|---|
| `/famous-lists-templates/<slug>` | 145 | One list with a short line, a "See list" button and 5 questions. The button opens a shared list in their app (`app.folk.app/shared/<name>-<id>`), and "Duplicate" copies it into your account |
| `/angel-investors/<slug>` | 114 | Angels by US state, city or focus, with 4 or 5 sample rows on the page, then "See full list" |
| `/vc-funds/<slug>` | 113 | VC firms by state, city, focus or stage, with sample rows (name, location, firm, focus, stage, number of investments, notable portfolio) |
| `/categories-of-famous-lists/<slug>` | 5 | Firms, Influencers, Investors, People, Universities |
| `/explore-investors-lists`, `/explore-venture-capitalists` | 2 | Hubs |

**What is in their famous lists:**

- **Roles by country:** "CEO in Canada", "CFO in UK", "CMOs in Germany".
- **Event speakers:** "SaaStr Europa 2024 speakers".
- **Copies of other publishers' rankings:** Forbes Midas List, Forbes Cloud 100, Choiseul, Shanghai university ranking.
- **Investor lists:** funds of funds, family offices, angels.
- **Funding lists:** "1K companies that fundraised in 2024".

Most lists are named people. Many are from 2022 to 2024 and haven't been updated.

**Page pattern:**

- The title is the list name.
- No meta description.
- The same 3 steps on every page: open, duplicate, then enrich and email.
- A "See more lists" grid that links every list from every page.
- Almost no unique text. The value sits behind the button, inside the app.

---

## 2. What we don't copy

- **Named people on public pages.** MoltSets terms (5.5) don't let us pull out or resell their rows, and our LinkedIn
  rule bans reading LinkedIn. Lists of private people (CEOs, angels, speakers) also raise GDPR problems in Europe.
- **Other publishers' rankings.** Forbes, Inc. and Deloitte lists are their own work. We link to them in blog posts at
  most.
- **Angel investors.** They are private people, and there is no open source for them.

---

## 3. What search wants

Google Ads, worldwide, English, December 2026 (DataForSEO).

| Search | A month |
|---|---:|
| y combinator companies | 368,000 (mostly people heading to YC's own site) |
| fortune 500 companies list | 12,100 |
| s&p 500 companies list | 12,100 |
| nasdaq 100 list | 5,400 |
| vc firms in india | 2,900 |
| top vc firms | 2,400 |
| ai companies list | 1,600 |
| ftse 100 companies list, asx 200 companies list, public companies list | 1,300 each |
| unicorn companies list | 1,300 |
| vc firms in singapore, angel investors uk | 1,300 each |
| biotech vc firms, pre seed investors | 1,000 each |
| private equity firms list, yc companies list, list of ceos | 880 each |
| family offices in dubai | 880 |
| venture capital firms in new york, vc firms in london, dax companies | 720 each |
| venture capital firms in boston, family offices list, recently funded startups, ceo email list | 590 each |
| cfo email list | 390 |
| vc firms in california | 260 |
| saastr speakers, seed funds list, most active vc firms | 10 each |

**What this means:**

- Stock index lists are the biggest open-data win.
- VC firms by city matter most outside the US (India, Singapore, London, Dubai).
- "Role in country" lists get small searches each (390 to 880). Build them later, and only for the top pairs.
- Event speaker lists get almost no searches.

---

## 4. Our version: two kinds of list

### A. Open lists (rows on the page)

Every row comes from data anyone may publish.

| List family | Pages | Source | License |
|---|---:|---|---|
| **Stock index members:** S&P 500, Nasdaq 100, Dow 30, FTSE 100, DAX 40, CAC 40, ASX 200, TSX 60, Nikkei 225, Sensex 30, Hang Seng, Euro Stoxx 50 | 12 | Wikidata ("part of" the index), checked against the count on the index maker's public page | CC0 |
| **US VC firms:** by state (50), by top metro (20), by size (AUM bands) | about 80 | SEC Form ADV data: advisers whose Schedule D lists a "venture capital fund". Gives firm, city, state, AUM, number of funds and website | US government, public domain |
| **US private equity firms:** by state and size | about 30 | SEC Form ADV, "private equity fund" | Public domain |
| **Recently funded US companies:** this week, each month, by state, by industry | 1 weekly page, plus a monthly archive and about 60 by state and industry | SEC Form D filings: company, state, industry group, amount sold, offering type, date. Company only, no people | Public domain |
| **Largest companies by country** | Already in the country plan | Wikidata | CC0 |
| **VC firms outside the US** (India, Singapore, UK, UAE) | Only where Wikidata has 25+ firms | Wikidata | CC0 |

Left out until checked:

- **YC companies.** Check YC's terms for reuse first.
- **Unicorns.** Wikidata has no clean flag for them.

### B. Search lists (no rows on the page)

"CEOs in Canada", "CFOs in the UK", "Marketing agencies in Dubai".

- **The page shows:**
  - The rounded count from a MoltSets search. This needs MoltSets' written OK, the same as the country pages.
  - The search in plain words.
  - The columns you will get.
  - Three example uses.
- **The button:** "Open this list in Omniscient". It opens sign-up, then Otto runs that exact Find leads search for
  the new workspace. The person sees the rows in the app (their own credits) and saves the ones they pick.
- **Why this works:** it does the same job as folk's "Duplicate" without putting anyone's name on a public page.
- **Scope:** 10 roles (CEO, CFO, CMO, CTO, COO, VP Sales, Head of Marketing, Head of HR, Founder, Head of Procurement) ×
  10 countries (US, UK, Canada, Australia, Germany, France, India, Singapore, UAE, Netherlands) = 100 pages.

---

## 5. The open list page, section by section

Example: `/lists/sp-500-companies/`.

1. **Head:**
   - Title: `S&P 500 Companies List (December 2026): All 503 | Omniscient`.
   - Meta: `All 503 companies in the S&P 500 with sector, HQ, employees and website. Free to view, filter and add to your
     CRM. Updated December 2026.`
   - JSON-LD: `BreadcrumbList`, `ItemList` (first 100 rows) and `Dataset` (with `license` set to the source's license).
2. **Breadcrumb.** Lists › Stock indexes › S&P 500.
3. **Heading.** H1 "S&P 500 companies list". The line under it: "All 503 companies, updated December 2026."
4. **Buttons:**
   - Primary: "Add all 503 to Omniscient" (section 7).
   - Secondary: "Download CSV", allowed because the data is open.
5. **Filter chips.** Sector, HQ state or country, and size. Plain JS, no library, and the page works without JS.
6. **The full table, in the HTML.**
   - Columns: name (linked to its website, nofollow), sector, HQ city, employees, founded, and the country page link.
   - Every row is in the page for Google. Rows wrap (no cut-off text).
7. **Data lines.** Made from rules, the same as the country pages: "Information Technology is 14% of the S&P 500 by
   count. 81 members have their head office in California."
8. **Source.** "Source: Wikidata. Checked against the index maker's published count. Not affiliated with S&P Dow Jones
   Indices."
9. **Questions.** Three, with data in the answers.
10. **Related lists.** Same family first, then the country page, for example "Companies in the United States".

**VC firm page** (`/lists/vc-firms/new-york/`):

- Title `Venture Capital Firms in New York: 412 Firms | Omniscient`.
- Columns: firm, city, AUM, number of VC funds, website.
- Data lines: "The 10 largest hold 61% of the assets."
- Source: "SEC Form ADV, filed by the firms".

**Funding page** (`/lists/recently-funded/`):

- One page that rolls every Monday: "US companies that raised money this week".
- Columns: company, state, industry, amount, date, and the SEC filing link.
- The week before moves to `/lists/recently-funded/2026-12-07/`, and a monthly archive groups them.
- This gives Google a reason to come back every week.

---

## 6. The hub and categories

- `/lists/` with the H1 "Lists". It has a search box and five blocks:
  - Stock indexes.
  - Investors.
  - Recently funded.
  - Largest companies (linking the country pages).
  - Search lists.
- `/lists/<category>/` for each block.
- Every list page links to its category and to 12 lists in the same family. The site-wide grid of every list, the way
  folk does it, is left out.
- Footer: "Lists" under Resources, next to "Companies by country".

---

## 7. "Add to Omniscient" (app repo)

There is no Lists page in the app, and that stays. A list is added as records.

1. The button goes to `https://app.tryomniscient.com/signup?list=<slug>&ref=list-<slug>`. A person already signed in
   goes straight to step 2.
2. After the workspace is made, a confirm card shows: "Add 503 companies from S&P 500 list?". Nothing is saved without
   the click.
3. The new route `/api/lists/import`:
   - Fetches `https://tryomniscient.com/lists/<slug>/data.json` (that host only).
   - At most 5,000 rows.
   - Batches of 100. A hiccup is tried again, and a failed batch is split so one bad row never stops the rest.
   - Records are matched by domain, so nothing is doubled.
4. Rows become companies with the tag `List: S&P 500`. The app opens Companies filtered to that tag.
5. **Search lists:** the button goes to `signup?ask=<prompt>`, which is the same deep link as the country pages. Otto
   shows its plan and asks before it searches, like today.
6. Every added record can be deleted, alone or several at once.

---

## 8. How it's built (site repo)

| Piece | Where | What it does |
|---|---|---|
| Index members | `tools/lists/wikidata-index.mjs` | SPARQL for each index. The build fails if the count is off by more than 2% from the number in `tools/lists/indexes.json` |
| SEC Form ADV | `tools/lists/sec-adv.mjs` | Downloads the monthly adviser data file from sec.gov and keeps advisers with VC or PE funds |
| SEC Form D | `tools/lists/sec-formd.mjs` | Reads EDGAR's daily index for form `D` and pulls each filing's XML. Under 10 requests a second |
| Page build | `tools/lists/build.mjs` | One template per family. Writes the page, `data.json` and the CSV |
| Checks | `tools/lists/check.mjs` | Unique titles of 60 or fewer characters, no empty cells in required columns, a source line on every page, and no people's names in a Form D page |
| Refresh | GitHub Action | Weekly (Form D), monthly (Form ADV, indexes). Commits "Lists: refresh <date>" |

**SEC rule:** SEC asks every automated client to send a User-Agent with a company name and contact email. That is how
we tell them who we are. We need a company address for it (section 10).

---

## 9. Order of work

| Wave | Pages | Content |
|---|---:|---|
| **1** | 13 | Hub plus 12 stock index lists. "Add to Omniscient" links to sign-up only |
| **2** | about 60 | Recently funded (weekly page, archive, by state, by industry). The import route in the app goes live |
| **3** | about 110 | VC and PE firms by state, metro and size, plus non-US VC lists where Wikidata has 25+ |
| **4** | 100 | Search lists (roles by country), after MoltSets' OK |

---

## 10. Before building

1. **A contact email for SEC's User-Agent.** For example an Omniscient support address. The person picks it.
2. **Wikidata coverage.** Check each index's member count against its official count.
3. **Check YC's terms** before any YC list.
4. **MoltSets' written OK** for the search list counts (Wave 4 only).

---

## 11. Monthly cost

| | Beta (50 reps) | Growth (500 reps) |
|---|---:|---:|
| Hosting (static pages) | $0 | $0 |
| SEC, Wikidata | $0 | $0 |
| App import (runs on the server we have) | $0 | $0 |
| MoltSets searches for 100 search list counts | $0 (inside the plan) | $0 |
| Claude tokens (no AI text on pages) | $0 | $0 |
| DataForSEO keyword checks, every 3 months | about $0.30 | about $0.30 |
| **Total a month** | **about $0** | **about $0** |
