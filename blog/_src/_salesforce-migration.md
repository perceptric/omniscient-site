---
title: "Salesforce Migration Guide: How to Move Your CRM (2027)"
slug: salesforce-migration
target_keyword: "migrate from salesforce"
meta_description: "Migrate from Salesforce in a sane order: the 30-day notice in the contract, which custom fields to keep, what to do with leads, and a twelve-week plan."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to leave Salesforce after years of customizing it: the contract deadline, the field audit, leads and contacts, and a twelve-week plan with a way back."
---

# Salesforce Migration Guide: How to Move Your CRM (2027)

There's a field on the account page called "Region (NEW) - do not use". Under it is "Region". Under that, "Region_Old2". All three are filled in, on different accounts.

The person who knew why left in 2021.

If your company has been on Salesforce for a while, you have something like this, and it's the real job when you leave. Getting data out of Salesforce isn't hard. It's an open system with plenty of tools. The hard part is that for years, every manager with an idea got a field, and now somebody has to decide which of them were good ideas.

That's what this guide is mostly about. That, and one date in your contract.

**To migrate from Salesforce, first check your renewal date and send notice in time, since the standard agreement renews for another year unless you give 30 days' written notice. Then audit your custom fields and keep only those people use, decide what to do with leads, connect the new CRM to import accounts, contacts, opportunities and notes, run both side by side for a month, and save a full copy of everything before your access ends.**

## Read the Contract First

I know. But it takes ten minutes and it can cost a year.

