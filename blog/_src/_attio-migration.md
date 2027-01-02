---
title: "Attio Migration Guide: How to Move Your CRM (2027)"
slug: attio-migration
target_keyword: "migrate from attio"
meta_description: "Migrate from Attio step by step: the full workspace export, the enriched columns that come out blank, custom objects, lists, emails and a two-week plan."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to move out of Attio: export the whole workspace, deal with the columns that come out empty, and turn custom objects and lists into something your next CRM understands."
---

# Attio Migration Guide: How to Move Your CRM (2027)

Attio makes it fairly easy to take your data with you. Any admin can export the whole workspace, on every plan. What needs planning is the part that doesn't come out: some columns arrive empty, emails stay behind, and lists and custom objects have to be rebuilt.

This guide shows you what the export includes, how to handle each gap and how to complete the move in about two weeks.

**To migrate from Attio, have an admin run the full workspace export (Workspace settings, General, Start new export), which gives you a zip of CSV files with companies, people, deals, notes, tasks, lists and custom objects. Expect enriched columns to be blank and emails to be missing. Import companies, people and deals into the new CRM first, then rebuild lists and custom objects, and cancel only after you've checked everything, because access ends with the billing period.**

## What Attio exports, and what stays behind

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

Three of these rows need some preparation before you leave.

### Enriched columns come out blank

Attio fills in details such as industry, headcount and location for you, and enriched data can't be exported. Open the companies file and you may find those columns empty for most of its 2,000 rows. That's expected, so there's no need to run the export again.

Values that a person typed are included. If your team corrected a headcount by hand, that number comes with you. For the rest, check whether your new CRM has its own enrichment, which can refill common fields such as industry and size.

Before you export, look for lists or filters that depend on an enriched column. If your "Ideal customers" list uses "headcount above 50", write that rule down so you can rebuild it once the column is filled again.

### Emails aren't included

Attio's [backup page](https://attio.com/help/reference/imports-exports/back-up-your-workspace-data) says emails can't be exported. The originals are still in Gmail or Outlook, so you can connect the same mailboxes to your new CRM and bring back much of the history. How far back it goes depends on the CRM.

Check for people who have left the company. If someone's mailbox was connected to Attio and has since been deleted, Attio may hold the only copy of those conversations. Copy the important ones into a note before you go.

### Call recordings need extra work

The export lists your recorded calls without the audio, video or transcripts. Getting those in bulk takes Attio's API, which usually means asking a developer. If you only need a handful, it's quicker to open each call and copy the transcript.

## Decide what each list and object becomes

Contacts and companies work in a similar way in most CRMs. Lists and custom objects vary much more, so this is where to spend your planning time.

Take an agency of six people that sells ad slots in podcasts. Alongside companies, people and deals, it has a custom object called Shows, with 180 podcasts linked to the advertisers who've bought there. It also has fourteen lists, including "Renewals Q3", "Wine brands" and "Shows, spring campaign".

An Attio list can have its own columns on top of the record. "Shows, spring campaign" holds a price and a status for each show that don't appear on the show itself. Many CRMs have no direct match for that, so decide what each list is really used for:

| If the list is... | It becomes... | At the podcast agency |
|---|---|---|
| A process with stages | A pipeline | "Renewals Q3" |
| A filter you look at often | A saved view | "Wine brands" |
| A set of items with their own details | A custom object | "Shows, spring campaign" |
| No longer in use | Nothing, keep it in the export | Nine of the fourteen |

Allow about an hour for this, and do it with the people who use the lists. Settling it before you import saves you from rebuilding things twice.

Ask a similar question about custom objects: has anyone opened one in the last month? The agency uses Shows every day, so it moves. An object that was created for a single project can stay in the archive.

## How to export your data from Attio

It's worth doing both of the exports below. The first gives you the fullest copy available, and the second gives you files that match what your team sees on screen.

### Export the whole workspace

You need to be an admin for this one.

```steps
1. Open the settings: Click your workspace name in the upper left, then Workspace settings.
2. Start the export: Under the General tab, find Export Workspace data and click Start new export.
3. Download it: When it reaches 100%, click the download icon. You get a zip with one CSV for each type of record.
4. Open the files right away: Check that companies, people, deals, notes and each custom object are there and have about as many rows as you'd expect.
```

### Export your most-used views

