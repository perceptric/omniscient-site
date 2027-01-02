---
title: "How to Track Sales: A Step-by-Step Guide (2027)"
slug: how-to-track-sales
target_keyword: "how to track sales"
meta_description: "Learn how to track sales in one spreadsheet: the ten columns to use, formulas to copy, which activities to count and a Friday routine that takes 15 minutes."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Track your sales in one sheet with ten columns, four formulas and a 15-minute Friday habit."
---

# How to Track Sales: A Step-by-Step Guide (2027)

Your bank balance shows the sales you've already made. To see what's likely to come in next month, you also need to track the conversations and quotes that lead to an order.

This guide helps you set that up in one spreadsheet. You'll get the columns to use, four formulas to copy, a way to work out how much activity you need, and a short weekly routine. It also covers when it makes sense to move to a CRM.

**To track sales, keep one list with a row for every possible order, note the stage, the value and the next step, and check it once a week. Count a few activities as well, such as first contacts and quotes, because they tell you what next month looks like.** A spreadsheet is a good place to start, because it's quick to set up and costs little or nothing.

- Ten columns are enough.
- Four numbers tell you if you're on course.
- It takes a couple of minutes a day and 15 on a Friday.

## Step 1: Decide what you want to know

A sheet with too many columns takes effort to fill in, and people soon stop using it. Beginning with the questions you need answered keeps it small. For most small teams, there are four:

1. How much did we sell this month?
2. How much is likely to come in next month?
3. Who needs a call today?
4. What's working?

If a column doesn't help to answer one of those, leave it out.

Say you run a two-person company that makes embroidered workwear, such as polo shirts and jackets with a customer's logo. You sell to builders, cafés and garden centers. An average order is $1,800, and you'd like to sell $9,000 a month. The rest of this guide uses that example.

## Step 2: Set up one sheet

Use one shared sheet, even if several people sell, so everyone sees the same information. Open a new spreadsheet, call the first tab "Deals" and add these columns:

| Column | What goes in | Example |
|---|---|---|
| A. Company | Who might buy | Green Thumb Garden Center |
| B. Contact | A person, with a number | Lydia, 555 0142 |
| C. Came from | One word from a short list | Referral |
| D. First contact | Date | Mar 3 |
| E. Stage | From a short list | Quote sent |
| F. Value | Your best guess | $2,100 |
| G. Next step | The exact action | Take fabric samples over |
| H. Next step date | When | Mar 19 |
| I. Closed on | Date you won or lost it | |
| J. Why | One sentence, when it ends | |

Column J is easy to skip, and it's worth filling in. After a few months, it shows you the real reasons you win and lose orders.

Make C and E drop-down lists. Without them, the same stage gets typed in several ways, such as "Quote", "quoted" and "Quote sent", and the formulas below will miss some rows. For the workwear company, five stages are enough: **Contacted, Talking, Quote sent, Won, Lost.**

Then add everything that's open right now. Look through your sent emails from the last two months too, because that's a good place to find quotes and conversations you'd forgotten.

## Step 3: Add four formulas

Make a second tab called "Month". In A1, put the first day of the month, such as March 1. Then add these:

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

The same formulas work in Google Sheets and Excel. The last one is the most useful day to day. If it says 11, you have 11 follow-ups to catch up on before you look for new customers.

## Step 4: Count the activities that lead to sales

Orders are the last step in the process. If they're the only thing you track, you'll learn about a slow month when it's too late to change it.

You don't need to log every email. For the workwear company, three activities matter: new companies contacted, real conversations and quotes. You could keep a simple tally during the week and type it in on Friday. Here's how March went:

![March for the workwear company: 72 new contacts, 18 conversations, 9 quotes and 4 orders](march.svg "What led to four orders in March")

Four orders at $1,800 is $7,200, and the goal was $9,000. You can use March's numbers to work out what reaching the goal would take:

| To get | You need | Because in March |
|---|---|---|
| $9,000 | 5 orders | An order is $1,800 on average |
| 5 orders | 12 quotes | 4 of 9 quotes said yes |
| 12 quotes | 24 conversations | Half of the talks led to a quote |
| 24 conversations | 96 new contacts | 1 in 4 contacts turned into a talk |

There are about 21 working days in a month, so 96 contacts means about five a day between two people. That's easier to plan than a revenue goal, because contacting five companies is something you can decide to do tomorrow.

Look at the quality of the activity as well as the amount. If contacts are the only number you praise, people may add many that were never likely to buy. Checking how many contacts turn into conversations will show you if that's happening.

## Step 5: Update the sheet at the same moment each day

A tracker is only useful when it's current, and keeping it up to date is often the hard part. Linking it to something you already do makes it easier.

The best moment is right after each call. Change the stage, write the next step and add a date, which takes about 30 seconds. If that doesn't suit your day, choose a fixed time, such as 4:45 every afternoon, and update everything at once.

One rule helps more than the others: **every open row needs a next step and a date.** If you can't think of a next step, the deal may be over, or it may be time to call and ask.

## Step 6: Spend 15 minutes on Friday

Put this in the calendar for everyone who sells:

```
FRIDAY, 15 MINUTES

1  Late next steps: do, move or close them   5 min
2  Quotes older than two weeks: who calls?   5 min
3  This week: new contacts, talks, quotes.
   On course for the month?                  3 min
4  One thing to try next week                2 min
```

At the end of the month, look at column C as well. Suppose that since January, referrals brought 7 orders out of 14 quotes, and a trade fair brought 1 out of 12. That's a good reason to ask more customers for referrals and to think carefully about paying for next year's stand.

Read down column J too. If "Needed them in ten days" appears three times in a quarter, you may be able to win those orders by keeping plain jackets in stock.

## Should you track sales by person?

If several people sell, add an "Owner" column so everyone can filter their own rows. It also makes clear who's responsible for each next step.

Be careful about turning the numbers into a ranking. It can discourage people from sharing leads, and it gives them a reason to make their figures look better than they are, which makes the sheet less reliable.

The numbers are more helpful for coaching. If one person has many conversations and few quotes, and another has the opposite, they could join each other's calls for a day and learn from it.

## When a spreadsheet stops working

A spreadsheet can take you a long way. These signs suggest you're outgrowing it:

- Two people write to the same company in the same week
- The answer to "What did we promise them?" is in someone's inbox
- Friday's 15 minutes have turned into an hour of catching up
- You have more than about 40 open rows

At that point, a CRM can do the same job with less typing. Your stages, next steps and reasons for winning or losing all carry over.

```graphic
kind: cols
# What changes when you move
col: Spreadsheet | [= Free or low cost]
+ Set up in half an hour
+ You can change anything
- Knows only what you type in
- No alert when a step is late
col: CRM | [= Paid, mostly]
+ Many add emails and meetings for you
+ Everyone sees the same thing
- Takes a day or two to get used to
- Costs money every month
```

**[Omniscient](/product/agentic-crm/)** is an agentic CRM for teams that sell to other businesses, and the sheet above fits into it almost column by column. You'd set it up by hand in three steps:

1. **Stages:** Open the pipeline's stages and type Contacted, Talking and Quote sent. Won and Lost are already there. Give each stage a win chance, such as 50% for Quote sent.
2. **Columns:** Value, next step, owner and close date become fields on the deal. Add two of your own: a select field called Came from, and a text field called Why.
3. **Rows:** Save your contacts as a CSV file and import them. You'll see which field each column goes to before anything is added, and Undo import removes the whole file if it looks wrong.

![The Stages panel in Omniscient with a win chance next to Lead, Discovery, Demo, Proposal and Negotiation, above Won at 100% and Lost at 0%](/assets/blog/product/edit-stages.webp "Stage names and win chances are typed in, so your own five stages fit")

The $2,100 quote to Green Thumb then sits in the Quote sent column of the board. The top of the column adds up every open quote, and the weighted amount counts this one as $1,050, which is its value times the 50% chance. That's the same forecast as your formula, without the formula.

Two parts of the weekly routine get shorter. Once an inbox is connected, Lydia's reply about the fabric samples is saved on her record and on the open deal, so you aren't copying notes from email. And on a Friday you can ask the built-in agent, Otto, "Which quotes haven't had an answer in two weeks?" and get the list with the last email for each one.

![The Opportunities table in Omniscient with a row for each deal and columns for company, stage, amount, close date, owner and next meeting](/assets/blog/product/deals-table.webp "Each row is one deal, much like the sheet, with the stage and amount in columns")

The board, your own fields and the CSV import are on the free plan. Connecting one inbox takes Starter, at $19 a month for the whole team, and Otto is $20 a month for each person who uses it. For two people with a handful of open deals, the spreadsheet above costs little or nothing and does the job well.

Omniscient tracks deals with other businesses, so it isn't made for counting daily shop sales. A point-of-sale system or your online shop's own reports will suit that better. To compare more options, see the guide to [CRMs for startups](/blog/best-crm-for-startups/).

## Conclusion

A simple system works well when it's kept up to date: one list, ten columns, a next step on every row and a short check each Friday.

You can set up the sheet today with only the deals that are open right now. By next Friday, you'll already have a clearer view of what next month could bring. We hope it makes your month easier to plan.

```faq
Q: What is the best way to track sales?
A: Keep one shared list with a row per possible order, showing the stage, value, next step and date. Review it every week. A spreadsheet is fine to begin with, and a CRM saves typing once there are more deals or more people.
Q: How do you track sales in Excel?
A: Make a table with columns for company, contact, source, first contact, stage, value, next step, next step date, closing date and reason. Use drop-down lists for stage and source, and SUMIFS to add up what you won in a month.
Q: What sales activities should you track?
A: The two or three that come before an order in your business, such as new contacts, real conversations and quotes. Leave out anything that wouldn't change what you do next week.
Q: How often should you update your sales tracker?
A: Right after each call or at a fixed time every day. Then look at the whole list once a week, for about 15 minutes.
Q: What should a small business track in sales?
A: Orders and their value this month, quotes waiting for an answer, late next steps, and where each customer came from. Those four cover most decisions.
```

```cta
Bring your spreadsheet, and let emails and meetings land on each customer's record.
```
