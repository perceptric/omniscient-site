---
title: "Attio MCP: Features, Setup and Best Alternatives"
slug: attio-mcp
target_keyword: "attio mcp"
meta_description: "Set up Attio MCP in Claude, ChatGPT or Cursor in a few minutes, see what its tools can do, try ten useful prompts and compare four CRMs that offer the same."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to connect Attio to Claude, ChatGPT or Cursor, what the AI can do once it's in, and which prompts to try first."
---

# Attio MCP: Features, Setup and Best Alternatives

Attio MCP connects your Attio workspace to an AI app such as Claude, ChatGPT or Cursor. Once it's set up, you can ask a question like "what did we promise Brightline last month?" and get an answer from your own CRM records. The AI can also add notes and tasks, move deals to a new stage and create views.

This is useful in Attio because every team sets up its workspace differently. Deals may be in a pipeline, partners in a list and investors in a custom object, and you can ask for any of them without remembering where they are.

This guide covers the setup, what the AI can see and change, ten prompts for your first week, and four other CRMs with a similar connection.

**To set up Attio MCP, search for Attio in your AI app's connector list, connect it and sign in with your Attio account. For any other app, add `https://mcp.attio.com/mcp` as a remote MCP server. It works on every Attio plan, and the AI can only see what you can see.**

## What Is Attio MCP?

Attio MCP is a server, run by Attio, that gives AI apps a set of tools for your workspace. MCP stands for Model Context Protocol, the open standard that Claude, ChatGPT, Cursor and others use to talk to outside software.

You don't have to manage the server yourself. You type a request, the AI picks the right tool, and Attio checks that you're allowed to do it. Here's the full path of a request:

![How Attio MCP works: you ask in plain words, the AI app picks a tool, Attio checks your permissions, and the answer or change comes back](/assets/blog/attio-mcp/how-it-works.svg)

Attio also has **Ask Attio**, its own AI chat inside the CRM, and the two are easy to confuse. Ask Attio needs no setup, so it's the simpler choice when your question is only about Attio. MCP is more useful when you want to combine Attio with something else, like your inbox, Slack or a spreadsheet.

## How to Set Up Attio MCP

You need an Attio account and an AI app that supports connectors. If your company manages your AI app, an admin may have to switch the Attio connector on first.

### In Claude

```steps
1. Open Customize: It's in Claude's side navigation. Then choose Connectors.
2. Add a connector: Click the + icon and search for Attio.
3. Sign in: Click + on Attio. You're sent to Attio's website.
4. Pick your workspace: Choose the right one and press Confirm access.
```

### In ChatGPT

Open Apps, search for Attio and connect it. You'll sign in with your Attio account there as well.

### In Cursor and other apps

Add this address as a remote MCP server, then sign in when the app asks:

`https://mcp.attio.com/mcp`

There's no API key to create or store. If you belong to two Attio workspaces, check the sign-in page carefully, since that's where you choose which one the AI gets.

### Check that it worked

Attio suggests starting with a question that doesn't change anything:

> Which Attio workspace am I connected to, and what access level do I have?

If the answer names the wrong workspace, disconnect, connect again and pick the other one. Then ask about a company you know well, so you can judge whether the answer is right.

## What Can Attio MCP Do?

Attio publishes the full tool list. It covers most of what you'd do in the CRM by hand:

| Area | What the AI can do |
|---|---|
| Records | Search, create, update and merge people, companies, deals and custom objects |
| Lists and views | Add records to lists, move entries, create or delete saved views |
| Notes, comments and tasks | Write them, search them by topic, assign tasks with a due date |
| Emails | Search synced emails and read them in full |
| Meetings and calls | Find meetings, search call recordings and read transcripts |
| Data model | Create objects, lists and fields, and link them together |
| Reports | Count and total records, such as open deals by stage |

The search by topic is a good place to start. A normal CRM search needs the right word, while this one can find notes where a customer worried about price even if nobody typed "price".

Some of these depend on your Attio plan. Call recording and custom objects start on Pro, so on Free or Plus there won't be any recordings or custom objects for the AI to use.

## Attio MCP Pros and Cons

### Pros

