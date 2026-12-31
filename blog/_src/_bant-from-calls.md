---
title: "BANT From Sales Calls: How to Score Deals Automatically"
slug: bant-from-calls
target_keyword: "bant from calls"
meta_description: "Score deals on BANT straight from sales calls: an eight-point scale, what the buyer has to say for each point, a prompt to copy and when to ignore the score."
type: how-to
topic: crm
updated: 2026-12-27
summary: "An eight-point BANT score based on what buyers say on calls, how to let AI fill it in, and when to ignore the number."
---

# BANT From Sales Calls: How to Score Deals Automatically

Two calls on the same morning.

The first is with a law firm. Lovely people. They ask good questions for 40 minutes, laugh at your jokes and want a proposal by Friday.

The second is with a dental group. The office manager is short with you, eats something during the call, and says: "Our current guy's contract ends April 30, I've got about two grand a month for this, and I need it sorted before he goes."

Guess which one gets the proposal first. In most teams, the law firm. They were nice.

This is what a score is for. It has no feelings. It asks whether anyone said a budget, a decider, a need or a date, and gives out points for sentences instead of for charm.

**To score deals on BANT from sales calls, give each of the four letters (budget, authority, need, timing) 0, 1 or 2 points: nothing said, hinted at, or said clearly by the buyer. Let AI read the transcript and return the points with the exact quote for each. Six or more goes to the top of your list, three or fewer goes to a slower track, and a person looks at everything in between.**

## The Scale

You could make this complicated, with weights and percentages. Don't. If a rep can't work out the score in his head, he won't trust it.

| | 0: nothing said | 1: a hint | 2: said clearly |
|---|---|---|---|
| **Budget** | No mention of money | "We'd have to find the money" | "I've got about two grand a month" |
| **Authority** | No idea who decides | "I'd need to check with my partners" | "I decide" or "Me and Tom decide, he's in on Thursday" |
| **Need** | "Just looking around" | "It could be better" | "We were down for six hours on Monday" |
| **Timing** | "Someday" | "This year, probably" | "The contract ends April 30" |

The highest score is 8. The words in the last column share something: a number, a name, an event or a date. That's a decent test for a 2. If you can't point at one of those, it's a 1.

Look at the authority row again. "I need to check with my partners" gets only 1 point, and that's not a criticism of the person. You get the second point when you know who those partners are and when they'll talk. Someone who isn't the boss can still get you full marks, as long as they tell you how it works.

## Six Calls, Scored

Say you run an IT support company. Eleven people, monthly contracts, mostly offices with 20 to 80 staff. Last week had six first calls. Here they are after scoring:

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

The law firm and its lovely people: 2 points. A bit of interest, a "we'd have to ask the partners", and no money or date anywhere. They want a proposal because proposals are free.

The architects are more interesting. Their server failed twice and the owner was on the call, so need and authority are full. But no money and no date. That isn't a bad lead. It's an unfinished conversation, and you know exactly which two questions are missing.

That's my favorite thing about scoring this way. The total tells you where to start. The zeros tell you what to say.

## Let AI Do the Scoring

You need transcripts, which Zoom, Google Meet and Teams can all make. Then you need something that reads them. A chat app will do for a start:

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

"No quote, no point" is the line that keeps it honest. Without it, AI tends to be generous. It hears a friendly tone, assumes a budget and gives the law firm a 5.

Before you rely on it, take ten calls you remember well and compare. If the AI and you are more than two points apart on a call, look at the quotes. Sometimes it misread. Sometimes you did, which is less fun and more useful.

### Get it into the CRM

A score in a chat window helps nobody on Thursday. Put it on the deal. Five fields will do: one per letter, and a total. Then make one list, sorted by total, and start there every morning.

