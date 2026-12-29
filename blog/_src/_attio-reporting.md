---
title: "Attio Reporting: Dashboards, Reports and Limits (2027)"
slug: attio-reporting
target_keyword: "attio reporting"
meta_description: "What Attio's five report types answer, which plan each needs, how many you get, and a five-report sales dashboard with every setting to copy into your own."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Attio's five report types, the limits on each plan, and a sales dashboard with the exact settings to copy."
---

# Attio Reporting: Dashboards, Reports and Limits (2027)

Monday, nine o'clock. The boss asks why January looks thin. Everyone turns to the dashboard, which has fourteen charts, and all fourteen of them are lovely. Nobody can answer her.

It's an easy thing to do in Attio, because building a chart takes about a minute and it's quite fun. Then you do it thirteen more times.

I'd rather you built five. This guide has the five, with the settings to copy, plus the limits you'll run into on each plan. There are a few that Attio only mentions quite far down the page.

**Attio has five report types: Insight, Funnel, Historical values, Time in stage and Stage changed. Insight reports are on every plan, Funnel starts at Plus, and the other three need Pro or higher. You can have 3 reports on Free, 15 on Plus, 100 on Pro and as many as you like on Ultra. Reports live on dashboards, and they show live data each time you open them.**

## The Five Types, in Plain Words

Attio's names are fine once you know them. Here's what each one is really for.

| Report | The question it answers | Plan |
|---|---|---|
| **Insight** | How many, or how much, right now? | All plans |
| **Funnel** | How many make it from one stage to the next? | Plus and up |
| **Historical values** | What did this number look like last month, and the month before? | Pro and up |
| **Time in stage** | Where do deals sit and gather dust? | Pro and up |
| **Stage changed** | What entered this stage in March, and what was it worth? | Pro and up |

Two of these get mixed up all the time. *Historical values* is a photo taken every week: how many deals were in Quoted on each Monday. *Stage changed* counts the traffic: how many went into Quoted during the week. A busy team can have a flat line in the first and big bars in the second. Deals came in and went out again.

## What Each Plan Gives You

```graphic
kind: rows
# Reports on each Attio plan
Free | [~ 3 reports] | Insight only, and no control over who sees a dashboard
Plus | [= 15 reports] | Adds funnels and segments
Pro | [+ 100 reports] | Adds targets, trends and the other three types
Ultra | [+ No limit] | Everything in Pro
```

Three reports sounds stingy. For a founder with 20 deals, it's actually the right number. I'd make them: deals by stage, value by owner, deals won per month.

If you're wondering whether to go from Plus to Pro for the reporting alone, ask yourself one question. Do you need to know *why* or only *how many*? Plus tells you how many get through. Time in stage, on Pro, tells you where they got stuck. The [prices are here](/blog/attio-pricing/).

## Make Your First Dashboard

```steps
1. Create it: Click Reports in the sidebar, then New dashboard. Name it for the meeting it's for, such as "Monday sales".
2. Add a report: Click + Add report and pick the type.
3. Choose the source: Deals, or whichever object or list you track sales in.
4. Set the metric and the group: Count of records, or the sum of a value. Then group by stage, owner or date.
5. Filter it: Leave out the noise, like deals marked as paused.
6. Save: Until you click Save, only you can see it.
```

A new dashboard is private to begin with. Nobody else can open it until you click **Share** and give them access. So when a colleague says the link is broken, it's usually this.

## Five Reports Worth Having

Say you run safety courses for building firms: first aid, scaffolding, working at height. Five people sell, and about 120 inquiries come in each quarter. Here's the whole dashboard.

### 1. What's Open Right Now

- **Type:** Insight
- **Source:** Deals
- **Metric:** Sum of Deal value
- **Grouped by:** Deal stage
- **Leave out:** Won and Lost

Look at this one first and spend the least time on it. It tells you the size of the pile and nothing about whether the pile is moving.

### 2. Where They Drop Out

- **Type:** Funnel
- **Source:** Deals
- **Included stages:** Only the ones on the way to a win. Leave out Lost and Paused
- **Metric:** Count of records
- **Filter:** Created in the last quarter

For the training company it comes out like this:

![A funnel of 120 inquiries, 72 quoted, 36 dates agreed and 27 paid, with half of all quotes going nowhere](/assets/blog/attio-reporting/funnel.svg)

Half the quotes go nowhere. That's the number for the meeting. The 27 paid out of 120 is a 22.5% win rate, and you can put it on a slide, but it won't tell anybody what to do on Tuesday.

### 3. Where They Wait

- **Type:** Time in stage
- **Source:** Deals
- **Filter:** Deal stage is Won
- **Calculate:** Average
- **Group by:** Deal owner

