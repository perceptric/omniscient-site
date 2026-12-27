---
title: "Sales Win Rate: How to Track and Improve It (2027)"
slug: sales-win-rate
target_keyword: "sales win rate"
meta_description: "Work out your sales win rate, split it so it tells you something, and raise it by choosing better deals. With a full example, a loss review sheet and formulas."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to calculate win rate, why one number isn't enough, and what to change once you've split it."
---

# Sales Win Rate: How to Track and Improve It (2027)

I can raise your win rate this afternoon. Stop chasing anything you aren't already sure of. By Friday you'll be winning nine out of ten, and by next month you'll be out of business.

That's the odd thing about win rate. It's one of the most useful numbers in sales and one of the easiest to fool, including by accident. So this guide covers how to work it out, and then what to look at so it tells you something true.

**Sales win rate is the share of finished deals that you won: deals won, divided by deals won plus deals lost.** If 80 deals finished last year and you won 20, your win rate is 25%.

- Leave open deals out of it.
- Split it by where the deals came from. That's where the surprises are.
- The quickest honest way to raise it is to stop working on deals you nearly always lose.

## How to calculate your win rate

**Win rate = won ÷ (won + lost)**

Say you sell fire alarm maintenance to apartment buildings. Your people visit twice a year, test everything and sign the book. Last year 80 deals finished: 20 signed and 60 didn't.

20 ÷ 80 = **25%**

Three decisions to make once and then stick to:

**What counts as a deal?** Start counting when there's been a real conversation and a real building. If one colleague opens a deal for every business card and another waits until the quote, their win rates can't be compared.

**What counts as lost?** Anything you've stopped working on. If quiet deals stay "open" for ever, your win rate looks wonderful, because half your losses are hiding.

**Which period?** Use the date the deal finished. For a small team, look at the last twelve months, updated every quarter. With 10 deals a quarter, one extra win moves the number by 10 points, and you'll be celebrating noise.

You can also do it in money: value won divided by value finished. If the two are far apart, you've learned something. Winning 25% of deals and 12% of the value means you're losing the big ones.

### In a spreadsheet

Put the status in column C and the amount in column D. Then:

```
By count:  =COUNTIF(C:C,"Won") /
   (COUNTIF(C:C,"Won")+COUNTIF(C:C,"Lost"))

By value:  =SUMIF(C:C,"Won",D:D) /
   (SUMIF(C:C,"Won",D:D)+SUMIF(C:C,"Lost",D:D))
```

## What's a good win rate?

You'll see averages quoted all over the place. I wouldn't use them. A company that answers public tenders and one that lives off referrals can be equally good and have win rates that look like different sports.

The comparison that helps is you against you: this year and last year, this kind of deal and that kind. Which brings us to the interesting part.

## Split it before you try to fix it

25% is an average of very different things. Here are the same 80 deals by where they came from:

| Source | Finished | Won | Win rate |
|---|---|---|---|
| Referral from a building manager | 16 | 9 | 56% |
| Website inquiry | 18 | 6 | 33% |
| Cold outreach | 12 | 2 | 17% |
| Tender lists | 34 | 3 | 9% |
| **Total** | **80** | **20** | **25%** |

![Win rate by source: referrals 56%, website 33%, cold outreach 17% and tenders 9%](by-source.svg "The same company, four different win rates")

Nobody in this company has a "25% win rate". They're brilliant at referrals and dreadful at tenders, and they spend most of their time on tenders.

Now add hours. Say a tender takes 9 hours to fill in, and a referral takes about 5 hours from first call to signature:

- Tenders: 34 × 9 = 306 hours for 3 wins, or **102 hours a win**
- Referrals: 16 × 5 = 80 hours for 9 wins, or about **9 hours a win**

That's the number I'd put on the wall.

Other splits worth trying: by size of deal, by type of customer, by who you lost to, and by whether the person who signs was ever in a meeting. Do one at a time. If a pile has fewer than ten deals in it, treat it as a hint and nothing more.

## Look at how you lose

There are three ways to lose, and they need different medicine. The fire alarm company's 60 losses:

```graphic
kind: rows
# 60 lost deals, three kinds of losing
26 did nothing | [~ No decision] | They kept the old arrangement. You hadn't given them a reason to change now
22 went elsewhere | [- Competitor] | Somebody else suited them better, or got there first
12 were never right | [= Not a fit] | Too far away, too small, or already tied into a contract
```

The biggest pile isn't the competitor. It rarely gets a meeting of its own, because "they decided not to do anything" doesn't feel like a defeat. It is, though, and it's a different problem from price.

Which means you need honest loss reasons. "Price" is what people say when they're being polite. A better way to find out is to ask, a week or two later, when nothing's at stake:

> Hi Joan, no need to change your mind, I promise. We're trying to get better at this. What made you go the way you did, and was there a moment when we lost you?

