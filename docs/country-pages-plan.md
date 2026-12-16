# Companies by country: content plan

Hidden from visitors (the server blocks `docs/`). Written December 16, 2026.

The goal: a page for every country that answers "companies in <country>" searches with real numbers, then sends the
reader to Find leads. The pages never name the site that gave us the idea.

---

## 1. What people search for

Google Ads search volume, worldwide, English, December 2026 (DataForSEO, $0.18 spent). Sum across 12 countries
(Canada, Germany, UAE, Dubai, UK, Australia, India, Singapore, USA, France, Brazil, Saudi Arabia):

| Wording | Monthly searches | Canada alone |
|---|---:|---:|
| startups in {country} | 87,540 | 2,400 |
| companies in {country} | 78,580 | 2,900 |
| largest companies in {country} | 34,210 | 3,600 |
| biggest companies in {country} | 26,460 | 3,600 |
| list of companies in {country} | 16,950 | 880 |
| software companies in {country} | 13,870 | 880 |
| manufacturing companies in {country} | 13,480 | 720 |
| {country} business directory | 11,300 | 880 |
| tech companies in {country} | 9,180 | 1,000 |
| {country} company database | 900 | 20 |
| b2b companies in {country} | 720 | 30 |
| b2b database {country} | 160 | 10 |
| {country} b2b leads | 20 | 0 |

Other numbers worth knowing:

- Nationality words: "british companies" 22,200, "japanese companies" 8,100, "german companies" 5,400,
  "canadian companies" 4,400.
- Cities: Berlin 9,900, Bangalore 8,100, Dubai 2,900, Mumbai 2,900, Austin 2,400, New York 2,400, London 1,600,
  San Francisco 1,600, Abu Dhabi 1,600, Toronto 1,300, Riyadh 1,000.
- States and provinces: California 5,400, Texas 1,000, Ontario 480, Bavaria 210.
- Regions: Europe 8,100, Asia 3,600, Africa 1,600, Middle East 1,000. Everything smaller (GCC, Southeast Asia, Latin
  America) is under 100.
- Industry in a country (UK): construction 5,400, pharmaceutical 3,600, law firms 2,900, energy 2,400, marketing 2,400,
  logistics 1,600, accounting firms 1,300, IT 1,300, AI 1,000, consulting 880.
- Hub words: "company database" 5,400, "b2b database" 1,600, "companies by country" 390.

**What this means for the pages:**

- Name every page "Companies in <Country>". The words "B2B database" go only on the hub.
- Put the nationality word in the title or the first line ("British companies").
- "Largest companies" is the second biggest search. Every country page needs a named list of its largest companies.
- Industry pages and state pages are worth building for the big countries. Region pages matter only for continents.
- "Startups in <country>" is the biggest search of all. It needs a funding data source we don't have yet (Wave 5).

---

## 2. Where every number comes from

| Data | Source | Use on the page | License |
|---|---|---|---|
| Company and people counts by country, industry, size, revenue, state, seniority, department | MoltSets search `total`, one search with `limit: 1` per number | Counts and charts | Needs MoltSets' written OK (section 9) |
| Largest companies by name: employees, revenue, HQ city, industry, founded year, website | Wikidata (SPARQL) | "Largest companies" table | CC0, free to publish |
| Population, GDP, new businesses registered a year | World Bank API (`SP.POP.TOTL`, `NY.GDP.MKTP.CD`, `IC.BUS.NREG`) | "Business facts" and the "per 1,000 people" numbers | CC BY 4.0, credit "World Bank" |
| Currency, languages, time zones, calling code, web ending (.de) | ISO 4217, Unicode CLDR, IANA time zones | "Business facts" | Free to use |
| States and provinces | ISO 3166-2 | State tables and state pages | Free to use |
| Cold email rules | Each country's law and regulator page, checked by hand | "Cold email rules" | Our own words, with links |
| Country shapes for the hub map | Natural Earth | Map on the hub | Public domain |

**Rules:**

- MoltSets rows never appear on a page. We show only counts, rounded to three digits (2,143,887 becomes "2.14M"). The
  terms (5.5) say users may not pull out or resell MoltSets data, and rounded counts keep us on the safe side.
- Named companies come only from Wikidata. Each table carries the line "Source: Wikidata".
- No number is made up or guessed. If a search fails, its section is left off the page and the page waits for the next
  refresh.

---

## 3. Page types and URLs

```
/companies/                                  Hub: companies by country
/companies/europe/                           Continent (7 pages)
/companies/germany/                          Country (one per ISO country, 249)
/companies/germany/software/                 Industry in a country (Tier 1 and 2 only)
/companies/germany/bavaria/                  State or province in a country (Tier 1 only)
/companies/industries/software/              Industry worldwide (Wave 4)
```

