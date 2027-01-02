---
title: "CRM Data Cleaning: The Complete Guide (2027)"
slug: crm-data-cleaning
target_keyword: "crm data cleaning"
meta_description: "A CRM data cleaning plan that fits in one day: start with open deals, archive old contacts, fix the fields you use, fill the gaps and spend 15 minutes a week."
type: how-to
topic: crm
updated: 2026-12-30
summary: "A one-day plan for cleaning a messy CRM, in the order that pays off first, with the formulas and the weekly habit that keep it that way."
---

# CRM Data Cleaning: The Complete Guide (2027)

If your team has stopped trusting the numbers in your CRM, you can fix most of the problem in about a day. The key is to work in the right order, so you don't spend hours correcting records you'll never use.

This guide gives you that order, along with spreadsheet formulas you can copy and a 15-minute weekly check. It starts with open deals. There are far fewer of them than contacts, and they have the biggest effect on your forecast.

**To clean your CRM data, export a backup, then work in this order: close or update old deals, archive contacts nobody will write to, merge duplicates, fix the few fields you use, and fill in what's missing. Finish with two or three rules that keep the data clean. For a small team, it's about a day's work.**

## What counts as dirty CRM data?

Look for these six problems first, since some cost you more than others:

| Problem | What it looks like | What it costs you |
|---|---|---|
| Dead deals | Still open, with a close date last spring | A forecast your team can't rely on |
| No active owner | Assigned to someone who left | Customers who don't hear from you |
| Duplicates | Three records for one person | Two reps contacting the same buyer |
| Dead addresses | Emails that bounce | Valid emails can start landing in spam too |
| Mixed or empty fields | "UK", "U.K." and "England" | Lists and reports that miss people |
| Unused fields | "Fax" or "Lead temperature 2" | Extra work and confusion for new colleagues |

Some errors are safe to ignore, such as a missing middle name, an extra space in a phone number or a company size that's off by thirty people. If a mistake wouldn't change what anyone on your team does, your time is better spent elsewhere.

## The example in this guide

Say you run an elevator service company with fourteen technicians and three people who sell maintenance contracts. Your CRM has been in use for six years without a cleanup. It holds 3,140 contacts and 212 open deals worth $2.1 million.

The steps below follow that company through one day of cleaning.

## Before you start: make a backup

Export your contacts, companies and deals to files, and put the date in each file name. It takes about five minutes, and it protects you if a merge or an import goes wrong.

Then tell the team which day you're planning to do it. Ask whether anyone keeps important notes in unusual fields, so you can save them first.

## 1. Close or update old deals (one hour)

List the open deals whose close date has passed. At the elevator company, that's 88 of the 212.

Go through each rep's deals together, spending about 30 seconds on each one. Every deal gets one of three answers:

- **It's over.** Mark it as lost and choose a reason. "No reply" is a valid reason.
- **It's still active.** Set a new close date and a next step with a day on it. If nobody can name a next step, it probably belongs in the first group.
- **It's too early to be a deal.** Take it out of the pipeline and set a reminder to get in touch later.

Marking deals as lost can be uncomfortable, especially when someone has put months into them. It may help to explain that the aim is an accurate forecast, and that a lost deal can be reopened if the buyer comes back.

In this example, 71 deals are marked as lost, with a combined value of $830,000.

```graphic
kind: table
# Open deals before and after one hour
What | Before | After
Open deals | 212 | 141
Past their close date | 88 | 0
Pipeline value | $2.1 million | $1.27 million
Safe to plan with? | [- No] | [+ Yes]
```

The pipeline is 40% smaller, but it now shows deals that can still close. That makes it a far better basis for hiring and revenue plans. Before you move on, assign a current owner to any deals that belonged to people who left.

## 2. Archive contacts you no longer need

Do this before you correct any contact details, because it cuts the number of records left to fix.

Filter for contacts who had no activity in three years and were never customers. Look through the first page for anyone important, then archive the group. Do the same for contacts whose email has bounced and who have no phone number.

Archiving is safer than deleting. In many CRMs, deleting a contact also removes the notes and emails attached to it. If your CRM has no archive, create a status called "Inactive" and hide it from your views.