- **On every plan:** All workspace members can use it, including on Free, which covers up to three seats at $0.
- **Wide range of tools:** It can work on records, notes, tasks, emails, call transcripts and even the setup of the CRM.
- **Your permissions apply:** The AI sees only what you can see in Attio, so connecting it doesn't open up private records.
- **Quick to connect:** You sign in with your Attio account and there's no API key to look after.

### Cons

- **It doesn't write or send email:** Your AI app can draft a message in the chat, but you'll need to copy it over or connect your mailbox to the AI app.
- **SQL queries need Ultra:** The most detailed reporting tool is on Attio's top plan, which starts at $1,000 a month, billed yearly.
- **It can change your setup:** Creating fields and deleting views affects the whole team, so agree on who may do that.
- **Limits on large cleanups:** Attio allows 25 changes a second per workspace, which a big job could reach.

## 10 Attio MCP Prompts to Start With

Say you sell software to logistics companies, with around 40 open deals, two colleagues and a pipeline meeting every Monday. These prompts cover the most common jobs. Replace the words in brackets with your own.

**Look something up**

1. "Summarize everything we know about [company]: people, emails, calls and open tasks."
2. "Find the notes and calls from this quarter where someone worried about moving their old data."
3. "Who have we spoken to at [company], and who did we speak to last?"

**Review the pipeline**

4. "List open deals with no close date or no owner."
5. "Which deals have been in the same stage for more than a month? Sort them by value."
6. "Count open deals by stage and give me the total value of each."

**Save typing**

7. "Read my last call with [company]. Write a note with their questions and our answers, and show it to me before you save it."
8. "Create a task for me to call [name] on Thursday about the pilot."
9. "Add [name] from [company] if we don't have them yet, and note that they're comparing three tools."

**Keep the data tidy**

10. "Create a view of companies in Germany that we haven't emailed in 60 days."

Prompt 5 works well just before the Monday meeting. It shows which deals need a decision, so you can spend the time on those.

Use the exact name of a stage or list as it appears in Attio. If you're not sure, ask the AI to list the options first, because that reduces the chance of a wrong guess.

## What Should You Let It Change?

By default, your AI app asks you before it uses most of Attio's tools. You can change that in the app's settings, one tool at a time.

This is a sensible way to divide them:

```graphic
kind: rows
# Which Attio tools to allow without asking
Search and read | [= Allow] | Nothing changes, and it saves you many confirmations
Notes and tasks | [= Ask first] | Easy to fix, but your team reads them
Stages and amounts | [= Ask first] | They feed your forecast
Merge records | [- Always ask] | Two records become one new record
Fields, lists and views | [- Always ask] | Your whole team works in them
```

Take extra care with the last row. When the AI deletes a view, it's gone for everybody in the workspace, although the records in it stay. If three people each ask for a "region" field, you could also end up with three of them.

It helps to choose one or two people who may change the setup. Everyone else can still search, ask questions and add notes.

## Common Problems

- **You can't find Attio in the list.** On a company plan for Claude or ChatGPT, an admin may have to enable it.
- **It can't see a deal your colleague can see.** The AI has the same permissions as you. Check whether you can open the deal in Attio yourself.
- **You get a rate limit error.** Attio limits calls per workspace, for example 25 changes a second. A single question won't come close to that. For a large cleanup, ask the AI to work in smaller batches.
- **The answer is missing details.** The AI can only read what's in Attio. If nobody has synced their mailbox, there are no emails to find.

## 4 Attio MCP Alternatives

If your team already works well in Attio, there's little reason to switch for the MCP connection alone. It has a wide set of tools, and it's included in the free plan.

If you're still choosing a CRM, these four connect to AI apps as well:

```tools
Omniscient | tryomniscient.com | An agentic CRM with a contact database, outreach and deals, and more than 80 MCP tools | [From $19 a month for the whole team](/pricing/) | B2B teams that also want to find and email new customers
HubSpot | hubspot.com | A CRM with marketing, sales and service tools on one database | [Free for two users, then from $20 per seat a month](https://www.hubspot.com/pricing/sales) | Teams that send a lot of marketing email
Close | close.com | A sales CRM with calling built in | [Essentials is $35 per user a month, billed yearly](https://www.close.com/pricing) | Teams that sell by phone
folk | folk.app | A light CRM for contacts and relationships | [From $24 per user a month, billed yearly](https://www.folk.app/pricing) | Agencies and small teams
```