- Slugs are lowercase English short names: `united-states`, `united-kingdom`, `united-arab-emirates`, `south-korea`,
  `cote-divoire`.
- Common short forms redirect: `/companies/usa/`, `/companies/uk/`, `/companies/uae/`.
- Canonical URLs end with a slash, like the rest of the site.

### Country tiers

Each tier is decided by search demand and by the size of the data.

| Tier | Countries | What they get |
|---|---|---|
| **1** (25) | United States, United Kingdom, India, Canada, Germany, Australia, France, Singapore, United Arab Emirates, Saudi Arabia, Brazil, Japan, Netherlands, Spain, Italy, Ireland, Mexico, South Africa, Nigeria, Indonesia, Philippines, Malaysia, Switzerland, Sweden, Poland | Full country page, all 20 industry pages above the threshold, state pages, cold email rules |
| **2** (about 50) | Every other country with 100K+ companies | Full country page, industry pages above the threshold |
| **3** (the rest) | Under 100K companies | Country page only. Below 1,000 companies it is `noindex, follow` and is linked only from its continent page |

### Thresholds (so no page is thin)

- Country page indexed: 1,000+ companies.
- Industry in a country: 200+ companies, and at least 4 size bands with a count.
- State page: 500+ companies.
- Any page under its threshold is not built. Its link shows the count with no link.

### Page count

| Type | Pages | Indexed (estimate) |
|---|---:|---:|
| Hub | 1 | 1 |
| Continents | 7 | 7 |
| Countries | 249 | about 170 |
| Industry in a country | about 900 (25 × 20 + 50 × 8) | about 700 |
| States (Tier 1) | about 400 | about 300 |
| Industries worldwide | 20 | 20 |
| **Total** | **about 1,580** | **about 1,200** |

---

## 4. The country page, section by section

Example: Germany. Every word comes from a template filled with data. No AI writes page text.

**Head**

- Title (60 characters or fewer): `Companies in Germany: 3.41M German Companies | Omniscient`. If it runs long, drop the
  word with the nationality first.
- Meta description (155 or fewer): `3.41M companies in Germany by industry, size, revenue and state, plus the largest
  German companies and the rules for cold email. Updated December 2026.`
- JSON-LD: `BreadcrumbList`, plus a `Dataset` (name, description, `spatialCoverage` as a `Country`,
  `variableMeasured`, `dateModified`, `creator` Omniscient). Skip `FAQPage`, since Google no longer shows it for most
  sites.
- Open Graph image: one per country, made by `tools/covers.mjs` on the Checker field with the count as the hero.

**Body, top to bottom**

1. **Breadcrumb.** Companies › Europe › Germany.
2. **Heading.** H1 "Companies in Germany". The line under it: "3.41M German companies and 38.2M professionals, by
   industry, size and state. Updated December 2026."
3. **Stat row** (four numbers):
   - Companies.
   - Professionals.
   - Companies with 51+ employees.
   - Companies per 1,000 people (count ÷ World Bank population).
4. **Primary button.** "Find leads in Germany". It opens sign-up with a Find leads prompt filled in (section 7). One
   secondary text link: "See how Find leads works" (`/product/find-leads/`).
5. **Companies by industry.** A bar chart of MoltSets' 22 industries, largest first, made with `tools/charts.mjs`.
   - Each bar with a page links to `/companies/germany/<industry>/`.
   - One data sentence under it, from rules: "Manufacturing is 14% of German companies, the highest share in Western
     Europe."
6. **Companies by size.** A bar chart of the 8 employee bands (1-10 through 5001+).
   - Data sentence: "92% of German companies have 50 or fewer employees. The world average is 95%."
7. **Companies by revenue.** A bar chart of the 7 revenue bands. Left off if fewer than 4 bands have counts.
8. **Companies by state.** Tier 1 only. A table with state, companies, share and top industry, linked to state pages.
   Data sentence: "Bavaria and North Rhine-Westphalia hold 41% of German companies."
9. **Decision makers.** People counts by seniority (C Suite, VP, Head, Director, Owner, Partner) and by department
   (Sales, Marketing, IT, Finance, Operations, Human Resources and the rest).
   - Shown as a small table plus one line: "41,200 sales directors and VPs work at German companies."
10. **Largest companies in Germany.** The top 25 from Wikidata by employees (by revenue when employees are missing).
    - Columns: name, industry, HQ city, employees, founded.
    - The name links to the company's own website, with `rel="nofollow"`.
    - Under the table: "Source: Wikidata".
    - Left off if Wikidata has fewer than 5.
