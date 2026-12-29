---
title: "HubSpot Migration Guide: How to Move Your CRM (2027)"
slug: hubspot-migration
target_keyword: "migrate from hubspot"
meta_description: "Migrate from HubSpot without losing forms, history or months of fees: what the export leaves out, the steps in HubSpot, a week-by-week plan and final checks."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to move your CRM out of HubSpot: what the exports leave out, which parts of your website depend on it, and a plan built around your renewal date."
---

# HubSpot Migration Guide: How to Move Your CRM (2027)

Picture this. You move your contacts out of HubSpot on a Wednesday. Smooth, quick, everyone's pleased. The following Tuesday somebody asks why there have been no website leads for six days.

The contact form was a HubSpot form. So was the one on the pricing page, the newsletter box in the footer and the pop-up somebody made in 2023.

That's what makes leaving HubSpot different from leaving most CRMs. The contacts are the easy bit. But HubSpot tends to be in your website, your newsletter and your automations as well, and those don't come along in a file.

**To migrate from HubSpot, list everything that touches it (forms, newsletters, workflows, meeting links), turn off auto-renewal, and export contacts, companies and deals with all properties and associations. Import them into the new CRM, run both for two weeks, replace the website forms, and only then let the subscription end. Notes and emails need a separate plan, because the normal export doesn't include them.**

## First, Three Questions

**When does your contract renew?** HubSpot doesn't allow cancellations in the middle of a commitment. You turn off auto-renewal, keep paying until the end of the term, and drop to the free tools on that date. So your renewal date is your deadline, and nearly everything in this guide counts back from it.

**Which part are you leaving?** Some people only want a different CRM for sales and are perfectly happy with HubSpot for the newsletter. You can do that. It means keeping two systems in step, though, so be honest about whether anyone will.

**What's plugged into it?** Look at the next section before you answer "nothing".

If you haven't picked the new CRM yet, start with our [HubSpot CRM alternatives](/blog/hubspot-crm-alternatives/) and come back.

## Make the List

Our example company makes industrial label printers. Nine people, three in sales, 6,200 contacts, 140 open deals, and four years of HubSpot. They sat down for an hour and wrote out everything with HubSpot in it:

