---
title: "AI CRM Dashboards: How to Build Reports by Asking"
slug: ai-crm-dashboards
target_keyword: "crm dashboards ai"
meta_description: "Build AI CRM dashboards by asking in plain words: how to phrase a question that gets a right answer, twelve prompts to copy, and how to check the numbers."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to get CRM reports by asking: the four parts of a good question, twelve prompts, a two-minute check, and what belongs on a dashboard at all."
---

# AI CRM Dashboards: How to Build Reports by Asking

Several CRMs now let you type a question and get a report back. You can ask "How many quotes did we send to food companies in May, and how many became orders?" and see a number or a chart, without working through a report builder.

The answer is only useful if it's right, and a wrong chart can look just as convincing. This guide covers both halves: how to phrase a question so the AI understands it, and how to check the result before you share it. You'll also find twelve questions to copy and a short list of reports worth keeping on a dashboard.

**To build a CRM dashboard with AI, type a question that names four things: what to count, for which period, split by what, and what counts as a yes. The AI turns it into a report, which you check against a few records you know and then save. Keep a dashboard to five or six reports that someone uses to decide something, and ask for everything else when you need it.**

## The four parts of a good question

Say you sell packaging, such as boxes, tape and inserts. You have a team of seven and send around 30 quotes a month.

"How are we doing?" is too open for a reliable report, because the AI has to guess what you mean. A question with these four parts leaves much less room for error:

```graphic
kind: table
# One question, four parts
Part | In the question | Without it
What to count | "How many **quotes**..." | It might count deals or emails
Which period | "...sent **in May**..." | You could get all time, or this month so far
Split by what | "...**by industry**..." | You get one total with no comparison
What counts as yes | "...and became an **order**?" | It chooses its own meaning of "won"
```

The last part is the easiest to leave out. "Active customer" could mean someone who ordered in the past year or someone with an open deal, and the AI may choose one without telling you. Write the definition into the question: "customers with at least one order in the last 12 months".

Dates need the same care. A quote has a date when it was created, one when it was sent and one when it closed, so "quotes in May" could mean any of them. Name the one you want.

## Twelve questions to copy

Change the words in brackets to match your business, and keep the rest.

**For your weekly pipeline review**

1. Show open deals by stage, with the number and total value of each.
2. List deals with a close date before today that are still open.
3. Which open deals above [$5,000] have had no email or meeting in [14] days?
4. Which deals moved forward last week, and which moved back?

**For the end of the month**

5. How many deals did we win in [May], by close date, and what was the total?
6. Show won deals per month for the last [12] months as a line.
7. For deals lost in [May], show the lost reasons with a count for each.
8. Where did the leads created in [May] come from, and how many of each source became deals?

**For finding the cause of a problem**

9. How long do deals spend in each stage on average, this quarter against last quarter?
10. What share of quotes became orders, by [industry], for quotes sent in the last [6] months?
11. Which customers ordered in the first half of last year and haven't ordered since?
12. Which reps have the most open deals without a next step?

The question about lapsed customers is a good one to try first. It gives you a list of people who've already bought from you, so you can contact them this week.

## Ask follow-up questions

A fixed dashboard answers questions that someone chose in advance. When you ask in plain words, each answer can lead to the next question, which makes it easier to find out why a number changed.

Here's how that might go at the packaging company. The first question is about conversion: last quarter, 84 quotes went out and 30 became orders, which is 36%.

The second question looks for a pattern: *"Split that by how quickly we sent the quote after the request."*

![Share of quotes that became orders by speed: same day 50%, next day 36%, later 19%](speed.svg)

Of the 30 quotes sent on the same day, 15 turned into orders. Of the 26 that took longer than the next day, only 5 did.

The third question looks for the cause: *"Who sends quotes later than the next day, and for what?"*

Most of the late quotes turn out to be for custom printed boxes, which need a price from the factory. The factory answers those requests once a week, on Thursdays. The team now has something specific to improve, and a standard report would have been unlikely to show it.

Be careful about reading too much into a result like this. Fast quotes may win more often because they're for simpler orders. The chart shows that speed and orders go together, and it can't show that one causes the other. You'd confirm it by getting factory prices sooner and watching whether the share changes.

## Check the report in two minutes

Before you share a number, go through these four checks:

1. **Read the filters it used.** Many tools show them next to the report. Confirm that it used the right date, the right pipeline and the right deal statuses.
2. **Count a small sample by hand.** Ask for one industry in one month and compare it with the list in your CRM. If the counts differ, find out why before you rely on the full report.
3. **Look for missing values.** If 25 of the 84 quotes have no industry, a chart by industry leaves out almost a third of them.
4. **Ask for the records behind the number.** "Show me the 30" should give you a list you can open. If you can't see the records, you can't confirm the total.

The third check is easy to overlook. A report is only as complete as the fields it uses, so if half of your lost reasons say "Other", the chart won't tell you why you lose deals. A [CRM with automatic data entry](/blog/crm-with-automatic-data-entry/) can help you close those gaps.

## What belongs on a dashboard?

Even when you can ask anything at any time, a dashboard is still useful. It brings important numbers to you without a question, and it keeps the whole team looking at the same ones.

For each chart, ask what you'd do differently if the number went up or down. If the answer is nothing, leave it off and ask for it when you're curious.

For a team like the packaging company, five reports are enough:

