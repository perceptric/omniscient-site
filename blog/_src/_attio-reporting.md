---
title: "Attio Reporting: Dashboards, Reports and Limits (2027)"
slug: attio-reporting
target_keyword: "attio reporting"
meta_description: "What Attio's five report types answer, which plan each needs, how many you get, and a five-report sales dashboard with every setting to copy into your own."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Attio's five report types, the limits on each plan, and a sales dashboard with the exact settings to copy."
---

# Attio Reporting: Dashboards, Reports and Limits (2027)

Attio can show you how much is in your pipeline, where deals drop out and how long they wait at each stage. What you can see depends on your plan, because both the report types and the number of reports are limited on the lower ones.

This guide explains what each report type is for and which plan includes it, so you can tell whether your current plan is enough. You'll also find a five-report sales dashboard with the settings to copy, and the limits to know about before you rely on the numbers.

**Attio has five report types: Insight, Funnel, Historical values, Time in stage and Stage changed. Insight reports are on every plan, Funnel starts at Plus, and the other three need Pro or higher. You can have 3 reports on Free, 15 on Plus, 100 on Pro and as many as you like on Ultra. Reports live on dashboards, and they show live data each time you open them.**

## The five Attio report types

Each type answers a different kind of question.

| Report | The question it answers | Plan |
|---|---|---|
| **Insight** | How many, or how much, right now? | All plans |
| **Funnel** | How many make it from one stage to the next? | Plus and up |
| **Historical values** | What did this number look like last month, and the month before? | Pro and up |
| **Time in stage** | How long do deals wait at each stage? | Pro and up |
| **Stage changed** | What entered this stage in March, and what was it worth? | Pro and up |

Historical values and Stage changed are easy to confuse. *Historical values* shows the total at regular points in time, such as how many deals were in Quoted each Monday. *Stage changed* counts movement, such as how many deals entered Quoted during the week.

The two can look very different for the same team. If ten deals enter Quoted and ten leave it in a week, the first report stays flat and the second shows a busy week.

## What each plan includes

```graphic
kind: rows
# Reports on each Attio plan
Free | [~ 3 reports] | Insight only, and no control over who sees a dashboard
Plus | [= 15 reports] | Adds funnels and segments
Pro | [+ 100 reports] | Adds targets, trends and the other three types
Ultra | [+ No limit] | Everything in Pro
```

Three reports can be enough for a founder with about 20 deals. Good choices are deals by stage, value by owner and deals won per month.

If you're deciding between Plus and Pro for reporting alone, think about the question you need answered. Plus shows how many deals get through each stage. Pro adds Time in stage, which shows where they slow down, so you have a better idea of why. You can compare the costs in our guide to [Attio's prices](/blog/attio-pricing/).

## How to make your first dashboard

```steps
1. Create it: Click Reports in the sidebar, then New dashboard. Name it after the meeting it's for, such as "Monday sales".
2. Add a report: Click + Add report and pick the type.
3. Choose the source: Pick Deals, or whichever object or list you track sales in.
4. Set the metric and the group: Use a count of records or the sum of a value. Then group by stage, owner or date.
5. Filter it: Leave out records that would distort the picture, such as deals marked as paused.
6. Save: Until you click Save, only you can see your changes.
```

A new dashboard is private at first. Other people can open it once you click **Share** and give them access, so check this first if a colleague can't see it. The Free plan doesn't include these access controls.

## Five reports for a sales dashboard

Say you run safety courses for building firms. You have five salespeople and about 120 inquiries each quarter. These five reports cover the questions you'd bring to a weekly sales meeting. The first and fourth work on every plan, the second needs Plus, and the third and fifth need Pro.

### 1. Open pipeline by stage

- **Type:** Insight
- **Source:** Deals
- **Metric:** Sum of Deal value
- **Grouped by:** Deal stage
- **Leave out:** Won and Lost

This shows how much possible business is open and which stage it's in. It's a useful starting point, but it can't tell you whether deals are moving. The next two reports do that.

