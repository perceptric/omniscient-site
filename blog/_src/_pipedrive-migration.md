---
title: "Pipedrive Migration Guide: How to Move Your CRM (2027)"
slug: pipedrive-migration
target_keyword: "migrate from pipedrive"
meta_description: "Migrate from Pipedrive without losing your follow-ups: what each export contains, how to carry over open activities, and a plan that takes about a week."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to leave Pipedrive in about a week: the exports to take, the open activities that need to be carried over, products and custom fields, and when to cancel."
---

# Pipedrive Migration Guide: How to Move Your CRM (2027)

A small team can move from Pipedrive to another CRM in about a week. Deals, people and organizations usually transfer without much trouble. Open activities are where teams tend to lose something, because some importers leave them out.

That matters more in Pipedrive than in most CRMs, since it encourages you to keep a next activity on every deal. If those calls and visits don't come along, your new board can look complete while the promises you've made to customers are missing.

This guide shows you what to clean up, which exports to take, how to carry your open activities over and when it's safe to cancel.

**To migrate from Pipedrive, clean up open deals and activities first, then export each item type from Tools and apps, Export data. Import organizations, people, deals and notes into the new CRM, by its importer or by CSV. Then move open activities by hand as a next step and a date on each deal, reconnect everyone's email, and cancel only after a week of working in the new system.**

## Step 1: Close old deals

Say you run a commercial roofing company with nine people. You've used Pipedrive for six years and have 143 open deals.

Go through them with your salespeople and ask one question for each: when did we last hear from this customer? In this example, 57 turn out to be lost, and the review takes about an hour. That leaves 86 active deals to move, and a more realistic forecast.

Pipedrive's Rotting feature can speed this up. When it's switched on, deals that have been idle for too long turn red, so you can start with those.

## Step 2: Sort your open activities

Open the activities list and filter for everything that isn't done. The roofing company has 214:

![Of 214 open activities, 120 were long overdue, 36 were internal, and 58 were real promises to customers](activities.svg)

- **120 are more than a month overdue.** Most are old reminders to follow up. Review them quickly and mark them done.
- **36 are internal tasks,** such as ordering brochures. Move these to whatever your team uses for its own to-dos.
- **58 are commitments to customers.** These need to come with you.

The most dependable way to move the last group is by hand, once your deals are in the new CRM. That's Thursday in the plan below. Create two fields on deals in the new CRM, "Next step" and "Next step date", and have each salesperson fill them in for their own deals:

| Pipedrive activity | Next step | Date |
|---|---|---|
| Visit, "roof" | Inspect flat roof at Dock Street, bring ladder | Wed Mar 10 |
| Call | Ask Priya if the board approved the quote | Thu Mar 11 |
| Email, no title | Send photos of the Bell Lane repair | Fri Mar 12 |

At two minutes each, that's about an hour per person for two people. It's also a chance to turn short notes into something a colleague could act on.

If an activity has a set time, add it to your calendar too. That way, nobody misses an appointment while the team is getting used to the new system.

## Step 3: Take your Pipedrive exports

Do this even if your new CRM has a Pipedrive importer. The files are your backup, and they include items that importers may skip.