| Report | What you do with it |
|---|---|
| Open deals by stage, in dollars | See early if next month looks low |
| Orders this month against target | Decide where to put your effort for the rest of the month |
| Quotes older than 14 days with no answer | Follow up on each one |
| Share of quotes that became orders, last 6 months | Notice gradual changes |
| New leads by source | Decide where to spend your marketing budget |

Keep them on one screen. If someone asks for another report, consider which existing one it could replace.

## How AI reporting works in four CRMs

### HubSpot

On HubSpot's Professional and Enterprise plans, go to Reporting, then Reports, click Create and choose [Create report with AI](https://knowledge.hubspot.com/reports/create-reports-using-ai). Type your question, adjust the result if needed, save it and add it to a dashboard.

HubSpot recommends naming the object and the time period, as in "What sales person won the most deals last quarter?" Each AI report covers one type of record, so a question that combines deals and tickets needs the standard report builder.

It's a good fit if your team is already on one of those plans and mostly asks about one type of record at a time.

### Pipedrive

In Pipedrive, open Insights and use the [AI report creation](https://support.pipedrive.com/en/article/ai-report-generation) button. You can write a prompt or choose a suggestion. If it can't build the report, it asks a follow-up question or explains why.

It creates single reports only. You put dashboards together yourself, and you choose the chart type by hand. That works well if you want help with the filters and don't mind arranging the page.

### Attio

Attio reports are built by hand. Open Reports, choose a dashboard, click Add report and pick [a report type](https://attio.com/help/reference/managing-your-data/dashboard-and-reports/reports). The help page includes a clear table showing which type answers which question.

The number of reports you can create depends on your plan. Attio suits teams that like setting up reports themselves and want full control over each one.

### Omniscient

In [Omniscient](/), an agentic CRM for the whole sales motion, you ask Otto, its built-in agent, in a chat. Lists come back as a table that you can save as a view or export, and you can ask for charts and spreadsheets too. The sales forecast is part of [both plans](/pricing/), which start at $19 a month for the whole team. Asking Otto comes with the AI add-on, at $20 a month for each person who uses it. Questions use AI credits, and each of those people has 1,000 a month.

Its answers can draw on what customers wrote and said, as well as on the fields in the CRM. Ask "Which deals need my attention this week?" and each deal comes with a reason:

![Otto in Omniscient answers which deals need attention this week with three deals, their amounts and what each buyer is waiting for](/assets/blog/product/otto-deals-this-week.webp "Otto lists three deals, each with the reason it needs attention")

A standard report can tell you that a deal hasn't moved for 14 days. An answer based on the conversation can also tell you that the CFO is waiting for a completed questionnaire.

When a report shows an outdated figure, you can correct the deal from your browser. The Chrome extension opens it beside a LinkedIn profile.

![A deal being edited in the Omniscient side panel, next to a LinkedIn profile](/assets/blog/product/extension-edit-deal.webp "A deal open for editing in the Omniscient side panel")

Here are Omniscient's main features:

- **Lead lists:** describe your buyer in a sentence and get people with verified work emails
- **Chrome extension:** save people from LinkedIn, Gmail and company websites, and see their record beside the page
- **Email outreach:** unlimited emails from your own mailboxes, with follow-ups that stop when someone replies
- **Email and calendar sync:** works with Gmail and Outlook, and goes back up to a year
- **Pipeline board:** drag deals from the first call to won
- **MCP, API and about 100 apps:** use your CRM from Claude, ChatGPT or Cursor, and connect tools like Slack
- **Call notes and meeting briefs:** from Zoom, Google Meet and Teams, with no bot in the call
- **Ask Otto and deal updates:** answers about any customer, and suggested changes to your deals
- **Sales forecast and deal reviews:** see what's likely to close and what each deal needs next

Choose Omniscient if you want the reasons behind your pipeline numbers and you'd also use it to find and contact customers. Reports from a question need the AI add-on, and you'd have to keep your deals in Omniscient, so it's a big step for reports alone. It also doesn't replace a full reporting tool. If your finance team needs to combine CRM data with invoices, stock and five years of history, a product such as Power BI or Looker is a better fit, and you can give it an export.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=ai-crm-dashboards&start=crm
```

## Where to start

Open your current dashboard and ask the team when each chart last led to a decision. Remove the ones nobody has used, and you'll have a clearer page straight away.

Then pick one of the twelve questions above, add your own dates and definitions, and run the two-minute check on the answer. Once you've confirmed a few results against records you know, you'll be able to answer questions in your next sales meeting with confidence.

```faq
Q: Can AI build CRM reports?
A: Yes. Several CRMs let you type a question and get a report or chart back, which you can edit and save. You still need to check the filters and the date it used.
Q: What should a CRM dashboard include?
A: Open deals by stage, results against target, quotes waiting for an answer, the share of quotes you win and where leads come from. Five or six reports are enough for most teams.
Q: Why does an AI report show the wrong number?
A: Often it used a different date, counted a different kind of record or skipped records with an empty field. Ask for the list behind the number and compare a few with your CRM.
Q: Do you need clean data for AI reports?
A: You need the few fields in your question to be filled in. Check how many records have the field empty before you trust a chart that's split by it.
Q: What's the difference between a report and a dashboard?
A: A report answers one question. A dashboard is a page with several reports that a team looks at regularly.
```

```cta
Ask about your pipeline and see the reasons behind the numbers. Try Omniscient free.
```