### 2. Where deals drop out

- **Type:** Funnel
- **Source:** Deals
- **Included stages:** Only the ones on the way to a win. Leave out Lost and Paused
- **Metric:** Count of records
- **Filter:** Created in the last quarter

For the training company, one quarter looks like this:

![A funnel of 120 inquiries, 72 quoted, 36 dates agreed and 27 paid, with half of the quotes leading to an agreed date](/assets/blog/attio-reporting/funnel.svg)

The overall win rate is 27 out of 120, or 22.5%. The more useful finding is between the second and third bars, where only half of the quotes lead to an agreed date. That tells the team where to look first: what happens after a quote goes out.

### 3. How long deals wait

- **Type:** Time in stage
- **Source:** Deals
- **Filter:** Deal stage is Won
- **Calculate:** Average
- **Group by:** Deal owner

Say this report shows that won deals spend 8 days in Quoted with one salesperson and 31 days with another. The number alone doesn't explain the gap, so ask both how they handle a quote. You may learn that the faster one offers two course dates with every quote, which gives the customer something easy to reply to.

The rest of the team can then try the same thing, and you can check next quarter whether the average came down.

### 4. Won deals by month

- **Type:** Insight
- **Source:** Deals
- **Metric:** Sum of Deal value
- **Grouped by:** Close date, by month
- **Filter:** Deal stage is Won

This one works on the Free plan. It relies on the close date being filled in, so make that field required, or have a workflow set it when a deal is won.

### 5. New quotes each month

- **Type:** Stage changed
- **Source:** Deals
- **Included stage:** Quoted
- **Metric:** Count of records
- **Target:** The number you need each month

This report gives you an early warning, because a drop in quotes today becomes a drop in sales later. To set the target, work back from your goal. If 27 wins come from 72 quotes, then 40 wins in a quarter need about 107 quotes, or 36 a month.

Add 36 as the target line. If the bars fall below it for a month or two, you still have time to find more inquiries before sales are affected.

## Limits of Attio reporting

**There are no reports on notes or tasks.** Attio says it doesn't support this. If you need a count of tasks finished per salesperson, you'll have to track it somewhere else.

**Reports on emails, meetings and sequences are limited.** You can use first and last interaction, for example to count the companies you met for the first time each month. For anything further, Attio suggests a workaround: a custom object for interactions, or a workflow that writes to a field. Someone on your team will need to maintain either one.

**Older stage history doesn't fully move over.** Stage changes from your previous CRM can't all be imported, so a funnel covering last year may look wrong at first. Attio recommends marking every migrated deal with a checkbox and reporting on the two groups separately. Save your old reports before you close the previous account.

**Deleted records disappear from past reports.** If you remove a deal, last year's totals change too. When you're tidying up, filter old deals out so the history stays correct.

**There's no built-in report on where deals were lost.** Attio suggests a field called "Lost stage" that a workflow fills in when a deal moves to Lost. It's worth setting up early, because it can only record deals from that day on.

**Exports cover the results only.** You can download the calculated values as a CSV and the chart as an image. The list of records behind a report doesn't export from there, so create a view if you need it.

## Check your data before you trust a report

A report is only as accurate as the fields behind it. Before you share a dashboard, create a list view of open deals that have no value, no close date or no owner.

If 3 deals are on that list, you can fix them in a few minutes. If there are 40, clean those up first, because the totals and dates in your charts may be wrong until you do.

```callout
Once a week, open five deals at random and ask the owner of each one whether the details are right. If two of the five are wrong, improve how the data gets in before you build another chart.
```

## When a question works better than a report

A dashboard suits numbers you check every week. For a one-time question, such as which quotes over 5,000 haven't had a reply, asking an AI assistant can be quicker. In Attio you can use Ask Attio, or connect Claude or ChatGPT. On Ultra they can also run SQL over your data, which helps when the answer has to be exact.

### Asking about your pipeline in Omniscient

