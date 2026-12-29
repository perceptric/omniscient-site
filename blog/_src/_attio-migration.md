---
title: "Attio Migration Guide: How to Move Your CRM (2027)"
slug: attio-migration
target_keyword: "migrate from attio"
meta_description: "Migrate from Attio with nothing left behind: the full workspace export, the enriched columns that come out blank, custom objects, lists and a two-week plan."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to move out of Attio: export the whole workspace, deal with the columns that come out empty, and turn custom objects and lists into something your next CRM understands."
---

# Attio Migration Guide: How to Move Your CRM (2027)

The export finishes. You open the companies file. The names are there, the domains are there, and the industry column is empty. So is headcount. So is location. You scroll down 2,000 rows to see if it gets better. It doesn't.

Nothing went wrong. Attio fills in a lot of company data for you, and that data doesn't come out. Its help page says so plainly: enriched data can't be exported, and those cells will be blank.

It's a bit like moving out of a furnished apartment. You lived with that sofa for two years. It was never yours.

Once you know what's furniture and what's yours, leaving Attio is one of the more pleasant CRM moves. This guide sorts one from the other.

**To migrate from Attio, have an admin run the full workspace export (Workspace settings, General, Start new export), which gives you a zip of CSV files with companies, people, deals, notes, tasks, lists and custom objects. Expect enriched columns to be blank and emails to be missing. Import companies, people and deals into the new CRM first, then rebuild lists and custom objects, and cancel only after you've checked everything, because access ends with the billing period.**

## What Comes Out, and What Stays

```graphic
kind: table
# Attio's workspace export
What | In the export? | What to do
Companies, people, deals | [+ Yes] | Import them
Notes, tasks, comments | [+ Yes] | Import the notes
Lists and custom objects | [+ Yes] | Rebuild, then import
Enriched values | [- Blank] | Refill in the new CRM
Emails | [- No] | Connect your mailboxes instead
Meetings and recordings | [~ API only] | Save the ones you need
Workflows and sequences | [- Not listed] | Rebuild the useful ones
```

The three things people get caught by, in order of pain:

**The blanks.** Anything Attio found for you stays with Attio. Anything a person typed comes with you. So if your team corrected a headcount by hand, that one survives. Your new CRM probably has enrichment of its own, and refilling industry and size takes a day at most.

But first check whether you *use* one of those columns for something. If your "Ideal customers" list is built on "headcount above 50", that list will come out empty-headed. Write down the rule, so that you can build it again.

**The emails.** Attio's [backup page](https://attio.com/help/reference/imports-exports/back-up-your-workspace-data) says emails can't be exported. That sounds worse than it is. They live in Gmail or Outlook, and Attio was only showing them to you. Connect the same mailboxes to the new CRM and most of the history comes back.

Most. A colleague who left last year may have had an inbox that was connected to Attio and has since been deleted. Those conversations exist nowhere else. If one of them matters, copy it into a note before you go.

**The recordings.** The export has a list of your recorded calls, but no audio and no transcripts. If you recorded calls in Attio, those need the API, which means a developer or a patient friend. For five important calls, just open each one and copy the transcript.

## Your Lists Are the Hard Part

Contacts are contacts everywhere. What makes Attio Attio is that you built your own shape with it, and shapes don't travel in a CSV.

Take an agency that sells ad slots in podcasts. Six people. In Attio they have the usual companies, people and deals. Then they also have a custom object called Shows, with 180 podcasts in it, each linked to the advertisers who've bought there. And they have fourteen lists: "Renewals Q3", "Wine brands", "People who like Dave".

A list in Attio can carry its own columns, on top of the record. So "Shows, spring campaign" has a price and a status per show that you won't see on the show itself. In most other CRMs, that idea doesn't exist. You have to decide what each list really is:

| If the list is... | It becomes... | At the podcast agency |
|---|---|---|
| A process with stages | A pipeline | "Renewals Q3" |
| A filter you look at often | A saved view | "Wine brands" |
| A thing with its own details | A custom object | "Shows, spring campaign" |
| Something from last year | Nothing | Nine of the fourteen |

Do this on paper before you touch an import button. It takes an hour, it's the only truly important hour of the whole move, and it's when you discover that nobody knows what "Dave list 2 (new)" was for.

Same with custom objects. Ask of each: did anyone open one last month? Shows, yes, every day. "Event sponsors", which somebody made in a burst of enthusiasm, no. Leave it.

## How to Export

You have two ways, and you want both.

### The whole workspace

You need to be an admin.

```steps
1. Open the settings: Click your workspace name in the upper left, then Workspace settings.
2. Start the export: Under the General tab, find Export Workspace data and click Start new export.
3. Download it: When it reaches 100%, click the download icon. You get a zip with one CSV for each type of thing.
4. Open the files right away: Check that companies, people, deals, notes and each custom object are there and have about as many rows as you'd expect.
```

