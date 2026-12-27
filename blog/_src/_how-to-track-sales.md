---
title: "How to Track Sales: A Step-by-Step Guide (2027)"
slug: how-to-track-sales
target_keyword: "how to track sales"
meta_description: "Learn how to track sales in one spreadsheet: the ten columns to use, formulas to copy, which activities to count and a Friday routine that takes 15 minutes."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Track your sales in one sheet with ten columns, four formulas and a 15-minute Friday habit."
---

# How to Track Sales: A Step-by-Step Guide (2027)

Ask a small business owner how sales are going and you'll often get the bank balance. It's a real number, but it's an old one. The orders behind it came from talks you had in the spring.

If you want to know how sales *are* going, and not how they went, you have to look a bit earlier in the chain. That's all sales tracking is.

**To track sales, keep one list with a row for every possible order, note the stage, the value and the next step, and check it once a week. Count a few activities as well, such as first contacts and quotes, because they tell you what next month looks like.** You can do it in a spreadsheet, and I'd start there.

- Ten columns are enough.
- Four numbers tell you if you're on course.
- It takes a couple of minutes a day and 15 on a Friday.

## Step 1: Decide what you want to know

People often start by making a big sheet and get tired of it by Wednesday. So start with the questions. For most small teams there are four:

1. How much did we sell this month?
2. How much is likely to come in next month?
3. Who do I need to call today?
4. What's working?

If a column doesn't help to answer one of those, leave it out.

Our example is a small company that makes embroidered workwear: polo shirts and jackets with your logo on them, for builders, cafés and garden centers. There are two people, Jo and Amir. An average order is $1,800, and they'd like to sell $9,000 a month.

## Step 2: Set up one sheet

One. Not one for Jo and one for Amir. Open a new spreadsheet, call the first tab "Deals" and give it these columns:

| Column | What goes in | Example |
|---|---|---|
| A. Company | Who might buy | Green Thumb Garden Center |
| B. Contact | A person, with a number | Lydia, 555 0142 |
| C. Came from | One word from a short list | Referral |
| D. First contact | Date | Mar 3 |
| E. Stage | From a short list | Quote sent |
| F. Value | Your best guess | $2,100 |
| G. Next step | What, exactly | Take fabric samples over |
| H. Next step date | When | Mar 19 |
| I. Closed on | Date you won or lost it | |
| J. Why | One sentence, when it ends | |

Column J is the one you'll thank yourself for in December.

Make E and C drop-down lists, or in two months you'll have "Quote", "quoted", "Quote sent" and "qote sent", and no formula in the world will add them up. For the workwear company, five stages do the job: **Contacted, Talking, Quote sent, Won, Lost.**

Then put in everything that's open right now. Look through your sent emails for the last two months, because that's where the forgotten ones are.

## Step 3: Add four formulas

Make a second tab called "Month". In A1, put the first day of the month, such as March 1. Then:

```
Sold this month
=SUMIFS(Deals!F:F, Deals!E:E, "Won",
  Deals!I:I, ">="&A1,
  Deals!I:I, "<"&EDATE(A1,1))

Number of orders this month
=COUNTIFS(Deals!E:E, "Won",
  Deals!I:I, ">="&A1,
  Deals!I:I, "<"&EDATE(A1,1))

Quotes waiting for an answer, in money
=SUMIFS(Deals!F:F, Deals!E:E, "Quote sent")

Next steps that are late
=COUNTIFS(Deals!H:H, "<"&TODAY(),
  Deals!H:H, ">0",
  Deals!E:E, "<>Won", Deals!E:E, "<>Lost")
```

The same formulas work in Google Sheets and Excel. If the last one says 11, you know what you're doing this afternoon.

## Step 4: Count the activities that lead to sales

Orders come last. If you only track those, you find out about a bad month when it's over. So count what happens before.

You don't need to log every email. For this company, three things matter: new companies contacted, real conversations, and quotes. Jo keeps a tally on paper by the phone and types it in on Friday. Here's March:

![March for the workwear company: 72 new contacts, 18 conversations, 9 quotes and 4 orders](march.svg "What led to four orders in March")

Four orders at $1,800 is $7,200. The goal was $9,000. So what would it take to get there? Work it out backward from March:

| To get | You need | Because in March |
|---|---|---|
| $9,000 | 5 orders | An order is $1,800 on average |
| 5 orders | 12 quotes | 4 of 9 quotes said yes |
| 12 quotes | 24 conversations | Half of the talks led to a quote |
| 24 conversations | 96 new contacts | 1 in 4 contacts turned into a talk |

