---
title: "Customer Health Score: Definition and Best Tools (2027)"
slug: customer-health-score
target_keyword: "customer health score"
meta_description: "What a customer health score is, how to build a simple one out of five signals, how to test it on customers you've already lost, and which tools can keep it."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Build a ten-point customer health score, test it on the customers you lost last year, and pick a tool to keep it in."
---

# Customer Health Score: Definition and Best Tools (2027)

Customers usually show signs of leaving long before they cancel. They log in less, your main contact changes jobs, or emails go unanswered. Those signs tend to sit in different places, so they're easy to miss until the cancellation arrives.

A customer health score brings them together. This guide shows you how to build one from five signals, check it against customers you've already lost, and choose a tool to keep it in.

**A customer health score is one number or color that says how likely a customer is to stay, built from signals such as how much they use you, who you know there and whether problems are getting solved.** It tells you who to call this week, while a call can still change something.

- Five signals are enough to start. With ten or more, the score gets hard to explain, and people may stop trusting it.
- Test it on customers you've already lost before you use it on the ones you have.
- Decide what your team will do at each score, so the number leads to action.

## What goes into a health score

Say you make booking software for vets. You have 120 clinics paying you each month, and one customer success manager looks after all of them. She can't call 120 clinics a week, but she can call six. The score's purpose is to choose the six.

Look for signals that move before a customer leaves. These five work for many businesses:

| Signal | 2 points | 1 point | 0 points |
|---|---|---|---|
| **Use:** are they using it? | Most appointments go through it | Some do | Hardly any this month |
| **People:** who do we know? | Two or more contacts, both answer | One contact | Our contact left |
| **Problems:** is anything stuck? | Nothing open | Something open under a week | Open for longer, or the same thing again |
| **Talk:** when did we last speak? | This month, both ways | This quarter | They've stopped replying |
| **Result:** are they getting what they came for? | They've told us so | Probably | They've said no, or we don't know |

Add up the points and every clinic has a score out of 10:

- **8 to 10: healthy.** No action needed, and it's a good time to ask for a referral.
- **5 to 7: watch.** Something is slipping, so find out which signal dropped.
- **0 to 4: call this week.**

"We don't know" gives zero points on purpose. If nobody on your team can say whether a clinic is getting what it paid for, that's worth finding out.

Some common choices are missing from the list for a reason. Company size isn't there because large customers can be unhappy too. The renewal date tells you when to act, but it says nothing about how the customer feels. Survey scores make a useful sixth signal if you have them. Don't rely on them alone, because a customer can give you a 9 in April and still leave in June.

## Three customers, scored

Here's how three of those clinics might look on the same day.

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

Elm Street needs a call first, with low use and no recent contact. Notice that it has no open problems, which is probably because the clinic has stopped using the software enough to run into any. **A customer who never complains may have stopped using your product.**

Hill Farm is easier to overlook. The clinic uses the software all day, so a usage chart alone would show a strong account. But the person who bought it has left, and the new practice manager has never spoken to you. The next time she reviews the clinic's subscriptions, she may not know why this one matters.

That's why it helps to read the rows as well as the total. The total tells you who to call, and the rows tell you what to talk about.

## Test it before you trust it

This step takes an afternoon, and it shows you whether your signals would have warned you in time.

Take the customers you lost in the last year. Say 8 of the 120 clinics left. For each one, work out what the score would have been **three months before they left**. Then do the same for 40 clinics that stayed, picked at random.

| | Scored 0 to 4 | Scored 5 or more |
|---|---|---|
| Left (8) | 6 | 2 |
| Stayed (40) | 4 | 36 |

![Of 8 clinics that left, 6 had a low score three months earlier; of 40 that stayed, 4 did](test.svg "The share with a low score, three months earlier")

In this example, the score would have caught six of the eight. It would also have flagged 4 of the 40 that were fine. If the same rate held across all 112 clinics that stayed, you'd call about 11 that were fine. For most teams that's a small cost for reaching six customers earlier.

If the clinics that left and the clinics that stayed get similar scores, change the signals. Ask what the lost customers had in common, and score that. For one business it's unpaid invoices. For another, it's that they never finished setting up.

Look at the ones the score missed as well. If one clinic was bought by a chain and the other closed down, no score would have helped, and you can leave your signals as they are.

## What to do with the score

Agree on what your team does at each level and write it down. Here's a set of rules you can copy and adjust:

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

The "dropped 3 points" rule catches changes that the total can hide. A clinic that goes from 9 to 6 only lands in the "watch" group, but something happened there this month, and it's easier to fix while it's recent.

When you call, start with a question and leave any offer for later. "You've had fewer bookings through us this month. Is everything all right?" gives the customer room to explain. A discount offered too early can miss the real cause, which is often a small problem nobody reported.

## Common mistakes

**Using too many signals.** With twelve signals and weights such as 7.5%, few people can explain why a customer is orange. A score your team can't explain is one they'll stop checking.

