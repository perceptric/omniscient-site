# Blog: facts to confirm before publishing

Each post marks a price or claim "check" when it couldn't be confirmed on the vendor's own site, or when the vendor's pages disagree. The posts link every price to the vendor's pricing page. Hidden from visitors (docs/ is blocked in .htaccess).

## Omniscient (applies to every post)

- January 2, 2027: every post's Omniscient section was rewritten from `docs/omniscient-facts.md`, which was checked against the app's code, the help docs and /pricing/. Still to confirm:
  - **WhatsApp Business:** posts state it as live, from /product/whatsapp/ and the owner's note of December 28. The app's integrations doc says it waits on Meta's review.
  - **Site pages that disagree with the app:** /product/clean-data/ and /security/ say a merge can be undone, /integrations/ shows a question answered in Slack and says Omniscient never posts on LinkedIn, and /product/mcp/ lists five tools. The app can't undo a merge, doesn't answer in Slack, sends LinkedIn steps on Growth and has more than 80 MCP tools.
  - **Facebook and Instagram lead ads:** built, waiting on Meta's app review, so posts describe the webhook route.
  - **Not settled, so posts make no claim:** whether call note connections count toward the inbox limit, a SOC 2 report, how far back WhatsApp chats go, and direct connections for Xero, NetSuite, Shopify, DocuSign, Google Forms, WordPress.com and Microsoft Bookings.
- Positioning: posts describe Omniscient as an agentic CRM built on Omniscience, the context layer agents query, with Otto answering through skills (see .claude/skills/omniscient-positioning). Deal Room, proposals and Contract Management are gone from every post.
- monday CRM (December 27, 2026): seats are sold in packs of 3, 5, 10, 15, 20, 25, 30, 40 and up (team size menu on monday.com/crm/pricing). Price a team of 4 as 5 seats, 6 to 9 as 10, 12 as 15 and 35 as 40.
- December 27, 2026: /pricing/ now shows Basic $39, Pro $69 and Enterprise $339 a seat a month billed yearly ($47, $83 and $407 monthly), plus leads at $0.04, $0.03 and $0.02 each. The 14-day Pro trial needs no card and includes 300 leads (it was 100 earlier that day). No Free plan. All drafts and docs/blog-prices.md match it. Live posts published before then still show older prices, and three (ai-powered-crm-platforms, omniscient-vs-day-ai, omniscient-vs-lightfield) still say 100 leads.
- December 26, 2026: /pricing/ shows Growth $39, Pro $59 and Enterprise $129 a seat a month billed yearly ($47, $71 and $155 monthly), no Free plan, and a 14-day trial on every plan with no card. The skills and docs/blog-prices.md now match it. The older lines below are history.
- December 19, 2026: Omniscient prices changed to Free (2 people, 10,000 records), Sales $40, Pro $99 and Enterprise on request, per seat a month billed yearly, with no seat discounts. Every post, chart and the positioning skill now use them; team-of-5 totals are Sales $200 and Pro $495. Comparisons that said Omniscient cost less (folk, Attio, HubSpot, the lowest-seat charts) were reworded or re-sorted.

## best-ai-crm (3066 words, 4 visuals)

- Pipedrive: the pricing page still returns 403 and we didn't try to get around it, so its price and free plan stay 'check'. The homepage confirms the AI Sales Assistant, that Nova is in all plans, and the 14-day trial with no card.
- HubSpot: the Starter price ($20, or 'starts at $7' for new customers) and the Professional price ($90 or $100) appear without a billing term.
- Close: the page doesn't say which price is monthly and which is yearly. We read the lower figures ($9, $35, $99, $139) as yearly because annual plans are discounted.
- Day AI: the plan cards don't state a billing term. 'Prices reflect annual billing, paid upfront' sits under the volume table only. Super's unit isn't stated, so the post now says only '$800 a month'.
- Clarify Starter: $50 a month with 5,000 credits. The table shows a 5,000 to 40,000 credit range, but no prices for the higher amounts.
- Salesforce: the trial length isn't stated, so the table says 'Length not stated'.
- folk: the workflow assistant limit (1,500 a month) has no unit, and no free plan is listed.
- Attio: Call Intelligence is named in the Pro plan description. Which plans include it in the comparison table isn't confirmed.
- Day AI: 'nothing went out without your approval' comes from an example on its homepage. The page doesn't say how sending is gated.
- These sibling posts aren't written yet: /blog/attio-vs-hubspot/, /blog/crm-with-automatic-data-entry/, /blog/best-crm-for-startups/. They are the only broken internal links. Every /product/ link works.
- Builder/shared CSS: at 1280px the tools table scrolls sideways by 2px, because its min-width is 720px and its framed box is only 718px inside (blog.css). Not fixed here.

## omniscient-vs-attio (2500 words, 4 visuals)

- The pricing section doesn't say which Omniscient plan includes custom objects (it lists 'Custom fields and saved views' on Pro). The app doesn't gate custom objects by plan in code.
- Omniscient Free seats: docs/pricing.md says a workspace needs a Pro or Business seat before it can add Free seats. index.html doesn't say this, so the post says only 'teammates who only view or log data'.
- Teams transcripts on Starter: the site FAQ and callSync.ts include Teams, but docs/pricing.md lists only Meet and Zoom for Starter.
- Ask Omniscient 'in the seat price': the site says AI is included, but ask.ts has a per-day cap (ASK_PER_DAY, default 50) and docs/pricing.md lists monthly smart-answer pools. The post doesn't claim unlimited answers.
- Attio iOS and Android apps are confirmed only by the footer links on attio.com/pricing, with no plan restriction stated.
- pacing-day.svg: in the browser pass the axis labels went from 15 to 16px and Lunch from 14 to 15px. Wednesday's lunch box is now 43 minutes instead of 40 (13:08, still within the 30 to 60 minute range), and the black marks no longer touch the green profile-view and invitation marks or the lunch boxes. All 720px blog SVGs, on every post, still shrink to about 0.44x on a 375px phone (text about 7px).
- Site build, not fixed: html scroll-padding-top (80px) plus the h2 scroll-margin-top (88px) put a heading 168px down after a contents click, and blog.js marks the active section at 120px, so the contents highlight the previous section.
- Site build, not fixed: '.bl-tools table {min-width:720px}' in a 720px frame with 1px borders scrolls 2px sideways on desktop. 'Keep reading. More on CRM.' shows two LinkedIn posts. The build's word count includes the CSS inside a shot's <style> block.

## best-crm-for-startups (2996 words, 4 visuals)

- HubSpot Sales Hub Starter: the pricing page shows 'Starts at $7/mo/seat' and '$20/mo/seat' with '*Discounts available for new customers only'. It doesn't say which price is monthly and which is yearly billing, or how long the $7 lasts. The post quotes the page as written.
- HubSpot Professional: the card shows $90 and $100 per seat with 'Commit annually' and doesn't label which is pay-yearly and which is pay-monthly. The post says 'starts at $90 per seat a month with a yearly commitment'.
- HubSpot for Startups: the top tier lists 90%, 50% and 25% off over three years, but the FAQ says the discount 'typically' lasts two years. The post and startup-discounts.svg now state both and tell readers to ask which applies.
- Attio for Startups: the eligibility wording conflicts ('must be venture-backed' versus 'venture backed or affiliated with one of our startup partners'), and the FAQ adds signing up within 90 days and incorporation less than 10 years ago. The post now gives both versions. The credit amount isn't stated. The startup-discounts.svg subtitle and its alt text said only 'venture backed'. They now say 'Yearly Pro plan and credits, workspaces up to 10 seats' and leave eligibility to the text.

## best-crm-for-founders (2928 words, 3 visuals)

- Pipedrive: pricing page still returns 403, so its starting price and free plan say check. Homepage facts are confirmed (Nova on all plans, 14 day trial, no card).
- HubSpot: Sales Hub Starter shows $20 next to a '$7 starts at' price marked 'for new customers only'. The page doesn't say how long the discount lasts.
- Day AI: $24 and $60 are shown under 'prices reflect annual billing, paid upfront', and the page meta gives Professional at $75 a month. But the FAQ says to contact Day to set up yearly billing.
- folk: the pricing FAQ mentions a free plan with no details, so the table says 'Not listed'.
- Omniscient: the site pricing says teammates who only view or log data are free, but doesn't say this needs a Pro or Business seat. The app (plans.ts freeSeats: pro, docs/pricing.md) requires one, and the post says so.