[Omniscient](/) is another CRM to consider if you prefer asking questions. It's an agentic CRM for B2B sales teams, which means an AI agent called Otto works on the same emails, calls and deals as your team. You [type a question to Otto](/product/ask-ai/) in the app, and the answer names the email or call it came from.

"Which quotes over $5,000 haven't had a reply?" gives you a list with amounts and close dates. A wider question, such as "Which deals need my attention this week?", adds what each buyer is waiting for:

![Otto listing three deals that need attention, worth $96,000, $64,000 and $36,000, and offering to set one amount to $48,000](/assets/blog/product/otto-deals-this-week.webp "Three deals with their amounts, close dates and reasons, and one amount to correct")

In this answer, Otto also noticed that a buyer's last email asked for 80 more seats. Press Confirm, and the deal's amount changes from $36,000 to $48,000, so the pipeline total is right the next time you look.

For the numbers you check every week, Omniscient uses saved views and a forecast. The board shows each stage's total, and you can see how many days a deal has been in its stage. The [forecast](/pricing/) multiplies each amount by the win chance you set for that stage, and compares it with a monthly or quarterly target for each rep or team.

![Deals by stage in Omniscient, with 2 deals worth $37,000 in Lead, $172,000 in Discovery, $27,000 in Demo and $78,000 in Proposal](/assets/blog/product/pipeline-board.webp "Open pipeline by stage, with the count and total at the top of each column")

If you find an outdated amount while you're on LinkedIn, you can correct it there. The free Chrome extension shows the deal beside the person's profile, with its stage, amount, close date, next step and owner.

![A $57,600 deal being edited in the Omniscient side panel, with buttons for its stage and fields for the amount, close date and next step](/assets/blog/product/extension-edit-deal.webp "A correction made beside the profile goes straight to the deal")

Here are Omniscient's main features for pipeline reporting:

- **Stage totals, days in stage and weighted amounts (free):** on the board and in tables
- **Saved views and exports (free):** up to 30 filters, with CSV, Excel or JSON downloads of the records themselves
- **Forecast and targets (Starter):** by rep or team, each month or quarter
- **Outreach reports (Starter):** sent and replied counts for each email in a workflow
- **Questions and reports from Otto (AI add-on):** each person has 1,000 credits a month, and a quick question takes 1
- **Suggested deal updates (AI add-on):** close dates and next steps from emails and calls, with the quote

Starter is $19 a month and Growth is $69, both for the whole team, and Otto adds $20 a month for each person who uses it. A sales manager who's the only one asking questions would bring Starter to $39.

If your team or board wants detailed charts with trends and funnels on one dashboard, Attio Pro is the stronger choice for reporting. Omniscient fits better when the problem is outdated fields, or when you also need to find and contact new customers.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=attio-reporting&start=crm
```

## Conclusion

Attio's reporting covers what many small sales teams need, as long as you know what your plan includes. Free is enough for simple totals, Plus shows where deals drop out, and Pro adds the time and history reports that help explain why.

Begin with the list of deals that are missing details, and fix those. Then build the first two reports and use them in one meeting before you add more. It also helps to write down what you'd do if each number fell, because that shows you which charts are worth keeping. We hope your next sales meeting is easier for it.

```faq
Q: Does Attio have reporting on the Free plan?
A: Yes. You can have 3 Insight reports. Funnels start on Plus, and the reports about time and history start on Pro.
Q: Can Attio do forecasting?
A: Attio shows a weighted pipeline, which multiplies each deal by how likely it is, and you can add a target line to charts on Pro and up.
Q: Can you export a report from Attio?
A: You can download the calculated values as a CSV and the chart as an image.
Q: Can you share a dashboard with someone outside Attio?
A: Attio's help pages only describe sharing with members and teams in your workspace. For anyone else, send the image or the CSV.
Q: How do you see your win rate in Attio?
A: Make a Funnel report with two stages, All records and Won, and choose the Funnel Metric view. It needs Plus or higher.
```

```cta
Ask a question about your deals and see the email or call behind each answer.
```
