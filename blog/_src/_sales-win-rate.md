---
title: "Sales Win Rate: How to Track and Improve It (2027)"
slug: sales-win-rate
target_keyword: "sales win rate"
meta_description: "Work out your sales win rate, split it so it tells you something, and raise it by choosing better deals. With a full example, a loss review sheet and formulas."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to calculate win rate, why one number isn't enough, and what to change once you've split it."
---

# Sales Win Rate: How to Track and Improve It (2027)

Your win rate shows how many of your sales opportunities turn into customers. Used well, it helps you forecast more accurately and decide which deals deserve your team's time.

It can also mislead you. A team can raise its win rate just by working on fewer deals, even as its sales fall. This guide shows you how to calculate the number, how to split it so it's useful, and how to improve it in a way that brings in more business. One worked example runs from start to finish, and there's a loss review sheet to copy.

**Sales win rate is the share of finished deals that you won: deals won, divided by deals won plus deals lost.** If 80 deals finished last year and you won 20, your win rate is 25%.

- Leave open deals out of the calculation.
- Split the number by where the deals came from, because the differences can be large.
- Look first at the deals you nearly always lose. Spending less time on them frees up hours for better ones.

## How to calculate your win rate

**Win rate = won ÷ (won + lost)**

Say you sell fire alarm maintenance to apartment buildings. Your engineers visit twice a year, test the system and sign the logbook. Last year 80 deals finished, of which 20 signed and 60 didn't.

20 ÷ 80 = **25%**

Before you rely on the result, agree on three definitions with your team:

**What counts as a deal?** Start counting after a real conversation about a specific building. If one person opens a deal for every business card and another waits until the quote, you can't compare their win rates.

**What counts as lost?** Include every deal you've stopped working on. If quiet deals stay open indefinitely, your win rate looks higher than it really is.

**Which period?** Use the date each deal finished. A small team should look at the last twelve months and update the number every quarter. With only 10 deals in a quarter, one extra win moves the rate by 10 points, so a short period can be misleading.

You can also calculate it by value: the value won divided by the value finished. Compare the two results. If you win 25% of your deals and only 12% of the value, you're losing the larger ones.

### In a spreadsheet

Put the status in column C and the amount in column D, then use these formulas:

```
By count:  =COUNTIF(C:C,"Won") /
   (COUNTIF(C:C,"Won")+COUNTIF(C:C,"Lost"))

By value:  =SUMIF(C:C,"Won",D:D) /
   (SUMIF(C:C,"Won",D:D)+SUMIF(C:C,"Lost",D:D))
```

## What's a good win rate?

Published averages are of limited use, because they mix companies that sell in very different ways. A business that answers public tenders and one that grows through referrals can both be healthy and have very different win rates.

Your own history is a better guide. Compare this year with last year, and one type of deal with another.

## Split your win rate by source

The 25% in our example is an average of four quite different results. Here are the same 80 deals by where they came from:

| Source | Finished | Won | Win rate |
|---|---|---|---|
| Referral from a building manager | 16 | 9 | 56% |
| Website inquiry | 18 | 6 | 33% |
| Cold outreach | 12 | 2 | 17% |
| Tender lists | 34 | 3 | 9% |
| **Total** | **80** | **20** | **25%** |

![Win rate by source: referrals 56%, website 33%, cold outreach 17% and tenders 9%](by-source.svg "One company's win rate for each source of deals")

The company does very well with referrals and wins few tenders, yet tenders are its largest group of deals.

Adding the time spent makes the difference clearer. Say a tender takes 9 hours to complete, and a referral takes about 5 hours from the first call to the signature:

- Tenders: 34 × 9 = 306 hours for 3 wins, or **102 hours a win**
- Referrals: 16 × 5 = 80 hours for 9 wins, or about **9 hours a win**

Hours per win is worth tracking next to your win rate, because it shows where an extra hour of work is most likely to pay off.

You can also split by deal size, customer type, the competitor you lost to, or whether the person who signs joined a meeting. Try one split at a time. If a group has fewer than ten deals, treat the result as a hint until you have more.

## Look at why you lose

Lost deals fall into three broad groups, and each one needs a different response. Here are the fire alarm company's 60 losses:

```graphic
kind: rows
# 60 lost deals in three groups
26 made no change | [~ No decision] | They kept their current arrangement and didn't see a strong reason to change now
22 chose someone else | [- Competitor] | Another company suited them better or replied sooner
12 weren't a match | [= Not a fit] | Too far away, too small, or already tied into a contract
```

The largest group didn't choose a competitor. They decided to change nothing. This kind of loss is easy to overlook, because there's no rival to discuss, and a lower price may not fix it.

To see patterns like this, you need accurate loss reasons. Buyers may say "price" because it's a simple and polite answer. You can learn more by asking a week or two later, once the decision is behind them:

> Hi Joan,
>
> Thank you again for considering us. I'm not writing to change your mind, but I'd value your view so we can improve.
>
> What decided it for you, and was there a point when we became less of a fit?

Some people won't reply, but the answers you do get can be very useful. Record them in the buyer's own words, next to the reason you had assumed.

## How to improve your win rate

### 1. Turn down poor-fit deals sooner