For the lists your team works in every day, [export the view](https://attio.com/help/reference/imports-exports/exporting-lists-and-views) as well:

1. Open the list or table and add every column you want.
2. If it has a filter, click **Save for everyone**. Without this step, the export ignores the filter.
3. Click **Import / Export** in the top right, then **Export view as CSV**.

If you don't see the option, ask your admin. On the larger plans, exports can be limited to admins.

## A two-week migration plan

![A two-week plan for leaving Attio: decide what each list becomes, export and save call transcripts, import the core records, rebuild lists and objects, run both, then cancel](plan.svg)

Four points will help it go smoothly:

- **Import in order.** Start with companies, then people, deals, notes and custom objects. A show has to link to an advertiser, so the advertiser needs to exist first.
- **Match records by domain and email.** The new CRM uses these to connect people to their companies. Review any rows that have neither by hand.
- **Check the links as well as the row counts.** All 180 shows can arrive without their advertisers attached. Open five and confirm that the connections are there.
- **Rebuild automations last.** Attio's backup page doesn't list workflows as part of the export. Go through them, keep the ones your team relies on and recreate those once the records are in place.

## Before you cancel Attio

Cancel only when the new CRM is working. When a cancelled subscription reaches the end of its billing period, you and your team [lose access to the workspace](https://attio.com/help/reference/workspace-settings-billing/billing-and-payments). Deleting the workspace removes access immediately, and that can't be undone.

The safest order is to export, import, check, work in the new CRM for a week, export *again* and then cancel. The second export captures anything that was added to Attio during the changeover.

Go through this list first:

- Open deals: same number and same total value in both
- Ten random companies: right people, right owner, notes in place
- Every custom object you kept: right number of rows, links intact
- Every list you kept: rebuilt, and used by someone on the team
- Call transcripts you want: saved
- Emails from people who left: saved
- Both exports: stored in a shared location that more than one person can open

## Moving from Attio to Omniscient

[Omniscient](/integrations/) is an agentic CRM for B2B sales teams. It combines a contact database, outreach and a CRM with an AI agent called Otto, and it has an importer for Attio. Here's how each part of the podcast agency's workspace would move.

### Companies, people, deals and notes

In Settings, open Imports, choose Attio and press Connect Attio. Companies, people, pipelines with their stages, deals and notes come over together. The import only reads Attio, so nothing there changes. If a company already exists in Omniscient, blank fields are filled and the duplicate is merged.

![The Imports page in Omniscient with Attio selected, a Connect Attio button and two finished imports, one with 61 accounts, 18 opportunities and 52 notes](/assets/blog/product/import-attio.webp "A finished import lists how many accounts, opportunities and notes arrived")

Compare those counts with your export files. They're a quick first check before you open ten companies by hand.

### Lists and custom objects

The importer doesn't bring custom objects, so you set those up by hand with the exported CSV as your reference. The agency would do three things:

- **"Renewals Q3" becomes a pipeline.** Under Opportunities, add a pipeline with stages such as Upcoming, In talks and Renewed, and a win chance for each.
- **"Wine brands" becomes a saved view.** Filter Companies by industry, save the view and share it with the team.
- **Shows becomes a custom object.** In Settings, under Data model, press New object. Add fields for price and status, and a relation to the advertiser's company.

![The Companies object in Omniscient's data model with a New field button and each field's data type](/assets/blog/product/data-model.webp "Each object has its own fields, and relations link one object to another")

File imports cover companies, people and deals, so the 180 shows would go in through the [API](/developers/) or by hand. That's the part of this move to plan time for.

### Emails and the columns that came out blank

Connect Gmail or Outlook and pick how far back to read, up to one year. Past emails and meetings are then filed under the right advertiser. Starter connects 1 inbox and Growth connects 3, so an agency of six would choose the three people with the most customer conversations.

For blank columns, set a field such as Industry to "Fill when empty", and Otto fills it from the company's website and your emails. This needs the AI add-on. The values are then yours to export as CSV, Excel or JSON.

### What works differently afterward

Otto does some of the work you'd have built as an Attio workflow. Say an advertiser emails, "We'd like to add two more shows in May for $6,000." Otto suggests a new amount and next step on the deal, with that sentence beside them, and you press the check mark to save each one.

![An Omniscient deal with two suggestions ringed, a new close date and a new next step, each with a check mark and an X](/assets/blog/product/suggested-updates.webp "Suggested changes appear under the fields they'd update")

Here are Omniscient's main features for a team leaving Attio:

- **Attio importer (free):** companies, people, pipelines, deals and notes
- **Custom objects (free):** up to 50, while Attio starts them on Pro
- **Email sync and outreach (Starter):** from 1 inbox, or 3 on Growth
- **Duplicate merging and Trash (free):** one record with both histories, and deleted records kept for 30 days
- **Lead finding (free):** one list for your ideal customer, such as marketing directors at US wine brands, with verified work emails. Otto searches for other buyers with the AI add-on
- **Call notes and deal updates (AI add-on):** from Zoom, Google Meet or Teams transcripts
- **Chrome extension (free):** a person's record beside LinkedIn, Gmail or a company's website

[Growth is $69 a month](/pricing/) for the whole team, and $189 if all six people use Otto.

Attio gives you more freedom to design your own workspace. If your team depends on list-specific columns and a detailed custom setup, staying with Attio is a reasonable decision. For more options, see this comparison of [Attio alternatives](/blog/attio-alternatives/).

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=attio-migration&start=crm
```

## Start with your lists

Before you export anything, write down every list and custom object in your workspace. Go through them with the people who use them, and mark each one as a pipeline, a view, an object or something to leave behind.

With those decisions made, the rest of the move is mostly importing and checking. Take the full two weeks if you can, and your team should be able to carry on selling while it happens.

```faq
Q: Can you export all your data from Attio?
A: Most of it. An admin can export the whole workspace as CSV files on every plan. Emails and enriched values aren't included, and meetings and call recordings are only available through the API.
Q: Why are some columns empty in an Attio export?
A: Those values were filled in by Attio's enrichment, and enriched data can't be exported. Values that your team typed in by hand are included.
Q: What happens to your data when you cancel Attio?
A: You keep access until the end of the billing period, and lose it after that. Export everything and check the files before you cancel.
Q: Can you move Attio custom objects to another CRM?
A: Yes, if the new CRM supports custom objects. They're in the workspace export as CSV files. You create the object and its fields first, then import the rows and link them to companies or people.
Q: How long does it take to migrate from Attio?
A: About two weeks for a small team, most of it spent checking and running both systems. Workspaces with many custom objects and lists need longer, because each of those has to be rebuilt.
```

```cta
Bring your Attio companies, people, deals and notes into one agentic CRM. Try Omniscient free.
```
