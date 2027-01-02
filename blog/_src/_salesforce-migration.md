---
title: "Salesforce Migration Guide: How to Move Your CRM (2027)"
slug: salesforce-migration
target_keyword: "migrate from salesforce"
meta_description: "Migrate from Salesforce in a clear order: the 30-day notice in the contract, which custom fields to keep, what to do with leads, and a twelve-week plan."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to leave Salesforce after years of customizing it: the contract deadline, the field audit, leads and contacts, and a twelve-week plan with a way back."
---

# Salesforce Migration Guide: How to Move Your CRM (2027)

Salesforce gives you several ways to export your data, so getting it out is rarely the hardest part of a move. Most of the effort goes into deciding what's worth taking. After years of use, an account can hold custom fields nobody remembers creating, thousands of old leads and automations that no longer match how the team works.

This guide helps you make those decisions in a sensible order. It starts with the notice date in your contract, then covers custom fields, leads, the two ways to move data and a twelve-week plan you can shorten for a smaller team.

**To migrate from Salesforce, first check your renewal date and send notice in time, since the standard agreement renews for another year unless you give 30 days' written notice. Then audit your custom fields and keep only those people use, decide what to do with leads, connect the new CRM to import accounts, contacts, opportunities and notes, run both side by side for a month, and save a full copy of everything before your access ends.**

## Check your contract first

This takes about ten minutes, and missing the notice date could mean paying for another year.

