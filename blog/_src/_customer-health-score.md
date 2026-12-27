---
title: "Customer Health Score: Definition and Best Tools (2027)"
slug: customer-health-score
target_keyword: "customer health score"
meta_description: "What a customer health score is, how to build a simple one out of five signals, how to test it on customers you've already lost, and which tools can keep it."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Build a ten-point customer health score, test it on last year's leavers, and pick a tool to keep it in."
---

# Customer Health Score: Definition and Best Tools (2027)

The cancellation email is always so polite. "We've really enjoyed working with you, but we've decided to go in a different direction."

You're surprised. Then you go back through the account, and you're not surprised at all. They stopped logging in around March. Your main contact left in May. Nobody had answered your last two emails. It was all there, spread over four different places, and no one had put it together.

A customer health score puts it together.

**A customer health score is one number or color that says how likely a customer is to stay, built from signals such as how much they use you, who you know there and whether problems are getting solved.** Its job is simple: to tell you who to call this week, while a call can still change something.

- Five signals are enough. Ten make a very nice dashboard that nobody believes.
- Test it on customers you've already lost before you trust it on the ones you've got.
- A score nobody acts on is decoration.

## What goes into a health score

Say you make booking software for vets. You've got 120 clinics paying you each month, and one person, Nina, looks after all of them. She can't call 120 clinics a week. She can call six. The score's only purpose is to choose the six.

Look for signals that move *before* a customer leaves. These five work for a lot of businesses:

| Signal | 2 points | 1 point | 0 points |
|---|---|---|---|
| **Use:** are they using it? | Most appointments go through it | Some do | Hardly any this month |
| **People:** who do we know? | Two or more contacts, both answer | One contact | Our contact left |
| **Problems:** is anything stuck? | Nothing open | Something open under a week | Open for longer, or the same thing again |
| **Talk:** when did we last speak? | This month, both ways | This quarter | They've stopped replying |
| **Result:** are they getting what they came for? | They've told us so | Probably | They've said no, or we don't know |

Add them up and every clinic has a score out of 10. Then:

- **8 to 10: healthy.** Leave them in peace, and maybe ask for a referral.
- **5 to 7: watch.** Something's slipping. Find out which row.
- **0 to 4: call this week.**

"We don't know" gives zero points on purpose. If nobody on your team can say whether a clinic's getting what it paid for, that's a finding.

You'll notice what isn't on the list. Company size isn't, because a big customer can be miserable. The date they renew isn't either. It tells you when to act and nothing about how they feel. And I left out survey scores. If you've got them, use them as a sixth signal, but plenty of customers give you a 9 in April and leave in June.

## Three customers, scored

```graphic
kind: table
# Three clinics on the same Monday
Signal | Paws & Co | Hill Farm Vets | Elm Street
Use | 2 | 2 | 0
People | 2 | 0 | 1
Problems | 1 | 2 | 2
Talk | 2 | 1 | 0
Result | 2 | 1 | 0
Score | [+ 9 healthy] | [~ 6 watch] | [- 3 call]
```

Elm Street is an easy one. Low use, no talk, call them. What would you say, though? Look at the rows. They've got no open problems, because they've stopped using it enough to have any. **Silence from a customer is easy to mistake for happiness.**

Hill Farm is the interesting one. They use the software all day long, and on a usage chart they'd be your star. But the person who bought it has left. The new practice manager has never met you, and at some point she'll go down the list of subscriptions and ask "what's this?"

So read the rows, not only the total. The number tells you who, and the rows tell you why.

## Test it before you trust it

This is the step most people skip, and it takes an afternoon.

Take the customers you lost in the last year. For the vet software, that's 8 clinics. For each one, work out what the score would have been **three months before they left**. Then do the same for 40 clinics that stayed, picked at random.

| | Scored 0 to 4 | Scored 5 or more |
|---|---|---|
| Left (8) | 6 | 2 |
| Stayed (40) | 4 | 36 |

![Of 8 clinics that left, 6 had a low score three months earlier; of 40 that stayed, 4 did](test.svg "The share with a low score, three months earlier")

So the score would have caught six of the eight. It would also have flagged 4 in 40 that were fine. Across all 112 clinics that stayed, that's about 11 calls Nina didn't need to make, spread over a year. I'd take that.

If your result looks like a coin toss, change the signals. Ask what those leavers had in common, and score that. For one business it's unpaid invoices. For another it's that they never finished setting up.

And look at the two it missed. If one was bought by a chain and the other closed down, no score would have helped. Let them go.

## What to do with the score

Agree on what each color means in terms of work, or it'll become a weather report.

