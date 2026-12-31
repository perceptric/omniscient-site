---
title: "What Is Data Enrichment? Definition, Types and Examples"
slug: what-is-data-enrichment
target_keyword: "data enrichment"
meta_description: "Data enrichment fills in what you don't know about a contact or company, such as job title, size and industry. See a before-and-after example and how to start."
type: how-to
topic: crm
updated: 2026-12-30
summary: "What data enrichment is, one contact before and after, and how to fill in your list without filling it with mistakes."
---

# What Is Data Enrichment? Definition, Types and Examples

Someone hands you the customer list and says, "Everything's in there."

You open it. The first row has a name and no company. The second has a company and no name. The third has a phone number with a note that says "ask Dave". You don't know a Dave.

Pretty much every list looks like this after a while. People type in what they have, promise to add the rest later, and then lunch happens.

Data enrichment is how you fill in those empty boxes without looking up every single person yourself. In this post, I'll explain what it is, show you one contact before and after, and walk you through trying it on your own list. I'll also tell you how to check if the new details are any good, because sometimes they aren't.

## What is data enrichment?

**Data enrichment means adding missing details to the contacts and companies you already have, using other sources.**

You start with something small, like a work email. You end up with a job title, a company, how big that company is, and where it's based.

It's a bit like getting a phone call from an unknown number. The number alone tells you nothing. If your phone says "Dentist, Main Street", you know who it is, what it's about, and that you've been avoiding it.

## What does enriched data look like?

Let's say a new person signs up for your newsletter. All you've got is an email address.

Here's that record before and after:

```graphic
kind: table
# One contact, before and after
Field | Before | After
Email | j.moreau@mirabelroutes.com | j.moreau@mirabelroutes.com
Name | [- Empty] | [+ Added] Julie Moreau
Job title | [- Empty] | [+ Added] Head of Operations
Company | [- Empty] | [+ Added] Mirabel Routes
Industry | [- Empty] | [+ Added] Logistics software
Employees | [- Empty] | [+ Added] 85
Location | [- Empty] | [+ Added] Lyon, France
```

With the first version, about all you can do is send the newsletter.

With the second one, you've got a person. She runs operations, so she probably cares about things arriving on time. Her company is big enough to have a budget. And she's in France, so you won't call her at 3 in the morning.

If you sell to software companies of that size, you'd want to talk to Julie today.

## What types of data can you add?

You'll hear a few long words here. They're all simpler than they sound:

| Type | What it means | What it helps you answer |
|---|---|---|
| Contact data | Job title, work email, phone number | Is this the right person? |
| Firmographic data | A company's industry, size, and location | Is this the right company? |
| Technographic data | The software a company uses | Will our product fit in? |
| Event data | Hiring, funding, a new office, a new job | Why would they need us now? |
| Your own data | Past emails, calls, and orders | Do we know them already? |

People tend to forget the last one. Julie might have talked to someone on your team two years ago, when she worked somewhere else. That's worth more than her exact employee count, and it's free. So check your own inboxes first.

