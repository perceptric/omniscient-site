---
title: "AI CRM Dashboards: How to Build Reports by Asking"
slug: ai-crm-dashboards
target_keyword: "crm dashboards ai"
meta_description: "Build AI CRM dashboards by asking in plain words: how to phrase a question that gets a right answer, twelve prompts to copy, and how to check the numbers."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to get CRM reports by asking: the four parts of a good question, twelve prompts, a two-minute check, and what belongs on a dashboard at all."
---

# AI CRM Dashboards: How to Build Reports by Asking

It's Monday, 8:50. The sales meeting is at nine. Your boss asks how many quotes you sent last month to food companies, and how many of those came back as orders.

You know the CRM has this. You also know that finding it means a report builder with nine dropdowns, one of which is called "Object". By 9:20 you have a pie chart of something.

These days you can type the question instead. "How many quotes did we send to food companies in May, and how many became orders?" Ten seconds, a number, a chart. It works surprisingly well, and it's surprisingly easy to get a wrong answer that looks great. So this guide is half about asking, and half about checking.

**To build a CRM dashboard with AI, type a question that names four things: what to count, for which period, split by what, and what counts as a yes. The AI turns it into a report, which you check against a few records you know and then save. Keep a dashboard to five or six reports that someone uses to decide something, and ask for everything else when you need it.**

## The Four Parts of a Good Question

Say you sell packaging: boxes, tape, inserts. Seven people, around 30 quotes a month.

"How are we doing?" gets you a cheerful paragraph. This gets you a report:

```graphic
kind: table
# One question, four parts
Part | In the question | Without it
What to count | "How many **quotes**..." | It might count deals or emails
Which period | "...sent **in May**..." | All time, or this month so far
Split by what | "...**by industry**..." | One lonely total
What counts as yes | "...and became an **order**?" | It picks its own meaning of "won"
```

The last one is where things go wrong most. "Active customer" means something to you. Ordered in the last twelve months? Has an open deal? Isn't angry? The AI will choose one, usually without mentioning it. So say it: "customers with at least one order in the last 12 months".

Dates are the other trap. A quote has several: when it was created, when it was sent, when it closed. "Quotes in May" could be any of them. Pick one and name it.

## Twelve Questions to Copy

Change the words in brackets, and keep the rest.

**For Monday morning**

1. Show open deals by stage, with the number and total value of each.
2. List deals with a close date before today that are still open.
3. Which open deals above [$5,000] have had no email or meeting in [14] days?
4. Which deals moved forward last week, and which moved back?

**For the end of the month**

5. How many deals did we win in [May], by close date, and what was the total?
6. Show won deals per month for the last [12] months as a line.
7. For deals lost in [May], show the lost reasons with a count for each.
8. Where did the leads created in [May] come from, and how many of each source became deals?

**For when something smells odd**

9. How long do deals spend in each stage on average, this quarter against last quarter?
10. What share of quotes became orders, by [industry], for quotes sent in the last [6] months?
11. Which customers ordered in the first half of last year and haven't ordered since?
12. Which reps have the most open deals without a next step?

The one about lapsed customers is my favorite. It's a list of people who already liked you once.

## Follow the Thread

The real advantage of asking is the second question. A normal dashboard answers what somebody wanted to know in 2024. Asking lets you go where the answer points.

The packaging company starts with number 10. For the last quarter, 84 quotes went out and 30 became orders. That's 36%. Fine. Is it always 36%?

*"Split that by how quickly we sent the quote after the request."*

![Share of quotes that became orders by speed: same day 50%, next day 36%, later 19%](speed.svg)

Well. Of the 30 quotes sent the same day, 15 turned into orders. Of the 26 that took longer than the next day, only 5 did.

*"Who sends quotes later than the next day, and for what?"*

Most of the late ones turn out to be for custom printed boxes, because those need a price from the factory. So nobody is lazy. There's just one person at the factory who answers these on Thursdays.

That took three questions. Nobody would have built a report for "quote speed by box type", since nobody suspected it. And now there's something to fix that isn't "try harder".

One caution, since numbers like these are seductive. Fast quotes might win more because they're the simple ones. The chart says the two go together. It doesn't say which one causes the other. Fix Thursdays, and see if it moves.

## Check It in Two Minutes

A wrong chart has the same nice colors as a right one. Before you show it to anybody:

1. **Read what it did.** Most tools show the filters they used. Is it the right date? The right pipeline? Did it leave out lost deals?
2. **Count something small by hand.** Ask for one industry in one month, and compare it with the list in your CRM. If four doesn't equal four, stop.
3. **Look for the missing ones.** Of the 84 quotes, how many have no industry? If it's 25, your chart by industry is a chart of who fills in forms.
4. **Ask for the list behind the number.** "Show me the 30." If you can't get to the records, don't trust the total.

The third one catches people out all the time. A report can't be better than the fields under it. When half the lost reasons say "Other", AI will make you a beautiful chart of Other. Our guide to a [CRM with automatic data entry](/blog/crm-with-automatic-data-entry/) is about fixing that end of it.

## What Deserves a Dashboard?

If you can ask anything at any time, why have a dashboard? Because some numbers should find you, and because a team needs to look at the same ones.

A test for each chart: what would we do differently if this went up or down? If the answer is "we'd be pleased", take it off.

For a team like this, five are plenty:

| Report | What you do with it |
|---|---|
| Open deals by stage, in dollars | See if next month will be thin |
| Orders this month against target | Decide whether to push or plan |
| Quotes older than 14 days with no answer | Call them |
| Share of quotes that became orders, last 6 months | Notice a slow change |
| New leads by source | Spend the marketing money there |

One screen, no scrolling. If somebody asks for a sixth, let them say which one goes.

## How It Works in Your CRM

**HubSpot.** On Professional and Enterprise plans, go to Reporting, then Reports, click Create and choose [Create report with AI](https://knowledge.hubspot.com/reports/create-reports-using-ai). Type your question, adjust it if needed, save it and put it on a dashboard. HubSpot recommends naming the object and the time, as in "What sales person won the most deals last quarter?" These reports look at one type of record at a time, so a question that mixes deals and tickets needs the normal report builder.

**Pipedrive.** In Insights, use the [AI report creation](https://support.pipedrive.com/en/article/ai-report-generation) button and enter a prompt or pick a suggestion. If it can't build the report, it asks a follow-up question or tells you why not. It makes single reports. Dashboards you put together yourself, and you choose the chart type by hand.

**Attio.** Reports are built by hand here: open Reports, choose a dashboard, click Add report and pick [a type](https://attio.com/help/reference/managing-your-data/dashboard-and-reports/reports). Attio's help page has a good table of which type answers which question. How many reports you can make depends on your plan.

**Omniscient.** In our CRM you ask in the chat. Lists come back as a table that you can save as a view or export. On the [Pro plan](/pricing/) and up, you also get charts and spreadsheets by asking, plus a sales forecast. What's different is that the answers can use what customers wrote and said, so "Which deals need my attention this week?" comes back with reasons:

![Otto in Omniscient answers which deals need attention this week with three deals, their amounts and what each buyer is waiting for](/assets/blog/product/otto-deals-this-week.webp "Three deals, each with the reason it's on the list")

A report builder can tell you a deal is 14 days old. It can't tell you that the CFO is waiting for a questionnaire.

It isn't a replacement for a proper reporting tool, though. If your finance team wants to join CRM data with invoices, stock and five years of history, send them to something like Power BI or Looker, and give it an export.

If a report shows an old number, you can fix the deal from your browser. The Chrome extension opens it next to a LinkedIn profile.

![A deal being edited in the Omniscient side panel, next to a LinkedIn profile](/assets/blog/product/extension-edit-deal.webp "A deal, ready to edit in the side panel")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=ai-crm-dashboards&start=crm
```

## Before Next Monday

Open the dashboard you have now. For each chart, ask the team when they last did something because of it. Delete the ones that get silence. You'll probably end up with three.

Then, at 8:50, type your boss's question the way he asked it, plus a date and a definition. You'll have the answer, and ten minutes for coffee.

```faq
Q: Can AI build CRM reports?
A: Yes. Several CRMs let you type a question and get a report or chart back, which you can edit and save. You still need to check the filters and the date it used.
Q: What should a CRM dashboard include?
A: Open deals by stage, results against target, quotes waiting for an answer, the share of quotes you win and where leads come from. Five or six reports are enough for most teams.
Q: Why does my AI report show the wrong number?
A: Usually it used a different date, counted a different kind of record or skipped records with an empty field. Ask for the list behind the number and compare a few with your CRM.
Q: Do I need clean data for AI reports?
A: You need the few fields in your question to be filled in. Check how many records have the field empty before you trust a chart that's split by it.
Q: What's the difference between a report and a dashboard?
A: A report answers one question. A dashboard is a page with several reports that a team looks at regularly.
```

```cta
Ask your pipeline a question and get the reasons with the numbers. Try Omniscient free.
```
