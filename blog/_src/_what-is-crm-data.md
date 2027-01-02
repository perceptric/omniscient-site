---
title: "What Is CRM Data? Types and Examples"
slug: what-is-crm-data
target_keyword: "crm data"
meta_description: "CRM data is everything you store about customers: who they are, what you said, what they bought. See the four types, what to keep and what to leave out."
type: how-to
topic: crm
updated: 2026-12-30
summary: "The four types of CRM data, which fields are worth having, and how the data gets in without anyone typing it."
---

# What Is CRM Data? Types and Examples

Good CRM data lets anyone on your team open a customer's record and know what to do next. Poor data does the opposite: people stop trusting the CRM, and then they stop using it.

This guide explains the four types of CRM data, helps you decide which fields to keep, and shows you a one-hour check to find out how accurate your own records are.

**CRM data is all the information you keep about customers and potential customers in your CRM: who they are, how you've been in touch, what they've bought and what they've said.** You use it to know who to call, what to say, and how the business is doing.

## The four types of CRM data

Say you supply plants and pots to garden centers. Here's what each type looks like for one of your customers:

```graphic
kind: table
# One customer, four types
Type | Answers | For a garden center you supply
Identity | Who are they? | Green Corner, 12 staff, owner Mia Lund
Interaction | What's happened between us? | 9 emails, 3 calls, a visit on March 4
Transaction | What have they bought? | $6,200 last year, mostly pots
Opinion | What do they think and want? | "The blue ones never sell"
```

**Identity data** covers names, companies and contact details. You need it to reach anyone at all, and it goes out of date as people change jobs, so it needs regular checks.

**Interaction data** is the history of emails, calls, meetings and visits. It shows whether a customer is active or hasn't heard from you in months.

**Transaction data** is about money: orders, contracts, and deals won and lost. It tells you what a customer is worth and what they tend to buy.

**Opinion data** is what customers told you: what they're planning, what bothers them and why they chose you. It's the most useful type right before a conversation. It's also the easiest type to miss, because somebody has to write it down.

Green Corner shows why the fourth type matters. The first three tell you that Mia buys a lot of pots. Only the last one tells you to stop offering her the blue ones.

## What CRM data is good for

- **Knowing who to contact:** You can list everyone who bought last spring and hasn't been in touch since.
- **Covering for each other:** When a colleague is away, you can read the history and help the customer without asking them to repeat it.
- **Finding similar customers:** If your ten best customers are all garden centers with a café, you know what to look for next.
- **Forecasting:** Open deals and their values give you an estimate for next month.
- **Respecting people's wishes:** If a customer asked for no marketing emails, everyone on the team can see it.

## Which fields should you have?

You probably need fewer than you think. Somebody has to fill in each field and keep it up to date, so every extra one adds work and makes gaps more likely.

Ask one question of each field: **what would we do differently if we knew this?** If you can't think of an answer, you can safely remove it.

| Keep | Think about it | Leave out |
|---|---|---|
| Name, company, email, phone | Industry, if you sell differently to each | Fax number |
| Owner, meaning who looks after them | Birthday, if you'd really send a card | "Lead temperature" next to "Lead status" |
| Last contact and next step | Number of staff | A second notes field |
| Deal value and stage | How they found you | Anything only one person understands |

You can then add one or two fields that are specific to your business. For garden centers, "Has a café" and "Main season" would tell you when to call and what to offer.

Take extra care with personal information. Details about health, family problems or religion don't belong in a CRM, even if a customer shared them with you. In many places, people can also ask to see what you've stored about them, so check the rules where your customers live. A simple guide is to write only what you'd be comfortable reading aloud to that customer.

## Where does CRM data come from?

Data can reach a CRM in six ways, and each has its strengths:

1. **People typing it in.** This is flexible, and it can be very accurate. It's also the first thing to slip in a busy week.
2. **Forms on your website.** The data arrives in a consistent format. Keep the form short, because long ones put people off.
3. **Imports.** You can bring in a spreadsheet or the records from your previous CRM. Clean the file first, or the old mistakes come along.
4. **Other systems.** Your accounting tool, for example, knows what each customer has paid.
5. **Data providers.** They add company size, industry and phone numbers.
6. **The conversations themselves.** Emails and calls are logged automatically, and the important facts are picked out for you.

