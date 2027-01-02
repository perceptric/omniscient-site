---
title: "HubSpot Migration Guide: How to Move Your CRM (2027)"
slug: hubspot-migration
target_keyword: "migrate from hubspot"
meta_description: "Migrate from HubSpot without losing forms, history or months of fees: what the export leaves out, the steps in HubSpot, a week-by-week plan and final checks."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to move your CRM out of HubSpot: what the exports leave out, which parts of your website depend on it, and a plan built around your renewal date."
---

# HubSpot Migration Guide: How to Move Your CRM (2027)

Moving contacts and deals out of HubSpot is fairly straightforward. The harder part is everything else that depends on it, such as website forms, newsletters, meeting links and automations. If one of those gets missed, you could lose new leads for days before anyone notices.

This guide will help you plan the whole move. You'll see what HubSpot's exports leave out, how to get your data, how to schedule the work around your renewal date, and what to check before you let the subscription end.

**To migrate from HubSpot, list everything that touches it (forms, newsletters, workflows, meeting links), turn off auto-renewal, and export contacts, companies and deals with all properties and associations. Import them into the new CRM, run both for two weeks, replace the website forms, and only then let the subscription end. Notes and emails need a separate plan, because the normal export doesn't include them.**

## Three questions to answer first

**When does your contract renew?** HubSpot doesn't allow cancellations in the middle of a commitment. You turn off auto-renewal, keep paying until the end of the term, and move to the free tools on that date. That makes your renewal date the deadline for the whole project.

**Which part of HubSpot are you leaving?** Some teams only want a different CRM for sales and are happy with HubSpot for the newsletter. That can work well, as long as someone is responsible for keeping the two systems in step.

**What's connected to it?** The answer can be longer than you expect, so the next section shows you how to list it.

If you haven't chosen a new CRM yet, compare the [HubSpot CRM alternatives](/blog/hubspot-crm-alternatives/) first and then come back to this plan.

## Make a list of everything in HubSpot

Say you make industrial label printers. You have nine people, three of them in sales, and four years of data in HubSpot. An hour with the team gives you a list like this:

```graphic
kind: table
# What's in the account, and what to do with it
What | How many | What happens to it
Contacts, companies, deals | 6,200, 1,900 and 140 open | [+ Export and import]
Notes and logged emails | 4 years of them | [~ Separate plan]
Custom properties | 61, of which 14 are used | [~ Recreate the 14]
Website forms | 6 | [- Rebuild and swap]
Workflows | 11, of which 4 matter | [- Rebuild the 4]
Email templates | 23 | [~ Copy the good ones]
Meeting links in signatures | 3 | [- Replace]
Newsletter | 1, monthly | [- Needs a new home]
```

Two things in this table are worth a closer look.

**Unused properties are common.** Properties are easy to add and rarely removed, so a long list builds up over the years. A move is a good time to leave the 47 you don't use behind.

**The red rows need the most attention.** Each item is a small job, but a problem with one of them can go unnoticed. A form that stops working doesn't send a warning, for example. You just stop hearing from new leads.

## What the HubSpot export leaves out