![3,140 contacts become 1,855 after archiving 640 with no activity for three years and 290 with dead email addresses, and merging 355 duplicates](contacts.svg)

Keep a record of everyone who asked not to be contacted. If you remove them completely, a later import could add them back as new leads, and someone might email them by mistake.

## 3. Merge duplicates

Start with companies and move on to people. When two company records become one, their contacts appear side by side, which makes the duplicates easier to find.

For each pair, keep the record with the longest history and the right email address. Match by email whenever you can, because two different people may share a name.

Take extra care with pairs that match only by name, since a merge can't be undone in HubSpot, Pipedrive or Attio. All three have their own merge screens, and they'll suggest some of the pairs for you.

## 4. Fix the fields you use

You can save hours here by asking which fields your team filters by, reports on or uses in emails.

The elevator company has 38 fields but relies on five: owner, building type, city, contract end date and phone number. The other 33 don't need any work today. For the five that matter, there are three jobs.

### Replace free text with a dropdown

When "building type" is a text field, you may find "Hotel", "hotel", "Hotels" and "htl" in it. Change it to a dropdown with six options and map the old values to them. This is one of the most useful fixes you can make, because it also prevents the same problem from returning.

### Correct the remaining values in a spreadsheet

Export the records and clean them. Then import the file again with the record ID, so your CRM updates the same people instead of creating new ones. These formulas work in Google Sheets:

```
Remove spaces and capitals from emails   =LOWER(TRIM(A2))
Fix names typed in capitals              =PROPER(TRIM(A2))
Keep only digits and + in phones         =REGEXREPLACE(TO_TEXT(A2),"[^0-9+]","")
Flag emails that appear twice            =COUNTIF(A:A,A2)>1
Get the website from an email            =REGEXEXTRACT(A2,"@(.+)$")
```

Check the results of PROPER by eye, because it gets names such as McDonald and de Vries wrong.

### Hide unused fields

Empty boxes make a CRM slower to use and harder to learn. If a field is blank on nine out of ten records, ask the team whether anyone needs it. When nobody does after a week, hide it.