The sixth way is fairly new, and it changes which types of data you end up with. When people type, you mostly get identity and transaction data. When the CRM reads the conversations, you get opinions as well.

[Omniscient](/product/omniscience/) works this way. It's an agentic CRM for B2B teams, which means an AI agent, called Otto, does part of the record keeping. Here's how each type of data about Green Corner would get in:

- **Identity:** When you email Mia, she's added as a person, and her work domain becomes the company. Fields such as Employees can be set to "Fill when empty", so Otto adds a figure from the company's website and leaves alone anything you typed.
- **Interaction:** The 9 emails and the visit on March 4 come from your connected inbox and calendar. They're listed in order on the company's timeline.
- **Transaction:** Deals you mark as won hold the amount. Invoices aren't copied over. You can connect QuickBooks or FreshBooks and ask Otto to look up what Green Corner paid last year.
- **Opinion:** Otto picks out facts from emails and call notes, and each one keeps the customer's sentence. "The blue ones never sell" would be saved with its date, so whoever calls next can read it before offering more pots.

![Three facts about a customer in Omniscient, each with a label, a one-line summary, the quote behind it and how long ago it was said](/assets/blog/product/facts-with-quotes.webp "Opinion data in practice: a short fact with the customer's sentence under it")

Email sync is on both paid plans, from $19 a month for the team. Call notes and facts come with the AI add-on, at $20 a month per person who uses it. Several other CRMs log conversations too, and our guide to [CRMs with automatic data entry](/blog/crm-with-automatic-data-entry/) compares them.

## How to tell whether your CRM data is any good

Pick 20 customers at random and check five things on each:

- Is there a working email address?
- Is the person still there?
- Is there exactly one record for them?
- Is there anything from the past six months?
- Does it say what should happen next?

That's 100 checks. If 68 are fine, your score is 68%. It takes about an hour, and it also shows you which of the five questions fails most often, so you know what to fix first.

Each question that fails points to a different fix:

```graphic
kind: rows
# What to fix, by the check that failed
No working email address | [= Fill in] | Look in recent emails, or ask on the next call
The person has left | [= Replace] | Ask the company who took over, and add them
More than one record | [= Merge] | Join them, so the history is in one place
Nothing from the past six months | [~ Get in touch] | Call and ask how things are going
No next step | [~ Assign] | Give the record an owner, who decides what happens next
```

Repeat the check with the same 20 customers in three months to see whether things have improved. You don't need special software to measure this. Fixing it is quicker with a tool that [finds duplicates and fills in what's missing](/product/clean-data/).

## How to keep your CRM data accurate

**Keep everything in one place.** If part of the history is in personal notebooks or inboxes, nobody can rely on the CRM to be complete.

**Use lists for anything you'll count.** "Hospital", "hospitals" and "Hosp." show up as three industries in a report. A dropdown prevents that.

**Use free text for context.** A sentence such as "She's nervous about the move to the new location" helps the next person who calls, and no dropdown can hold it.

**Give each customer an owner.** When one person is responsible for a record, it's clear who should update it.

**Clean up a little at a time.** Ten minutes every Friday is easier to keep up than one large cleanup a year, and the data stays useful in between.

## Conclusion

CRM data covers who your customers are, what has happened between you, what they've bought and what they think. If you already have a reasonable amount of the first three, the fourth is a good place to improve next.

Try this with your best customer: open the record and look for one sentence they said themselves. If there isn't one, give them a call, ask how things are going, and save their answer in their own words. The next person who talks to them will be glad to have it.

```faq
Q: What is CRM data?
A: It's the information you store in your CRM about customers and potential customers, including contact details, emails and calls, purchases, deals and what people have told you.
Q: What are the types of CRM data?
A: Identity data (who they are), interaction data (how you've been in touch), transaction data (what they've bought) and opinion data (what they think and want).
Q: What are examples of CRM data?
A: A name and email address, the date of the last call, a $6,200 order total, a deal's stage, and a note such as "the blue ones never sell".
Q: What data should you not store in a CRM?
A: Sensitive personal details such as health or religion, anything you have no reason to keep, and comments you wouldn't want the customer to read.
Q: How do you keep CRM data accurate?
A: Keep the number of fields small, give each customer an owner, log emails and calls automatically, merge duplicates, and check a small random sample every few months.
```

```cta
Fill your CRM from real conversations, with a quote behind every fact.
```