```
HEALTH SCORE RULES

0 to 4   Call within 5 days. Ask before you offer:
         "What's changed since you started?"
5 to 7   Fix the weakest row this month.
         Contact left?    Meet the new one.
         Not using it?    Show them one feature.
         Problem stuck?   Own it until it's solved.
8 to 10  No action. Ask for a referral or a quote.

Dropped 3 points or more since last month:
         treat as 0 to 4, whatever the total.

Who updates it:               When:
```

That "dropped 3 points" rule does a lot of work. A clinic that goes from 9 to 6 is still in the "watch" zone, but something happened there this month, and you want to hear about it while it's fresh.

When Nina calls, the first question matters more than the offer. "I saw you've had fewer bookings through us this month, is everything all right?" is better than a discount. Often it turns out to be something small and annoying that nobody reported.

## Common mistakes

**Too many signals.** With twelve things and weights such as 7.5%, nobody can explain why a customer is orange. If Nina can't explain it, she won't trust it, and she'll go back to her gut feeling.

**Letting the account's owner score by feel.** "They love us" is what everyone says about a friendly contact. Tie each point to something you could check.

**Scoring once a quarter.** A lot can happen in a quarter. Once a month by hand is fine. Weekly is better if software does it.

**Using it to judge people.** If a low score makes someone look bad, scores will be high. Praise whoever spots a red one early.

## Which tool should you keep it in?

It depends on where your signals live.

| Tool | How the score works there | Suits you if |
|---|---|---|
| A spreadsheet | You fill in the five columns once a month | You have fewer than about 100 customers |
| [Omniscient](/for/customer-success/) | A health field with your own options, and it suggests updates from calls and emails | The warning signs are in conversations |
| [HubSpot Service Hub](https://knowledge.hubspot.com/help-desk/customize-a-health-score-in-the-customer-success-workspace) | A points-based score builder with events, properties and labels | You already use HubSpot for support |
| A customer success platform | A whole system built around keeping customers | You have a team for it |

### A spreadsheet

Start here. Really. One row per customer, five columns, a total. You'll find out in two months whether the score helps, and which signals matter, before you've paid anybody.

It stops working when filling it in takes longer than the calls it leads to.

### Omniscient

This one's ours. You add a health field to your companies with the options you want, such as Healthy, Watch and At risk, and Omniscient can suggest a change after a call or an email, for you to accept or skip. It also flags accounts that have gone quiet or lost a key contact, which covers two of the five rows without any typing. And you can ask "which customers haven't replied in a month?" and get a list.

![The fields on a company in Omniscient, including Health as a select field next to ARR and Plan](/assets/blog/product/data-model.webp "Health is a field you set up yourself, with the words your team uses")

It doesn't work the points out for you from product logins. If use of your product is the main signal, you'd have to send that in yourself through the [API](/developers/), or pick a tool made for it.

### HubSpot Service Hub

HubSpot has a proper score builder in its customer success workspace. You add groups of events or properties, give or take away points, set a maximum for each group, and choose the thresholds and labels. It comes with ready groups for things like support tickets, meetings and survey answers. According to its help page, you need Service Hub Professional or Enterprise and a Service seat.

It makes most sense when your tickets are in HubSpot as well, because that's where the points come from.

### A customer success platform

Gainsight, Totango and Custify are names you'll come across here. These are systems for teams whose full-time job is keeping customers. They're worth a look when you've got several Ninas. When you talk to them, take your five signals along and ask one thing: "Show me how each of these gets in here, with our data." The demo will be a lot shorter and a lot more useful.

## Conclusion

You can build a health score on a whiteboard before lunch: five signals, zero to two points each, three colors and a rule for each one. Check it against the customers you lost last year, and you'll know by the end of the day if it's any good.

Then pick up the phone to the lowest one. Ask what's changed. It's a much nicer conversation than the one that starts with "we've decided to go in a different direction".

```faq
Q: What is a customer health score?
A: It's a single number or color that shows how likely a customer is to stay with you. It combines a few signals, such as how much they use your product, how recently you spoke and whether they have open problems.
Q: How do you calculate a customer health score?
A: Pick about five signals, give each 0, 1 or 2 points using rules you can check, and add them up. A total of 8 to 10 is healthy, 5 to 7 needs watching and 0 to 4 needs a call this week.
Q: What is a good customer health score?
A: On a ten-point scale, 8 or more. A sudden drop matters more than the number itself, so look at anyone who loses three points in a month, even if their total still looks fine.
Q: How often should you update health scores?
A: Once a month if you do it by hand, and weekly if software does it. Update a customer straight away when your main contact leaves.
Q: Is a customer health score the same as NPS?
A: No. NPS is what a customer says in a survey. A health score also counts what they do, such as using the product, replying and reporting problems. You can use a survey answer as one of the signals.
```

```cta
Hear about the quiet customers while there's still time to call them.
```