### Omniscient

**[Omniscient](/)** is an agentic CRM for B2B sales teams. It combines a contact database, email and LinkedIn outreach, and a CRM, and its own AI agent, Otto, works inside the product. If you'd rather stay in the AI app you know, it also [connects to Claude, ChatGPT and Cursor](/product/mcp/), with more than 80 tools.

#### How to connect it

The address is `https://app.tryomniscient.com/api/mcp`. You'll find it in Omniscient's settings, next to a copy button. Paste it into your AI app as a custom connector, sign in and press Allow.

![The MCP server address in Omniscient's settings, https://app.tryomniscient.com/api/mcp, with a button to copy it](/assets/blog/product/mcp-address.webp "One address works for Claude, ChatGPT and Cursor")

The approval screen has switches for what the connection may read and change. You could let Claude read companies, people and deals for the first week, and allow updates once the answers look right.

#### What you can do from the chat

Three of the prompts you'd use with Attio look like this in Omniscient:

- **Look something up:** "What did Lumen Health ask for in the last two weeks?" The AI opens the company, reads its emails and meetings, and answers.
- **Update a deal:** "Set the amount on the Lumen Health expansion to $48,000 and add a note that they want 80 more seats."
- **Clean up in bulk:** "Find the deals in Proposal with no next step, and suggest one for each." It can update up to 100 records at once.

The server takes up to 600 calls a minute and sends up to 20 emails an hour, so sending a follow-up from the chat is possible too. Attio's connection reads email without sending it.

#### What the AI finds when it looks

An answer from MCP is only as good as the record behind it. Omniscient files emails and meetings on each company, and Otto's brief pulls out the next step, dates and open questions with the customer's own sentence.

![The Lumen Health record in Omniscient with a brief and three facts: send pricing for 80 more seats by Friday, the board meets on the 16th, and a question about sign-on with Okta](/assets/blog/product/company-record.webp "Claude reads the same record your team sees, including the quotes")

With the AI add-on, Otto also suggests deal changes from what was said, so the fields Claude reads are more likely to be current. Below, a new close date and next step are waiting for a check mark.

![Suggested updates on a $96,000 Brightline Freight deal in Omniscient: a close date of December 18 and a next step to send the security answers by Friday](/assets/blog/product/suggested-updates.webp "Two suggestions, each with a check mark and an X")

Here are Omniscient's main features for someone who works from an AI app:

- **MCP server (Starter):** companies, people, deals, notes and emails, with access you can limit
- **Email and calendar sync (Starter):** up to a year of history, from 1 inbox on Starter or 3 on Growth
- **Email outreach (Starter):** sequences that stop when someone replies, books a meeting or unsubscribes
- **Lead finding (free):** one list for your ideal customer on every plan, and searches of up to 500 people typed to Otto with the AI add-on
- **Ask Otto and Skills (AI add-on):** the same kind of chat inside the CRM
- **Custom objects (free):** up to 50, such as Partners or Investors
- **Chrome extension (free):** a person's record beside their LinkedIn profile

**Pros**

- **Access you can narrow:** Separate switches for reading and changing records let you start small.
- **Email from the chat:** The AI can send a follow-up from your mailbox, which Attio's connection doesn't do.
- **New customers included:** A lead database and outreach are part of the product, so your AI app isn't limited to people you already know.

**Cons**

- **MCP needs a paid plan:** The free plan covers the CRM and 25 contacts. Attio is free for up to three people, with MCP and email sync.
- **Three inboxes at most:** Growth syncs 3 mailboxes for the whole team, so some conversations may be missing from the answers if more people email customers.
- **The built-in AI costs extra:** Otto is $20 a month for each person who uses it, and that's where call notes and suggested updates come from.

Choose Omniscient if you want to find customers, email them and ask about them in one place. MCP is included from $19 a month for the whole team, so five people pay $69 on Growth without Otto. Stay with Attio if a free plan matters most, or if your records need the flexible structure you've already built.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=attio-mcp&start=crm
```

### HubSpot

HubSpot combines a CRM with marketing and customer service tools. It has ready-made connectors for Claude and ChatGPT on every plan, and they can read marketing emails, landing pages and reports as well as deals.

**Pros**

- **Marketing data included:** You can ask about campaigns and sales in the same chat.
- **Limited risk of lost data:** The connector can't delete records.
- **Free to start:** The free plan covers up to two users.

**Cons**

- **Ten records at a time:** Larger cleanups take several rounds.
- **Approval needed:** Users who can't install apps need a Super Admin to approve the connector first.
- **Sequences cost much more:** Automated follow-ups start on Professional, at $90 to $100 per seat a month plus $1,500 for onboarding.

HubSpot is a good choice when marketing and sales share one database. If you only need to track deals, you may end up paying for tools you don't use.

### Close

Close is a sales CRM with calling and texting built in. When you connect an AI app, you choose one of three access levels: read, make safe changes, or make destructive changes too.

**Pros**

- **Clear access levels:** You decide at sign-in how much the AI may do, which makes it easy to start with low risk.
- **Calling on every plan:** There's no separate phone system to connect.
- **Useful display in the chat:** Claude and ChatGPT can show leads, contacts and tasks as cards.

**Cons**

- **Completing tasks needs the highest level:** You'd have to allow destructive changes to let the AI mark a task as done.
- **Usage is billed on top:** Calls, texts and phone numbers cost extra on every plan.
- **Automation starts on Growth:** Workflows and the Power Dialer need the $99 plan, billed yearly.

Close suits teams that spend much of the day on the phone. A team that sells mainly by email would get less from it.

### folk

folk is a lighter CRM built around contacts and relationships. You add it to your AI app with its own server address, and the AI can then search and update your workspace on every plan.

**Pros**

- **Easy contact capture:** The folkX extension saves people from LinkedIn, Gmail and any website.
- **WhatsApp sync:** It's included with email and calendar sync on every plan.
- **Unlimited contacts:** You won't pay more as your network grows.

**Cons**

- **Deals need Premium:** Deal records start at $48 per user a month, billed yearly.
- **Short history on Standard:** It shows the last 30 interactions with each contact, so there's less for the AI to read.
- **No free plan:** You get a 14-day trial, and folk blocks the account afterward if you don't upgrade.

folk fits agencies and small teams that depend on their network. For a sales process with many stages and reports, compare the price of Premium with the other options here.

## Conclusion

Attio MCP is worth connecting if you already use both Attio and an AI app. It takes a few minutes, it's included in every Attio plan, and it covers more than searching. The main things to plan for are email, which it doesn't send, and who may change the setup.

Begin with read-only questions, and try prompt 5 before your next pipeline meeting. Once the answers look right, let it add notes too. If you're still deciding on the CRM itself, the [Attio review](/blog/attio-review/) covers the rest of the product, and [Attio alternatives](/blog/attio-alternatives/) has more options. We hope it saves you some searching this week.

This guide is based on Attio's MCP documentation and help center, and on each vendor's website and help pages, read in December 2026.

```faq
Q: Is Attio MCP free?
A: Yes, on Attio's side. It's available on all plans and to every member of a workspace. Your AI app may ask for a paid plan before you can use connectors.
Q: What is the Attio MCP server URL?
A: It's https://mcp.attio.com/mcp. Add it as a custom connector or remote MCP server, then sign in with your Attio account. You don't need an API key.
Q: Can Claude update deals in Attio?
A: Yes. It can change stages, amounts and other fields you're allowed to edit. By default it asks before most actions, and you can keep it that way for anything that changes data.
Q: What's the difference between Ask Attio and Attio MCP?
A: Ask Attio is the AI chat inside Attio and needs no setup. Attio MCP connects your workspace to an outside AI app, so you can use Attio together with your other tools.
Q: Can Attio MCP send emails?
A: No. It can find and read emails that are synced to Attio, and your AI app can write a draft from them. You send it from your own mailbox.
```

```cta
Ask Claude or ChatGPT about your own deals. Start free in Omniscient with the CRM and 25 contacts, then add MCP with Starter.
```
