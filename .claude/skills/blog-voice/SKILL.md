---
name: blog-voice
description: The Omniscient writing doc. Read the tone rules and the sample articles here before you write or edit any copy for tryomniscient.com, and write that way.
---

# Omniscient writing doc

Write like a friendly expert advising a buyer: professional, warm and specific. The reader is choosing software or learning a sales skill, and every paragraph should help them do that.

## The samples

Read the first one for tone right before you write.

- **Tone and tool reviews:** [Top sales tools for SMBs, by folk](https://www.folk.app/articles/the-modern-sales-stack-for-smbs). Straight to the point, no jokes. Each tool gets who it's good for, what it does, then its pros and cons.
- **Structure only:** [16 best AI apps](https://www.gumloop.com/blog/best-ai-apps), [8 best open weight AI models](https://www.gumloop.com/blog/open-weight-ai-models), [10 Lindy AI alternatives](https://www.gumloop.com/blog/lindy-ai-alternatives). Borrow the order of sections and the depth of the feature lists. Leave the jokes and personal asides.

Do better than the folk article in four places: give exact prices with the billing period, keep the number in the title equal to the number of tools, vary the wording from tool to tool, and never promote Omniscient inside another tool's review.

## Tone

- **No jokes.** That covers puns, sarcasm, comic characters, running gags, funny asides, mock dialogue and punchlines at the end of a paragraph. This applies to headings, captions, charts, FAQs and the closing banner too.
- **Open with the reader's goal.** Say what they're trying to decide or do, and what the article gives them. Skip the opening anecdote.
- **Examples are plain.** "Say you sell payroll software and get 900 leads a month" is enough. No names, moods or scenery, unless a sample email needs a name.
- **Warm comes from being useful.** Use "you" and contractions, explain new terms, give a reason with each tip, and say kindly when a step is hard.
- **Leave out "I".** Give recommendations directly: "Choose Close if your team sells by phone." Never write as if we've used a tool when we've only read about it.
- **Plain headings.** "11x pricing" beats a clever line.

## Reviewing a product

A reader should finish the section knowing what the tool does, what it costs and whether it fits them. For every tool, in a list or in its own review:

1. **Best for** and **Pricing**, with the billing period.
2. **What it is, first.** The opening sentence under every tool says what the tool is, in the form "HubSpot is a CRM platform with tools for sales, marketing and customer service." Then explain how it works, in a paragraph or two about the product itself. The review comes after that. Never open with a feature, a strength, a price, a comparison or who it suits ("HubSpot keeps sales, marketing and support on one database", "Attio comes closest to Salesforce", "Pipedrive is a good fit for..."), because a reader who has never heard of the tool can't follow an opinion of it yet. `docs/blog-tool-definitions.md` has the facts for the common tools. Vary the wording from post to post.
3. **Main features** ("Here are Streak's main features:"), with the plan each one starts on. Take them from `docs/blog-tool-facts.md` or the tool's own site, and leave out anything you can't find there.
4. **Pros** and **Cons,** under the plain labels "Pros" and "Cons" (`**Pros**` and `**Cons**` in a list article, `##` or `###` headings in a full review). Each point is a bold label, a colon and one sentence: "**Free phone support:** Every plan includes live help, so you aren't paying extra to get set up." Give 3 to 6 pros and 2 to 5 cons, each specific to this tool. "**Email sync costs more:** It starts on Growth, at $36 a user" helps. "**Learning curve:** May take time to learn" doesn't.
5. **The verdict:** who should choose it, who shouldn't, and what a team would pay.

A full review opens with a "What is X?" section, before the verdict on whether it's any good. It also covers each main feature in its own section, the pricing in detail, the alternatives, and one line on what the review is based on (for example, the vendor's pricing page and help center, and the month they were read).

Review every tool honestly, Omniscient included: say what competitors do well, and give Omniscient the same treatment as the rest, with real cons and a clear note on who should pick something else.

**Write about Omniscient in the third person, by name.** Don't write "we make Omniscient", "our own CRM", "our product" or "I'm biased". Equally, never claim the opposite: no "independent", "unbiased", "we tested" or "we have no stake", and no made-up experience with any tool.

## Before you finish

Run `python3 .claude/skills/blog-voice/scripts/check_voice.py <slug>` and fix what it prints. It can't recognise a joke, so then read the piece once only for tone. If a line is there to be funny, cut it or replace it with a fact. Then check that every fact, number, link and heading that should be there still is.