## best-crm-for-b2b-saas (2987 words, 4 visuals)

- Pipedrive prices: the pricing page still returns 403. I removed the unverified $14 to $79 range. The tools table shows 'check', and the post sends readers to Pipedrive's pricing page.
- Pipedrive built-in outreach is unconfirmed, so the comparison table shows 'check'.
- Pipedrive's 14-day trial with no card comes from a search summary of Pipedrive's homepage. I couldn't open that page directly.
- HubSpot Sales Hub Starter: the page shows $20 and 'starts at $7' without saying which billing period each is. The $7 is marked 'Discounts available for new customers only'.
- HubSpot Professional: the page shows $90 and $100 without billing labels. The post now says only 'starts at $90' plus the required $1,500 onboarding fee.
- HubSpot sequences and forecasting rows have no tier labels. The table says 'Email sequences (check tier)', and I removed the claim that Professional adds custom forecasting.
- Day AI: the price table says 'Prices reflect annual billing, paid upfront', but the FAQ offers a 20% annual discount through sales. So it's unclear whether $24, $60, $200 and $800 are yearly or monthly prices.
- Salesforce: the pricing page doesn't state a free trial length. The table says 'Length not stated'.
- Freshsales: the page's meta description mentions a free plan, but no plan card is free. The table says 'Not listed'.

## crm-with-automatic-data-entry (2995 words, 3 visuals)

- Pipedrive price: pipedrive.com/en/pricing and /pricing both returned 403 to WebFetch on Nov 3, so the tools block still says 'check' and the body links to the pricing page. Nova, the 14-day trial and the five email accounts come from the homepage.
- HubSpot Sales Hub Starter: the page says 'Starts at $7/mo/seat', also shows $20 without a label, and has a footnote saying discounts are for new customers only. The post gives both prices and the note. It doesn't say which price is the regular one.
- HubSpot Professional: the post uses the page's 'Starts at $90/mo/seat'. The page also shows $100 without saying which billing period it belongs to.
- HubSpot and Salesforce call notes: the pricing pages list transcription hours (HubSpot) and Conversation Intelligence and Activity Capture (Salesforce), but don't show which plan includes them. The comparison table still says 'check' for both.
- Coffee: the pricing table doesn't show which tiers include automatic contact and company creation. The post takes that feature from the homepage and doesn't name a tier.
- Attio: the per-tier checkmarks for Call Intelligence and Ask Attio didn't come through, so the post says Call Intelligence is on Pro, as Pro's plan card lists it.
- Copper: neither the homepage nor the pricing page mentions AI meeting notes. The table says 'Not listed' and the body names both pages. A notetaker may still exist somewhere else on Copper's site.
- Lightfield Starter's 'up to 3 seats' and Pro's capture-seat sync come from the pricing page and its FAQ, read through WebFetch's summary.
- Omniscient free seats: the app code (plans.ts NEEDS.freeSeats = pro) and docs/pricing.md say free seats need a Pro workspace. The site's pricing section doesn't say this. The post now says 'on a Pro workspace', and index.html may need the same line.

## attio-alternatives (2954 words, 3 visuals)

- Nov 15 voice pass (blog-voice skill): research dates and unconfirmed details moved out of the post. Assumed wording to confirm: Affinity sells through a demo ('Demo instead', 'Talk to sales'); tools with no listed free plan show 'Trial instead'.

- Pipedrive: pipedrive.com/en/pricing still returns 403 to our reader. Every plan price stays 'check' in the tools table, and so does its free plan in the comparison table. Search snippets show $14, $39, $59 and $79 per seat billed annually, but we couldn't confirm these on the page itself.
- HubSpot: Sales Hub Starter shows 'starts at' $7 per seat for new customers next to $20, and neither has a billing label. The pricing page's Sequences row doesn't say which plan each value belongs to. HubSpot's own Sales Hub pricing guide (blog.hubspot.com, updated 09/09/26) lists sequences for Starter as 'None', so the post now says sequences start on Professional and cites that guide.
- Close: each plan shows two prices ($9/$19, $35/$49) with no monthly or yearly label, so the post says 'depending on billing'.
- Attio: 5,000 extra workspace credits show $70 and $85 with no billing label, so the post says 'depending on billing'. The page doesn't say whether the email limits (200 on Free, 1,000 on Plus) count per user or per workspace.
- Twenty: the page gives only yearly prices ($9 and $39). It shows no monthly price and names no license.
- folk: the Workflow Assistant limit (1,500 a month on Standard) has no unit. The page mentions a free plan only in its cancellation FAQ, so the comparison table says 'Not listed'.
- Clarify: the page mentions no free trial. Starter says 5,000 credits but its table shows 5k to 40k. The 30 credits per meeting summary comes from an FAQ example, and the post says so.
- Affinity: its pricing page mentions no free trial.
- Import shot: the counts (1,240 accounts and so on) are made up. Labels, tab order, status tag and count wording match ImportsDialog.tsx.

## hubspot-crm-alternatives (2965 words, 4 visuals)

- Pipedrive plan prices: pipedrive.com/en/pricing returned 403 again on Nov 3, 2026, so the tools table still says 'check'
- Pipedrive: whether a free plan exists and which plan email sequences start on are not confirmed ('check' in the comparison table)
- Zoho CRM: the pricing page doesn't say which plan has cadences or sequences, or how long the trial lasts. Prices of $14/$20 and $23/$35 were confirmed in Zoho's own pricing data file (zohowebstatic crm-pricing-val.json), because the page fills them in with JavaScript
- HubSpot Starter: the page shows a $20 price and a 'starts at' $7 (new customers only) without saying which billing each one goes with. HubSpot's pricing guide gives other figures
- HubSpot Professional: $90 sits next to 'Commit annually', and an unlabeled $100 is also shown. Only the HubSpot guide says $90 is the yearly price
- HubSpot calling minutes (500 Starter, 3,000 Professional): the page doesn't say whether they are per seat or per account
- HubSpot: no free trial of the paid plans is mentioned on the pricing page
- EngageBay: the first price block labels Basic $14.99 'per user/month, paid yearly' next to the Monthly toggle, while the yearly tab shows $13.79
- Freshsales: a free plan appears only in the page metadata, with no limits. Monthly prices sit behind a toggle and aren't in the page source
- folk: a free plan is mentioned in the page title and FAQ, but no free tier or limits are listed
- Import shot numbers (portal 48291, 1,180 accounts, 3,402 contacts, 615 leads) are example data, and the alt text says 'An example'
- Sibling links /blog/attio-vs-hubspot/ and /blog/omniscient-vs-hubspot/ have sources in blog/_src but aren't built yet. They only resolve after the final --all build

## pipedrive-alternatives (2996 words, 3 visuals)

- Pipedrive prices: pipedrive.com/en/pricing still returned 403 on Nov 3, 2026, so the post gives no Pipedrive prices. Plan limits come from its help center articles (updated Sept 3 and Sept 23, 2026). Growth's '50 reports' isn't labeled per user or per company.
- Zoho CRM USD prices: the comparison page shows only INR, so the tools table says check. The homepage says 'flexible free trial' with no length, and the flattened table doesn't show which edition has the Sales Navigator integration.
- HubSpot: the pricing page doesn't label which of $7/$20 (Starter) or $90/$100 (Professional) is monthly. 'Sequences under Professional and Enterprise' comes from reading unlabeled comparison columns.
- Close: each plan shows two prices ($9/$19 Solo, $35/$49 Essentials, $99/$109 Growth) and the page doesn't say which is yearly. The post says so.
- monday CRM: $12/$17/$28 sit next to crossed-out $18/$25/$41 with no billing label. The toggle says yearly saves 33% but the FAQ says 18%. The post gives no savings figure.
- Pipedrive has no native LinkedIn feature: this is inferred because LinkedIn isn't in its homepage's visible text or its plans article. LinkMatch (Logical Pure Minds) is confirmed on its Marketplace listing.
- Omniscient free teammate seats: the site pricing says teammates who only view or log data are free, but the app (src/lib/plans.ts, NEEDS.freeSeats) gates free seats at Pro. The post follows the site, so confirm which is right.
- Omniscient Starter vs Pro: the site and src/lib/plans.ts put the pipeline board and field filling ('Fields filled with proof', NEEDS.fields) on Pro. The post now says the board and Otto's field rules come with Pro. The tools table still pairs 'A CRM that fills itself in' with the $19 Starter price, so confirm that wording is acceptable.