They find that a won deal spends 8 days in Quoted with Priya and 31 days with Tom. Now you've got something. Tom isn't lazy. It turns out he sends the quote and waits politely, and Priya sends the quote with two course dates in it.

That's the best thing a report can do. It should end in a conversation between two people, and then a small change.

### 4. What We Won, by Month

- **Type:** Insight
- **Source:** Deals
- **Metric:** Sum of Deal value
- **Grouped by:** Close date, by month
- **Filter:** Deal stage is Won

It works on the Free plan. It also only works if someone fills in the close date, so make that field required, or have a workflow set it when the deal is won.

### 5. Is New Business Slowing Down?

- **Type:** Stage changed
- **Source:** Deals
- **Included stage:** Quoted
- **Metric:** Count of records
- **Target:** The number you need each month

If 27 wins come from 72 quotes, then 40 wins need about 107 quotes. Put 36 a month on the chart as the target line. When the bars dip under it in October, you'll know about January before January does.

And that's the answer to the boss's question, by the way. It was sitting there three months ago.

## Limits Nobody Mentions Until It Hurts

**No reports on notes or tasks.** Attio says it isn't supported. If you want "tasks finished per rep", you won't get it here.

**Very little on emails, meetings and sequences.** You can use first and last interaction, for example the number of companies you met for the first time each month. Past that, Attio suggests workarounds: an object of your own for interactions, or a workflow that writes to a field. Both work, and both are something you'll have to look after.

**Your history starts when you arrive.** Stage changes from your old CRM can't all come across. So a funnel over last year will look odd for your first few months. Attio's advice is sensible: tick a box on every migrated deal, keep the two groups apart, and save your old reports before you close the old account.

**Deleting changes the past.** Delete a record and it's gone from the reports too, last year's included. If you're tidying, filter old deals out instead.

**Lost deals don't say where they were lost.** There's no built-in report for it. Attio suggests a field called "Lost stage" that a workflow fills in when a deal moves to Lost. It takes ten minutes, and I'd do it on the first day.

**You can export the numbers, not the picture's data.** The table of calculated values downloads as a CSV. The chart itself downloads as an image. The list of records behind it doesn't export from the report, so make a view for that.

## The Report That's Always Wrong

It's the one built on fields that people forget.

Before you trust any of this, make one more view. Not a report, only a list: open deals with no value, no close date or no owner. If that list has 3 deals in it, wonderful. If it has 40, no chart on earth will help you, and the boss will spot it before you do.

```callout
Try this on Friday: open five deals at random and ask the person who owns each one, "Is this right?" If two of the five are wrong, fix how the data gets in before you build another chart.
```

## If You'd Rather Ask Than Build

Sometimes you don't want a dashboard. You want to know which quotes over 5,000 have gone quiet, once, right now. In Attio you can ask Ask Attio, or connect Claude or ChatGPT. On Ultra they can also run SQL over your data, which helps when the answer has to be exact.

We make [Omniscient](/), and it leans that way. You [ask Omniscient](/product/ask-ai/) in a sentence and get the deals, with the email or call each fact came from. It also fills in the next step and the close date from your conversations, so there's less of the forgetting that spoils reports in the first place. If your board wants a wall of trend lines with targets on them, though, Attio's Pro plan gives you more to play with there.

![Otto listing the deals that need attention this week](/assets/blog/product/otto-deals-this-week.webp "A question instead of a chart: which deals need me this week?")

If a report turns up an old amount, you can fix it from your browser. Omniscient's Chrome extension shows the deal next to a LinkedIn profile.

![A deal being edited in the Omniscient side panel, next to a LinkedIn profile](/assets/blog/product/extension-edit-deal.webp "Change a deal without leaving the page")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=attio-reporting&start=crm
```

## Conclusion

Start with the list of deals that are missing something, and clean it. Then build number 1 and number 2, and use them in one Monday meeting before you add a third.

For each chart, finish this sentence: "If this goes down, we'll…" If you can't, delete the chart. It'll be missed by nobody, including the person who made it.

```faq
Q: Does Attio have reporting on the Free plan?
A: Yes. You can have 3 Insight reports. Funnels start on Plus, and the reports about time and history start on Pro.
Q: Can Attio do forecasting?
A: Attio shows a weighted pipeline, which multiplies each deal by how likely it is, and you can add a target line to charts on Pro and up.
Q: Can I export a report from Attio?
A: You can download the calculated values as a CSV and the chart as an image.
Q: Can I share a dashboard with someone outside Attio?
A: Attio's help pages only describe sharing with members and teams in your workspace. For anyone else, send the image or the CSV.
Q: How do I see my win rate in Attio?
A: Make a Funnel report with two stages, All records and Won, and choose the Funnel Metric view. It needs Plus or higher.
```

```cta
Want the answer without the chart? Ask a question about your deals.
```
