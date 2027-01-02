---
title: "BANT From Sales Calls: How to Score Deals Automatically"
slug: bant-from-calls
target_keyword: "bant from calls"
meta_description: "Score deals on BANT straight from sales calls: an eight-point scale, what the buyer has to say for each point, a prompt to copy and when to ignore the score."
type: how-to
topic: crm
updated: 2026-12-30
summary: "An eight-point BANT score based on what buyers say on calls, how to let AI fill it in, and when to ignore the number."
---

# BANT From Sales Calls: How to Score Deals Automatically

After a week of first calls, it can be hard to tell which deals deserve your time. A friendly conversation often feels more promising than it is, while a short, direct one can hide a buyer who's ready to sign.

A simple score helps you compare them fairly. This guide gives you an eight-point BANT scale, six scored calls as an example, a prompt that lets AI do the scoring, and a rule for what to do with each result. You'll also see when it's better to set the score aside.

**To score deals on BANT from sales calls, give each of the four letters (budget, authority, need, timing) 0, 1 or 2 points: nothing said, hinted at, or said clearly by the buyer. Let AI read the transcript and return the points with the exact quote for each. Six or more goes to the top of your list, three or fewer goes to a slower track, and a person looks at everything in between.**

## The BANT scoring scale

Keep the scale simple enough to work out in your head. Reps tend to trust a score they can check for themselves, and weights or percentages make that harder.

| | 0: nothing said | 1: a hint | 2: said clearly |
|---|---|---|---|
| **Budget** | No mention of money | "We'd have to find the money" | "We've got about two grand a month" |
| **Authority** | No idea who decides | "We'd need to check with our partners" | "It's my decision" or "Tom and our director decide, and he's in on Thursday" |
| **Need** | "Just looking around" | "It could be better" | "We were down for six hours on Monday" |
| **Timing** | "Someday" | "This year, probably" | "The contract ends April 30" |

The highest score is 8. Every answer in the last column contains a number, a name, an event or a date, so that's a good test for a 2. If the buyer's answer has none of these, give it a 1.

Authority often causes questions. "We'd need to check with our partners" earns 1 point, because you don't yet know who the partners are or when they'll talk. Your contact doesn't have to be the decision maker for you to reach 2. You only need them to explain how the decision gets made.

## Six first calls, scored

Say you run an IT support company with eleven people. You sell monthly contracts, mostly to offices with 20 to 80 staff, and you had six first calls last week. Here they are after scoring:

```graphic
kind: table
# Last week's first calls
Company | B, A, N, T | Score | What to do
Dental group | 2, 2, 2, 2 | [+ 8] | Quote today
Print shop | 1, 2, 2, 1 | [+ 6] | Quote this week
Law firm | 0, 1, 1, 0 | [- 2] | Monthly email
Charity | 2, 1, 1, 1 | [~ 5] | One more call
Architects | 0, 2, 2, 0 | [~ 4] | Ask about timing
Travel agency | 1, 0, 0, 1 | [- 2] | Monthly email
```

**The dental group scores 8.** The office manager was brief, but she said: "Our current guy's contract ends April 30, we've got about two grand a month for this, and we need it sorted before he goes." She also confirmed that the decision is hers. That covers all four letters.

**The law firm scores 2.** The call lasted 40 minutes, the questions were good, and they asked for a proposal by Friday. Even so, nobody mentioned money or a date, and the partners still have to be asked. Without a score, this pleasant call could easily have been put ahead of the dental group.

**The architects score 4.** Their server failed twice and the owner was on the call, so need and authority are both full. Budget and timing never came up. This is a promising lead with two questions left to ask.

The architects show how to read the result. The total tells you where to start, and each zero tells you what to ask next.

## How to score calls with AI

You need a transcript, which Zoom, Google Meet and Teams can all create. You also need something to read it, and an AI chat app is enough to begin with:

```
Read this sales call transcript. Our side: [names].

Score the deal on four things, 0, 1 or 2 points each:
Budget: 2 = a number or an approved budget. 1 = money
  came up without a number. 0 = not mentioned.
Authority: 2 = we know who decides and when they'll be
  involved. 1 = others are involved, unclear who. 0 = unknown.
Need: 2 = a specific problem with a consequence. 1 = general
  interest in improving. 0 = none.
Timing: 2 = a date or an event. 1 = a rough period. 0 = none.

Rules:
- Only count what the buyer said. Ignore our side, even
  when the buyer agreed with it.
- Give the exact quote for every point. No quote, no point.
- If you're between two scores, take the lower one.

Return: the four scores, the quotes, the total, and one
question for each score below 2.
```