Salesforce publishes its [standard agreement](https://www.salesforce.com/en-us/wp-content/uploads/sites/4/documents/legal/Salesforce_MSA.pdf). Your own order form can set different terms, and those take priority, so read the two together. In the standard text, three points matter:

- **It renews automatically for a year.** To stop that, one side has to give written notice at least 30 days before the end of the term. Email is accepted.
- **Reducing seats can change your price.** If you renew with fewer seats or for a shorter time, the price per seat can be set again. Get a quote before you plan on keeping a few licenses.
- **You have 30 days to ask for your data.** If you request it within 30 days after the contract ends, Salesforce makes it available for download. After that, it has no obligation to keep it.

Add two reminders to your calendar: one 60 days before the end, to make the decision, and one 35 days before, to send the notice. The extra five days protect you if someone is away or an approval takes longer than expected.

## Audit your custom fields

Take a company that distributes medical devices to clinics. It has 24 people on Salesforce and eleven years of history. Its accounts, contacts and opportunities have 340 custom fields between them, including three versions of "Region" that are filled in on different accounts.

For each field, the team asked two questions:

1. Is it filled in on more than one record in twenty?
2. Has anyone used it in a report, a list or a decision in the last year?

![Of 340 custom fields, 212 were nearly empty, 71 were filled in but nobody used them, and 57 were in use](fields.svg)

Only 57 of the 340 passed both. It's easy to reach that point through years of small additions, and a shorter list makes the rest of the migration much easier.

To do the same, ask your admin for the list of fields in a spreadsheet and add these columns:

```
Field name | Filled in on what % of records? |
Who uses it, and for what? | Keep, merge or drop
```

Then hold a short meeting with one person from each department, and ask what they'd do differently without each field. If there's no clear answer, drop it. Keep anything required by a regulator or a contract, even if it's rarely opened.

Merge fields that hold the same information. For the three Region fields, that means choosing one and agreeing on what each value covers before you move the data.

## Decide what to do with leads

Salesforce stores people in two places. A lead is someone you haven't qualified yet. When you convert a lead, it becomes a contact linked to an account.

Many newer CRMs keep everyone in one list, so you need a plan for the leads that were never converted. The medical distributor had 18,000 of them. These rules can help you sort yours:

| The lead is... | What to do |
|---|---|
| Also a contact, with the same email | Drop the lead and keep the contact |
| From the last 12 months, with an email | Bring it as a person |
| Older, but replied at least once | Bring it, marked "old lead" |
| Older, and never answered | Leave it in the archive |
| Without an email or phone | Leave it, since there's no way to contact them |

The distributor brought 2,600 of the 18,000 across. The rest stayed in the archive, where the team can still look them up.

## What moves, and what has to be rebuilt

```graphic
kind: table
# Leaving Salesforce
What | How it goes | Plan for
Accounts, contacts, opportunities | [+ Import] | An afternoon
Unconverted leads | [~ Sort first] | A day
The custom fields you keep | [~ Recreate, then load] | A few days
Notes | [~ Check which kind] | Salesforce has two note tools
Files | [- Separate download] | They can be large
Custom objects | [- Rebuild or drop] | Your biggest decision
Flows and automations | [- Rebuild] | Only the ones you still need
Reports | [- Rebuild] | The ones people open regularly
```

Three of these need a closer look:

- **Notes.** Salesforce has an older note tool and a newer one, and a team that has been there for years may have used both. Ask which of the two your new CRM's importer supports, then check an old account and a recent one after the test import.
- **Custom objects.** These hold records other than accounts, contacts and opportunities. The distributor has one for the devices installed at each clinic, with serial numbers. That data matters, but it may belong in a service system instead of a CRM. Ask who uses it and where they'd look for it.
- **Automations.** Export or write down the full list and check who relies on each one. Some may still send emails to people who've left. Rebuild the most important few first, and add others when someone asks for them.

## Two ways to move the data

### Use the new CRM's importer

Many CRMs have a Salesforce importer. You sign in with an admin account, and it reads the records along with the links between them. A contact stays connected to the right clinic and the right deal, which is harder to achieve with files. Use the importer for everything it supports.

### Export the files yourself

You'll need files for anything the importer skips, and for your archive. Salesforce describes its built-in export in the help article [Export Backup Data from Salesforce](https://help.salesforce.com/s/articleView?id=sf.admin_exportdata.htm&language=en_US&type=5). To export single objects or large amounts, you can use [Data Loader](https://github.com/forcedotcom/dataloader), Salesforce's own app for Windows and Mac.

Keep the Salesforce ID column in every file. Each record has a unique ID, and it lets you link a contact to its account later or trace a record back to the original. Create a field called "Salesforce ID" in the new CRM to store it.

## A twelve-week migration plan

This plan suits a team of 20 to 30 people with years of customization. A smaller team with a tidy setup may need about half the time.

![A twelve-week plan: contract and list, field audit, build the new CRM, trial import, run both, and archive](plan.svg)

Here's what happens at each stage:

```steps
1. Weeks 1 and 2, take stock: Note your contract dates, number of users, objects and every system connected to Salesforce. Accounting, the website and the phone system are often on the list.
2. Weeks 3 and 4, decide: Do the field audit, then agree on the leads and custom objects you'll keep. These decisions shape everything that follows.
3. Weeks 5 and 6, build: Set up the pipelines, stages and chosen fields in the new CRM, and leave extras for later.
4. Week 7, rehearse: Import one region or one rep's accounts. Ask that rep to work with it for a week and report every problem.
5. Weeks 8 to 11, run both: Do the full import, then enter new work in the new CRM only. Keep Salesforce read-only for looking things up.
6. Week 12, archive: Make one last full export, store it in two places and remove access.
```

If you're short of time, protect the rehearsal in week 7. A missing phone number found by one rep is quick to correct. The same problem found after the full import affects all 24 people.

## How to check that it worked

Compare these figures between the two systems:

- Number of accounts, contacts and open opportunities, allowing for the leads and duplicates you chose to leave behind
- Total value of open opportunities, by stage
- Total won last year, by month, which should match exactly
- Twenty records, chosen by the people who know them best
- Three accounts with a very long history

Last year's won total is an especially good test. Your finance team already knows the number, so any gap is easy to spot.

## Moving from Salesforce to Omniscient

[Omniscient](/integrations/) is an agentic CRM for B2B sales teams. It has companies, people and deals like Salesforce, plus a lead database, email and LinkedIn outreach, and an AI agent called Otto for call notes and deal updates. Here's how the main steps of this guide work in it, using the medical device distributor as the example.

#### Build the fields and stages you kept (weeks 5 and 6)

Open Settings, Data model, choose an object and press New field. The distributor would add its single Region field to Companies as a select, so a rep picks a value from a list and a fourth spelling can't appear. Field types also include currency, date, multi-select, formula and rollup, which is a total from linked records.

![The fields of the Companies object in Omniscient's data model, each with its type, and a New field button](/assets/blog/product/data-model.webp "The fields that passed your audit are added here, one by one")

Custom objects work the same way, and you can have up to 50. If you decide that the installed devices belong in the CRM, make a Devices object with Serial number, Model, Install date and a relation to the clinic. You'd then load those records from a CSV. Each pipeline stage gets a win chance, and it can require fields, such as Amount, before a deal moves in.

#### Rehearse the import (week 7)

Go to Settings, then Imports, choose Salesforce and press Connect Salesforce. The import only reads your old account, so the team can keep working there. Accounts become companies, contacts and unconverted leads become people, and opportunities keep their stage and owner. People who appear twice are merged, and a field that already has a value isn't overwritten.

![The Imports page in Omniscient with Salesforce selected, a Connect Salesforce button and two finished imports with their record counts](/assets/blog/product/import-salesforce.webp "Finished imports show how many accounts, opportunities and notes arrived, for the check against Salesforce")

Notes made with the classic tool are included. Files, tasks and custom objects aren't, so export those separately. Because unconverted leads come along, sort them before you connect. The other way is to bring the 2,600 leads you're keeping as a CSV, which fits well under the limit of 5,000 rows a file. An import from a file can be removed again with Undo import.

#### Let the history fill in (weeks 8 to 11)

Each connected Gmail or Outlook inbox adds up to a year of email to the right people and accounts. When a clinic's purchasing manager asks about a delivery date, the rep sees that question on the clinic's record next to the deal. Growth connects 3 inboxes for the whole team, so a company of 24 would pick the three that handle the most customer email.

With the AI add-on, Otto also keeps deals current after each call. If the clinic says, "We'll need the board's approval on the 12th", it suggests the close date and the next step, with that sentence beside them. The rep accepts each one with a check mark.

![A deal in Omniscient with a suggested close date and a suggested next step, each with a check mark and an X](/assets/blog/product/suggested-updates.webp "Two fields a rep would have typed by hand in Salesforce")

Here's what else a team leaving Salesforce tends to ask about, with the plan each part needs:

- **Roles and field permissions (Starter):** who can see or change each field
- **SSO, SCIM and audit logs (Starter):** sign-in through your company account, and a record of security changes
- **Forecast and targets (Starter):** by rep or team, each month or quarter
- **Field history (free):** who changed a value and when
- **Workflows (Starter):** up to 50 steps each, for the few automations you decide to rebuild
- **API and webhooks (Starter):** for accounting or phone systems that were joined to Salesforce
- **Lead list (every plan):** it follows one ideal customer, such as practice managers at orthopedic clinics in Ohio with over 50 employees, and brings up to 100 people a month on Starter or 1,000 on Growth
- **Searches typed to Otto (AI add-on):** extra lists for other regions or kinds of clinic
- **Chrome extension (free):** change a deal's stage or amount beside LinkedIn or Gmail

Omniscient is a good match for a team that uses Salesforce mainly for contacts and a pipeline, and would like lead lists, call notes and deal updates without a dedicated admin. [Starter is $19 a month and Growth is $69](/pricing/), for the whole team. Otto is $20 a month on top for each person who uses it, so 24 people on Growth, with ten of them using Otto, pay $269.

Salesforce remains the better choice if you have several divisions, partner portals or complex approval chains, because Omniscient doesn't offer those. The same is true if all 24 people need their own inbox synced. You can compare more options in this guide to [Salesforce alternatives for startups](/blog/salesforce-alternatives-for-startups/).

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=salesforce-migration&start=crm
```

## Keep the new CRM simple

Partway through the build, someone will probably ask for the new CRM to look just like Salesforce did. It's an understandable request, since people know the old layout. Copying it would also bring back the fields you've just decided to drop.

Start with what the team needs now, and let everyone know that fields can be added later. When someone requests one, write down what it's for beside the field, so the next audit takes far less time.

For today, look up your renewal date and set the two reminders. With the deadline under control, you can work through the rest at a steady pace.

```faq
Q: How long does a Salesforce migration take?
A: Plan about twelve weeks for a team of twenty or thirty with years of customization. A small team with few custom fields can do it in four to six. Most of the time goes into deciding what to keep.
Q: When do you have to cancel Salesforce?
A: The standard agreement asks for written notice at least 30 days before the end of your term, otherwise it renews for a year. Check your order form, since it can set other terms.
Q: Can you export all your data from Salesforce?
A: Records and files can be exported, with Salesforce's built-in export or its Data Loader app. Automations, page layouts and reports can't simply be carried into another CRM, so you rebuild the ones you need.
Q: What happens to your data after the contract ends?
A: Under the standard agreement, you can ask for it within 30 days after the end. After that Salesforce has no obligation to keep it. Export everything before the last day.
Q: Do you need a consultant to leave Salesforce?
A: For a small team, usually not, if the new CRM has an importer. Consider one if you have many custom objects, code written for you, or other systems connected to Salesforce.
```

```cta
Connect Salesforce, import a copy and compare the two side by side. Try Omniscient free.
```