Not everyone answers. The ones who do are worth more than a sales course. Write their words down exactly, next to the reason you'd assumed.

## How to improve your win rate

### 1. Say no sooner

The company goes through its 34 tenders and notices that all three wins had something in common: they knew someone in the building before the paperwork arrived. So they make a rule. No contact inside, no tender.

That leaves 12 tenders a year instead of 34. Suppose they still win the same 3:

| | Before | After |
|---|---|---|
| Deals finished | 80 | 58 |
| Won | 20 | 20 |
| **Win rate** | **25%** | **34%** |
| Hours on tenders | 306 | 108 |

Win rate up nine points. And look carefully: they haven't sold one more contract. If they stop there, it's a vanity project. The gain is the **198 hours**, roughly five working weeks, that they can now spend on referrals and website inquiries, where they win.

So whenever you see your win rate go up, ask what you did with the time.

### 2. Spend the time where you win

Nine of 16 referrals said yes. So, how do you get to 30 referrals? Ask. After every good annual test, the engineer says: "Do you know anyone else managing a building like this?" Put it in the visit checklist, because nobody remembers it otherwise.

You'd expect the win rate on referrals to drop a bit as you get more of them. That's fine. Even at 40%, 14 more would bring five or six new contracts.

### 3. Give "do nothing" a price

For those 26, the competitor was Tuesday carrying on as normal. Help them see what normal costs. What happens at the next inspection if the book isn't signed? Who gets the call at 3 in the morning when it goes off for no reason? How often was that last year?

Ask, and let them do the adding up. If it turns out that doing nothing really is fine for them, you've just saved yourself a quote.

### 4. Get to the person who signs

Go back through ten wins and ten losses and mark whether the decision maker was ever in the conversation. Don't take my word for what you'll find. It's a 20-minute job, and it may be the clearest pattern you find.

### 5. Fix the stage where they leave

If you lose people right after the quote, work on the quote. If you lose them after the site visit, go along on one. Better "closing" won't help with a leak three steps earlier.

### 6. Answer first

When two companies are equally good, the one that rang back on the same day has an advantage. It's not clever, but it's the cheapest item on this list.

## A loss review you'll keep doing

Once a month, 30 minutes, three lost deals. Pick them at random, or everyone brings the ones they can explain.

```
LOSS REVIEW                 Date:

Deal:              Source:        Value:
They chose:  someone else / nothing / not a fit
What they told us (their words):
What we think happened:
Last moment it could have gone another way:
Did we meet the person who signs?  yes / no

One thing to do differently next time:
```

Nobody's on trial. If the same line turns up three months in a row, you've found your project for the quarter.

## Tracking it without a monthly export

Any CRM can give you won divided by finished, as long as people close their lost deals and pick a reason. That "as long as" is the hard part.

Two habits help. Make the loss reason a short list of five or six, plus a line for what they said. And when a deal goes quiet, close it, so the loss gets counted in the month it happened.

[Omniscient](/product/ask-ai/), our own CRM, takes some of the digging out of it. It keeps every email and call on the deal, so when you review a loss you can ask what the buyer said about price, or about switching, and get the quote with the date. You can also [ask for a report in a sentence](/pricing/), such as win rate by source for the last twelve months. That needs the source filled in on each deal, and no software can guess it if nobody ever wrote it down.

![A table of companies in Omniscient with owner, relationship and yearly value](/assets/blog/product/companies-list.webp "Fields you can split by are only useful if they're filled in")

And if you've got fewer than 50 finished deals a year, print the list and use a highlighter. It's surprisingly good.

## Conclusion

Work out the one number, then immediately stop looking at it and split it by source. Find the row with lots of work and few wins, and decide what you'll stop doing.

For the fire alarm company it was tenders. I'd guess you already have a feeling about yours. Go and count it.

```faq
Q: How do you calculate sales win rate?
A: Divide the deals you won by all the deals that finished, won and lost. Leave open deals out. If you won 20 and lost 60, that's 20 divided by 80, or 25%.
Q: What is a good sales win rate?
A: One that's higher than your own last year without fewer sales. It varies too much by business to compare: in the example above, the same company wins 56% of its referrals and 9% of its tenders.
Q: What's the difference between win rate and close rate?
A: People often use them for the same thing. Some use close rate for sales divided by all leads, and win rate for sales divided by finished deals. Ask which one is meant before comparing.
Q: Why did my win rate go down?
A: You may have closed a lot of old deals as lost, added a new source of leads, or started going after bigger customers. Split it by source and size before you worry.
Q: How can I improve my win rate quickly?
A: Look at the source where you lose most often, and stop taking on those deals unless something makes them different. Then put the time you saved into the source where you win most.
```

```cta
Ask what your lost deals said, and get the answer with the quote and the date.
```