## folk-crm-alternatives (2936 words, 4 visuals)

- Pipedrive: the pricing page still returns 403, so its plan prices, whether it has a free plan and where email sequences start stay marked check. The plan names (Lite, Growth, Premium, Ultimate) come from Pipedrive's pricing help article dated Sep 3, 2026.
- HubSpot: the pricing page shows $7 and $20 for Starter, and $90 and $100 for Professional, without saying which is yearly. The post now says 'starts at' and dropped the unconfirmed 'yearly commitment'. HubSpot's knowledge base confirms that sequences start on Professional, at 500 emails a day per seat.
- Attio: the Pro card names 'Call Intelligence & sequences', but the comparison table's checkmarks didn't load. It isn't confirmed that Plus has no sequences.
- Nimble: email sequences are listed among Nimble's features, but the pricing page doesn't say whether the one plan includes them.
- Copper: the pricing page doesn't say which plans include Gmail and Calendar sync. 'Start free, no credit card' gives no trial length.
- folk: the post says we didn't find automated LinkedIn invitations or LinkedIn sequence steps. That is an absence claim. We checked the pricing page, the folkX page and the help articles on sequences and message templates.
- folk: the pricing page doesn't explain whether 'Interactions sharing: last 30' is per contact or per workspace, or what kind of account 'Accounts sync 1/member' means.
- folk export: the post says 'a few fields stay behind'. The help article lists contact custom field, strongest connection and people in the company view, and it is dated only 'updated over a week ago'.
- Omniscient: the homepage says teammates who view or log data are free. docs/pricing.md and plans.ts (NEEDS.freeSeats = pro) say Free seats need a Pro or Business seat.
- Omniscient import shot: the names, rows and the 312 count are sample data in a mock of the real ImportDialog. The Company to Skip and Job title to Title matches are drawn as if the user picked them.
- Omniscient import shot: in the app's ImportDialog, guess() matches a 'Company' header to Name on a people import, so the shot's Company to Skip is something the user would change by hand. The shot also leaves out the dialog's last line, 'Need another field? Add it from any record page with Add field, then import again.'
- Salesflare: the pricing page doesn't say whether LinkedIn messages sync into the CRM. The post tells readers to test it.

## salesforce-alternatives-for-startups (2996 words, 4 visuals)

- Pipedrive: plan prices (Lite, Growth, Premium, Ultimate) and whether there's a free plan. pipedrive.com/en/pricing still returns 403 to our reader, so the tools block and the table say "check". The 14 day trial with no card and Nova on every plan are confirmed on Pipedrive's homepage.
- HubSpot: free trial length. Sales Hub's pricing page doesn't state one, so the table says "check".
- HubSpot for Startups: the funding tier lists 90%, 50% and 25% off over three years, but the FAQ says the discount lasts "typically two years". The post tells readers to confirm the third year.
- Salesforce Launchpad: the startups page says it adds "exclusive discounts and implementation support" for venture backed startups but gives no amount. The post gives no figure.
- Zoho CRM: the per user prices (Standard $14 yearly or $20 monthly, Professional $23 or $35) come from Zoho's pricing data file (crm-pricing-val.json), not the page text. The trial length isn't stated.
- Close: the pricing page doesn't say which of each plan's two prices is yearly and which is monthly, so the post shows both.
- Twenty: monthly prices aren't listed. Only $9 for Pro and $39 for Organization, billed yearly, are confirmed.
- Attio: the pricing text runs the figures together, and we read them as Plus $44 monthly or $35 yearly and Pro $99 or $79. The 14 day Pro trial is in the FAQ. "No credit card" comes only from the page header, so the table no longer says "no card".

## attio-vs-hubspot (2500 words, 4 visuals)

- HubSpot shows Sales Hub Starter at $7 a seat billed yearly and $10 monthly for new customers, against a listed $20. HubSpot doesn't say how long the discount lasts. Its CRM pricing page only says 'Select offers available for a limited time'.
- Attio's extra workspace credits are written as '$70 billed yearly, or $85 monthly'. The page shows both prices without labelling them. We matched them to billing periods by the Monthly/Annual toggle order, which follows the same pattern as its seat prices ($44/$35).
- HubSpot custom objects on Enterprise come from hubspot.com/products/crm (Smart CRM Enterprise). The Sales Hub pricing page doesn't say whether Sales Hub Enterprise alone includes them.
- Attio's Chrome extension saving LinkedIn profiles as records rests only on a 2023 changelog entry. Its current help page doesn't mention LinkedIn, and the post now says so.
- Attio's help page says credits renew monthly, but neither it nor the pricing page says whether unused credits carry over. The post says rollover isn't stated.
- HubSpot Notetaker on Starter: the Sales Hub pricing table and the Notetaker product page list Starter, but the 'Notetaker best practices' help page (updated October 1, 2026) lists only Professional and Enterprise.

## omniscient-vs-hubspot (2492 words, 4 visuals)

- HubSpot Starter price: the pricing page card shows both 'Starts at $7/mo/seat' and '$20/mo/seat' under '*Discounts available for new customers only', with no monthly or yearly labels. HubSpot's own pricing guide (updated 09/09/26) says $9 a year or $15 a month, which conflicts. The post says 'from $7 per seat a month (check)' and tells readers to confirm their price with HubSpot.
- HubSpot trial: no Sales Hub trial appears on the pricing page. Third-party sites mention 14-day trials, mostly for Marketing Hub Professional. The post only says 'None shown on the pricing page'.
- Omniscient migration: the site says 'we migrate ... for you' but gives no price, so the post lists the onboarding fee as 'No fee listed'.
- Omniscient call recording add-on: the site says '$25 per seat' without saying whether that is per month. The post repeats the site's wording.
- LinkedIn Sales Navigator Advanced Plus price: not stated in the post. The post only calls it a separate subscription.

## Nov 15, 2026 voice pass (all posts, blog-voice skill)

Research narration, dates and unconfirmed details were taken out of the posts and their charts. What was dropped or assumed, to confirm or restore as plain facts:

- All posts: "read on November 3", "we haven't run every CRM", and "Pipedrive's pricing page didn't load / blocked our reader" are gone. Each post keeps one line: "Prices are from each vendor's site in November 2026." Chart footnotes now say "Plans as of November 2026."
- Table wording assumed everywhere: "Trial instead" where no free plan was confirmed, "Free plan instead" where no trial was confirmed, "Talk to sales" or "Demo instead" where a vendor sells through sales (Affinity, Salesforce call notes in crm-with-automatic-data-entry).
- Tool names: the build now links each tool's first mention in its section to the domain in the ```tools block. Deeper links that sat on names moved onto facts (Dynamics 365, Zoho CRM, monday CRM, Freshsales). monday CRM's name now links to monday.com rather than monday.com/crm.
- best-ai-crm: Pipedrive's $14 / $39 / $79 were kept although its price is unconfirmed elsewhere. Salesforce "30 day trial, no card" here conflicts with "trial length not stated" in the b2b-saas post.
- best-crm-for-b2b-saas: dropped Day AI "no free trial", Zoho trial length, monday CRM AI plan prices and its two different yearly discounts, Salesflare product usage and renewal tracking.
- best-crm-for-founders: dropped Day AI and Clarify "no free trial", Salesflare "no call recording".
- crm-with-automatic-data-entry: dropped Salesflare and Copper "no call recording / AI meeting notes", folk "no notetaker", Clarify "no approval step", Day AI and Affinity "no free trial". New cells to confirm: HubSpot call notes "Notetaker on Sales Hub Starter" (from the startups post), Copper "Meetings logged as you work", folk "Follow up and recap assistants".
- hubspot-crm-alternatives: dropped Nutshell forecasting, Salesflare AI features, Copper trial length and onboarding fee, Less Annoying CRM AI/sequences, HubSpot trial, Pipedrive free plan and sequences tier, Zoho trial length and sequences tier. folk and Freshsales free plans now read "Trial instead".
- salesforce-alternatives-for-startups: dropped the Launchpad discount size, Copper trial length, Freshsales "annual prices only" (conflicts with the Pipedrive post's monthly prices $11 / $47 / $71) and Nutshell forecasting.
- attio-vs-hubspot: dropped the "Fees you pay once", "Emails a month" and "Calling" rows where one side was unknown (HubSpot's fees, Attio's email caps and HubSpot's calling minutes stay in the text). HubSpot per-seat AI credits now read "Shared pool instead".
- omniscient-vs-attio / omniscient-vs-hubspot: still say "no mobile app"; omniscient-vs-hubspot says Ask Otto has "a daily limit on questions for each person". Neither is on the approved positioning list.
- Copper's trial is "14 days" in the Pipedrive post and unstated in the others.

## attio-review (2141 words, 4 visuals)

- Attio moved to workspace pricing: each paid plan has a workspace price that includes the first user, plus a price per added user. The plans are now Free, Plus, Pro and Ultra (Enterprise is gone). The page prints two prices side by side with no labels. The post treats the lower one as yearly billing (Plus $40 and $35, Pro $100 and $79, objects past 12 at $400, monthly $50 and $44, $125 and $99), which matches "Save 20% with annual billing". Confirm the labels.
- Ultra: "$1,000 a month, includes 5 users, annual billing", added users $189. No monthly price. Governance add-on is $30 per user a month billed yearly, with no monthly price given.
- G2 returned 403, so the post has no rating block.
- Startup program: the FAQ now says "incorporated less than 5 years ago". best-crm-for-startups says 10 years, so that post needs updating. omniscient-vs-attio, attio-alternatives and attio-vs-hubspot still show Attio's old per-user prices and Enterprise plan.
- The SQL-in-workflows row on the pricing table reads oddly for Free, so the post leaves it out.

## agentic-crm (2065 words, 4 visuals)

- Day AI: the plan cards show $24, $60, $200 and $800 with "Prices reflect annual billing, paid upfront" under the volume table, and the FAQ talks about annual billing with a 20% discount. The post says "agents from $24 a month" with no billing term. The homepage "Want a free month?" banner isn't explained, so the post leaves it out.
- Lightfield: lightfield.app now redirects to lightfield.com. The post uses lightfield.com.
- HubSpot: Agent Hub is "included in all Starter, Professional, and Enterprise editions", but the page doesn't map each agent to a plan or list credit amounts, so the post names no plan per agent and gives no price. The page no longer explains Breeze, so the post doesn't use the name.
- Salesforce: no separate price for the SDR or Sales Coach agents. The post gives Foundations ($0) and Flex Credits ($500 per 100,000, 20 credits per action) only.
- Attio: the custom agents page names no plan or credit cost, so the post links to Attio's pricing for prices.
- Salesforce homepage screenshot: salesforce.com returns a bot wall (403) to tools/shot-tools.mjs, also with --wait 8000, so its numbered section shows the logo with no screenshot.

## attio-pricing (1833 words, 4 visuals)

- Attio's pricing page still shows two prices per plan with no labels. The post reads the lower one as yearly billing, which matches "Save 20% with annual billing" and the FAQ's labelled credit-pack prices.
- Not stated by Attio, so left out: taxes, whether users added mid-cycle are prorated (the FAQ covers plan upgrades), whether guests or viewers are free, Call Intelligence and sequence limits, and whether the trial needs a card.
- attio.com/help/reference/billing-and-plans returns 404. The post links the credits guide instead.
- Copper: no trial length is stated, so the table says "Free to start, no credit card".
- folk and HubSpot were left out of the comparison: folk's page doesn't label which price is yearly, and HubSpot shows $7 and $20 for Starter (and $90 and $100 for Professional) without saying which billing each is. Pipedrive's pricing page still returns 403.

## hubspot-crm-review (1882 words, 5 visuals)

- HubSpot's pages disagree on Starter and Professional prices. The Sales Hub pricing page shows Starter "starts at $7" and "$20", and Professional "starts at $90" and "$100", with no label tying either figure to monthly or yearly billing, and a footnote that discounts are for new customers only. The CRM page shows Starter from $15, Professional from $50 and Enterprise from $75. The Sales Hub product page shows Starter "$10 $20" and Professional from $100. The post says Starter from $20 with lower prices for new customers, and Professional $90 to $100 by how you pay.
- Sequences on Starter: the Starter cell in the pricing table is a checkmark or blank that didn't come through as text. The post says sequences start on Professional, as HubSpot's own Sales Hub pricing guide said earlier (see attio-alternatives).
- Custom objects on Enterprise, Notetaker by plan, and the plans for the Prospecting, Data and Customer agents are checkmark-only, so the post names no plan for them.
- Free CRM: the 1,000-contact limit came from a page summary only, so the post leaves it out. HubSpot Credits on Free are not stated.
- HubSpot for Startups: the page doesn't say which products or tiers the 90% first-year discount covers, so the post says "90% off the first year" only.
- G2 was not read today, so there is no rating block.

## Listicle guideline rework (November 23, 2026): all 10 list posts and the agentic-crm tool list

Prices now come from docs/blog-prices.md (checked November 20 to 23). Ratings are the Capterra scores the posts already had; tools without one show "Not rated". G2 blocks our reader.

- Salesforce: salesforce.com returns a bot wall to tools/shot-tools.mjs (also with --wait 8000), so its entries show the logo with no screenshot. The build warns about this on 5 posts.
- Pipedrive and Zoho CRM: their pricing pages can't be read (403, and figures drawn by script), so entries give the free plan where one exists and link "See pricing". Old figures ($14 to $79 for Pipedrive, $14 to $52 for Zoho) are gone.
- Breakcold: every page on breakcold.com returns 404, so it was removed. folk-crm-alternatives now lists Less Annoying CRM in its place, using facts from the HubSpot and Pipedrive posts.
- Prices dropped because the sheet doesn't have them: HubSpot's "$7 for new customers", Salesforce Agentforce for Sales ($125), Close call rates, Freddy AI Agent ($49 per 100 sessions), Nutshell add-ons, Twenty and folk monthly figures, Lightfield extra capture seat, EngageBay Growth and Pro.
- Changed to match the sheet: Clarify Starter is $50 a month for the workspace (was $40 yearly), Nimble $29.90 / $35.90 (was $24.90 / $29.90), Freshsales trial 14 days (was 21), Dex trial 7 days with a card (was 6), Lightfield Growth $2,999 (was $1,999), Attio Plus "$40 for the workspace and first user, then $35".
- HubSpot for Startups: today's page says 90% off the first year for Seed and Series A founders and gives no later-year figures. The old 90%/50%/25% chart in best-crm-for-startups was redrawn with first-year figures only.
- Reused from earlier November posts, not re-read this week: monday CRM's 3-seat minimum and 14-day trial (hubspot-crm-alternatives says 14 days), Salesforce's 30-day trial, Close Auto Updates on Growth, Freshsales chatbot sessions over 500, Day AI campaign tools on Executive, Dynamics agents on Copilot Credits, Attio Call Intelligence on Pro, Affinity selling through a demo.
- Soft scope cons (comparisons, not hard gaps) on Day AI, Freshsales, Copper, EngageBay and Zoho. Each con is true, but a few competitors have one concrete gap con plus a comparison.
- Omniscient details dropped because they aren't in the positioning skill: the 60% and 85% confidence rules, Gmail tab and Outlook filters, the do-not-track list, meeting checks every 30 minutes, the "Quote may not match" label, round-robin lead assignment.
- Unused images left on disk: crm-by-channel.svg (founders), crm-by-stage.svg and import-order.svg (startups), seat-prices.svg (folk), email-checks.svg, what-fills.svg and fill-a-field.svg, import-map.svg and import.shot.html (HubSpot alternatives), import.svg (Pipedrive), capture.shot.html (B2B SaaS).
- The builder has no byline, so posts carry no author line yet.

## Full guideline pass (November 23, 2026): every published post

- Cons now follow the guideline's rules: no numbers, no other tool named, hedged. About 85 cons were reworded so the fact stays true without the figure (for example "Professional may add a one-time onboarding fee").
- Every CTA link carries utm_source=article (the ```try buttons, the 👉 links and the ```cta "Start free" button, with utm_medium set to the post's slug).
- Versus posts now use Attio's workspace pricing and HubSpot's "from $20" and "$90 to $100". Left out because the price sheet doesn't have them: Attio credit packs, HubSpot Revenue Hub, smart properties and credit prices, Sales Navigator, lemlist and HeyReach prices, Omniscient plan gating for dashboards and notes.
- omniscient-vs-hubspot setup.svg said HubSpot Professional needs "a yearly commitment, even paid monthly". HubSpot's page shows Pay Monthly, Commit annually and Pay Annually options without making this clear, so the chart now shows the seat price instead.
- No byline yet: the builder has no author line, and the guideline's "Blog / Guides" breadcrumb and "Book a demo" header button aren't built either.
- Featured images now carry a headline card (post kind, year, short title) with the logo art on the right.

## what-is-an-ai-crm (2284 words, 5 visuals)

- HubSpot's pricing page returned only its title today (likely drawn by script), so HubSpot was left out of this post's list.
- Attio's page shows each plan's two prices with no labels again. The post keeps the yearly reading from docs/blog-prices.md ($40 then $35, $100 then $79).
- Zoho CRM paid prices still don't load, so the entry gives the free plan and "See Zoho's pricing".
- Salesforce has no homepage screenshot (bot wall), so its entry shows the logo only.
- Tool facts (Agentforce, Zia Agents, Day AI approval trail, Lightfield capture seats, Clarify recording) come from best-ai-crm and agentic-crm, checked earlier this month. Prices were re-read today.

## close-crm-review (1870 words, 5 visuals)

- Close's homepage says "4.7 rating across 2,000+ G2 reviews", but G2 itself can't be read from here, so the post has no rating block.
- Close's /features page returned the homepage, so the per-plan features come from the pricing page's tables.
- Not stated by Close, so left out: per-message SMS prices, per-country call rates beyond "around $0.02 a minute", and the price of extra AI credits.
- Agents are marked "in beta" on Close's site, with the Voice Agent live; the post says Close "offers AI Agents" and names the Voice Agent as live.

## copper-crm-review (1832 words, 5 visuals)

- Copper's pricing page doesn't state a trial length ("Start free, no credit card required"); its homepage FAQ says every plan starts with a 14-day free trial, so the post uses 14 days.
- The pricing page's feature matrix lost its tier checkmarks, so the post names a plan only for features in each plan's bullet list. Tiers for the AI email tools, email tracking, Okta single sign-on and custom fields aren't stated.
- Copper's Gemini features are described in a blog article with no plan or price, so the post leaves them out. The homepage's "Capterra 4.4" and "G2 Leader" badges aren't used, since G2 can't be read here.
- No seat limits or add-on prices are stated. Personal onboarding and premium support are "for eligible Business & Professional annual tier accounts".

## hubspot-crm-pricing (1707 words, 5 visuals)

- HubSpot's Sales Hub page loaded today but its flat text doesn't tie each price to a billing option: Starter shows "$7" and "$20" with "Pay Monthly", "Commit monthly" and "Pay Annually", and Professional shows "$90" and "$100" with "Pay Monthly", "Commit annually" and "Pay Annually". The post says Starter "from $20, lower for new customers" and Professional "$90 to $100, by how you pay".
- The price of extra HubSpot Credits came only from a page summary ($0.010 each), so the post leaves it out.
- Plan markings for Notetaker, meeting prep, Deal Summaries and similar features are checkmarks that don't come through as text, so the post doesn't name a plan for them.
- The team-of-5 chart uses each plan's lowest seat price: HubSpot's lowest listed figure for Starter ($20) and Professional ($90), and yearly prices for Omniscient, Close and Copper. Close's and Copper's prices are from their pages read on November 25 and 26.

## folk-crm-review (2026-11-28)
- folk.app/pricing shows a "Pay yearly −20%" toggle but the page text doesn't say whether $24 and $48 are the yearly or monthly view. Post gives the prices with no billing term and says folk offers a yearly discount.
- "5,000+ companies" is folk's own homepage claim, worded as "folk says".
- Homepage says "30+ integrations" while pricing says "5,000+ integrations" on Premium. Post names Zapier and the API only.

## ai-native-crm (2026-11-29)
- Attio's page text merges the monthly and yearly figures ($50/$40, $125/$100, $44/$35, $99/$79). Post uses the yearly figures from the price sheet, matching "Save 20% with annual billing".
- Day AI card prices have a Monthly/Annual toggle; the volume table says prices reflect annual billing, so the post labels them billed annually. Trial length not stated.
- Lightfield and Day AI don't say they were built from scratch. Lightfield calls itself an AI-native CRM; the post describes the others by what they do.
- No G2 ratings read today, so every tool shows "Not rated".
- Clarify's Starter annual price isn't stated; the post gives $50/month, billed monthly or annually.

## pipedrive-review (2026-11-30)
- pipedrive.com/en/pricing returns 403 to our reader, so the post gives no prices and links to the pricing page. Plan names, features and limits come from Pipedrive's help center (plan features and "What's new in Pipedrive plans" articles). No team-of-5 cost chart for the same reason.
- Ultimate's per-user lead and deal limit isn't listed in the help article, so the plans chart shows its custom field limit instead.
- No G2 rating read today, so the post shows none. Pipedrive's features page shows Capterra 4.5 and G2 4.2.
- "100,000 companies in 179 countries", Nova "included in all plans" and the AI Sales Assistant's deal predictions are from pipedrive.com/en.

## folk-crm-pricing (2026-12-01)
- Billing labels resolved: folk.app/pricing price data shows Standard $24 yearly / $30 monthly ($288 a year) and Premium $48 yearly / $60 monthly ($576 a year). The price sheet is updated. The folk review and folk alternatives posts still give $24 and $48 with no billing term, which is still correct.
- Attio's monthly vs yearly pairing is read from the page order and its "Save 20%" note; the post uses the yearly figures ($40 and $100 with the first user, then $35 and $79).
- No tax note: folk's page doesn't say whether prices include tax.

## attio-alternatives refresh (2026-12-02)
- Every price re-checked on the vendor's site today. Changes: folk now shows billing labels ($24 and $48 billed yearly, $30 and $60 monthly), and monday CRM renamed Enterprise to Ultimate. All other prices unchanged.
- Ratings couldn't be re-read today: Capterra and G2 both return 403 to our reader. The existing Capterra scores stay, as the owner chose on Nov 23.
- Pipedrive pricing still returns 403, so the post keeps "See Pipedrive's pricing".
- Attio's and monday's monthly vs yearly pairs are read from page order and their "save 20%" and "save 33%" notes.

## lightfield-crm-review (2026-12-03)
- Workspace credit amounts for Pro, Growth and Enterprise and the overage rate aren't stated on lightfield.com/pricing, so the post gives none.
- Lightfield's help docs are mostly text; the workflow image is from docs.lightfield.app, and the target accounts and Ask Lightfield images are from the product views on lightfield.com. The page doesn't say whether the accounts shown are real customers.
- "5,000+ companies" and the $47M Series A led by a16z are Lightfield's own claims on its site.
- No G2 rating read today (G2 blocks our reader), so the post shows none.

## monaco-crm-review (2026-12-04)
- Monaco lists no plan tiers or per-month prices: only the $10,000 upfront commit (1,000,000 credits at one cent) and usage billing after. Credit costs per agent action aren't stated, so the post gives none.
- No free trial is mentioned on monaco.com; the post says Monaco starts with a demo.
- No help or docs site is linked, so both product images are from monaco.com (product and home pages). The page doesn't say whether the accounts shown are real customers. A video still with a person's face was left out.
- No customer count or funding amount is stated; the post names investors from the company page only. "$40M Series A" appears only in customer quotes and is left out.
- No G2 rating read today (G2 blocks our reader).

## pipedrive-pricing (2026-12-05)
- pipedrive.com/en/pricing and /en-gb/pricing return 403 to our reader, so the post gives no Pipedrive prices and links to the pricing page. Search snippets show $14, $39, $59 and $79 per seat billed annually and "save up to 42%" on yearly billing, but captures disagree and we couldn't confirm them on Pipedrive's page.
- Plans, limits, top-ups, AI by plan, Smart Docs and Campaigns come from Pipedrive's help center (new-pipedrive-plans, usage-limits-in-pipedrive, automation-limits, top-ups, pipedrive-ai, sales-documents-esignatures-beta, campaigns-by-pipedrive), updated Sept to Oct 2026. The 14-day trial with no card is from pipedrive.com/en.
- Not confirmed, so left out: whether Pipedrive has a free plan, top-up prices, Campaigns and Smart Docs add-on prices, whether LeadBooster and Web Visitors are still sold as add-ons on Lite and Growth, and whether enrichment credits reset monthly.
- No G2 rating: G2 blocks our reader.
- Other CRM prices read today on attio.com/pricing, close.com/pricing and folk.app/pricing.

## day-ai-review (2026-12-06)
- Prices, plans, the feature table, volume discounts and the FAQ read today on day.ai/pricing. Features from day.ai, day.ai/ai-agents, day.ai/integrations and day.ai/mcp, read today.
- Billing term: the volume table says "Prices reflect annual billing, paid upfront" and the plan cards have a Monthly/Annual toggle, but the FAQ says annual billing comes with a 20% discount set up through Day AI. The post labels $24, $60, $200 and $800 as billed annually, as earlier posts do. Monthly prices are left out.
- Left out: the homepage "Want a free month?" offer (terms not explained) and any free trial length (not stated).
- No G2 rating: G2 returned 403 to our reader.
- Team of 5 bills are worked out from the per-agent prices: 1 Professional + 4 Turbo = $156, 5 Professional = $300, 5 Executive = $1,000.

## omniscient-vs-folk (2026-12-07)
- folk prices re-read on folk.app/pricing today: Standard $24 and Premium $48 per user a month billed yearly, Enterprise from $80 (yearly only), "Pay yearly −20%". The monthly figures ($30 and $60) sit behind the page's billing toggle and weren't in today's page text, so the post gives yearly prices and the 20% saving only.
- No G2 rating: g2.com returned 403 to our reader today. folk's own page shows "4.5 on G2", which the post doesn't use.
- folk's call recording runs from its mobile app ("Call from the mobile app"); the post says so. Which phone numbers and countries it supports isn't stated.
- Omniscient's move-from-folk steps use the CSV import shown in folk-crm-alternatives (import.shot.html). folk isn't one of the one-click importers (HubSpot, Salesforce, Attio, Pipedrive).
- Omniscient's mobile app and WhatsApp sync are left out of the comparison because they aren't in the positioning skill.

## omniscient-vs-pipedrive (2026-12-08)
- pipedrive.com/en/pricing still returns 403 to our reader, so the post gives no Pipedrive prices, links to the pricing page and has no team-of-5 cost chart.
- Plans, limits, AI by plan and Campaigns (paid add-on) read today on Pipedrive's help center: new-pipedrive-plans and pipedrive-ai (updated Sept 3, 2026), usage-limits-in-pipedrive (updated Oct 12, 2026), campaigns-by-pipedrive (Sept 3, 2026). Leads and deals limits are "per company, N x seats", shown in the post as per seat.
- From pipedrive.com/en today: 100,000+ companies in 179 countries, 500+ integrations, 14-day trial with no credit card, two-way email sync with up to five accounts, Nova meeting intelligence "included in all plans, at no additional cost", the AI Sales Assistant's win and loss predictions. "Pipedrive MCP" appears in the site's features menu; its feature page returned 404, so the post only names it.
- The Pipedrive screenshots are the help-center images saved for pipedrive-review.
- Whether Pipedrive has a free plan isn't confirmed, so the post says only that every plan starts with a 14-day trial.
- No G2 rating: g2.com returned 403 to our reader today.

## best-ai-crm refresh (2026-12-09)
- No ratings: g2.com returned 403 to our reader today, so every rating block and the table's Rating column came out (the old scores were Capterra's).
- Salesforce: the editions and prices come from the page data on salesforce.com/sales/pricing (Free Suite $0, Starter Suite $25, Pro Suite $100, Core $195, Advanced $395, Max $550). Enterprise is now called Core. The billing period for each edition wasn't in the page text, so the post gives prices without "billed annually". Its screenshot couldn't be taken (bot wall, 403), so its entry keeps the logo only.
- Lightfield: the pricing page now shows Pro ($999 a month for the workspace, billed annually) and Growth ($2,999); Pro says "Includes everything in Starter", but no Starter price was on the page today, so the $89 Starter line and the "14-day free trial on Starter" pro came out.
- Clarify: Starter is now $40 a month for the workspace, billed annually ("Save 20%"); the monthly price behind the toggle wasn't in the page text.
- Pipedrive: pipedrive.com/en/pricing returned 403, so the post keeps "See Pipedrive's pricing".
- Re-read and unchanged: HubSpot, Microsoft Dynamics 365 Sales, Attio, Day AI, Zoho CRM, monday CRM, Freshsales, Close, folk.

## Salesforce Review (2027): Is It a Good CRM? (2026-12-10)

- No G2 rating: G2 returned 403.
- Free Suite user limit: salesforce.com/sales/pricing doesn't state how many users the Free Suite covers today, so the post gives no limit.
- Which editions include Activity Capture, opportunity scoring, pipeline inspection and deal insights: the comparison table didn't map cleanly to editions in the page text, so the post states them without edition names.
- Flex Credits per edition (500K Core, 1M Advanced, 2.75M Max): read from the table order; only Max says "per org per year", so the post says "per org".
- No Salesforce screenshot: salesforce.com showed a bot wall to the screenshot tool earlier; the post uses charts and an Omniscient product shot instead.

## Salesforce Pricing: Plans and Costs Explained (2027) (2026-12-11)

- No G2 rating: G2 returned 403.
- Free Suite user limit isn't stated on salesforce.com/sales/pricing, so the post gives none.
- "Web Services API: Additional $25 USD/user/month" shows in the comparison table, but the page text doesn't say which edition it applies to, so it's left out.
- Edition mapping for opportunity scoring, pipeline inspection, deal insights and activity capture is still unclear in the page text, so the post doesn't tie them to editions.
- Flex Credits: only Max says "per org per year"; Core and Advanced say "per org", and the post keeps that wording.
- HubSpot Starter shows "$7/mo/seat" on yearly billing today, likely a new-customer price; the post says "starts at $20, with lower prices for new customers" as in docs/blog-prices.md.
- Zoho CRM prices (Standard $14, Professional $23) rendered, but the page didn't make clear which billing period was selected, so Zoho is left out of the comparison.
- Pipedrive's pricing page is still blocked (403), so Pipedrive is left out of the comparison.
- Attio switched to workspace pricing (Pro $100 a month with 1 seat, then $79 a seat, billed yearly); the team-of-5 figure ($416) uses that.

## 11 Best Close CRM Alternatives in 2027 (close-crm-alternatives, December 12, 2026)

- Ratings: G2 returned 403, so no ratings in the post; the recap table says "Not rated" for every tool.
- HubSpot: the Sales Hub pricing page renders its prices in the browser, so no paid figures could be read today. The post gives Free ($0) and "See HubSpot's pricing" for Starter, Professional and Enterprise. The free user limit wasn't confirmed today, so it's left out.
- Pipedrive: pricing page still returns 403. "See Pipedrive's pricing" only; entry facts carried from the November 23 check.
- Zoho CRM: paid edition figures don't show for our reader; free edition up to 3 users confirmed on zoho.com/crm/free-crm.html.
- Nutshell: $13/$25/$42/$59 per user a month shown with a Monthly/Annual toggle and "save $6 to $8 a month with annual billing"; the billing term of the headline figures isn't clear, so the post gives them with no billing term.
- folk: monthly prices weren't shown today; yearly prices only.
- Freshsales: trial length not stated today; the post says "free trial".
- Attio: workspace pricing as of today (Plus $40 with the first user then $35, Pro $100 then $79, billed annually), matching the December 11 change.

## 11 Best Copper CRM Alternatives in 2027 (copper-crm-alternatives, 2026-12-13)

- No ratings: G2 returned 403 to our reader, so every tool is "Not rated".
- Copper, Streak, Attio, Salesflare, Nutshell, monday CRM, folk and Close prices confirmed on each vendor's page today. Attio's per-workspace prices match the post.
- HubSpot's paid prices didn't come through in the page text, so the post shows Free ($0) and a "See HubSpot's pricing" link.
- Pipedrive's pricing page returned 403, so Pipedrive is link-only.
- Zoho shows no paid figures to our reader; the post gives the free edition and a link.
- Nutshell's headline prices carry no billing label, so they have no billing term in the post.
- Copper doesn't state a trial length, so the post says only that it starts free with no card.

## Omniscient vs Salesforce: Which CRM Is Best for You? (2027) (2026-12-14)

- Salesforce editions and prices were read on salesforce.com/sales/pricing today: Free Suite $0, Starter Suite $25 (billed monthly or annually), Pro Suite $100 (billed annually), Core $195, Advanced $395, Max $550, with 500K, 1M and 2.75M Flex Credits per org on Core, Advanced and Max. Every edition has a free 30-day trial.
- No G2 rating: G2 has blocked the reader on every recent run, so none is shown.
- No Salesforce screenshot: salesforce.com shows a bot wall to tools/shot-tools.mjs. The Salesforce section uses the Agentforce chart from the Salesforce review instead.
- The AI-by-edition table lists only what the pricing page states per edition. Which editions can buy Agentforce for Sales below Max is shown as "To buy" on Core and Advanced, following the page's "Available for purchase" marks.
- Flex Credits at $500 per 100,000 and Headless Sales (Slack, Teams, ChatGPT, Claude) are reused from the Salesforce review (Dec 10), not re-read today.
- What the Salesforce importer brings over (accounts, contacts, unconverted leads, opportunities with stages and owners, classic notes; files, tasks, events, cases, enhanced notes and custom objects stay) is reused from salesforce-alternatives-for-startups.

## Omniscient vs Close: Which CRM Is Best for You? (2027) (omniscient-vs-close, 2026-12-15)

- Ratings: G2 returned 403, so the post has no rating.
- Close prices and plan features are from close.com/pricing today: Solo $9 ($19 monthly), Essentials $35 ($49), Growth $99 ($109), Scale $139 ($149); 14-day trial, no card, 30-day money-back guarantee. AI credits 500 / 1,000 / 1,500 / 2,000 per user, pooled up to 10,000 / 15,000 / 20,000. New since November: AI Enrichment and website forms on Solo, AI Agents described as calling, qualifying and following up, and the Call Assistant listed as a paid add-on on every plan.
- Not stated by Close, so left out: per-message SMS prices, per-country call rates beyond "around $0.02 a minute", the price of extra AI credits, and which video tools the AI Notetaker joins.
- Close export: help.close.com/account-management/exporting-data (leads, contacts or opportunities as CSV or JSON; JSON is the only format for all activities).
- Omniscient importing from Close: the post describes CSV import of contacts (as in omniscient-vs-folk), since the positioning skill lists direct imports from HubSpot, Salesforce, Attio and Pipedrive only.

## 11 Best AI-Powered CRM Platforms in 2027 (ai-powered-crm-platforms, 2026-12-16)

- Ratings: G2 returned 403, so no ratings in the post; the recap table says "Not rated" for every tool.
- Lightfield changed its pricing since November: the page now shows Growth (up to 20 seats) and Enterprise (21 seats and up), both "Talk to sales" and billed annually. The $89 Starter and $999 Pro figures in docs/blog-prices.md are gone, so the post says "Contact sales" and leaves Lightfield out of the price chart.
- Clarify Starter now shows $40 a month billed annually (docs/blog-prices.md had $50); the post uses $40.
- HubSpot Starter shows "Starts at $7/mo/seat" next to "$20/mo/seat" today, likely a new-customer price; the post keeps "from $20, with lower prices for new customers". Professional "starts at $90" next to $100; the post says "from $90".
- Zoho CRM shows Standard US$14, Professional US$23 and Enterprise US$40 per user a month, but the same figures appear under both the Monthly and Annually toggle in the page text, so the billing period isn't clear. The post gives the free edition and a "See Zoho's pricing" link, and leaves Zoho out of the price chart.
- Salesforce: the pricing page returned 403 to the browser but was read with a plain request (Free Suite $0, Starter $25 billed monthly or annually, Pro $100, Core $195, Advanced $395, Max $550 billed annually; 30-day trial on every edition). No Salesforce screenshot: tools/shot-tools.mjs hit a bot wall (HTTP 403), so the build warns "no screenshot for Salesforce".
- Day AI: prices are the annual figures ("Prices reflect annual billing, paid upfront"); monthly prices weren't read.
- Freshsales: only yearly prices were shown today ($9, $39, $59); monthly prices aren't in the post.
- Microsoft Dynamics 365 Sales: prices and agents (Sales Close Agent on Enterprise; 1,000 Copilot Credits per user a month and the Qualification, Opportunity, Research and Close agents on Premium) read on microsoft.com today.


## 9 Best Monaco CRM Alternatives in 2027 (monaco-crm-alternatives, 2026-12-17)

- Ratings: G2 returned 403, so the post has no ratings; the recap table says "Not rated" for every tool.
- Monaco: monaco.com and monaco.com/pricing read today ($10,000 upfront commit, 1,000,000 credits at one cent, then monthly usage; no seats, no platform fee; forward-deployed AE). The pricing FAQ answers (how long the $10,000 lasts) are collapsed on the page, so the post gives no length of time.
- How to export data out of Monaco isn't stated on monaco.com, so the move steps say to ask the Monaco account executive.
- HubSpot Starter shows "Starts at $7/mo/seat" next to "$20/mo/seat" today, likely a new-customer price; the post keeps "from $20, with lower prices for new customers". Professional "from $90" next to $100.
- Apollo.io: only the yearly prices ($49 Basic, $79 Professional) were read today; monthly prices aren't in the post. New to the blog: screenshot and logo captured with tools/shot-tools.mjs.
- folk: the page text showed yearly prices only today ($24, $48, Enterprise from $80); the $30 and $60 monthly figures in docs/blog-prices.md weren't re-read, so the post gives yearly prices.
- Clarify Starter is "from $40" a month billed annually with 5,000 credits; larger credit tiers have higher prices that weren't read.
- Day AI: prices are the annual figures ("Prices reflect annual billing, paid upfront"); monthly prices weren't read. The team-of-5 chart counts one Professional agent with teammates free, per the page.
- Lightfield: Growth (up to 20 seats) and Enterprise (21+) are "Talk to sales", billed annually; extra capture seat $200 a month billed annually.

## lightfield-alternatives (2026-12-18)
- No G2 ratings: g2.com returned 403 to our reader, so every tool shows "Not rated".
- Lightfield: lightfield.com/pricing shows Growth (up to 20 seats, up to 750,000 records) and Enterprise (21+ seats), both "Talk to sales" and billed annually; extra capture seat $200 a month billed annually; workspace credits are annual and don't roll over. No plan prices, credit amounts or overage rate are stated, so the post gives none.
- How to export data out of Lightfield isn't stated on its site; the move steps say to ask your Lightfield contact for an export.
- HubSpot Starter still shows "Starts at $7/mo/seat" next to "$20/mo/seat" with "*Discounts available for new customers only"; the post keeps "from $20, with lower prices for new customers".
- Day AI's plan cards have a Monthly/Annual toggle and the rendered text didn't say which one was shown; the post labels $24, $60 and $200 as billed annually, as earlier posts do. Monthly prices left out.
- Apollo.io (annual billing shown, "SAVE 24%") and folk ("Pay yearly −20%") monthly prices sit behind their toggles, so the post gives yearly prices only.
- Clarify Starter monthly price ($50) now read in its pricing FAQ; the post adds it.
- Re-read today and unchanged: Attio, Close, Monaco ($10,000 upfront commit).

## day-ai-alternatives (2026-12-19)
- No G2 ratings: g2.com returned 403, so every tool shows "Not rated".
- Omniscient prices: the omniscient-positioning skill still lists Starter $19, Pro $49 and Business $99 with Free for view-only teammates, but /pricing/ changed today (commit 404cc06) to Free for up to 2 people and 500 records, Starter $12, Pro $39 and Business $79, billed yearly. The post uses the live /pricing/ figures. The skill needs updating, and older posts still show $19. Resolved December 19: the skill, the blog-tool-review example and every older post and chart now use the new prices.
- Day AI: Monthly/Annual toggle read today. Annual: Turbo $24, Professional $60, Executive $200; monthly: $30, $75, $250; Super $800 a month on annual plans only.
- Lightfield: Growth (up to 20 seats) and Enterprise (21+) are "Talk to sales", billed annually; extra capture seat $200 a month billed annually. No plan prices, so the post says "Custom pricing, contact sales".
- How to export data out of Day AI isn't stated on its pricing or home page; the move steps say to export or ask its team.
- HubSpot Starter shows $7/mo/seat next to $20/mo/seat (lower price for new customers); the post keeps "from $20, with lower prices for new customers".
- Apollo.io and folk monthly prices weren't read (toggle text not captured), so the post gives yearly prices. folk Enterprise is "starting price, annual billing only".
- Attio Ultra's workspace price wasn't in the rendered text today ("Includes 5 seats, annual billing", then $189 a seat), so the post gives only the seat price.
- Re-read today and unchanged: Attio Plus and Pro, Clarify, Close, Monaco ($10,000 upfront commit).

## hubspot-crm-alternatives (refresh, December 20, 2026)

- No ratings: G2 returned 403 today, so every rating block was removed and the recap table reads "Not rated".
- Pipedrive's pricing page returned 403, so its prices stay "See pricing". Its cons now use what its feature pages show (LeadBooster add-on, Marketplace apps); "every seat is billed" and the LinkedIn Marketplace app were not confirmed and came out.
- HubSpot's free plan no longer shows a 1,000 contact limit on the pricing page, so it came out of the text and chart. Starter shows $7 for new customers next to $20; the post keeps "from $20 with lower prices for new customers". The HubSpot for Startups 90% offer wasn't shown, so the post says only that it has offers for Seed and Series A.
- Zoho CRM now shows edition prices (Standard $14/$20, Professional $23/$35, Enterprise $40/$50); "free migration help from HubSpot" became "free onboarding", since the page shows Free Onboarding. "Zia" isn't named on the page, so it reads "AI agents".
- EngageBay's yearly Basic is $13.79 ($14.99 monthly); the old post said $14.99 billed annually.
- Nutshell now has a fifth plan at $79 (name not shown) and includes email marketing in every plan; the add-on con now says advanced email marketing reporting. The page doesn't label its prices yearly or monthly.
- folk prices are labeled "Billed yearly"; monthly prices weren't read.
- Freshsales: "Freddy intent scores" became contact scoring on Pro, as the plan page shows. Attio's startup discount answer is collapsed on its page, so that pro came out.
- Less Annoying CRM: calendar logging and the daily follow-up email weren't on the pricing page, so the entry now says email logging.

## Omniscient vs Copper (2026-12-22)

- Omniscient prices: the omniscient-positioning skill still lists Free, Sales $40, Pro $99 and Enterprise (custom), while /pricing/ today shows Growth $39, Pro $59 and Enterprise $129 a seat a month billed yearly, with no Free plan and a 14-day trial. The post uses /pricing/. The skill needs updating.
- /pricing/ lists 50 and 150 mobile numbers a month on Pro and Enterprise. The owner asked on December 19 to drop mobile numbers from pricing, so the post leaves them out.
- Copper's pricing page says "Start free, no credit card required" without a trial length, so the post gives no number of days.
- Copper's AI email template writer and rewriter aren't tied to a plan on its pricing page, so the post names them without a plan.
- Copper's pricing page lists no call recording or call notes of its own, only calling apps (JustCall, RingCentral); the post says so.
- No ratings in this post (versus posts carry none).

## Omniscient vs Monaco: Which AI CRM Wins? (2027) (omniscient-vs-monaco, 2026-12-22)

- Monaco: monaco.com, /pricing, /product and /company read today. $10,000 upfront commit for 1,000,000 credits at one cent, then monthly usage with no lock-in; no seats or platform fee; unlimited users and agents; forward-deployed AE and GTM strategy support. The pricing FAQ now shows the $10,000 "covers roughly the first three months" for most customers. Investors (Benchmark, Founders Fund, Greenoaks, Human Capital) are logo alt text on /company; Sam Blond is listed as "Fmr. CRO Brex, Zenefits".
- No trial is offered on monaco.com; it starts with "Request demo", so the post says it starts with a demo call.
- How to export data out of Monaco isn't stated on monaco.com; the move steps say to ask the Monaco account executive.
- No G2 rating: G2 returned 403.
- Omniscient: /pricing/ read today matches the positioning skill (Growth $39, Pro $59, Enterprise $129, 14-day trial, no mobile numbers listed). Workflow stop on reply isn't in the positioning facts, so the post says workflows stop when a meeting is booked.

## omniscient-vs-lightfield (2026-12-23)
- No G2 rating: g2.com returned 403, so the post has no rating block.
- Lightfield lists no prices: Growth (up to 20 seats, base credits, up to 750,000 records) and Enterprise (21+ seats) are "Talk to sales", billed annually. The only listed price is an extra capture seat at $200 a month, billed annually. The post gives no plan price and no team cost for Lightfield.
- Lightfield's viewer seat FAQ still names a "Pro" plan, which isn't on the pricing page anymore. The post says everyone else in the workspace gets a viewer seat, without naming plans.
- Lightfield's site doesn't say how to export your data, so the post suggests asking your Lightfield contact for an export.
- Lightfield shows no free trial, only "Request demo".
- The Omniscient trial's "100 leads and 500 emails" comes from /pricing/; the positioning skill doesn't list it. /pricing/ otherwise matches the skill.
- The Ask Lightfield and target accounts images are reused from lightfield-crm-review (lightfield.com product views).


## Omniscient vs Day AI: Which AI CRM Wins? (2027) (2026-12-24)

- No G2 rating: g2.com/products/day-ai/reviews returned 403.
- Day AI's cards show $60, $200 and $24 with a Monthly/Annual switch; the volume table says the prices reflect annual billing, and the page's description gives Professional at $75 a month. The post gives $75 monthly for Professional only; Turbo and Executive monthly prices weren't shown, so they're left out.
- Day AI's pricing says every workspace needs a Professional or Executive agent, so the post doesn't call Free a way to start on its own. The homepage offers a free month through an onboarding prompt; left out, since its terms weren't shown.
- How to export data from Day AI isn't stated on its site, so the post suggests asking Day AI's team.
- Day AI's integrations list Gmail and Google Calendar for email; Outlook wasn't listed, so the post states only what each tool connects to.
- /pricing/ matches the omniscient-positioning skill.

## Close CRM Pricing: Plans and Costs Explained (2027) (close-crm-pricing, 2026-12-26)

- Every figure and its source is in docs/blog-claims/close-crm-pricing.json.
- Lead enrichment has two prices on Close's help center: AI credits (AI Credits article) and $0.05 a field (Variable Usage Costs article). The post says it uses credits, which matches the pricing page, and gives no price per field.
- Close doesn't say if an unanswered call is billed, so the example counts all 40 calls a day at up to two minutes.
- Close's yearly plans: the pricing page doesn't say if the year is charged up front, so the post says "billed yearly".
- No rating: pricing posts carry none, and G2 can't be read from here.

## Copper CRM Pricing: Plans and Costs Explained (2027) (copper-crm-pricing, 2026-12-26)

- Every figure and its source is in docs/blog-claims/copper-crm-pricing.json.
- New today: the comparison table's check and cross marks were read from the page code. Sales opportunities, leads, revenue tracking, the AI email tools and email open tracking start on Professional, and click tracking on Business. Copper's help center backs this up ("Basic (without Sales Tracking)").
- Fixed on December 26, 2026: copper-crm-review, omniscient-vs-copper and copper-crm-alternatives now say Basic has no sales tracking, and name the plan for email tracking, the AI email tools, Google Sheets, permissions, single sign-on and the app connections. Each has a claim log.
- Copper doesn't say which plans have pipeline card flags, so the review names no plan for them.
- copper-crm-alternatives: "More than 500 integrations" for Pipedrive had no source on file, so it's now "Marketplace of add-on apps". Six other posts still carry the figure.
- Copper doesn't say what happens when an account passes its contact limit, so the post only says how many each plan holds.
- Copper MCP for Claude is in private beta, by invitation, so the post leaves it out.

## New pictures and worked examples in all 47 posts (2026-12-26)

- The drawn Omniscient mockups are gone. Every Omniscient picture is now a screenshot of the real app in `assets/blog/product/`, with a made-up company called Northwind in it.
- Sums in the new graphics are in each post's docs/blog-claims file (`graphic-math-*`). Sample data is under `sample-figures`.
- `vendor-picture-figures` are numbers visible in a vendor's own help center picture, such as Attio's credits page. They're an example workspace, not a limit.
- Omniscient's lead and email limits are per seat on /pricing/, so every post now says so.
- close-crm-pricing: at $6.50 a day in calls and texts, the $100 limit is reached on working day 16, so it now says the fourth week.
- ai-powered-crm-platforms: "One platform for five tools" for Lightfield didn't match the text under it, so it's now "CRM, recorder and sequencer in one".
- omniscient-vs-hubspot said HubSpot's call transcripts start on Professional. HubSpot's notetaker page says it comes with Starter, so the table now says that, like the other posts.
- No product pictures yet, only homepages: Zoho CRM, monday CRM, Freshsales, Salesflare, Nutshell, Clarify, Day AI, Streak, Affinity, Salesforce, Dex, Nimble, EngageBay, Less Annoying CRM, Apollo.io and Coffee. Their sites couldn't be opened from the cloud session.
