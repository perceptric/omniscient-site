---
name: blog-fact-check
description: The fact check every Omniscient blog post passes before it's built or published. Use it when you research a post, after you draft one, and after any edit or polish pass that touches prices, limits, dates or claims about another company.
---

# Check the facts before anyone reads them

A wrong price does more damage than a dull sentence. Readers plan budgets with these posts, and the companies we write about read them too.

## 1. Read the source, today

Open the vendor's own pages for each tool the post covers: the pricing page, the usage or rate page if there is one, and the help articles for billing and plan limits. The help center is worth the extra minutes, because that's where the surprises are (Copper's says Basic pipelines come "without Sales Tracking", which its plan cards leave out).

- Take Omniscient's prices from /pricing/ first, then the omniscient-positioning skill. If they differ, fix the skill in the same change.
- A checkmark table often loses its marks when it's read as text. Look for the check or cross in the page's code, or open it in a browser.
- When two pages from the same vendor disagree, leave the claim out of the post and log both in `docs/blog-checks.md`.
- If a page won't load, leave the figure out. Never fill it in from memory, a search summary or another blog.
- Update `docs/blog-prices.md` with what you read and the date.

## 2. Log every claim

Write `docs/blog-claims/<slug>.json` while you draft. One entry can cover several figures from the same page.

```json
{
  "evidence_scope": "close.com/pricing, close.com/rates, help.close.com billing articles, tryomniscient.com/pricing",
  "checked": "2026-12-26",
  "claims": [
    { "id": "plans", "claim": "Essentials costs $35 a user billed yearly, or $49 monthly", "status": "supported", "evidence": "https://www.close.com/pricing" },
    { "id": "team-essentials", "claim": "A team of 5 pays $175 on Essentials", "status": "math", "evidence": "5 x $35 = $175" },
    { "id": "calls", "claim": "Each rep makes 40 calls a day", "status": "example", "evidence": "A sample workload for the math, worded as 'if you make 40 calls a day'" }
  ]
}
```

- **supported:** the page says it, at the scope you're claiming. If the source covers less, narrow the sentence.
- **math:** worked out from supported figures, with the sum written down.
- **example:** a sample size or workload used for math. Word it as "if", "say" or "for a team of five", so it never reads as a real customer. The post never says it's made up.
- **unsupported** or **uncertain:** take it out, narrow it, or find its source. The check fails until you do.

Log claims without figures too, when a buyer would act on them ("everyone shares one plan", "calls stop at the limit").

Not finding something isn't proof that it doesn't exist. Write "Copper has no free plan" when the plan list shows it, and leave a feature out when a page is silent about it.

## 3. Run the check

```
python3 .claude/skills/blog-fact-check/scripts/check_claims.py blog/_src/<slug>.md docs/blog-claims/<slug>.json
```

It checks the log and lists every figure in the post that no claim covers. It can't tell whether a claim is true, so read the post once more yourself and ask of each sentence about a company: which page says this?

## 4. Protect the facts while you polish

Humanizers and tidy-up edits like to round numbers and drop "up to". Copy the post first, polish, then compare:

```
python3 .claude/skills/blog-fact-check/scripts/compare_edit.py <before.md> blog/_src/<slug>.md --protected "Power Dialer;Local Presence"
```

Fix every STOP, unless you meant to change that fact. In that case, update the claim log and run step 3 again.

## Credits

The claim statuses are adapted from claim-boundary-checker (MIT) and the before-and-after comparison from humanizer-en (MIT). Their licenses are in `licenses/`.