You need to be a global admin. Open the account menu at the top right, go to **Tools and apps**, then **Export data**. Choose a type, choose Excel or CSV, click **Export**, and repeat for each type. [Pipedrive's guide](https://support.pipedrive.com/en/article/exporting-data-from-pipedrive) lists what each file contains:

```graphic
kind: table
# Your Pipedrive export list
Export | What's inside | What to know
Organizations | All organization fields | Import these first
People | All people, with their organization | Check emails and phones
Deals | Fields, organization, contact | Include archived ones
Leads | Lead fields, linked contacts | A separate list from deals
Activities | By date done, due or added | [~ Separate file]
Notes | Plain text or HTML | [~ Separate file]
Files | By the date they were added | [~ Google Drive files aren't included]
Products | The catalog, or products on deals | Take both
```

Four details are easy to miss:

- **Archived deals.** The export has a filter for not archived, archived or all. Choose all.
- **Field settings.** Go to Personal preferences, then Data fields, and export your field setup and dropdown options. You can use that file as a checklist when you create the fields in the new CRM.
- **The download limit.** Exports stay available for 28 days. Download them right away and store them in two places.
- **Emails.** They aren't on the export list. If your team used Pipedrive's email sync, the originals are still in Gmail or Outlook, so connect those mailboxes to the new CRM and let it read the history from there.

## Step 4: Decide on products and custom fields

### Products

Pipedrive lets you attach products to deals, with prices and quantities. Before you rebuild that elsewhere, check whether your team relies on it.

The roofing company has 40 products, such as "membrane, per square foot", and adds them to deals to reach the right total. Its quotes come from separate estimating software, so the CRM only needs the final amount, which is already on the deal. It can keep the products file as a record and leave the catalog behind.

If you do build quotes from products in Pipedrive, confirm that your new CRM supports it before you commit. If it doesn't, staying with Pipedrive may be the better option.

### Custom fields

Of the company's 14 custom fields, three are in regular use: roof type, square footage and how the customer found them. It can create those three in the new CRM and leave the other 11 in the export.

To fill them in, use the deals file. If your new CRM can update deals from a CSV, match on the deal name, and check first that no two deals share one. If it can't, entering three fields by hand for 86 deals takes about an afternoon.

## A one-week migration plan

This plan suits a team of up to about fifteen people with one or two pipelines:

![A one-week plan: tidy, export, import, promises, live, and cancel later](week.svg)

```steps
1. Monday, tidy: Close old deals, clear overdue activities and agree on which fields you'll keep.
2. Tuesday, export and import: Take all the exports. Build your stages in the new CRM, then bring in organizations, people, deals and notes, in that order.
3. Wednesday, check: Compare the number of open deals and the total per stage. Open ten deals you know well, and read the notes.
4. Thursday, carry over activities: Everyone fills in the next step and date for their own deals. Connect mailboxes and calendars.
5. Friday, go live: From today, enter new work in the new CRM only. Reconnect your website form too.
6. The week after: Check Pipedrive each morning for anything you missed. Then cancel.
```

Give the website form on Friday special attention. If it still sends leads to Pipedrive, new inquiries will arrive in a system your team no longer checks. Submit a test entry to make sure it reaches the new CRM.

## Step 5: Cancel Pipedrive

Go to the Billing tab and choose **Cancel my subscription** at the bottom. Pipedrive asks for your reason, offers a chat and shows a short questionnaire before it confirms.

You keep access until the end of the billing period you've paid for. Pipedrive then permanently [deletes canceled accounts](https://support.pipedrive.com/en/article/how-can-i-cancel-my-paid-pipedrive-account) after six months. If you've paid for several more months, you can cancel early and still look things up. If you pay monthly, wait until you've worked in the new CRM for a full week without needing Pipedrive.

Take care with the "start-over" link in the help pages. It deletes the data in your account without closing it, so it isn't the right choice when you're leaving.

## Moving from Pipedrive to Omniscient

[Omniscient](/integrations/) is an agentic CRM for B2B sales teams. It has the pipeline board you know from Pipedrive, plus a lead database, email and LinkedIn outreach, and an AI agent called Otto that writes up calls and suggests deal updates. Here's how the one-week plan looks when you move there.

#### Tuesday: run the import

In Settings, open Imports, choose Pipedrive and press Connect Pipedrive. The import only reads your old account, so your team can keep working in it during the move.

![The Imports page in Omniscient with Pipedrive selected, a Connect Pipedrive button and two finished imports with their counts](/assets/blog/product/import-pipedrive.webp "Each finished import shows how many companies, deals and notes came over, which you can compare with Pipedrive")

Organizations become companies, and people are matched by email to avoid duplicates. Your pipelines arrive with their stages and the win chance of each one. Won and lost deals keep their status, and notes stay with their record. For the roofing company, that means 86 open deals in the same columns as before.

#### Before the import: three fields

Activities, products and custom fields aren't imported. Open Settings, Data model, choose Opportunities and press New field for the ones you still use. The roofing company would add:

- **Roof type**, as a select with choices such as flat, pitched and metal
- **Square footage**, as a number
- **How they found us**, as a select

Omniscient has a products list with a price, quantity and discount per deal, so you can also re-enter a small catalog if your totals depend on it.

![The fields of the Companies object in Omniscient's data model, with each field's type and a New field button](/assets/blog/product/data-model.webp "Custom fields are added here, and deals have a page like this one too")

#### Thursday: carry over the commitments

Deals already have a Next step field, so the salesperson types "Inspect flat roof at Dock Street, bring ladder" there. Add a date field called "Next step date", and save a view of deals sorted by it. That view becomes the list your team works from each morning.

After that, next steps can come from the conversation. Suppose Priya emails, "The board approved it. Could you come by Wednesday to look at the roof?" Otto suggests "Visit Priya on Wednesday to look at the roof" as the next step, with her sentence beside it. The salesperson presses the check mark to save it. This is part of the AI add-on.

![A deal in Omniscient with two suggested changes, a new close date and a new next step, each with a check mark and an X](/assets/blog/product/suggested-updates.webp "Suggested changes wait beside the field until someone accepts them")

#### Thursday: connect the mailboxes

Each connected Gmail or Outlook inbox adds up to a year of past email to the right people, companies and deals. Starter connects 1 inbox for the whole team and Growth connects 3. In a company of nine, choose the three people who write to customers most. The others still see those emails on the shared records, depending on the privacy level the mailbox's owner picks.

#### Friday: point the website form at the new CRM

Make a form in Omniscient and embed it, or connect Typeform, Tally, Jotform or Webflow if you use one. New requests can take turns between your salespeople, and each owner gets an email with the person's name.

Here's what a team coming from Pipedrive gets, with the plan each part needs:

- **Pipelines (free):** as many as you need, with required fields per stage and days in stage on each deal
- **Chrome extension (free):** change a deal's stage, amount, close date or next step beside LinkedIn or Gmail
- **Email and calendar sync (Starter):** new mail every few minutes
- **Workflows (Starter):** for example, an email 3 days after a deal moves to Proposal, if nobody replied
- **Forecast and targets (Starter):** by rep or team, each month or quarter
- **Lead list (free):** set your ideal customer, such as facility managers at Denver warehouses with over 100 employees, and people who fit arrive with verified work emails. Free covers 25 in total, Starter 100 a month and Growth 1,000
- **Separate searches (AI add-on):** a second list for another buyer, such as school districts, typed to Otto as a sentence
- **Call notes (AI add-on):** from Zoom, Google Meet and Teams transcripts
- **LinkedIn automation (Growth):** 1 account included, more at $50 a month each

Nine people pay $69 a month on Growth, or $129 if three of them use Otto. Omniscient doesn't have a phone dialer, so a team that makes 60 calls a day from its CRM should look at Close, which has one built in. It's also a newer product than Pipedrive, with fewer reviews.

If Pipedrive works well for you apart from one missing feature, a higher Pipedrive plan may be less effort than a move. This comparison of [Pipedrive alternatives](/blog/pipedrive-alternatives/) covers more options.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=pipedrive-migration&start=crm
```

## One last check

After your first full week in the new CRM, ask each salesperson which commitments they made to customers and where those are written down. If the answer is the new CRM, you're ready to cancel. If some are still in Pipedrive, carry them over while you have access.

To get started, open your list of deals and close the ones you know are lost. It's a quick job, it helps your forecast whether or not you move, and it makes every later step lighter.

```faq
Q: How do you export all your data from Pipedrive?
A: As a global admin, open the account menu, then Tools and apps, then Export data. Export each type separately: organizations, people, deals, leads, activities, notes, files and products. Files are available to download for 28 days.
Q: How long does a Pipedrive migration take?
A: About a week for a team of up to fifteen with one or two pipelines. The import takes an hour or so. Tidying deals and moving open activities takes the rest.
Q: Do Pipedrive activities transfer to a new CRM?
A: It depends on the importer, and some leave them out. Export them as a file, close the overdue ones and carry over the open commitments as a next step and a date on each deal.
Q: What happens to your data when you cancel Pipedrive?
A: You have access until the end of your billing period. Pipedrive permanently deletes canceled accounts after six months. Export everything before you cancel.
Q: Can you run Pipedrive and a new CRM at the same time?
A: Yes, and a week of overlap is useful. Enter new deals in the new CRM only, and use Pipedrive to look things up.
```

```cta
Connect Pipedrive and see your deals on a new board, with the notes in place. Try Omniscient free.
```