```graphic
kind: table
# What's really in there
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

Two things about that table. First, "61, of which 14 are used" is normal. HubSpot makes it easy to add a property, and nobody ever deletes one. Moving is your chance to leave 47 of them behind.

Second, the red rows. None of them is hard. Each one takes an hour or less. But every one of them fails silently, a week after you've stopped thinking about it.

## What the Export Leaves Out

HubSpot lets you export your records on every plan. [The file](https://knowledge.hubspot.com/import-and-export/export-records) has the property values and which records belong together. It doesn't have your activities: the notes, emails and calls on the timeline.

You'd think the full backup would fix this. It doesn't. HubSpot says the [CRM backup](https://knowledge.hubspot.com/object-settings/back-up-crm-data) covers contacts, companies, deals, tickets, tasks and more, but leaves out associations and activity data. So the backup is a safety net for your fields, and the export is what you'll import from.

For the history, you have four options:

1. **Use the new CRM's HubSpot importer, if it has one.** These connect directly and can bring notes along. Ask which activities they bring. "Everything" is not an answer.
2. **Connect your mailboxes to the new CRM.** Your emails still live in Gmail or Outlook. A CRM that syncs past emails will rebuild most of the conversation history by itself, which is why this is the step I'd do first.
3. **Export single contacts.** HubSpot can export one person with all their activities. Too slow for 6,200, fine for your 20 most important customers.
4. **Ask a developer to use the API.** Worth it if you have years of call notes that exist nowhere else.

Most small teams are fine with one and two.

## Get Your Data Out of HubSpot

You need export permission in HubSpot for this.

```steps
1. Open the records: Go to CRM, then Contacts, and open the All contacts view. HubSpot may tuck CRM under More.
2. Open View settings: It's the icon in the upper right. Under Sharing, select Export.
3. Pick CSV: It has no column limit, and it's the only format that can include all associated records.
4. Click Customize: Choose all properties and associations on records. Tick the box for all email addresses, or you'll only get each contact's main one.
5. Export: HubSpot emails you a download link. It stops working after 30 days, so save the file now.
6. Repeat: Do the same for companies and for deals. Deals are exported one pipeline at a time.
```

Then grab the things people forget:

- **People who unsubscribed.** They're in the contacts export. Bring that column with you. Emailing someone who opted out because "the new system didn't know" is a bad look and, in many places, illegal.
- **Your workflows.** HubSpot can export a spreadsheet with a list of them. It tells you which ones exist, not how they work, so take screenshots of the ones you'll rebuild.
- **Your lost deals.** Import them too. "Not this year" turns into a yes more often than you'd think, and you'll want to know what you quoted.

## Clean Before You Carry

Moving day is the best day to throw things away. Open the contacts file and be a little ruthless.

The label printer people sorted theirs by last activity. Of 6,200 contacts, 2,700 had done nothing in three years and never bought anything. They kept that file in a folder called "old HubSpot" and moved 3,500. Nobody has asked for the folder since.

While you're in there: fill in missing email addresses for people you care about, since most CRMs match on email and may skip or duplicate anyone without one. And check that owners' addresses in HubSpot are the ones they'll use in the new CRM, so everyone still owns their own deals after the move.

## The Plan, Counted Back From Renewal

Say the contract renews on September 1.

![An eight-week plan before a September 1 renewal: list and clean in July, import and run both CRMs in early August, swap forms in mid August, then switch off](plan.svg)

A few notes on it.

**Turn off auto-renewal early.** In HubSpot, click your account name in the top right, then Account & Billing, then Subscriptions, and look for Cancel auto-renewal. Nothing changes until the end of the term, and you can [turn it back on](https://knowledge.hubspot.com/account/how-do-i-cancel-my-hubspot-account) if the move goes badly. If you're only stepping down to a smaller plan, HubSpot wants to hear from you at least five business days before the renewal.

**Import companies first, then contacts, then deals.** Each needs the one before it to hang on to.

**Run both for two weeks, with one rule.** New things go in the new CRM only. HubSpot is for looking things up. If people type in both, you'll have two half CRMs instead of one full one.

**Swap forms one at a time.** Change one, fill it in yourself, watch the lead arrive in the new CRM with an owner on it. Then do the next. HubSpot warns that forms lose their paid features when the account is deactivated and that its older call-to-action buttons stop working altogether, so go through your landing pages, too. Especially the ones nobody remembers.

## How to Know It Worked

Before you let go, check these. It takes an hour with two people.

- The number of companies, contacts and open deals matches your files
- The total value of open deals matches HubSpot, to the dollar
- Ten deals picked at random have the right stage, owner and close date
- Five customers you know well show their recent emails
- Someone who unsubscribed is still marked as unsubscribed
- Every form on the website creates a lead in the new CRM
- The meeting links in everyone's signature open the right page

The dollar check is the sneaky good one. If the totals differ, something's missing, and you'd never have noticed by scrolling.

## Moving From HubSpot to Omniscient

[Omniscient](/integrations/) is our CRM, and it has a HubSpot importer. You find it in Settings, under Imports. Pick HubSpot, connect, and it brings companies, people, deals with their stages and owners, and notes on the records they belong to. Duplicates merge on the way in.

![The Imports page in Omniscient with HubSpot selected, a Connect HubSpot button and finished imports below](/assets/blog/product/import-hubspot.webp "Connect HubSpot, and the finished import shows what came over")

What it doesn't bring: custom properties, workflows, sequences, and contacts that have no email address. So the 14 properties you use get recreated as fields, and your workflows get rebuilt, which is a decent moment to ask whether you still want all four. Connect your inbox before the import, and up to a year of past email lands on the right people.

And here's when you shouldn't move to us: if your marketing team lives in HubSpot. We don't send newsletters or bulk marketing email, and a team that needs that every week should stay, or keep HubSpot for marketing and move only sales.

If your team uses HubSpot's extension today, ours takes over that job. It shows a person's record beside LinkedIn and Gmail, and saves new people with their work email.

![A person's full record in the Omniscient side panel, next to their LinkedIn profile](/assets/blog/product/extension-record.webp "A person's full record in the side panel")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=hubspot-migration&start=crm
```

## Don't Delete the Account Yet

When the term ends, you fall back to HubSpot's free tools and the account stays. Leave it there for a few months. It costs nothing, and someone will want to look up one thing from 2024.

Then, once nobody has opened it for a quarter, delete it. And check the footer newsletter box one last time. It's always the footer.

```faq
Q: How long does it take to migrate from HubSpot?
A: The data move itself is often a day. With cleaning, two weeks of running both systems and replacing forms, plan six to eight weeks for a small team. Larger setups with many workflows take longer.
Q: Can I export everything from HubSpot?
A: You can export records with their properties and associations on any plan. Notes, emails and calls aren't part of that file. They need an importer that supports them, single-contact exports or HubSpot's API.
Q: Can I cancel HubSpot in the middle of my contract?
A: No. You can turn off auto-renewal at any time, and the subscription ends when the commitment term does. You're charged until then.
Q: Will I lose my data when I cancel HubSpot?
A: Your account moves down to HubSpot's free tools after the cancellation date. Export everything and check the files before that day anyway, so you never have to depend on it.
Q: Can I keep HubSpot for marketing and use another CRM for sales?
A: Yes, and it can be the right choice if the newsletter works well. Decide which system owns the contact details, and sync new leads into the sales CRM automatically.
```

```cta
Connect HubSpot and see your deals in a new home before you decide. Try Omniscient free.
```
