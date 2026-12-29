---
title: "Pipedrive Migration Guide: How to Move Your CRM (2027)"
slug: pipedrive-migration
target_keyword: "migrate from pipedrive"
meta_description: "Migrate from Pipedrive without losing your follow-ups: what each export contains, how to carry over open activities, and a plan that takes about a week."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to leave Pipedrive in about a week: the exports to take, the open activities that need rescuing, products and custom fields, and when to cancel."
---

# Pipedrive Migration Guide: How to Move Your CRM (2027)

On the Monday after the move, everything looked great. All the deals were on the new board, in the right columns, with the right amounts.

On Thursday a property manager called. Someone had promised to come and look at her roof on Wednesday.

The deal had moved. The promise hadn't. It was an activity in Pipedrive, and nobody had thought about activities.

This is the thing to know about leaving Pipedrive. The deals are the easy part. Pipedrive is built around the next activity: every deal is supposed to have a call, a visit or an email waiting. For a team that works that way, the activity list is what gets people out of bed. And it's the part that tends not to come along.

**To migrate from Pipedrive, clean up open deals and activities first, then export each item type from Tools and apps, Export data. Import organizations, people, deals and notes into the new CRM, by its importer or by CSV. Then move open activities by hand as a next step and a date on each deal, reconnect everyone's email, and cancel only after a week of working in the new system.**

## First, Close What's Dead

Take a commercial roofing company: nine people, six years on Pipedrive, 143 open deals. The owner goes through them with the two salespeople, coffee on the table, one question per deal: when did we last hear from them?

After an hour, 57 have been marked lost. Nobody is surprised by any of them. One was for a building that has since been demolished.

That leaves 86 deals that are real. Moving 86 is a lot nicer than moving 143, and your forecast just became honest.

In Pipedrive, the Rotting feature helps here. If it's on, deals nobody has touched for too long turn red. Start with those.

## The Activities

Now the bit that went wrong for the property manager. Open the activities list and filter for everything not done. The roofers had 214.

![Of 214 open activities, 120 were long overdue, 36 were internal, and 58 were real promises to customers](activities.svg)

- **120 were more than a month overdue.** Old reminders to "follow up". If it mattered, somebody would have done it by now. Mark them done.
- **36 were internal.** "Order brochures". Those go to whatever you use for your own to-dos.
- **58 were promises to a customer.** These are what you're moving.

How do you move 58 promises? By hand, and it's fine. Create two fields on deals in the new CRM, "Next step" and "Next step date". Then each salesperson goes through their own list and fills them in:

| Pipedrive activity | Next step | Date |
|---|---|---|
| Visit, "roof!!" | Inspect flat roof at Dock Street, bring ladder | Wed Mar 10 |
| Call | Ask Priya if the board approved the quote | Thu Mar 11 |
| Email, no title | Send photos of the Bell Lane repair | Fri Mar 12 |

At two minutes each, that's about an hour per person for two people. While they're at it, they rewrite "roof!!" into something a colleague would understand. I'd call that the most useful hour of the whole project.

Put anything with a clock time in your calendar as well. A visit on Wednesday at nine belongs there anyway.

## Take the Exports

Do this even if your new CRM has a Pipedrive importer. It's your backup, and it holds the things importers leave behind.