There are about 21 working days in a month, so 96 contacts means five a day between two people.

Isn't that a calmer thought than "we need $9,000"? You can't decide to sell $9,000 tomorrow. You can decide to write to five garden centers.

A warning, though. As soon as you count something, people do more of it, whether it's useful or not. If you praise Amir for contacts, you'll get 200 contacts with no hope in them. Always look at the number next to it.

## Step 5: Update it at the same moment each day

This is where most sales tracking dies. The sheet's fine, but nobody opens it.

Tie it to something you do anyway. Right after each call, before you stand up: change the stage, write the next step, put a date on it. That's 30 seconds. If that's not realistic for you, do the lot at 4:45 every day with a cup of tea.

One rule helps more than the others: **no open row without a next step and a date.** If you can't think of one, the deal's either over or you owe someone a call.

## Step 6: Spend 15 minutes on Friday

Put it in the calendar for both of you:

```
FRIDAY, 15 MINUTES

1  Late next steps: do, move or close them   5 min
2  Quotes older than two weeks: who calls?   5 min
3  This week: new contacts, talks, quotes.
   On course for the month?                  3 min
4  One thing to try next week                2 min
```

At the end of the month, add a look at column C. Suppose that since January, referrals brought 7 orders out of 14 quotes, and the trade fair brought 1 out of 12. You now know what to do about next year's stand.

And read down column J. "Needed them in ten days" three times in a quarter isn't bad luck. It's a reason to keep plain jackets in stock.

## Should you track sales by person?

If there are several of you, add an "Owner" column so that everyone can filter their own rows. I'd be careful about turning it into a league table. Rankings make people protective of their leads and creative with their numbers, and the sheet stops being true.

Use it to help. If Jo gets lots of conversations and few quotes, and Amir's the other way around, let them sit in on each other's calls for a day.

## When a spreadsheet stops working

You'll notice. It usually looks like this:

- You both write to the same company in the same week
- The answer to "what did we promise them?" is in someone's inbox
- Friday's 15 minutes have turned into an hour of catching up
- You've got more than about 40 open rows

At that point, a CRM does the same job with less typing. Everything above carries over: the stages, the next step, the reasons. Only the updating changes.

```graphic
kind: cols
# What changes when you move
col: Spreadsheet | [= Free]
+ Set up in half an hour
+ You can change anything
- Knows only what you type in
- Nobody gets told when a step is late
col: CRM | [= Paid, mostly]
+ Emails and meetings show up by themselves
+ Everyone sees the same thing
- Takes a day or two to get used to
- Costs money every month
```

In [Omniscient](/product/agentic-crm/), which we make, emails and meetings land on each deal without being logged. It suggests stage and next step changes from what the customer wrote or said, and you say yes or no. For the questions from step 1 you can just ask, for example "which quotes haven't had an answer in two weeks?" You can bring your companies and contacts along as a CSV file.

![A CSV file being imported into Omniscient, with each column matched to a field](/assets/blog/product/import-csv.webp "Columns from a sheet, matched to fields")

It tracks sales to other businesses, in the form of deals. If what you want is to count what goes over the counter each day, that's a job for your till or your online shop, and neither a deal sheet nor a CRM like ours will be much use. If you'd like to look around, we've written about [CRMs for startups](/blog/best-crm-for-startups/) as well.

## Conclusion

One list, ten columns, a next step on every row, and Friday at the same time. That's a sales tracking system, and it'll beat a clever one that nobody fills in.

Set the sheet up today and put in only what's open right now. By next Friday, you'll know something about your sales that your bank account won't tell you till May.

```faq
Q: What is the best way to track sales?
A: Keep one shared list with a row per possible order, showing the stage, value, next step and date. Review it every week. A spreadsheet is fine to begin with, and a CRM saves typing once there are more deals or more people.
Q: How do I track sales in Excel?
A: Make a table with columns for company, contact, source, first contact, stage, value, next step, next step date, closing date and reason. Use drop-down lists for stage and source, and SUMIFS to add up what you won in a month.
Q: What sales activities should you track?
A: The two or three that come before an order in your business, such as new contacts, real conversations and quotes. Leave out anything that wouldn't change what you do next week.
Q: How often should you update your sales tracker?
A: Right after each call or at a fixed time every day. Then look at the whole list once a week, for about 15 minutes.
Q: What should a small business track in sales?
A: Orders and their value this month, quotes waiting for an answer, late next steps, and where each customer came from. Those four cover most decisions.
```

```cta
Bring your spreadsheet and let the emails and meetings fill in the rest.
```
