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

[Omniscient](/) is an agentic CRM for B2B sales teams. It keeps your contacts, emails, meetings and deals in one place, and it has a built-in AI agent, Otto, that you can ask for a report in a chat. The data behind each answer includes the fields on your deals and what customers wrote or said.

#### Asking for a report

Open Ask Otto and type the question with its four parts, such as "How many deals in Proposal did we win in May, by industry?" To run the same report every week, pick the Build a report skill by typing / in the chat. A skill is a saved set of steps, so the answer keeps the same format each time.

Otto can also give you the reason behind a number. Ask "Which deals need my attention this week?" and you get names, amounts, close dates and what each buyer is waiting for:

![Otto in Omniscient answers which deals need attention this week with three deals worth $96,000, $64,000 and $36,000, and offers to change the amount on the third](/assets/blog/product/otto-deals-this-week.webp "Three deals, each with its amount, close date and the thing holding it up")

A standard report would show the $36,000 deal in Proposal. This answer adds that the buyer's last email asks for 80 more seats, which is closer to $48,000. Press Confirm, and the amount on the deal changes, so next week's pipeline total is right.

#### Keeping a report as a saved view

The reports you check every week work better as a view. For a packaging company that wants its open quotes in one place, that means opening Opportunities, filtering by the Proposal stage and sorting by Close date, oldest first. Save the view under a name such as "Quotes to follow up" and share it with the team.

![Deals in Omniscient as a table with company, stage, amount, close date, owner and next meeting for each](/assets/blog/product/deals-table.webp "A table view you can filter, sort and save for the team")

The Display menu switches the same list between table, board, calendar and list. A view holds up to 30 filters and 5 sorts, and it exports as CSV, Excel or JSON. On the board, each stage shows its total in dollars, which covers "open deals by stage", and you can see how many days a quote has been waiting in its stage.

#### Comparing orders with a target

Set a target for each rep or team, by month or quarter, and the forecast compares it with what's won and what's open. The forecast uses a weighted amount, which is the deal amount times the chance of winning at that stage. At a 60% chance for Proposal, say a $10,000 quote counts as $6,000.

![The Stages panel in Omniscient with a win chance for each stage, from 10 percent at Lead to 80 percent at Negotiation](/assets/blog/product/edit-stages.webp "You set the win chance for each stage, and the forecast uses it")

Here are Omniscient's main features for reporting:

- **Saved views (free):** table, sheet, board, calendar and list, with exports
- **Custom fields (free):** formula fields, and rollups that total linked records, such as all orders for one customer
- **Field history (free):** who changed a deal's amount or close date, and when
- **Forecast and targets (Starter):** by rep or team, each month or quarter
- **Outreach reports (Starter):** emails sent, opened, clicked and replied to for each workflow
- **Reports from a question (AI add-on):** a quick question takes 1 of each person's 1,000 monthly credits, and a deep answer takes 20
- **Deal reviews (AI add-on):** the Review the pipeline skill goes through open deals and says what each one needs next
- **Team digest (Starter):** today's meetings and the deals that need attention, sent to Slack at 8 AM

Omniscient starts at [$19 a month for the whole team](/pricing/), and asking Otto costs another $20 a month for each person who uses it. For the packaging team of seven, Growth is $69 a month, or $89 if only the sales manager asks for reports.

Choose it if you'd also use it to find customers and run your deals, since reports alone don't justify moving CRMs. It doesn't replace a full reporting tool either. If your finance team needs to combine CRM data with invoices, stock and five years of history, a product such as Power BI or Looker is a better fit, and you can give it an export.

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
Ask which deals need attention this week, and see what each buyer is waiting for. Try Omniscient free.
```