(Maybe that's what Dave knows.)

## Is data enrichment the same as data cleansing?

No, but they go well together.

**Cleansing** fixes what's wrong. You merge the two records for Julie, correct "Mirable", and delete the address that bounces.

**Enrichment** adds what's missing.

Clean first, then enrich. If you do it the other way around, you'll have two very detailed records for the same Julie, and you might have paid for both.

## Why would you enrich your data?

Here are the main reasons teams do it:

- **Shorter forms:** If you can look up the company size, you don't have to ask for it. Nobody has ever enjoyed picking their industry from a list of 140.
- **Getting leads to the right person:** Say one coworker handles companies under 50 people, and you handle the bigger ones. You need that number before anyone can say hello.
- **Knowing who to call first:** You can only sort your leads by how well they fit if you know something about them.
- **Writing better emails:** "I saw you're hiring drivers in Lyon" gets more attention than "I hope you're well".
- **Waking up an old list:** Some of those people have changed jobs since you met. A few of them could be running the department now.

If none of those sound like you, that's useful to know as well. A baker with 60 regular customers doesn't need anyone's revenue range.

## How does data enrichment work?

There are three ways to do it, and you can mix them.

### By hand

You open the company's website and LinkedIn, and you type in what you find. Let's say that takes two minutes per person. It's free, and you'll notice things a tool wouldn't, like the fact that they closed last month.

For your 30 most important accounts, I'd still do it this way.

### All at once

You upload your list to a data provider, and it comes back with the gaps filled in. That's handy when you have an old list to rescue. At two minutes each, 2,000 contacts would take you about 67 hours by hand. Nobody has that kind of week.

### As people come in

Your CRM looks up each new contact when it's added. A CRM is the software where you keep your customers and your conversations with them. This way you don't have to plan a big cleanup every year, because the details are there from the start.

The last two work in a similar way. The tool takes something you have, usually a work email or a website address, and looks for a match in a big database. If there's no match, you get nothing back.

That's why a Gmail address is hard to enrich. It doesn't say where someone works. So if you only ask for one thing on your form, ask for a work email.

Our own CRM, [Omniscient](/product/clean-data/), does it the third way. You save a company, and its industry, size, and location get filled in. You save a person, and it looks for their work email. You can see where each detail came from, and undo it if it's wrong.

![The People table in Omniscient with names, emails, titles and companies](/assets/blog/product/people-list.webp "Every person has an email, a job title and a company")

## How to enrich your data in five steps

You can try this on a small part of your list this week.

### 1. Pick the fields you'll really use

For each one, finish this sentence: "If I knew this, I would..."

If you knew the company size, you'd send the lead to the right coworker. If you knew the year they were founded, you'd... think "huh". Skip that one.

For most small teams, five is enough: job title, company, industry, size, and location.

### 2. Clean up the list

Merge the duplicates, and delete the test contacts called "asdf". Put some music on, because it's not exciting. But you won't pay to look up people you were about to delete anyway.

### 3. Test it on 50 people you know

This is the step I'd never skip. Pick 50 contacts where you already know the right answers, run them through the tool, and compare.

Let's say 41 of the 50 come back with something. That's 82%. You check those 41, and 37 of them are right, which is about 90%.

Now you can guess what happens with your full list of 2,000:

```graphic
kind: rows
# What a test of 50 tells you about 2,000
2,000 contacts | [= Your list] | After you've cleaned it up
About 1,640 | [+ Come back] | 82% have a match
About 1,480 | [+ Correct] | 90% of those are right
About 160 | [- Wrong] | They look exactly as confident as the others
```

Is that good enough? If you're sorting leads into groups, probably. If you're printing names on 2,000 gift boxes, please check them first.

### 4. Decide who wins

Your record says Julie is "Ops Lead", and the tool says "Head of Operations". Which one do you keep?

I'd go with a simple rule. If a customer told you something, or a coworker typed it in, it stays. The tool only gets to fill in empty boxes.

You can make exceptions later. But start with that, because it's really annoying to learn something on a call and have software replace it overnight.

### 5. Do it again now and then

People switch jobs, and companies move. A record you filled in last January might describe someone who's left.

For people you're talking to right now, check every few months. Once a year is fine for everyone else.

## Is data enrichment legal?

It can be, but there are rules, since you're storing details about real people. They depend on where those people live.

In Europe, for example, there's a privacy law called GDPR. You need a proper reason to hold someone's data, you have to tell them about it, and you have to delete it if they ask.

So here's what I'd do:

- Pick a provider that explains where its data comes from
- Only keep the fields you use
- Answer quickly when someone wants to be removed

If a lot of your contacts are in Europe, talk to a privacy lawyer before you upload anything big. An hour of that costs less than fixing it later.

## What can go wrong?

These are the slips I'd watch out for:

- **Trusting every detail:** An employee count is often an estimate. Treat it as a hint.
- **Adding 30 fields because you can:** You'll scroll past 25 of them forever.
- **Being a bit creepy:** Just because you know something doesn't mean you should say it. "I see you've been in your role for 14 months" isn't a great opening line.
- **Forgetting to ask:** Sometimes the fastest way to learn what someone does is to ask them.

## Final thoughts

Data enrichment turns "j.moreau" into Julie, who runs operations and works in Lyon. That's all it is, and it can save you a lot of looking around.

I'd start by hand. Take the last ten people who contacted you, and spend two minutes on each. If you find a couple you should have called right away, that's a good sign it's worth automating.

And if you ever meet Dave, write down what he knows.

```faq
Q: What is data enrichment in simple words?
A: It's filling in the blanks. You have an email address or a company name, and you add things like job title, industry and company size from other sources.
Q: What is an example of data enrichment?
A: Someone signs up with only a work email. Enrichment adds that she's the head of operations at a logistics software company in Lyon with 85 people. Now you know if you should call, and what to talk about.
Q: What is the difference between data enrichment and data cleansing?
A: Cleansing fixes what's wrong, like duplicates and typos. Enrichment adds what's missing. It's best to clean first.
Q: How often should you enrich your CRM data?
A: Do it when a new contact comes in, then every few months for the people you're talking to. Once a year is usually enough for everyone else.
Q: Can you enrich data for free?
A: Yes, if you do it by hand. Company websites and LinkedIn have most of what you need. It works well for a short list and takes forever with a long one.
```

```cta
Save a company, and see its industry, size and location fill in.
```