11. **Business facts.** A two-column list:
    - Population and GDP (World Bank, with the year).
    - New businesses registered a year (World Bank).
    - Currency.
    - Business languages.
    - Time zones.
    - Work week (Sunday to Thursday where true).
    - Calling code.
    - Web ending.
12. **Cold email rules in Germany.** Tier 1 only, hand-checked (section 6).
13. **Find leads in Germany.** Three short steps with a still from the Find leads scene, plus three example prompts made
    from this page's data:
    - "Heads of procurement at manufacturers in Bavaria with 201 to 1,000 employees."
    - "Marketing directors at German software companies."
    - "Owners of construction firms in Berlin."
14. **Questions.** Five, with data-filled answers:
    - How many companies are there in Germany?
    - What is the biggest industry in Germany?
    - Which state has the most companies?
    - What are the largest companies in Germany?
    - Can I send cold email to German companies? (Tier 1 only)
15. **Nearby.** "Other countries in Europe": 12 chips with counts, by size. Then "Industries in Germany", linking
    every industry page.
16. **How we count.** One short paragraph:
    - A company counts in the country of its head office.
    - Counts come from Omniscient's lead data and are refreshed every month.
    - Large companies come from Wikidata, and country facts from the World Bank.
    - Numbers are rounded.

### Data sentences (the unique text on each page)

A rules file (`tools/companies/sentences.mjs`) writes each sentence from numbers. Each rule fires only when its
condition is true, so pages differ for real reasons.

| Rule | Fires when | Example |
|---|---|---|
| Top industry share | Always | "Information Technology is 18% of companies in Ireland." |
| Rank in region | The country ranks first, second or third in its continent for an industry's share | "...the highest share in Western Europe." |
| Small business share vs world | The gap is 3+ points | "88% have 50 or fewer employees, below the world average of 95%." |
| Companies per 1,000 people | Always (where population exists) | "Estonia has 61 companies per 1,000 people, the most in Europe." |
| State concentration | The top 2 states hold 35%+ | "Ontario and Quebec hold 62% of Canadian companies." |
| Decision makers | Always | "12,400 C Suite leaders work at Singapore companies." |
| Growth | After the second refresh, when the change is 1%+ | "Up 2.3% since September 2026." |

`tools/companies/check.mjs` fails the build if two indexed pages share more than 70% of their text. It also fails on a
sentence with an empty number.

---

## 5. The other page types

### Industry in a country (`/companies/canada/software/`)

- **Title:** `Software Companies in Canada: 41.2K by Size and Province | Omniscient`.
- **H1:** "Software companies in Canada". The line under it gives the count and its share of all Canadian companies.
- **Sections:**
  - Stat row.
  - Button: "Find software leads in Canada".
  - Size bands.
  - Revenue bands.
  - By province (Tier 1).
  - Decision makers in this industry (people search with `industry` + `country` + `seniority`).
  - Largest in this industry from Wikidata, matched by industry ID, left off under 5.
  - Example prompts.
  - Three questions.
  - "Software companies in other countries": the same industry in 12 countries.
  - "Other industries in Canada".
- **The 20 industries and their MoltSets filters.** Section 9 covers checking that these values work outside the US.

| Slug | Page name | Filter |
|---|---|---|
| software | Software companies | `linkedin_industry: Software Development` |
| it-services | IT companies | `linkedin_industry: IT Services and IT Consulting` |
| cybersecurity | Cybersecurity companies | `linkedin_industry: Computer and Network Security` |
| financial-services | Financial services companies | `industry: Finance and Banking` |
| construction | Construction companies | `industry: Construction` |
| manufacturing | Manufacturing companies | `industry: Manufacturing` |
| pharmaceutical | Pharmaceutical companies | `linkedin_industry: Pharmaceutical Manufacturing` |
| healthcare | Healthcare companies | `industry: Health and Pharmaceuticals` |
| logistics | Logistics companies | `industry: Transportation and Logistics` |
| energy | Energy companies | `industry: Energy` |
| real-estate | Real estate companies | `industry: Real Estate` |
| law-firms | Law firms | `linkedin_industry: Law Practice` |
| accounting-firms | Accounting firms | `linkedin_industry: Accounting` |
| marketing-agencies | Marketing agencies | `industry: Marketing & Advertising` |
| consulting | Consulting firms | `linkedin_industry: Business Consulting and Services` |
| engineering | Engineering companies | `linkedin_industry: Engineering Services` |
| food-and-beverage | Food and beverage companies | `industry: Food and Beverage` |
| retail | Retail companies | `industry: Retail` |
| education | Education companies | `industry: Education` |
| automotive | Automotive companies | `industry: Automotive` |