How automatic that gets depends on your CRM. In HubSpot, [deal progression](https://knowledge.hubspot.com/records/move-deals-forward-with-deal-progression) can suggest updates to deal properties from call transcripts and can take your sales method into account. It's a public beta on the Professional and Enterprise subscriptions of Sales Hub and Service Hub, and custom properties use credits.

In Omniscient, our CRM, [budget, decision maker and timing](/product/meetings/) are filled in after a call on the Pro plan, with the buyer's words behind each one. You can add your own fields too, such as a 0 to 2 for each letter, and write down the rule for filling them.

![A deal in Omniscient with a suggested close date and next step, each with accept and dismiss buttons](/assets/blog/product/suggested-updates.webp "A new close date and next step, suggested after a call")

If you'd rather not add fields at all, ask. "Which deals from last week's calls have a budget and a date?" gets you a list with the quotes.

You can update a deal from your browser, too. The Chrome extension shows it next to a LinkedIn profile, so a new budget takes a few seconds to add.

![A deal being edited in the Omniscient side panel, next to a LinkedIn profile](/assets/blog/product/extension-edit-deal.webp "Change a deal without leaving the page")

Here are Omniscient's main features:

- **Lead lists:** describe your buyer in a sentence and get people with verified work emails, on every plan
- **Chrome extension:** save people from LinkedIn, Gmail, and company websites, and see their record beside the page, on every plan
- **Email outreach:** unlimited emails from your own mailboxes, with follow-ups that stop when someone replies, on every plan
- **Email and calendar sync:** works with Gmail and Outlook, and goes back up to a year, on every plan
- **Pipeline board:** drag deals from the first call to won, on every plan
- **MCP, API, and about 100 apps:** use your CRM from Claude, ChatGPT, or Cursor, and connect tools like Slack, on every plan
- **Call notes and meeting briefs:** from Zoom, Google Meet, and Teams, with no bot in the call, on Pro
- **Ask Otto and deal updates:** answers about any customer, and suggested changes to your deals, on Pro
- **Sales forecast and deal reviews:** see what's likely to close and what each deal needs next, on Pro

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=bant-from-calls&start=crm
```

## What Happens After the Score

Numbers without a rule attached just decorate the CRM. Agree on this once:

| Score | What you do |
|---|---|
| 6 to 8 | Quote or demo within two days. Block time for it |
| 4 or 5 | One short call or email to ask about the zeros. Then score again |
| 0 to 3 | No proposal. Something useful once a month until they raise their hand |

For the IT company, that's two quotes, two short calls and two people on the monthly email. Compare that with writing six proposals at three hours each. Twelve hours saved, and the dental group gets its quote while the current guy still has a contract.

The bottom row takes some nerve. When the law firm asks for a proposal by Friday, try: "Happy to. So I don't waste your time, roughly what are you paying now, and is there a date you'd want this to start?" If they answer both, they jump to a 6 and it's worth a proposal. If they don't, you've got your Friday back.

## Four Ways the Score Fools You

**It gets old.** A 7 from January isn't a 7 in May. If nobody has said anything new for 60 days, take the timing back to 0.

**First calls score low, and that's fine.** People don't open with their budget. Look at how the score moves. A deal that goes from 3 to 6 in two calls is healthier than one that sits at 5.

**Reps can lead the witness.** "So you'd want this by summer, right?" "Sure." That's a 0, whatever the transcript looks like.

**New ideas have no budget.** If you sell something people don't know they need, nobody has set money aside for it. Then a missing budget means very little, and need deserves most of your attention. BANT works best for things companies already buy, like IT support.

And sometimes you should ignore it. If a hospital group with 400 beds calls and scores a 2, you call them back anyway. The score sorts your ordinary Tuesday. It doesn't overrule your eyes.

## Which Four Questions Get You There?

If your calls end with too many zeros, the scoring isn't the problem. These four questions fit into a normal conversation:

- **Budget:** "What are you spending on this today?" Much easier to answer than "What's your budget?"
- **Authority:** "Who else would want a say in this?"
- **Need:** "What made you look into this now?"
- **Timing:** "Is there a date this needs to be running by?"

The third one is the best opener of the lot. It often gets you need and timing in one breath, as in "Our current guy's contract ends April 30".

## Start With Last Week

Take last week's first calls, however many there were, and score them. By hand is fine, it's four numbers each. Then look at which one you've spent the most time on since.

If it's the one with the highest score, carry on. If it's the one that laughed at your jokes, well, now you know.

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
A: BANT for quick deals and first calls. MEDDICC for large ones with several people and months of meetings, where you need to know how the decision gets made.
```

```cta
See budget, decision maker and timing on every deal, in the buyer's own words. Try Omniscient free.
```