"No quote, no point" is the most important rule in the prompt. Without it, AI tends to be generous and may read a friendly tone as a sign of budget. The quote also lets you check any score in a few seconds.

Before you rely on the results, compare them on ten calls you remember well. If you and the AI are more than two points apart, read the quotes. Sometimes the AI has misread a sentence, and sometimes the quotes show that the call went differently from how you remember it.

### Put the score in your CRM

A score is only useful where your team makes decisions, so save it on the deal. Five fields are enough: one for each letter and one for the total. Then create a list sorted by total and use it to plan the day.

How much of this happens automatically depends on your CRM.

**HubSpot** can suggest updates to deal properties from call transcripts through [deal progression](https://knowledge.hubspot.com/records/move-deals-forward-with-deal-progression), and it can take your sales method into account. It's a public beta on the Professional and Enterprise subscriptions of Sales Hub and Service Hub, and custom properties use credits. Sales Hub Professional costs $90 to $100 a seat a month, depending on how you pay, plus $1,500 once for onboarding. It makes sense if your team already works in one of those plans.

**Omniscient** suggests [deal updates](/product/meetings/) after a call, such as the next step and the close date, with the buyer's words behind each one. You can add your own fields too, such as a 0 to 2 for each letter, and choose whether its AI agent, Otto, suggests a value or fills the field when it's empty.

![A deal in Omniscient with a suggested close date and next step, each with accept and dismiss buttons](/assets/blog/product/suggested-updates.webp "A new close date and next step, suggested after a call")

If you'd prefer not to add fields, you can ask a question instead. "Which deals from last week's calls have a budget and a date?" returns a list with the quotes.

### Omniscient in brief

Omniscient is an agentic CRM for B2B teams that covers lead finding, outreach and deals in one product. Here's how the IT support company would set up its eight-point score there.

#### 1. Add five fields to the deal

Open Settings, then Data model, then Opportunities. Press New field and add four number fields: Budget, Authority, Need and Timing. Add a fifth as a formula that adds them up, and call it BANT total. In the description of each field, write the rule from the scale above, such as "2 = the buyer named a number or an approved budget".

![Settings in Omniscient with the list of fields on Companies, their data types and a New field button](/assets/blog/product/company-fields.webp "Fields are added in Settings, and each object, such as companies or deals, has its own list")

#### 2. Score the call with the Qualify a deal skill

Otto writes the call notes from the transcript that Google Meet, Zoom or Teams makes. Then you open the deal, type / and pick Qualify a deal. It scores the deal on BANT, MEDDPICC or SPICED, backs each point with a quote and gives one question for each gap.

For the dental group, Budget would come with "we've got about two grand a month for this" and Timing with "Our current guy's contract ends April 30". For the architects, it would show no quote for budget or timing and suggest a question for each.

![The skill menu in Omniscient after typing a slash, with Find leads, Research an account, Prep for a meeting and Qualify a deal in the list](/assets/blog/product/skill-picker.webp "Type / to pick a skill. Qualify a deal is the one for BANT")

#### 3. Sort the week by total

On Opportunities, save a table view with the five fields showing, sorted by BANT total from high to low. Name it "First calls this week". The dental group sits at the top with 8, and the law firm is near the bottom with 2. Otto can answer from the same data: "Which deals from last week's calls have a budget and a date?" returns a list with the quotes.

If you learn something new on LinkedIn or in an email, the Chrome extension lets you change the deal right there. The panel has the stage, amount, close date, next step and owner.

![A deal being edited in the Omniscient side panel next to a LinkedIn profile, with the stage, amount, close date, next step and owner](/assets/blog/product/extension-edit-deal.webp "Changing a deal without leaving the profile")

Here's what the setup uses, and the plan for each part:

- **Custom fields and formulas (free):** the four scores and the total on each deal
- **Saved views (free):** deals sorted by total, shared with the team
- **Call notes (AI add-on):** from Google Meet, Zoom and Teams transcripts, or an uploaded recording
- **Qualify a deal (AI add-on):** the score, the quotes and the questions to ask
- **Deal updates (AI add-on):** a suggested next step and close date after each call

The AI add-on is $20 a month for each person who uses it, on top of Starter at $19 or Growth at $69 for the whole team. One person on Starter would pay $39, which is less than a HubSpot Professional seat, and the lead lists and email outreach come with it. If you only want scores, a chat app and five fields in the CRM you already have may be all you need. Teams that sell by phone should also know that it has no built-in dialer, so phone calls would need a transcript or recording from another tool.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=bant-from-calls&start=crm
```

## What to do with each score

Agree on one rule for each range, so that everyone on the team treats the same score the same way:

| Score | What you do |
|---|---|
| 6 to 8 | Quote or demo within two days. Block time for it |
| 4 or 5 | One short call or email to ask about the zeros. Then score again |
| 0 to 3 | No proposal yet. Send something useful once a month until their situation changes |

For the IT company, that means two quotes, two short calls and two people on the monthly email. Writing all six proposals would take three hours each, so this saves twelve hours, and the dental group gets its quote well before April 30.

Turning down a proposal request can feel uncomfortable. You can keep it friendly and give the buyer a chance to raise their score. For the law firm, you might write:

> Happy to put a proposal together. To make it useful for you, could you tell me roughly what you're paying now, and whether there's a date you'd like this to start?

If they answer both questions, they move up to 6 and a proposal is worth the time. If they don't, you can stay in touch with the monthly email.

## When the score can mislead you

**The score gets old.** A 7 from January may not be a 7 in May. If nobody has said anything new for 60 days, set timing back to 0 and ask again.

**First calls often score low.** Many buyers don't mention their budget at the start. Look at how the score changes over time: a deal that goes from 3 to 6 in two calls is healthier than one that stays at 5.

**Leading questions produce weak answers.** If a rep asks, "So you'd want this by summer, right?" and the buyer says "Sure", that's a 0. The date came from the rep.

**New kinds of products rarely have a budget.** If buyers don't yet know they need what you sell, they won't have set money aside. Give more attention to need in that case. BANT works best for things companies already buy, such as IT support.

**Some accounts matter whatever they score.** If a hospital group with 400 beds contacts you and scores a 2, call them back. The score is there to help you order an average week, and you can overrule it when you have a good reason.

## Four questions that fill the gaps

If many of your calls end with zeros, a few small changes to the conversation will help. These questions fit naturally into a first call:

- **Budget:** "What are you spending on this today?" Buyers often find it easier to answer than "What's your budget?"
- **Authority:** "Who else would want a say in this?"
- **Need:** "What made you look into this now?"
- **Timing:** "Is there a date this needs to be running by?"

Try the question about need early on. It often gives you timing as well, as in "Our current guy's contract ends April 30".

## Conclusion

BANT scoring gives you a fair way to compare deals, because each point rests on something the buyer said. Use the total to plan your week and the zeros to plan your next conversation.

To see how it works for you, score last week's first calls by hand. Each one needs only four numbers. Then compare the scores with the time you've spent on each deal since. If your best-scoring deal hasn't had much attention, you know who to call next, and we hope that call goes well.

```faq
Q: Can BANT be scored automatically?
A: Yes. AI can read the call transcript and score budget, authority, need and timing from what the buyer said. Ask for the exact quote behind each point, and have a person look at the middle scores.
Q: What is a good BANT score?
A: On a scale of 0 to 8, six or more means the buyer has been clear on most points and deserves a quick quote. Below four, you're missing too much to write a useful proposal.
Q: Should all four letters count the same?
A: Start that way, because it's easy to understand. After a few months, look at the deals you won. If nearly all of them had a clear date, count timing double.
Q: What if the buyer refuses to talk about budget?
A: Ask what they pay today, or offer a range and watch the reaction: "Companies your size usually spend between this and that. Does that sound right?" If they still won't say, leave it at 0 and carry on with the other three.
Q: BANT or MEDDICC for call scoring?
A: BANT suits quick deals and first calls. MEDDICC suits large ones with several people and months of meetings, where you need to know how the decision gets made.
```

```cta
See budget, decision maker and timing on every deal, in the buyer's own words. Try Omniscient free.
```