AI companies (1,900 a month in Canada) have no clean filter. They wait until a `query` search gives a stable count.

### State or province (`/companies/canada/ontario/`)

- **Title:** `Companies in Ontario, Canada: 812K by Industry | Omniscient`.
- **Sections:**
  - Stat row.
  - Button.
  - Industries (22 bars).
  - Sizes.
  - Largest companies with HQ in the state (Wikidata HQ city inside the state).
  - Example prompts.
  - Other provinces.
- **City-states:** Berlin, Hamburg, Bremen, Dubai, Abu Dhabi, Washington DC and similar places are states in ISO 3166-2.
  They get these pages, which covers the high-volume "companies in Berlin" (9,900) and "companies in Dubai" (2,900).

### Continent (`/companies/europe/`)

- **Title:** `Companies in Europe: 31.4M by Country and Industry | Omniscient`.
- **Sections:**
  - Stat row.
  - A bar chart of countries.
  - A full table of countries: count, per 1,000 people, top industry, linked.
  - Industries across the continent.
  - Groups inside it as filter chips: EU, DACH, Nordics, Benelux, UK and Ireland. Middle East and GCC go on Asia.
- **The seven continents:** Europe, Asia, Middle East, Africa, North America, Latin America and the Caribbean, Oceania.
  Middle East gets its own page because it has its own search demand (1,000).

### Hub (`/companies/`)

- **Title:** `Company Database: Companies in 249 Countries | Omniscient`.
- **H1:** "Companies by country". The line under it: "<N>M companies and <N>M professionals in 249 countries. Updated
  <Month Year>."
- **Sections:**
  - A world map in inline SVG (Natural Earth shapes, shaded by count in black and gray tones, per the brand). Each
    country links to its page.
  - A search box that filters the country list as you type (plain JS, no library).
  - Top 20 countries chart.
  - Seven continent blocks with every country and its count.
  - Industries worldwide (Wave 4).
  - How we count.
  - Button: "Find leads".

### Industry worldwide (`/companies/industries/software/`) (Wave 4)

- Count by country (chart and table) and size bands.
- Links to every "Software companies in <country>" page.

---

## 6. Cold email rules (Tier 1, written by hand)

Each entry is a short block from `tools/companies/rules/<iso>.md`:

- **Law:** the name of the law, linked to the official text.
- **Business email:** "Allowed without consent if...", or "Needs consent first".
- **Every email must have:** sender name, a postal address, a working unsubscribe link, and so on.
- **Regulator:** name and link.
- **Checked:** date.

Rules for writing them:

- Write only from the law's own text or the regulator's own page.
- Anything not confirmed goes in `docs/blog-checks.md` and stays off the page.
- Each block ends with "General information, not legal advice."
- Start with the 10 biggest markets:
  - United States (CAN-SPAM, FTC)
  - Canada (CASL, CRTC)
  - United Kingdom (PECR, ICO)
  - Germany (UWG section 7)
  - France (CNIL)
  - Australia (Spam Act, ACMA)
  - India
  - Singapore (Spam Control Act)
  - United Arab Emirates
  - Netherlands

  The other 15 follow later.

---

## 7. Calls to action and tracking

- **Primary button:** `https://app.tryomniscient.com/signup?ref=companies-<slug>&ask=<prompt>`.
  - `ask` is the first example prompt.
  - **App change (small, in the app repo):** sign-up keeps `ask` and opens Ask Otto with it typed in after the
    workspace is made. Otto still asks before it searches, like today.
- **`ref`:** saved on the workspace, so sign-ups can be counted per page.
- **Links into the pages:**
  - The Find leads product page links to the hub.
  - The footer gets "Companies by country" under Resources.
  - Blog posts that name a country link to its page.
- **Watch in Search Console:**
  - Impressions and clicks by folder.
  - Indexed vs not indexed for each page type.
  - Average position for "companies in <country>".
- **Stop rule:** if Wave 1 has under 5,000 impressions a month after 90 days, pause the later waves and look at why.

---

## 8. How it's built

All of it goes in the site repo, except the count job.