You need a global admin. Open the account menu at the top right, go to **Tools and apps**, then **Export data**. Choose a type, choose Excel or CSV, click **Export**, and repeat. According to [Pipedrive's guide](https://support.pipedrive.com/en/article/exporting-data-from-pipedrive), this is what you'll find:

```graphic
kind: table
# Your Pipedrive export list
Export | What's inside | Watch out for
Organizations | All organization fields | Do these first
People | All people, with their organization | Emails and phones
Deals | Fields, organization, contact | Include archived ones
Leads | Lead fields, linked contacts | A separate list from deals
Activities | By date done, due or added | [~ Separate file]
Notes | Plain text or HTML | [~ Separate file]
Files | By the date they were added | [~ Not files in Google Drive]
Products | The catalog, or products on deals | Take both
```

Three things people miss:

- **Archived deals.** There's a filter for not archived, archived or all. Choose all.
- **Your fields.** Go to Personal preferences, then Data fields, and export the field setup and the options in your dropdowns. When you rebuild the fields elsewhere, that's your shopping list.
- **The clock.** Exports stay available for 28 days. Download them today, to two places.

There's no "Emails" in that list. If your team used Pipedrive's email sync, the originals are still in Gmail or Outlook. Connect those mailboxes to the new CRM and let it read the history from there. That's cleaner than any export.

## Products and Custom Fields

Pipedrive lets you attach products to deals, with prices and quantities. Do you need that in the new place?

The roofers had 40 products, such as "membrane, per square foot". They'd been adding them to deals since 2022 to get the total right. But the quote itself was made in their estimating software. The CRM needed one number, the total, and the deal already has it. So they kept the products file and moved nothing.

If your quotes really are built from products in Pipedrive, check this before you choose a new CRM. It might be a reason to stay.

Custom fields are quick to judge at this size. The roofers had 14. Roof type, square footage and "how did they find us" were in use. The other 11 weren't. Create the three, and fill them from the deals file. If your new CRM can update deals from a CSV, match on the deal name. If it can't, then for 86 deals and three fields, somebody types for an afternoon.

## The Week

Pipedrive accounts tend to be tidy enough that you don't need a big project. Here is a plan that suits a team of up to about fifteen:

![A one-week plan: tidy, export, import, promises, live, and cancel later](week.svg)

```steps
1. Monday, tidy: Close dead deals, clear old activities. Agree on which fields you'll keep.
2. Tuesday, export and import: Take all the exports. Build your stages in the new CRM, then bring in organizations, people, deals and notes, in that order.
3. Wednesday, check: Compare the number of open deals and the total per stage. Open ten deals you know well, and read the notes.
4. Thursday, promises: Everyone fills in the next step and date for their own deals. Connect mailboxes and calendars.
5. Friday, go live: From today, new things go in the new CRM only. Move the website form, too.
6. The week after: Look into Pipedrive every morning for anything you missed. Then cancel.
```

The website form on Friday is easy to forget. If leads go straight from your site into Pipedrive, they'll keep going there, quietly, to a CRM nobody opens.

## When to Cancel

Go to the Billing tab and choose **Cancel my subscription** at the bottom. You'll be asked why, offered a chat, and given a short questionnaire. Then it's done.

You keep access until the end of the billing period you've paid for, and after that you're out. Pipedrive [deletes canceled accounts](https://support.pipedrive.com/en/article/how-can-i-cancel-my-paid-pipedrive-account) for good after six months. So canceling early is safe if you've paid until June. If you pay monthly, wait until you've had one quiet week.

And don't mix it up with the "start-over" link in the help pages. That one empties your account right there. It's for people who want to begin again, and you don't.

## Moving From Pipedrive to Omniscient

[Omniscient](/integrations/), our CRM, connects to Pipedrive directly. In Settings, then Imports, pick Pipedrive and press Connect. Organizations become companies, people are matched by email so they don't double up, pipelines keep the win probability of each stage, and won and lost deals keep their status. Notes stay with their record.

![The Imports page in Omniscient with Pipedrive selected and a Connect Pipedrive button](/assets/blog/product/import-pipedrive.webp "Pick Pipedrive and connect it")

Activities, products and custom fields stay in Pipedrive, so do the export and the hour of promises as described above. Connect your mailbox afterwards, and up to a year of email joins the right people.

What's different then is where next steps come from. Otto reads new emails and call notes, and suggests the step it found, with the sentence it came from: "Could you come by Wednesday to look at the roof?"

Who shouldn't switch? If your team makes 60 calls a day from inside the CRM, you need a built-in dialer, and we don't have one. Close does. And if Pipedrive works for you and you're only annoyed by one missing feature, a bigger plan is less trouble than a move. We compared more options in [Pipedrive alternatives](/blog/pipedrive-alternatives/).

Reps can also update deals from LinkedIn. The Chrome extension shows them next to a person's profile, and the stage or amount can be changed there.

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=pipedrive-migration&start=crm
```

## One Last Check

On the first Friday, ask each salesperson the same question: "What did you promise somebody this week, and where is it written down?"

If they open the new CRM to answer, you've moved. If they open Pipedrive, you've got a few more promises to carry over.

The property manager got her inspection, by the way. On Friday, with an apology and a discount on the gutters.

```faq
Q: How do I export all my data from Pipedrive?
A: As a global admin, open the account menu, then Tools and apps, then Export data. Export each type separately: organizations, people, deals, leads, activities, notes, files and products. Files are available to download for 28 days.
Q: How long does a Pipedrive migration take?
A: About a week for a team of up to fifteen with one or two pipelines. The import takes an hour or so. Tidying deals and moving open activities takes the rest.
Q: Do Pipedrive activities transfer to a new CRM?
A: It depends on the importer, and many leave them out. Export them as a file, delete the overdue ones and carry over the open promises as a next step and a date on each deal.
Q: What happens to my data when I cancel Pipedrive?
A: You have access until the end of your billing period. Pipedrive permanently deletes canceled accounts after six months. Export everything before you cancel.
Q: Can I run Pipedrive and a new CRM at the same time?
A: Yes, and a week of overlap is useful. Enter new deals in the new CRM only, and use Pipedrive to look things up.
```

```cta
Connect Pipedrive and see your deals on a new board, with the notes in place. Try Omniscient free.
```