If you use HubSpot, its [data quality page](https://knowledge.hubspot.com/data-management/use-data-quality-tools) lists duplicates, formatting problems and fields that are empty or unused. It can also email you a weekly summary.

## 5. Fill in missing details

This step comes last because you now have 1,855 contacts to consider instead of 3,140.

Begin with people linked to open deals and current customers. For everyone else, decide whether you'll contact them in the next three months. If you won't, a missing job title can wait until you do.

There are a few ways to find the missing details:

- **Look them up by hand.** This works well for a short list of important contacts.
- **Use an enrichment tool.** It can add company size, industry and work email to many records at once.
- **Ask the person.** "Are you still the right person for the elevators at Baxter House?" is an easy question to answer, and it can restart a useful conversation.
- **Search your own email with AI.** A contract end date may be in a message from two years ago. A tool that reads your synced inbox can find it and show you the sentence, so you can confirm it.

## How to keep your CRM clean in 15 minutes a week

Data drifts out of date as people change jobs and deals move on. Three rules prevent most of the problems:

1. **Every open deal has a next step and a future date.** Review this on Mondays so the forecast stays current.
2. **Every contact has an email address.** Your CRM uses it to spot duplicates.
3. **One person approves new fields.** Anyone can request one, but a single owner keeps the list short.

On Fridays, check these four numbers:

| What to check | Target |
|---|---|
| Open deals past their close date | 0 |
| Deals and customers without an active owner | 0 |
| Emails that bounced this week | Fixed or archived |
| Contacts added without a company | Fewer than 10 |

If a number keeps rising, ask your team what makes the data hard to enter. A required field that reps can't answer yet, for example, leads to blanks and guesses. Removing that obstacle works better than a reminder.

## How to reduce manual data entry

Much of the mess comes from people typing in updates at the end of a busy day. If your CRM can capture emails, meetings and contact details for you, there's less to correct later.

[Omniscient](/product/clean-data/) is an agentic CRM for B2B teams. It saves emails and meetings on the right person and company, and it has its own tools for each step of this cleanup. Here's how the elevator company could use them.

**Old deals.** Open Opportunities, press the filter button and choose Close date before today. Save that as a view called Past close date, so it's one click next week. You can then tick several rows and edit them together, which helps when 71 deals need to be marked as lost.

![The filter menu in Omniscient open over a list of companies, with fields such as Relationship, Health, Open pipeline, Last touch and Next meeting](/assets/blog/product/filter-menu.webp "You can filter by any field, including your own")

**Duplicates.** New people and companies from your inbox are matched by email address and website, so the same customer isn't added twice. When you find an old pair, open the record you want to keep, choose "Merge a duplicate" and search for the other one. Its emails, notes and deals move across, and the values on the record you kept stay as they are.

![A Merge into Lumen Health window in Omniscient with a search box for the duplicate and a line saying its history moves here](/assets/blog/product/merge-duplicate.webp "The duplicate joins the record you have open")

**Fields.** Building type can be a select field with your six options, which stops "htl" and "Hotels" from coming back. Each field that Otto, the built-in AI agent, can fill has three settings: Off, Suggest, or Fill when empty. With Suggest on for Contract end date, an old email saying "our contract runs to June 30" becomes a suggestion with a check mark and an X.

**New contacts.** When you save someone from LinkedIn with the Chrome extension, it looks up their current title, company, website and work email. Anything you typed yourself stays.

![A saved person in the Omniscient side panel with their email, company, job title and location filled in and a fit score of 92](/assets/blog/product/extension-filled-in.webp "A person saved from LinkedIn, with the details filled in")

Here are the features that matter most for clean records, with the plan each one needs:

- **Email grades (Starter):** A, B, D or F for each address, so you can see which ones may bounce
- **Bulk edit and saved views (free):** change many records at once, and keep your weekly checks one click away
- **Field history (free):** the earlier value, who changed it and when
- **Trash (free):** deleted records can be restored for 30 days
- **CSV import (free):** up to 5,000 rows a file, with an Undo import button, so 3,140 contacts fit in one file
- **Clean up data skill (AI add-on):** Otto works through a cleanup you describe and shows each change on a card to confirm

Paid plans start at $19 a month for the whole team, and the AI add-on is $20 a month for each person who uses it.

It's a good fit for B2B teams that want one system for finding leads and managing deals. It's a newer product with a shorter track record, and it has no phone dialer. If you like your current CRM and only need cleaner records, its own data tools or a separate enrichment tool will take less effort than switching. You'll also still need someone to decide which old deals to close.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=crm-data-cleaning&start=crm
```

## Should you clean your CRM or start over?

If you're moving to a new CRM, clean the old one first and bring over only the records you want to keep. In this example, that leaves 1,285 inactive and duplicate contacts behind, and your team starts with a list they can trust.

If you're staying with the same CRM, clean it instead of wiping it. Starting from zero would remove years of emails, notes and deal history that you can't easily rebuild.

## Conclusion

A CRM cleanup is easier to finish when you start with open deals, remove what you don't need and correct only the fields you use. The weekly check then keeps the work small.

If you can't spare a full day, set aside one hour this week for your overdue deals. You'll have a more accurate forecast by the end of it. To cut down on typing after that, compare the [CRMs with automatic data entry](/blog/crm-with-automatic-data-entry/). We hope your next pipeline meeting is a shorter one.

```faq
Q: How often should you clean a CRM?
A: For a small team, plan a full cleanup once or twice a year, with 15 minutes of checks each week. Add a short review after every large import, since imports often bring in duplicates and blanks.
Q: What should you clean first?
A: Open deals with a close date in the past. There are fewer of them than contacts, they affect your forecast, and you'll see the difference the same day.
Q: Should you delete old contacts?
A: Archive them if you can, because deleting can remove the notes and emails too. Keep a record of anyone who asked not to be contacted. If someone asks you to erase their personal data, treat it as a legal request and handle it separately.
Q: Can AI clean a CRM?
A: It can do parts of the work, such as spotting likely duplicates, tidying formats and finding missing details in old emails. A person should decide which deals are over, and whether to merge records that match only by name.
Q: Who should be responsible for CRM data?
A: Name one person to look after the setup and the fields, and ask each rep to keep their own deals up to date. Clear ownership makes it much more likely that problems get fixed.
```

```cta
Spend less time typing updates and cleaning up after them. Try Omniscient free.
```