| Piece | Where | What it does |
|---|---|---|
| Count job | App repo: worker job `company_counts`, monthly | Runs the MoltSets searches with the server's key, a few per minute. Saves rows to a new `company_counts` table (scope, country, state, industry, facet, value, count, run date). Then publishes `/api/public/company-counts.json` (cached, no login) |
| Country list | `tools/companies/countries.json` | ISO code, slug, name, short name (UK), nationality word, continent, groups, tier |
| Industry list | `tools/companies/industries.json` | Slug, page name, MoltSets filter |
| Wikidata pull | `tools/companies/wikidata.mjs` | Top 25 by employees per country, state and industry, saved to `tools/companies/data/wikidata/<iso>.json` |
| World Bank pull | `tools/companies/worldbank.mjs` | Latest year of each indicator, saved to `data/worldbank.json` |
| Sentences | `tools/companies/sentences.mjs` | The rules in section 4 |
| Page build | `tools/companies/build.mjs` | Writes every page from one template per type. Charts come from `tools/charts.mjs`, styles from `assets/omni.css` plus a small `assets/companies.css`, and the map is drawn at build time |
| Checks | `tools/companies/check.mjs` | Titles 60 or fewer and unique, descriptions 155 or fewer, no empty number, no "·", internal links resolve, text overlap under 70%, `noindex` under the thresholds |
| Sitemap | `tools/layout.mjs` | Writes a separate `sitemap-companies.xml` and lists it in `robots.txt` |
| Refresh | GitHub Action in the site repo, monthly after the count job | Pulls the JSON, rebuilds, runs checks, commits "Companies: refresh <Month Year>", pushes. "Updated <Month Year>" changes only when a count changed |

**Search budget for each refresh**

| Item | Searches |
|---|---:|
| 249 countries × (2 totals + 22 industries + 8 sizes + 7 revenues + 10 seniorities + 12 departments) | 15,300 |
| Industry pages: 900 × (1 + 8 sizes + 7 revenues + 6 seniorities) | 19,800 |
| States: 400 × (1 + 22 + 8) | 12,400 |
| **Total** | **about 47,500** |

- Each search asks for 1 row.
- Industry and state pages refresh every 3 months.
- Country totals refresh every month (about 500 searches).
- Averaged out, that is about 4,000 searches a week.

---

## 9. Before building: open checks

1. **MoltSets' written OK** to publish rounded counts on public pages. Terms 5.5 (no extracting or reselling) and 6.4
   (no competing contact data product) make this a must. Without it, the pages fall back to Wikidata and World Bank
   data only.
2. **MoltSets plan room.** Is the Solo plan's weekly row limit enough for about 4,000 searches a week? Does a
   `limit: 1` search cost 1 row? (check)
3. **`total` is exact.** Some search APIs stop counting at 10,000. Test with the United States, where the count must be
   in the millions.
4. **Filters outside the US.** Do `linkedin_industry` and `state` give counts for Germany, India and Brazil? Test 5
   industries in 5 countries.
5. **Country names.** Find out which country spelling MoltSets takes (for example "Türkiye" or "Turkey", "Côte
   d'Ivoire") and map all 249.
6. **Reaching Wikidata and the World Bank** from the build (query.wikidata.org, api.worldbank.org).

---

## 10. Order of work

| Wave | Pages | Content |
|---|---:|---|
| **0** | 0 | Checks in section 9, count job, data pulls, templates, check script |
| **1** | 33 | Hub, 7 continents, 25 Tier 1 countries, rules for the first 10 countries |
| **2** | about 150 | All other indexed country pages |
| **3** | about 500 | Tier 1 industry pages, 100 a week. Watch indexing before each batch |
| **4** | about 520 | Tier 1 state pages, Tier 2 industry pages, 20 worldwide industry pages |
| **5** | later | "Startups in <country>", once there is a funding data source. Rules for the other 15 Tier 1 countries |

Release slowly on purpose. Many near-identical pages at once can look like scaled content to Google. The overlap check
and the thresholds are there for the same reason.

---

## 11. Monthly cost

| | Beta (50 reps) | Growth (500 reps) |
|---|---:|---:|
| Hosting (static pages on the server we have) | $0 | $0 |
| MoltSets searches (about 4,000 a week, inside the current plan) | $0 (check plan room) | $0 (Team plan room is large) |
| If the Solo plan runs out: a second Solo plan just for the pages | +$27 (check) | n/a |
| Wikidata, World Bank, Natural Earth | $0 | $0 |
| Claude tokens (no AI text on the pages) | $0 | $0 |
| DataForSEO keyword checks, every 3 months | about $0.20 | about $0.20 |
| **Total a month** | **about $0, or $27 if a second plan is needed** | **about $0** |

When this is built, add the page searches to `USAGE` in `scripts/cost-model.mjs` (app repo), run `npm run costs` and
update `docs/costs.md`.