### The views you care about

The full export is complete, and it's also raw. For the lists your team works in every day, [export the view](https://attio.com/help/reference/imports-exports/exporting-lists-and-views) too, because that file looks like what you see on screen:

1. Open the list or table and add every column you want.
2. If it has a filter, click **Save for everyone**. Otherwise the filter won't count.
3. Click **Import / Export** in the top right, then **Export view as CSV**.

If the option is missing, your admin may have limited exports to admins, which is possible on the bigger plans.

## A Two-Week Plan

![A two-week plan for leaving Attio: decide what each list becomes, export and save call transcripts, import the core records, rebuild lists and objects, run both, then cancel](plan.svg)

Some advice for each part:

**Import in this order:** companies, people, deals, notes, and then custom objects. A show has to point at an advertiser, so the advertiser needs to be there first.

**Use the domain and the email as your keys.** That's how the new CRM knows that a person belongs to a company. Rows without either need a look by hand.

**Check links, not only rows.** All 180 shows can arrive perfectly and still have forgotten who bought ads in them. Open five shows and see if the advertisers are attached.

**Move the automations last.** Attio workflows don't travel. Look at each and ask if anyone would notice if it were gone. Then rebuild the ones where the answer is yes.

## Don't Cancel Too Early

This is where Attio differs from some others. When you cancel, there's no quiet free version to fall back on: you and your team [lose access to the workspace](https://attio.com/help/reference/workspace-settings-billing/billing-and-payments) when the billing period ends. If you delete the workspace instead, it's gone at once, for good.

So the order is: export, import, check, wait a week, export *again*, and then cancel. The second export catches whatever people typed into the old system in the meantime. They will. Somebody always does.

Before you click it, go through this:

- Open deals: same number and same total value in both
- Ten random companies: right people, right owner, notes there
- Every custom object you kept: right number of rows, links intact
- Every list you kept: rebuilt, and someone has used it
- Call transcripts you want: saved
- Emails from people who left: saved
- Both exports: stored somewhere other than one person's laptop

## Moving From Attio to Omniscient

We make [Omniscient](/integrations/), and it has an importer for Attio. In Settings, under Imports, pick Attio and connect. Companies, people, deals and notes come over in one go, and duplicates are merged as they arrive.

![The Imports page in Omniscient with Attio selected, a Connect Attio button and finished imports listed below](/assets/blog/product/import-attio.webp "Pick Attio, connect, and check the totals in the list")

Your custom objects don't come through the importer. You set them up again under [your data model](/product/data-model/), with the exported CSV beside you as the source. For the podcast agency, that would be one object, Shows, linked to companies. Industry, size and location fill in again by themselves, so the blank columns look after themselves. And connecting Gmail or Outlook brings back up to a year of email.

What you'd gain is mostly the part where the CRM does work without being designed first: finding leads, writing up calls, keeping deals up to date. What you'd give up is some of the freedom. If building your own agents and fourteen kinds of list is the fun part of your week, stay with Attio. It's very good at that, and we'd only annoy you. Our [Attio alternatives](/blog/attio-alternatives/) article goes through the other options.

Your team gets a Chrome extension as well. It shows a person's record next to LinkedIn, Gmail, or a company's website.

![A person's full record in the Omniscient side panel, next to their LinkedIn profile](/assets/blog/product/extension-record.webp "The record beside the page you're on")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=attio-migration&start=crm
```

## Start With the Paper

Before you export anything, print your list of lists. Go through it with the people who use them and a pen. Cross out what's dead, and write "pipeline", "view" or "object" next to what's left.

By the time you're done, the move is half finished, and you've probably found out about Dave.

```faq
Q: Can I export all my data from Attio?
A: Most of it. An admin can export the whole workspace as CSV files on every plan. Emails and enriched values aren't included, and meetings and call recordings are only available through the API.
Q: Why are some columns empty in my Attio export?
A: Those values were filled in by Attio's enrichment, and enriched data can't be exported. Values that your team typed in by hand are included.
Q: What happens to my data when I cancel Attio?
A: You keep access until the end of the billing period, and lose it after that. Export everything and check the files before you cancel.
Q: Can I move Attio custom objects to another CRM?
A: Yes, if the new CRM supports custom objects. They're in the workspace export as CSV files. You create the object and its fields first, then import the rows and link them to companies or people.
Q: How long does it take to migrate from Attio?
A: About two weeks for a small team, most of it spent checking and running both systems. Workspaces with many custom objects and lists need longer, because each of those has to be rebuilt.
```

```cta
Bring your Attio records over and see the blanks fill in. Try Omniscient free.
```