HubSpot lets you export your records on every plan. [The file](https://knowledge.hubspot.com/import-and-export/export-records) has the property values and shows which records belong together. It doesn't include activities, which are the notes, emails and calls on the timeline.

The full backup doesn't fill that gap. HubSpot says the [CRM backup](https://knowledge.hubspot.com/object-settings/back-up-crm-data) covers contacts, companies, deals, tickets, tasks and more, but leaves out associations and activity data. Keep a backup as a safety copy of your fields, and use the export for the import itself.

You have four options for bringing over the history:

1. **Use the new CRM's HubSpot importer, if it has one.** An importer connects directly and may bring notes along. Ask the vendor for a list of the activity types it covers, because this varies.
2. **Connect your mailboxes to the new CRM.** Your emails are still in Gmail or Outlook. A CRM that syncs past emails can rebuild much of the conversation history for you, so it's a good step to do early.
3. **Export single contacts.** HubSpot can export one person with all their activities. It's too slow for 6,200 people, but manageable for your 20 most important customers.
4. **Ask a developer to use the API.** This is worth the cost if you have years of call notes that exist nowhere else.

If you're a small team, start with the first two options, since they take the least work.

## How to export your data from HubSpot

You'll need export permission in HubSpot for these steps.

```steps
1. Open the records: Go to CRM, then Contacts, and open the All contacts view. CRM may be listed under More.
2. Open View settings: It's the icon in the upper right. Under Sharing, select Export.
3. Pick CSV: It has no column limit, and it's the only format that can include all associated records.
4. Click Customize: Choose all properties and associations on records. Tick the box for all email addresses, or you'll only get each contact's main one.
5. Export: HubSpot emails you a download link. It stops working after 30 days, so save the file right away.
6. Repeat: Do the same for companies and for deals. Deals are exported one pipeline at a time.
```

Three other things are easy to overlook:

- **People who unsubscribed.** They're included in the contacts export, so make sure that column comes with you. Emailing someone who has opted out damages trust, and it's illegal in many places.
- **Your workflows.** HubSpot can export a spreadsheet that lists them. The list tells you which ones exist but doesn't explain how they work, so take screenshots of the ones you plan to rebuild.
- **Your lost deals.** Import these as well. A buyer who said "not this year" may come back, and you'll want to know what you quoted.

## Clean your data before you import it

It's much easier to clean a spreadsheet than a new CRM that people already use. Start by sorting contacts by last activity.

In the label printer example, 2,700 of the 6,200 contacts have had no activity in three years and never bought anything. You could save those in a separate file and import the other 3,500. If you ever need one of the older contacts, the file is still there.

Two more checks will save time later:

- **Fill in missing email addresses** for the people who matter to you. Many CRMs match records by email, and they may skip or duplicate a contact without one.
- **Check the owners' email addresses.** They should be the same in HubSpot and in the new CRM, so each deal still belongs to the right person after the move.

## An eight-week plan, counted back from your renewal

Say the contract renews on September 1.

![An eight-week plan before a September 1 renewal: list and clean in July, import and run both CRMs in early August, swap forms in mid August, then switch off](plan.svg)

**Turn off auto-renewal early.** In HubSpot, click your account name in the top right, then Account & Billing, then Subscriptions, and look for Cancel auto-renewal. Nothing changes until the end of the term, and you can [turn it back on](https://knowledge.hubspot.com/account/how-do-i-cancel-my-hubspot-account) if you need more time. If you're only moving to a smaller plan, HubSpot asks for at least five business days' notice before the renewal.

**Import companies first, then contacts, then deals.** Contacts link to companies, and deals link to both, so this order lets each record find the ones it belongs to.

**Run both systems for two weeks, with one clear rule.** New information goes into the new CRM only, and HubSpot is for looking things up. If people enter data in both places, neither system will be complete.

**Replace your forms one at a time.** Change one form, fill it in yourself, and confirm that the lead arrives in the new CRM with an owner. Then move on to the next. HubSpot warns that forms lose their paid features when the account is deactivated, and that its older call-to-action buttons stop working. Go through your older landing pages too, because those are the easiest to miss.

## How to check that the move worked

Set aside an hour with a colleague and go through this list before the subscription ends:

- The number of companies, contacts and open deals matches your files
- The total value of open deals matches HubSpot, to the dollar
- Ten deals picked at random have the right stage, owner and close date
- Five customers you know well show their recent emails
- Someone who unsubscribed is still marked as unsubscribed
- Every form on the website creates a lead in the new CRM
- The meeting links in everyone's signature open the right page

Comparing the total deal value is especially useful. A difference tells you right away that a deal is missing or an amount has changed, which is hard to see by scrolling through a list.

## Moving from HubSpot to Omniscient

[Omniscient](/integrations/) is an agentic CRM for B2B sales teams. It keeps companies, people and deals, finds new leads, sends outreach from your own mailbox, and has an AI agent called Otto that writes call notes and suggests deal updates. It also has a built-in HubSpot importer, so you don't need the CSV files for the main records.

Here's the move for the label printer company, step by step.

### 1. Connect your inbox first

Connect the mailbox that talks to customers most and set it to read 1 year back. Old emails then appear on the right people, which covers part of the history that HubSpot's export leaves out. Starter connects 1 inbox for the team and Growth connects 3, so Growth fits a company with three people in sales.

### 2. Run the HubSpot import

Open **Settings**, then **Imports**, choose HubSpot and press **Connect HubSpot**. The import brings companies, people, leads, pipelines with their stages, deals with their owners, and notes. It only reads from HubSpot, fills blank fields and merges duplicates.

![The Imports page in Omniscient with HubSpot selected, a Connect HubSpot button and two finished imports below](/assets/blog/product/import-hubspot.webp "A finished import lists its accounts, opportunities and notes, so you can compare the totals with HubSpot")

When it's done, compare the three totals with your own list. In this example you'd look for 1,900 companies and 140 open deals.

**What the importer doesn't bring:** custom properties, workflows, sequences, and contacts that have no email address. Those are the next two steps.

### 3. Recreate the properties you use

Open **Settings**, **Data model**, pick Companies, People or Opportunities, and press **New field**. Give each of the 14 properties you kept a name and a type, such as a Select field for Printer model or a Date field for Service due. Then import a CSV with an email or website column and those 14 columns. People and companies who are already there only get their blank fields filled, so the values land where they belong. A file holds up to 5,000 rows, which is enough for the 3,500 contacts you kept.

![The Companies object in Omniscient's data model with its fields, their types and a New field button](/assets/blog/product/data-model.webp "Each HubSpot property you still use becomes a field with a type")

### 4. Rebuild the workflows and forms

Each of the 4 HubSpot workflows you kept becomes a workflow in Omniscient. Say one of them reminds a rep about quotes. You'd start it when a deal moves to Proposal, wait 3 days, check for a reply, and send a follow-up in the same thread if there isn't one.

![A workflow in Omniscient that starts at the Proposal stage, waits 3 days and branches on whether the person replied](/assets/blog/product/workflow.webp "The quote reminder, rebuilt with a trigger, a wait and a branch")

For the 6 website forms, build each one under lead capture. You pick the fields, the button and the thank-you message, then embed it on the page or link to its own address. New leads go to your reps in turn, and the owner gets an email with the person's name and the form they filled in. Typeform, Tally, Jotform and Webflow forms can also send leads in directly.

### 5. Give the team their side panel back

If your team uses HubSpot's browser extension today, Omniscient has a similar one. It opens beside LinkedIn, Gmail and company websites, and shows the person's details, past emails, notes and open deals. A rep can change a deal's stage or next step from there, and save someone new with their work email.

![A person's full record in the Omniscient side panel, next to their LinkedIn profile](/assets/blog/product/extension-record.webp "Details, activity and notes beside the page a rep already has open")

### What you get and what it costs

- **CRM, imports and extension (free):** including custom fields, several pipelines and saved views
- **Email sync, outreach and workflows (Starter):** $19 a month for the whole team, with 1 inbox
- **Three inboxes, LinkedIn steps and website visitors (Growth):** $69 a month for the whole team
- **New leads (free):** one list that follows your ideal customer, with verified work emails for 25 people in total, 100 a month on Starter or 1,000 a month on Growth
- **Forecast and targets (Starter):** by rep or by team, for each month or quarter
- **Call notes, Ask Otto and deal updates (AI add-on):** $20 a month for each person who uses them

For three salespeople on Growth, all using the AI agent, that's $129 a month. The other six people in the company can log in without a fee.

**Who it suits:** sales teams that want lead finding, outreach and deals in one CRM, and don't rely on HubSpot's marketing tools. It's newer than HubSpot and has fewer reviews, so run one real pipeline in it for a few weeks before your renewal date.

**Who should stay with HubSpot:** teams whose marketing runs on it. Omniscient doesn't send newsletters or bulk marketing email, and it has no help desk. If you need those every week, stay with HubSpot, or keep it for marketing and move only your sales team. If you only need a simple CRM and like how HubSpot works, its own Starter plan is from $20 a seat and saves you the move.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=hubspot-migration&start=crm
```

## Keep the old account for a few months

When the term ends, your account moves down to HubSpot's free tools and stays open. It costs nothing to keep, and it's helpful when somebody needs to look up an older detail.

Once a quarter has passed without anyone opening it, you can delete it. Before you do, check your website one last time for leftover forms, including the newsletter box in the footer.

## Conclusion

A HubSpot migration goes well when you start from your renewal date and give the forms, workflows and history as much attention as the contacts. The export covers your records, a mailbox sync brings back much of the history, and two weeks with both systems gives you time to catch anything that's missing.

Your first step can be a small one: look up your renewal date today, then book an hour with the team to list everything that touches HubSpot. With that list in hand, the rest of the plan is much easier to manage. Your team will be glad of the early start.

```faq
Q: How long does it take to migrate from HubSpot?
A: The data move itself is often a day. With cleaning, two weeks of running both systems and replacing forms, plan six to eight weeks for a small team. Larger setups with many workflows take longer.
Q: Can you export everything from HubSpot?
A: You can export records with their properties and associations on any plan. Notes, emails and calls aren't part of that file. They need an importer that supports them, single-contact exports or HubSpot's API.
Q: Can you cancel HubSpot in the middle of a contract?
A: No. You can turn off auto-renewal at any time, and the subscription ends when the commitment term does. You're charged until then.
Q: Will you lose your data when you cancel HubSpot?
A: Your account moves down to HubSpot's free tools after the cancellation date. Export everything and check the files before that day anyway, so you never have to depend on it.
Q: Can you keep HubSpot for marketing and use another CRM for sales?
A: Yes, and it can be the right choice if the newsletter works well. Decide which system owns the contact details, and sync new leads into the sales CRM automatically.
```

```cta
Connect HubSpot to Omniscient and see your companies, deals and notes there before you decide.
```
