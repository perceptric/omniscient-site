---
title: "What Is Data Enrichment? Definition, Types and Examples"
slug: what-is-data-enrichment
target_keyword: "data enrichment"
meta_description: "Data enrichment fills in what you don't know about a contact or company, such as job title, size and industry. See a before-and-after example and how to start."
type: how-to
topic: crm
updated: 2026-12-27
summary: "What data enrichment is, a record before and after, and how to do it without filling your CRM with junk."
---

# What Is Data Enrichment? Definition, Types and Examples

Someone called "j.moreau@brightpath.io" signs up for your newsletter at midnight.

Is that the chief executive of a 400-person company, or an intern? Should you call? Would you say "bonjour"? The email address alone can't tell you, so most teams do nothing, and Moreau goes on the list with everybody else.

Two minutes of looking around would have told you that Julie Moreau runs operations at a logistics software company in Lyon with 85 people, and that they're hiring. Data enrichment does those two minutes for you, for every name on the list.

**Data enrichment is adding missing details to the records you already have, using outside sources.** You start with a little, such as an email address or a company name, and end up with job title, company size, industry, location and whatever else helps you decide what to do next.

## A record, before and after

```graphic
kind: table
# The same person, enriched
Field | Before | After
Email | j.moreau@brightpath.io | j.moreau@brightpath.io
Name | [- Empty] | Julie Moreau
Job title | [- Empty] | [+ Added] Head of Operations
Company | [- Empty] | [+ Added] Brightpath
Industry | [- Empty] | [+ Added] Logistics software
Employees | [- Empty] | [+ Added] 85
Location | [- Empty] | [+ Added] Lyon, France
```

On the left, you've got something to send a newsletter to. On the right, you've got somebody to talk to. You know she fits (if you sell to mid-sized software companies), you know roughly what she worries about, and you know what time it is where she lives.

## Types of data you can add

There are five kinds you'll hear about. You won't need all of them.

| Type | What it covers | A question it answers |
|---|---|---|
| Contact data | Job title, work email, phone | Is this the right person, and how do I reach them? |
| Firmographic data | Industry, size, revenue, location | Is this the right company? |
| Technographic data | The software they use | Would our product fit with what they have? |
| Event data | Funding, hiring, new office, job change | Why would they need this now? |
| Your own data | Emails, calls, purchases | What do we already know? |

That last row is the one people forget. The best information about Julie might be in a colleague's inbox. She may have spoken to you two years ago from another company. Look at home before you go shopping.

## Data enrichment vs data cleansing

They're often done together, and they're two jobs.

**Cleansing** fixes what's wrong. It merges the two records for Julie, corrects "Brihgtpath" and removes the email that bounces.

**Enrichment** adds what's missing.

Do them in that order. If you enrich first, you'll have two beautifully complete records for the same person.

## What do people use it for?

**Shorter forms.** If you can look up company size and industry, you don't have to ask. A form with one box gets filled in more often than a form with eight, and nobody ever enjoyed choosing their industry from a list.

**Sending leads to the right person.** If one colleague looks after companies under 50 people and another looks after the rest, you need the number of employees before you can decide who gets Julie.

**Scoring.** You can only rank leads by fit if you know something about them.

**Better first messages.** "I see you're hiring drivers in Lyon" is a sentence you can only write if someone looked.

**Reviving an old list.** You've got 2,000 contacts from the last five years. Some have changed jobs, some of the companies are gone, and a few people are now in charge of exactly the budget you need.

## How data enrichment works

You can do it by hand, with a tool, or let your CRM take care of it.

1. **By hand.** You look up the website and LinkedIn. It's free and accurate, and it takes about two minutes a record. For your top 30 accounts, this is still the best way.
2. **In bulk.** You upload a list to a data provider, and it comes back filled in. That's good for a one-time cleanup.
3. **As they arrive.** Your CRM looks up each new contact automatically. That's best for the long run, because the data is there when you need it.

Under the hood, options two and three match something you have, usually the email address or the company's web domain, against a large database. No match, no data. That's why personal addresses like Gmail are hard to enrich, and why the domain is worth collecting if you collect nothing else.

[Omniscient](/product/clean-data/) works the third way. It fills in missing emails and company details, merges duplicates with their full history, and lets you undo a change if you don't like it.

![The People table in Omniscient with names, emails, titles and companies](/assets/blog/product/people-list.webp "Names, titles and companies filled in and matched up")

## How to enrich your data, step by step

### 1. Decide which fields you'd use

For each field, finish the sentence "if I knew this, I would...". If you knew the company size, you'd send it to the right colleague. If you knew the founding year, you'd... do nothing. Skip the founding year.

Most small teams end up with five: job title, company, industry, size and location.

### 2. Clean up first

Merge duplicates and delete the obvious junk. It's dull, it takes an afternoon, and it means you only pay to enrich records you're going to keep.

### 3. Test 50 records

Before you do all 2,000, take 50 where you know the right answers. Enrich them and count two things: how many came back with something, and how many of those were right.

Say 41 of the 50 come back, which is 82%. You check those 41 and 37 are correct, or about 90%. Now you know what to expect: out of 2,000 contacts you'd get data for about 1,640, and roughly 160 of those would be wrong. Whether that's good enough depends on what you'll do with it.

### 4. Decide who wins when they disagree

Your record says Julie is "Ops Lead". The provider says "Head of Operations". Which do you keep?

A sensible rule: anything a person typed in or the customer told you stays. Outside data only fills in empty fields. You can make exceptions, but start there, because nothing annoys a sales team like software overwriting what they learned on a call.

### 5. Do it again

People change jobs and companies move. A record you enriched last January is a year out of date. Refresh the ones you're actively working on every few months, and the rest once a year.

## Is data enrichment legal?

You're handling information about real people, so yes, there are rules, and they depend on where those people live. Privacy laws such as GDPR in Europe ask you to have a good reason for holding someone's data, to tell them, and to delete it if they ask.

In practice, that means choosing a provider that explains where its data comes from, keeping only what you use, and answering quickly when somebody asks to be removed. If you deal with a lot of European contacts, a short conversation with a privacy lawyer is money well spent.

## Conclusion

Data enrichment turns a name on a list into someone you know a little about. Used lightly, on a handful of fields you act on, it saves a lot of looking around.

Try it by hand first. Take the last ten people who signed up for anything of yours, and give each of them two minutes. If three turn out to be someone you should have called, you've found your reason to automate it.

```faq
Q: What is data enrichment in simple words?
A: It's filling in the blanks. You have an email address or a company name, and you add details such as job title, industry and company size from other sources.
Q: What is an example of data enrichment?
A: A person signs up with only a work email. Enrichment adds that she's head of operations at an 85-person logistics software company in Lyon, so you know whether to call and what to talk about.
Q: What is the difference between data enrichment and data cleansing?
A: Cleansing fixes or removes what's wrong, such as duplicates and typos. Enrichment adds what's missing. Clean first, then enrich.
Q: How often should you enrich your CRM data?
A: When a new record comes in, then every few months for people you're actively selling to. For everyone else, once a year is usually enough.
Q: Can you enrich data for free?
A: Yes, by hand. Company websites and LinkedIn cover most of what you need at about two minutes per person. That's fine for a short list and slow for a long one.
```

```cta
Let missing emails and company details fill themselves in.
```
