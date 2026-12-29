---
title: "Attio MCP: Features, Setup and Best Alternatives"
slug: attio-mcp
target_keyword: "attio mcp"
meta_description: "Set up Attio MCP in Claude, ChatGPT or Cursor in a few minutes, see what its tools can do, try ten useful prompts and compare four CRMs that offer the same."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to connect Attio to Claude, ChatGPT or Cursor, what the AI can do once it's in, and which prompts to try first."
---

# Attio MCP: Features, Setup and Best Alternatives

Attio is a flexible CRM, which is a nice way of saying that everyone builds it differently. Your deals might live in a pipeline called "New business", your partners in a list, and your investors in an object somebody added on a quiet Friday.

That's great until you want a quick answer and have to remember where it is.

Attio MCP lets you ask instead. You connect Attio to Claude, ChatGPT or Cursor once, and from then on you can type "what did we promise Brightline last month?" and get the answer from your own workspace. It can also do the filing: notes, tasks, stage changes, even new views.

This guide shows how to set it up, what it can touch, and the prompts that are worth your time in the first week.

**To set up Attio MCP, search for Attio in your AI app's connector list, connect it and sign in with your Attio account. For any other app, add `https://mcp.attio.com/mcp` as a remote MCP server. It works on every Attio plan, and the AI can only see what you can see.**

## What Is Attio MCP?

Attio MCP is a server, run by Attio, that gives AI apps a set of tools for your workspace. MCP stands for Model Context Protocol, the open standard that Claude, ChatGPT, Cursor and others use to talk to outside software.

You never deal with the server itself. You type a request, the AI picks the right tool, and Attio checks that you're allowed to do it. Here's the whole trip:

![How Attio MCP works: you ask in plain words, the AI app picks a tool, Attio checks your permissions, and the answer or change comes back](/assets/blog/attio-mcp/how-it-works.svg)

One thing people mix up. Attio also has **Ask Attio**, its own AI chat inside the CRM. That one needs no setup, so if all your questions are about Attio and you're already in Attio, use it. MCP earns its place when you want to combine Attio with something else, like your inbox, Slack or a spreadsheet.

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

There's no API key to create or store. If you belong to two Attio workspaces, take a second look at the sign-in page, since that's where you choose which one the AI gets.

### Check that it worked

Attio suggests starting with a harmless question:

> Which Attio workspace am I connected to, and what access level do I have?

If the answer names the wrong workspace, disconnect, connect again and pick the other one. Then ask about a company you know well. You'll spot a wrong answer right away.

## What Can Attio MCP Do?

Quite a lot, and more than most people expect. Attio publishes the full tool list, and it falls into these groups:

| Area | What the AI can do |
|---|---|
| Records | Search, create, update and merge people, companies, deals and custom objects |
| Lists and views | Add records to lists, move entries, create or delete saved views |
| Notes, comments and tasks | Write them, search them by topic, assign tasks with a due date |
| Emails | Search synced emails and read them in full |
| Meetings and calls | Find meetings, search call recordings and read transcripts |
| Data model | Create objects, lists and fields, and link them together |
| Reports | Count and total records, such as open deals by stage |

The search by topic is the part to try first. A normal CRM search needs the right word. This one finds notes where a customer worried about price even if nobody typed "price".

Two limits to know about. Attio MCP **doesn't write or send email**. The AI drafts it in your chat, and you copy it over or connect your mailbox to the AI app as well. And the tool for running SQL queries isn't on every Attio plan.

## 10 Attio MCP Prompts to Start With

Imagine you sell software to logistics companies. You have around 40 open deals, two colleagues and a Monday meeting that always runs long. These are the prompts you'd reach for.

**To look something up**

1. "Summarize everything we know about [company]: people, emails, calls and open tasks."
2. "Find the notes and calls from this quarter where someone worried about moving their old data."
3. "Who have we spoken to at [company], and who did we speak to last?"

**To keep the pipeline honest**

4. "List open deals with no close date or no owner."
5. "Which deals have been in the same stage for more than a month? Sort them by value."
6. "Count open deals by stage and give me the total value of each."

**To save typing**

7. "Read my last call with [company]. Write a note with their questions and our answers, and show it to me before you save it."
8. "Create a task for me to call [name] on Thursday about the pilot."
9. "I met [name] from [company] today. Add both if we don't have them, and note that they're comparing three tools."

**To tidy up**