**Scoring by feel.** "They love us" is easy to say about a friendly contact. Tie each point to something you can check, such as a date or a count.

**Scoring once a quarter.** A lot can change in three months. Once a month works if you do it by hand, and weekly is better if software does it.

**Using it to judge your team.** If a low score reflects badly on the account manager, scores will drift upward and stop being useful. Thank people for spotting a problem early.

## Which tool should you keep it in?

The right tool depends on where your signals already are.

| Tool | How the score works there | Suits you if |
|---|---|---|
| A spreadsheet | You fill in the five columns once a month | You have fewer than about 100 customers |
| [Omniscient](/for/customer-success/) | Number fields for each signal with a formula for the total, and suggested updates from calls and emails | The warning signs are in conversations |
| [HubSpot Service Hub](https://knowledge.hubspot.com/help-desk/customize-a-health-score-in-the-customer-success-workspace) | A points-based score builder with events, properties and labels | You already use HubSpot for support |
| A customer success platform | A whole system built around keeping customers | You have a team for it |

### A spreadsheet

A spreadsheet is the best place to begin. Use one row per customer, five columns for the signals and one for the total. After a couple of months you should see whether the score helps and which signals matter, before you've paid for any software.

**The drawback** is the manual work. Once filling it in takes longer than the calls it leads to, move to a tool that updates itself.

### Omniscient

Omniscient is an agentic CRM for B2B teams, with an AI agent called Otto that reads your synced emails and call notes. It doesn't have a health score builder, but its custom fields can hold the ten-point score from this article. Here's how you'd set it up for the 120 clinics.

#### 1. Add the five signals

In Settings, Data model, Companies, press New field and add five number fields: Use, People, Problems, Talk and Result. Then add a formula field called Health score that sums them. Companies also come with a Health field, which you can set to Healthy, Watch or At risk.

![The fields on Companies in Omniscient, including Health as a select field next to ARR and Plan](/assets/blog/product/data-model.webp "Health sits next to ARR and Plan, and you add a number field for each signal")

Each field can be Off, Suggest or Fill when empty. Set Result to Suggest, and when a clinic writes "we've cut our no-shows in half", Otto can suggest a 2 with that sentence beside it.

#### 2. Let email and calendar fill in two signals

The Last touch and Next meeting columns update from your connected inboxes, which tells you the Talk score at a glance. For People, saved contacts are checked once a month for job changes. If the practice manager at Hill Farm Vets moves to another company, you find out without waiting for a bounced email.

#### 3. Open the list of six

Save a view of customers with a Health score of 4 or less, sorted by ARR, and name it "Call this week". Pulse gives you a second way to look: it puts every account on a map and lists the ones that need attention beside it.

![The Pulse page in Omniscient with 14 accounts on a map, the total value, and one account listed under Needs you](/assets/blog/product/pulse-map.webp "All accounts at once, with the one that needs attention on the right")

#### 4. Prepare the call

A saved skill can do the reading for you. The one below checks a customer's ARR, plan, health and renewal date, reads the last 30 days of emails and meetings, and answers in three lines. You'd run it on Elm Street before you pick up the phone.

![A skill named Renewal check in Omniscient with three steps that read a customer's fields, emails and meetings and describe how the renewal looks](/assets/blog/product/skill-file.webp "A renewal check your team can write once and run on any customer")

You can also ask, "Which customers haven't replied in a month?" and get a list with the last email for each.

**The drawback** is that it doesn't work out points from product logins. If use of your product is your main signal, you'd have to send that data in through the [API](/developers/), type it in once a month, or pick a tool with a points-based score builder.

Starter is $19 a month for the whole team with 1 connected inbox, which fits the single customer success manager in this example. Otto's suggestions, skills and answers add $20 a month for each person who uses them, so she'd pay $39.

### HubSpot Service Hub

HubSpot has a dedicated score builder in its customer success workspace. You add groups of events or properties, give or take away points, set a maximum for each group, and choose the thresholds and labels. Ready-made groups cover support tickets, meetings and survey answers.

It makes most sense when your tickets are already in HubSpot, because those records feed the score. **The drawback** is the plan you need. HubSpot's help page lists Service Hub Professional or Enterprise, plus a Service seat for the person using it.

### A customer success platform

Gainsight, Totango and Custify are three names you'll come across in this group. These systems are built for teams whose full-time job is keeping customers, so they're worth a look once you have several customer success managers.

Bring your five signals to the demo and ask, "Show me how each of these gets in here, with our data." The answer tells you how much setup is involved. For a team of one or two people, a spreadsheet or a field in your CRM is usually enough.

## Conclusion

You can build a first health score in a day. Choose five signals, give each zero to two points, set three levels and agree on an action for each. Then check it against the customers you lost last year to see whether it would have warned you.

Once it holds up, call the customer with the lowest score and ask what's changed. Update the scores each month, and you'll soon see which signals tell you the most. Good luck with your first few calls.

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
See which customers have gone quiet, and reach out while there's still time to help.
```