Salesforce publishes its [standard agreement](https://www.salesforce.com/en-us/wp-content/uploads/sites/4/documents/legal/Salesforce_MSA.pdf). Your own order form may say something different, and it wins if it does, so have both open. In the standard text, three things matter:

- **It renews by itself, for a year.** Unless one side gives written notice at least 30 days before the end of the term. Email is fine.
- **Shrinking has a price.** If you renew with fewer seats or for a shorter time, the price per seat can be worked out afresh. "We'll just keep five licenses" may cost more per license than you expect.
- **You get 30 days for your data.** If you ask within 30 days after the end, they make it available for download. After that they have no obligation to keep it.

So put two dates in your calendar right now: 60 days before the end, to decide, and 35 days before, to send the notice. Not 30. People get the flu.

## The Field Audit

Let's take a company that distributes medical devices to clinics. Twenty-four people on Salesforce, eleven years of it. Somebody counted the custom fields on accounts, contacts and opportunities, and got to 340.

They checked each one with two questions. Is it filled in on more than one record in twenty? And has anybody used it in a report, a list or a conversation in the last year?

![Of 340 custom fields, 212 were nearly empty, 71 were filled in but nobody used them, and 57 were in use](fields.svg)

57 out of 340. That's not because they were careless. It's what eleven years look like.

You can do the same in a day. Get the list of fields from your admin in a spreadsheet, and add four columns:

```
Field name | Filled in on what % of records? |
Who uses it, and for what? | Keep, merge or drop
```

Then a short meeting, one person per department. For each field, somebody has to say out loud what they'd do differently without it. "It's nice to have" means drop. "The regulator asks for it" means keep, no discussion.

Fields that say the same thing get merged. That's where our three Regions become one, and somebody finally has to choose what "North" means.

## Leads and Contacts: Two Drawers for the Same Thing

Salesforce keeps people in two places. A lead is someone you don't know yet. When you decide they're serious, you convert them, and they become a contact with an account.

Many newer CRMs have just one list of people. So before moving, you need to decide about the leads nobody ever converted. The medical distributor had 18,000 of them. Here's a way to sort it out:

| The lead is... | Do this |
|---|---|
| Also a contact, same email | Drop the lead, keep the contact |
| From the last 12 months, with an email | Bring it as a person |
| Older, but someone wrote back once | Bring it, marked "old lead" |
| Older, never answered | Leave it in the archive |
| Without an email or phone | Leave it. There's nothing you could do with it |

They brought 2,600 of the 18,000. Sales was nervous for about a week and hasn't mentioned it since.

## What Moves, and What Doesn't

```graphic
kind: table
# Leaving Salesforce
What | How it goes | Plan for
Accounts, contacts, opportunities | [+ Import] | An afternoon
Unconverted leads | [~ Sort first] | A day
The custom fields you keep | [~ Recreate, then load] | A few days
Notes | [~ Check which kind] | Salesforce has two note tools
Files | [- Separate download] | They're large
Custom objects | [- Rebuild or drop] | Your biggest decision
Flows and automations | [- Rebuild] | Fewer than you have now
Reports | [- Rebuild] | The ten people open
```

**Notes** are a trap. Salesforce has an older note tool and a newer one, and a team that's been there for years has usually used both. Ask any importer which of the two it brings. Then check on an account from 2017 and one from last month.

**Custom objects** are things that aren't accounts, contacts or opportunities. The distributor has one for the devices installed at each clinic, with serial numbers. That one is precious. It might not even belong in the new CRM. A system for service visits may be the better home. Ask where people look for it, and put it there.

**Automations.** Print the list. Eleven years produce a lot of "when this, email that person", including to people who left. Start in the new CRM with the three you'd miss by Friday.

## Two Ways to Get the Data Across

**Let the new CRM connect.** Most CRMs that want your business have a Salesforce importer. You log in with an admin account, it reads the records and their links, and it brings them over. This is easier than files because the connections survive: this contact, at that clinic, on this deal. Use it for everything it supports.

**Export files yourself.** You need this for what the importer skips, and for the archive. Salesforce describes its built-in export in its help article [Export Backup Data from Salesforce](https://help.salesforce.com/s/articleView?id=sf.admin_exportdata.htm&language=en_US&type=5). For picking single objects or large amounts, there's [Data Loader](https://github.com/forcedotcom/dataloader), Salesforce's own app for Windows and Mac. Your admin will know both.

One tip for the files. Salesforce gives every record an ID, a long string of letters and numbers. Keep that column. It's how you link a contact to its account later, and if something looks wrong in month three, it's how you find the original. Make a field called "Salesforce ID" in the new CRM and put it there.

## Twelve Weeks

Smaller teams with a tidy Salesforce can halve this.

![A twelve-week plan: contract and list, field audit, build the new CRM, trial import, run both, and archive](plan.svg)

What each part looks like in practice:

```steps
1. Weeks 1 and 2, know what you have: Contract dates, number of users, list of objects, list of everything connected to Salesforce. Accounting, the website and the phone system tend to be on it.
2. Weeks 3 and 4, decide: The field audit, the leads, the custom objects. This is where the project is won.
3. Weeks 5 and 6, build: Pipelines, stages and your chosen fields in the new CRM. Nothing else yet.
4. Week 7, rehearse: Import one region or one rep's accounts. Let that rep work with it for a week and complain freely.
5. Weeks 8 to 11, run both: Do the full import, then new work goes into the new CRM only. Salesforce becomes read-only, for looking things up.
6. Week 12, archive: One last full export, stored in two places. Remove access. Buy the admin lunch.
```

The rehearsal is the step people cut when time gets short. Please cut something else. In week 7 one annoyed rep finds the missing phone numbers. In week 9 it's twenty-four.

## How Do You Know It Worked?

Compare these between the two systems:

- Number of accounts, contacts and open opportunities
- Total value of open opportunities, by stage
- Total won last year, by month. It should match to the dollar
- Twenty records picked by the people who know them best
- Three accounts with a very long history

Last year's won total is the best test of all. It's a number your finance team already knows, so any gap shows up at once.

## Moving From Salesforce to Omniscient

[Omniscient](/integrations/), our CRM, imports from Salesforce. Under Settings, then Imports, choose Salesforce and connect it. Accounts become companies, contacts and unconverted leads both become people, and opportunities keep their owner. Notes made with the classic tool come along. Files, tasks and custom objects stay behind, so export those first.

![The Imports page in Omniscient with Salesforce selected, a Connect Salesforce button and finished imports below it](/assets/blog/product/import-salesforce.webp "Connect Salesforce and import while it keeps running")

You can do this while Salesforce is still running, which makes the rehearsal in week 7 easy. Then connect your inboxes, and up to a year of email lands on the right accounts.

Should you? If you're a team of five to fifty that uses Salesforce as an expensive address book with a pipeline, I think so. You'd get lead lists, call notes and deal updates without needing an admin. If you have several divisions, partner portals, or complicated approval chains that people depend on, stay where you are. That's what Salesforce is for, and we don't do it. For more options, see the [Salesforce alternatives for startups](/blog/salesforce-alternatives-for-startups/).

Your reps also get a Chrome extension. It shows deals next to LinkedIn and Gmail, and they can change the stage or amount right there.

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=salesforce-migration&start=crm
```

## Don't Rebuild the Old House

There will be a moment, around week 5, when someone says: "Can we make it look like it did in Salesforce?" It's a natural wish. It's also how you end up with 340 fields again.

Start with what's needed. Tell everyone that a field can be added any time, and that whoever asks for one has to say what it's for. Write that down next to the field.

And call it something sensible. Region will do.

```faq
Q: How long does a Salesforce migration take?
A: Plan about twelve weeks for a team of twenty or thirty with years of customization. A small team with few custom fields can do it in four to six. Most of the time goes into deciding what to keep.
Q: When do I have to cancel Salesforce?
A: The standard agreement asks for written notice at least 30 days before the end of your term, otherwise it renews for a year. Check your order form, since it can set other terms.
Q: Can I export all my data from Salesforce?
A: Records and files can be exported, with Salesforce's built-in export or its Data Loader app. Automations, page layouts and reports can't simply be carried into another CRM, so you rebuild the ones you need.
Q: What happens to my data after the contract ends?
A: Under the standard agreement, you can ask for it within 30 days after the end. After that Salesforce has no obligation to keep it. Export everything before the last day.
Q: Do I need a consultant to leave Salesforce?
A: For a small team, usually not, if the new CRM has an importer. Consider one if you have many custom objects, code written for you, or other systems connected to Salesforce.
```

```cta
Connect Salesforce, import a copy and compare the two side by side. Try Omniscient free.
```