10. "Create a view of companies in Germany that we haven't emailed in 60 days."

Number 5 is the one for your Monday meeting. Read it out loud at the start and the meeting gets shorter by itself.

A small tip: name the deal stage or the list exactly as it's written in Attio. If you're not sure, ask the AI to list the options first. It guesses far less that way.

## What Should You Let It Change?

By default, your AI app asks you before it uses most of Attio's tools. You can relax that in the app's settings, tool by tool.

A sensible split looks like this:

```graphic
kind: rows
# Which Attio tools to allow without asking
Search and read | [= Allow] | It only looks, and it asks constantly if you don't
Notes and tasks | [= Ask first] | Easy to fix, but your team reads them
Stages and amounts | [= Ask first] | They feed your forecast
Merge records | [- Always ask] | Two records become one new record
Fields, lists and views | [- Always ask] | Your whole team works in them
```

That last row deserves a second of thought. When the AI deletes a view, it's gone for everybody in the workspace, although the records in it stay. And "add a field for region" typed by three people on the same day gets you three fields.

So agree on who may change the setup. Everyone else can ask, search and log to their heart's content.

## Common Problems

- **You can't find Attio in the list.** On a company plan for Claude or ChatGPT, an admin usually has to enable it.
- **It can't see a deal your colleague can see.** The AI has your permissions and nothing more. Check whether you can open the deal in Attio yourself.
- **You get a rate limit error.** Attio limits calls per workspace, for example 25 changes a second. Normal chats stay far below that. A big cleanup might not, so ask the AI to go slower or work in smaller batches.
- **The answer is thin.** The AI can only read what's in Attio. If nobody has synced their mailbox, there are no emails to find.

## 4 Attio MCP Alternatives

If you're happy in Attio, stay there. Its MCP server is one of the most complete we've read about, and it's on the free plan too.

If you're still choosing a CRM, these four connect to AI apps as well:

```tools
Omniscient | tryomniscient.com | An agentic CRM that runs your whole sales motion, from finding leads to closing deals, on one shared memory | [from $39 per seat a month, billed yearly](/pricing/) | B2B teams that want one CRM for the whole sales motion
HubSpot | hubspot.com | A CRM with marketing, sales and service tools on one database | [See pricing](https://www.hubspot.com/pricing/sales) | Teams that send a lot of marketing email
Close | close.com | A sales CRM with calling built in | [See pricing](https://www.close.com/pricing) | Teams that sell by phone
folk | folk.app | A light CRM for contacts and relationships | [See pricing](https://www.folk.app/pricing) | Agencies and small teams
```

**[Omniscient](/)** is our product, so take this with the usual pinch of salt. It [connects to Claude, ChatGPT and Cursor](/product/mcp/) on every plan, as read only or as read and write. An owner or admin approves the connection. What it adds is the work before the question: it finds leads on every plan. On Pro, at $139 a seat, it also writes up your Zoom, Google Meet and Teams calls, and suggests the stage and next step with the customer's words next to them. Its MCP tools are fewer and simpler than Attio's, so if you want an AI to redesign your data model from a chat, Attio is the better pick.

![Suggested updates on a deal in Omniscient: a new close date and next step, each with buttons to accept or dismiss](/assets/blog/product/suggested-updates.webp "The deal, updated from what the customer said")

**HubSpot** has ready-made connectors for Claude and ChatGPT on every plan, and they can't delete records. Choose it when marketing and sales share one database.

**Close** lets you pick how much the AI may do when you connect: read, make safe changes, or make destructive ones too. It suits teams that call all day.

**folk** has its own server address and suits people who think in relationships more than in deals.

Omniscient also has a Chrome extension that shows a person's record beside LinkedIn, Gmail, or a company website.

![A person's full record in the Omniscient side panel, next to their LinkedIn profile](/assets/blog/product/extension-record.webp "Deals, emails, and notes next to a profile")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=attio-mcp&start=crm
```

## Conclusion

Attio MCP takes a few minutes to connect, costs nothing extra on Attio's side and does more than look things up. Start with reading only, run the "same stage for more than a month" prompt before your next pipeline meeting, and let it write notes once you trust it.

If you're not sold on Attio itself yet, our [Attio review](/blog/attio-review/) covers the rest of the product, and [Attio alternatives](/blog/attio-alternatives/) has more options.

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
Want a CRM that writes up the call before you ask about it? Try Omniscient free for 14 days.
```
