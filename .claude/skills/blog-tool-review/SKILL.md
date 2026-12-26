---
name: blog-tool-review
description: The template for one tool's numbered entry in an Omniscient list post (Rating, Overview, Pros, Cons, Pricing), including Omniscient's own #1 entry, from the Listicle Content Structure Guideline and the "List posts and reviews" rules in the root CLAUDE.md. Use it whenever you write or edit a "### N. Tool" section.
---

# One tool's entry

Every entry uses the same fields in the same order, so readers can skim, and different writing inside them, so readers want to. Aim for 150 to 240 words. The builder adds the tool's logo and homepage screenshot under the numbered heading when the tool is in the post's ```tools block.

## Template

Example only. Check every fact and con against the vendor before you use it.

~~~
### 5. Close

```rating
4.7 | Capterra | https://www.capterra.com/p/132667/Close-io/reviews/
```

**Overview**

If your reps spend the morning on the phone, Close will feel like it was built for them. It's a sales CRM with its own calling, texting and email, so a rep can dial, leave a voicemail and send the follow-up without opening a second tool.

Picture a rep with 40 names to call before lunch. On Growth, the Power Dialer works down the list and logs each call as it goes. Salesflare's popular plan costs half as much, and Close is still the one to pick when the phone is where your deals start.

**Pros**

- Calling, email and SMS in one inbox
- Power Dialer on Growth, Predictive Dialer on Scale
- AI Notetaker on every plan
- Works from ChatGPT and Claude
- 14-day free trial, no card

**Cons**

- Calls and texts are billed on top of the plan, so a busy month costs more than a quiet one
- The Power Dialer starts on Growth at $99, nearly three times the price of Essentials
- Everyone shares one plan, so moving three reps to Growth moves the whole team

**Pricing**

- Solo: [$9/month billed annually](https://www.close.com/pricing) or $19/month billed monthly
- Essentials: $35/user/month billed annually or $49/user/month billed monthly
- Growth: $99/user/month billed annually or $109/user/month billed monthly
~~~

- **Rating:** the ```rating block only when docs/blog-prices.md lists a score for the tool. Otherwise leave it out. Never invent or round up a score.
- **Overview** (70 to 130 words, 1 to 3 short paragraphs). It has four jobs, in any order that reads well:
  - Say what the tool is, with the category keyword, in the first two sentences.
  - Show one job from start to finish, so the reader can picture using it: one lead, one call, one deal. Use a moment any sales team knows, told as "you" or "a rep". No named characters, cities or niche trades.
  - Say who would love it, and who would get annoyed with it.
  - Compare it with another tool on the list by name, when there's a real difference in price, plan or approach.
  - Start each overview differently: a moment the reader knows, a first impression, an everyday comparison, or the one thing that sets the tool apart. Never "[Tool] is a strong [category] for [roles] who [job]", because twelve of those in a row read like a form.
  - Say how you know. "We tested" is only for tools someone on the team used. Otherwise the facts stand on their own with a link.
  - No feature lists here; those go in Pros. Name the tool in the first paragraph, since the builder links it to the tool's site there.
- **Pros:** 5 bullets, short noun phrases or short third-person verbs, 2 to 10 words, sentence case, no periods. Slot order: core job or integration, scale or verification, extra feature, ease or fit, free plan or trial last. Mild boosters only ("Strong", "Large", "Very simple"); no "best" or "#1".
- **Cons:** 3 bullets, up to 25 words each. Each one is true, kind and specific, and says what it means for the reader: "Workflows start on Professional, so on Basic someone has to remember every follow-up."
  - Name the plan, the price or the limit. "Contact limits can feel tight" tells the reader nothing; "Basic holds 2,500 contacts, so count yours before you pick it" does.
  - Naming another tool is fine when it helps the reader choose, and both facts are checked.
  - Hedge ("can", "may", "often") only when you really aren't sure. A vague con on a fact you've checked reads as a dodge.
  - Cover different ground: usually one about money, one about what the tool doesn't do, and one about setup, data or limits. Point to a gap Omniscient fills when that's true, and never invent one.
- **Pricing:** 3 or 4 lines, free first, cheapest to most expensive, Enterprise or Custom last. One format for every entry: `Tier: $X/user/month billed annually or $Y/user/month billed monthly`. Link the first price to the vendor's pricing page. If the page gives one figure with no label, write it with no billing term. If prices are hidden, write "Custom pricing, contact sales" and still list the free plan.
- Same formatting in every entry: bold one-word field labels, no extra sub-headings.

## Omniscient's entry (#1)

Same fields, so it never reads like an ad:

~~~
### 1. Omniscient

**Overview**

[Open with a moment from the reader's week that Omniscient changes, such as Monday's empty pipeline or the deal nobody updated.] Omniscient is one agentic CRM for the whole sales motion. Otto, its built-in agent, [finds leads], [captures every email and call] and [keeps deals current], and all of it lands in Omniscience, one shared memory of every customer conversation.

[Say where it stops, before the pros: "It has no phone dialer, so a team that calls all day will be happier with Close."] [Then who it fits: B2B teams that want (goal) without juggling several tools.]

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=<slug>&start=crm
```

**Pros**

- [Core category job, linked to its product page]
- [Core category job, linked]
- [Only-Omniscient strength, e.g. [Answers with the quote behind each fact](/product/ask-ai/)]
- [Only-Omniscient strength, e.g. [Skills keep every rep's work consistent](/product/skills/)]
- [Only-Omniscient strength, e.g. [New leads with work emails in every seat](/product/find-leads/)]

**Cons**

- [The trade-off that matters most to this reader, with its consequence: "No phone dialer, so phone teams will need a calling tool next to it"]
- [A second real one: "The pipeline board and forecast start on Pro, so Growth suits teams still building a pipeline", or "A newer product, with a shorter track record than HubSpot"]

**Pricing**

- Growth: [$39/seat/month billed annually](/pricing/) or $47/seat/month billed monthly
- Pro: $59/seat/month billed annually or $71/seat/month billed monthly
- Enterprise: $129/seat/month billed annually or $155/seat/month billed monthly
~~~

- Overview: use the value line, and say what Omniscient doesn't do before the reader reaches the pros. Saying it early makes the rest easier to believe.
- 5 pros: the first 2 cover the category job, the last 3 cover what only Omniscient does. Link each to its product page (/product/omniscience/, /product/ask-ai/, /product/skills/, /product/find-leads/, /product/meetings/, /product/email-sync/, /product/clean-data/, /product/workflows/, /pricing/).
- 2 cons that would change a buyer's mind, from "Honest trade-offs you may use" in the omniscient-positioning skill. "Not a standalone X tool" is a compliment dressed as a con, so leave it out.
- Facts and prices come only from the omniscient-positioning skill, checked against /pricing/ on the day you write. There is no Free plan. Every plan has a 14-day free trial with no card.