When the company reviews its 34 tenders, it finds that all three wins had something in common. The team already knew someone at the building before the tender arrived. So it sets a rule to answer a tender only when it has a contact there.

That leaves 12 tenders a year instead of 34. Suppose it still wins the same 3:

| | Before | After |
|---|---|---|
| Deals finished | 80 | 58 |
| Won | 20 | 20 |
| **Win rate** | **25%** | **34%** |
| Hours on tenders | 306 | 108 |

The win rate rises by about nine points, but the number of new contracts is the same. The real gain is **198 hours**, about five working weeks, that the team can now spend on referrals and website inquiries.

Whenever your win rate goes up, check that your total sales are holding steady or growing as well.

### 2. Spend more time where you win

Nine of the 16 referrals became customers, so the next question is how to get to 30 referrals. A simple way is to ask. After a good annual test, the engineer can say, "Do you know anyone else who manages a building like this?" Add the question to the visit checklist so it happens every time.

The win rate on referrals may drop a little as you get more of them. That's fine. Even at 40%, 14 more referrals would bring in five or six new contracts.

### 3. Show the cost of making no change

For the 26 buyers who stayed as they were, help them work out what their current setup costs. You could ask what happens at the next inspection if the logbook isn't signed, or who gets the call when there's a false alarm at night, and how often that happened last year.

Let the buyer answer in their own numbers. If staying as they are turns out to be fine for them, you've both saved the time a quote would take.

### 4. Meet the person who signs

Look back at ten wins and ten losses, and mark whether the decision maker took part in the conversation. It takes about 20 minutes. If the wins mostly involved that person and the losses didn't, make an early introduction part of your process.

### 5. Fix the stage where buyers leave

If deals stop after the quote, review the quote. If they stop after the site visit, join a few visits and see what happens. Work on the stage where you lose people before you spend time on closing skills, because those buyers never get that far.

### 6. Reply quickly

When two companies look equally good, the one that replies on the same day has an advantage. A fast first answer costs little and shows the buyer what working with you will be like.

## A monthly loss review

Set aside 30 minutes a month to go through three lost deals. Choose them at random, so you see a fair sample instead of only the ones that are easy to explain.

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

Keep the review about the process, so people feel comfortable sharing what went wrong. If the same point comes up three months in a row, make it your project for the next quarter.

## Tools for tracking your win rate

Most CRMs (customer relationship management software) can work out your win rate if your team closes its lost deals and records a reason. Two habits help with that. Keep the list of loss reasons to five or six, with a line for what the buyer said. Close deals that have gone quiet, so each loss is counted in the right period.

[Omniscient](/product/ask-ai/) is an agentic CRM that helps with the number and with the reasons behind it. For the fire alarm company, you'd add three fields to your deals by hand: Source, with the four choices from the table above, Loss reason, with No decision, Competitor and Not a fit, and a text field for what the buyer said.

Every finished deal then has a Won or Lost stage, a close date and a source. Filter the table to deals that closed in the last twelve months and group it by Source to count 9 wins out of 16 for referrals. With the AI add-on, you can [ask for the report in a sentence](/pricing/): "Win rate by source for the last twelve months."

![The Opportunities table in Omniscient with the stage, amount, close date and owner of each deal, including two marked Won and one marked Lost](/assets/blog/product/deals-table.webp "Won and lost deals stay in the same table, with their amount and close date")

For the monthly loss review, open one of the three lost deals and ask the built-in agent, Otto, "What did Joan say about switching, and when did she last reply?" You get her sentence with the email it came from, which answers two lines of the review sheet. To look at all 60 losses together, pick the Study closed deals skill. Skills are saved instructions you open by typing /.

A report by source is only as good as the source field, so make it required before a deal moves to your second stage. The table, fields and filters are free. Saving emails from one inbox costs $19 a month for the whole team, and the AI add-on is $20 a month for each person who uses it.

If you have fewer than 50 finished deals a year, a spreadsheet with the formulas above will give you everything you need at no extra cost.

## Conclusion

Start by calculating your overall win rate, then split it by source and add the hours you spend. Look for the group that takes a lot of work and brings in few wins, and decide what you could stop doing or do differently.

In our example, that group was tenders. Yours may be a type of customer, a deal size or a lead source. An hour with last year's deals should be enough to find it, and we hope it leads to a stronger year.

```faq
Q: How do you calculate sales win rate?
A: Divide the deals you won by all the deals that finished, won and lost. Leave open deals out. If you won 20 and lost 60, that's 20 divided by 80, or 25%.
Q: What is a good sales win rate?
A: One that's higher than your own last year without fewer sales. It varies too much by business to compare: in the example above, the same company wins 56% of its referrals and 9% of its tenders.
Q: What's the difference between win rate and close rate?
A: People often use them for the same thing. Some use close rate for sales divided by all leads, and win rate for sales divided by finished deals. Ask which one is meant before comparing.
Q: Why did my win rate go down?
A: You may have closed a lot of old deals as lost, added a new source of leads, or started going after bigger customers. Split it by source and size to find out which.
Q: How can you improve your win rate quickly?
A: Look at the source where you lose most often, and stop taking on those deals unless something makes them different. Then put the time you saved into the source where you win most.
```

```cta
Ask what your lost deals said, and get the answer with the quote and the date.
```
