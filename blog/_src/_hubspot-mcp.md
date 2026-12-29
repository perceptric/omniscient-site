---
title: "HubSpot MCP: Features, Setup and Best Alternatives"
slug: hubspot-mcp
target_keyword: "hubspot mcp"
meta_description: "What HubSpot MCP does in Claude, ChatGPT, Gemini and Copilot, how to approve and set it up, its limits, prompts to copy and four CRM alternatives with MCP."
type: how-to
topic: crm
updated: 2026-12-27
summary: "What HubSpot's MCP server can read and change in each AI app, how a Super Admin sets it up, where it stops, and four alternatives."
---

# HubSpot MCP: Features, Setup and Best Alternatives

HubSpot MCP lets AI apps read and update your HubSpot data. You use it through a ready-made connector for Claude, ChatGPT or Gemini, an agent for Microsoft Copilot, or by connecting another AI app to HubSpot's MCP server. It's included in every HubSpot plan.

The connectors don't all do the same things, though. Gemini can only read. Claude and ChatGPT can change records, but only 10 at a time. None of them can delete. In this guide, we cover what each one does, how to set it up, eight prompts for HubSpot data and four alternatives if HubSpot isn't the right CRM for you.

```callout
Everything about HubSpot here comes from its own help center and website, read on December 27, 2026.
```

## What is HubSpot MCP?

**HubSpot MCP is a server that gives AI apps access to your HubSpot data through the Model Context Protocol, an open standard for connecting AI to other software.**

HubSpot runs the server, so there's nothing to host. It also powers HubSpot's own connectors. When you ask Claude about a deal, Claude calls the server, the server checks your HubSpot permissions, and the record comes back.

Most people only need a connector. The server itself is for teams that build their own agents or use an AI app without a HubSpot connector. HubSpot explains that part in its developer documentation.

## What can HubSpot MCP do in each AI app?

This is the biggest source of confusion, so check your AI app first:

| | Claude | ChatGPT | Gemini | Copilot |
|---|---|---|---|---|
| Read records | Yes | Yes | Contacts, companies, deals | Yes |
| Create and update | Yes | Yes | No | Yes |
| Delete | No | No | No | No |
| Who approves it | HubSpot Super Admin | HubSpot Super Admin | Google Workspace admin | Microsoft 365 admin, then HubSpot admin |

Claude and ChatGPT go furthest. In Claude, the connector covers:

- **Sales:** contacts, companies, deals, tasks and notes, with the history of emails, calls and meetings.
- **Service:** tickets and conversations from the inbox and help desk.
- **Marketing:** campaigns, marketing emails, landing pages and blog posts.
- **Reports:** single-object and custom reports that you can create and save.

It also draws charts from your data in the chat, which is useful before a meeting.

### The HubSpot Sales Plugin for Claude

HubSpot offers a [plugin for Claude](https://www.hubspot.com/claude) with ready-made skills on top of the connector. They cover the jobs a rep repeats each day: a brief before a call, a morning summary, a follow-up draft, a debrief after a call and a check for stalled deals. If you're new to this, start with the plugin. You get useful results before you've learned to write prompts.

## How to set up HubSpot MCP

There are two parts. A Super Admin approves the connector once, and then each person connects their own account.

![How to set up HubSpot MCP in four steps: a Super Admin approves the connector, chooses which data it may use, each person signs in with their own HubSpot login, and write tools are set to ask first](/assets/blog/hubspot-mcp/setup.svg)

### 1. Approve the connector

Super Admins and people with App Marketplace access can connect without approval. For everyone else, a Super Admin approves the connector first. During approval, they choose which data it may use and who may install it.

Think about two choices here. Conversations from the inbox may contain private messages, and access to them depends on a permission only Super Admins have. If your account stores Sensitive Data, the connector can be given read-only access to it, but only if a Super Admin turns that on.

### 2. Connect it to Claude

```steps
1. Open the settings: Click your profile icon, then Settings, then Customize.
2. Find HubSpot: Search for HubSpot and click Connect.
3. Choose permissions: Sign in to HubSpot, select what to allow and click Connect app.
4. Turn it on: In a chat, click +, then Connectors, and switch HubSpot on.
5. Set it to ask first: In the connector's tool settings, set Write tools to Needs Approval.
```

HubSpot says you need a paid Claude plan for this. The connector works in Claude on the web, on the desktop and on mobile.

### 3. Or connect it to ChatGPT

Open Plugins in ChatGPT, search for HubSpot and click Install plugin. Continue to HubSpot, choose your permissions and click Connect App. HubSpot has a [step-by-step guide](https://knowledge.hubspot.com/integrations/connect-your-hubspot-account-to-chatgpt).

### 4. Test it with one record

Ask for something you can check: "Show me my active deals by name, amount and stage, sorted by close date." Compare it with HubSpot. Then update a single record before you try ten.

## 8 prompts for HubSpot MCP

These use things HubSpot stores that many CRMs don't. Change the words in brackets:

1. "How long did contacts spend in each lifecycle stage last quarter? Show it as a chart."
2. "Which campaign brought in the most revenue last month?"
3. "Which marketing email subject lines got the most clicks last month?"
4. "Give me the full conversation history with [contact] across email, chat and calls. What are they waiting for?"
5. "List the open tickets for [company]. Is there anything I should know before I call them about renewal?"
6. "Create a follow-up task for each contact who opened my email this week. Show me the list first."
7. "Move [deal] to [stage] and add a note with the reason: [reason]."
8. "What are the most common questions in our help desk this month?"

Prompt 5 shows where HubSpot is strong. Sales and support share a database, so a rep can see an unhappy customer before asking for a renewal.

## What are the limits of HubSpot MCP?

- **Ten records at a time.** A bulk change to 300 contacts would take 30 rounds. Use an import or a workflow in HubSpot instead.
- **No deleting.** You also can't ask it to remove a phone number from a contact.
- **One HubSpot account at a time.** An agency with several clients has to disconnect and reconnect to switch.
- **Some saved reports don't open.** If a report uses data with property-level permissions, you'll see an error. HubSpot calls this a known limitation, so open the report in HubSpot.
- **Some report types can't be created.** Web analytics, attribution and journey reports aren't supported.
- **Drafts are mostly hidden.** For pages and posts, the connector reads published content. For drafts, it sees only basic details.

Every change is recorded in HubSpot's audit log under both the person and the connector. This makes it easy to find out later who changed a deal.

### Is your HubSpot data used for training?

It depends on the AI app. According to [HubSpot's FAQ](https://knowledge.hubspot.com/integrations/frequently-asked-questions-ai-connectors):

- **Claude:** Not used, except in cases such as giving feedback or opting in.
- **ChatGPT:** Not used on Business, Enterprise and Education plans. On personal plans, you can opt out.
- **Gemini and Copilot:** Not used.

HubSpot itself may collect short summaries of what was asked and whether it worked, with names made anonymous.

## Best alternatives to HubSpot MCP

HubSpot's server is a good reason to stay if you already use HubSpot for marketing. If you mainly need a sales CRM, these four also have an official MCP server:

```tools
Name | Domain | What it is | Starting price | Best for
Omniscient | tryomniscient.com | An agentic CRM for the whole sales motion | [$39 per seat a month, billed yearly](/pricing/) | B2B sales teams that want leads, outreach and records in one place
Attio | attio.com | A CRM with a flexible data model | [$0 for up to three seats](https://attio.com/pricing) | Teams with their own record types
Pipedrive | pipedrive.com | A visual sales CRM | [See Pipedrive's pricing](https://www.pipedrive.com/en/pricing) | Teams that want a simple pipeline
Close | close.com | A CRM with calling built in | [$9 a month for one user, billed yearly](https://www.close.com/pricing) | Teams that sell by phone
```

### 1. Omniscient

[Omniscient](/) finds leads, sends outreach from your own mailbox and keeps deals current. Its [MCP server](/product/mcp/) is on every plan and works with Claude, ChatGPT and Cursor. You can make the connection read only, which is a simple way to begin.

The bigger difference is what the AI can read. Omniscient saves each email and meeting on the right record and keeps the customer's words behind each fact:

![The Lumen Health record in Omniscient with a brief and three facts ringed, each with the customer's own words behind it](/assets/blog/product/company-record.webp "Facts with the sentence they came from")

It has no bulk marketing email, no landing pages and no help desk. If those run your business, stay with HubSpot. If you do want to move, Omniscient has an import from HubSpot.

The Chrome extension shows the same history in your browser. Open a company's website or LinkedIn page, and its record appears beside it.

![A company's record in the Omniscient side panel, next to the company's own page](/assets/blog/product/extension-company.webp "A company's record, next to its page")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=hubspot-mcp&start=crm
```

### 2. Attio

Attio lets you design your own records, and its server works with them. It's on every plan and in the directories of Claude and ChatGPT. On the Ultra plan, an AI app can query your data with SQL. It has fewer marketing tools than HubSpot. Our [Attio vs HubSpot](/blog/attio-vs-hubspot/) comparison goes through the details.

### 3. Pipedrive

Pipedrive's server is on every plan, with a token limit that depends on the plan. Actions are saved in its change log, and it has ready-made Skills for sales tasks. Choose it if your team wants a simple pipeline and little else.

### 4. Close

Close asks you to pick read, write safe or write destructive when you connect. That gives you more control at sign-in than most CRMs, but the highest level does allow deleting. It fits teams that spend their day on the phone.

## Should you use HubSpot MCP?

If your data is in HubSpot, yes. It's included, it follows your permissions and it leaves a clear log. Start with one rep and one manager, keep approval on for changes, and see which questions they ask twice. Those are the ones to teach the rest of the team.

```graphic
kind: rows
# Stay with HubSpot, or look around?
Marketing emails and landing pages | [+ Stay] | Claude can work on them through the connector
Sales and support share customers | [+ Stay] | Tickets and deals sit in one database
You mainly need leads and outreach | [= Compare] | Omniscient has both in the CRM
Your reps call all day | [= Compare] | Close has calling built in
```

If you keep asking questions HubSpot can't answer because nobody logged the call, the connector isn't the problem. You'll get more from a CRM that records conversations on its own. For more options, see our [HubSpot alternatives](/blog/hubspot-crm-alternatives/) and [Omniscient vs HubSpot](/blog/omniscient-vs-hubspot/).

```faq
Q: Does HubSpot have an MCP server?
A: Yes. HubSpot runs an MCP server that also powers its connectors for AI apps. Most people use the ready-made connectors for Claude, ChatGPT and Gemini, or the agent for Copilot.
Q: Is HubSpot MCP free?
A: The connectors are available on every HubSpot plan, including the free one. You may need a paid plan for the AI app. HubSpot's guide asks for a paid Claude plan, for example.
Q: Can Claude update HubSpot?
A: Yes. Claude can create and update records and log notes and tasks, up to 10 records at a time. Set Write tools to Needs Approval, so you see each change before it's saved.
Q: Can HubSpot MCP delete contacts?
A: No. HubSpot's connectors don't support deleting, and they can't clear a single field either.
Q: Can I connect several HubSpot accounts?
A: Not at the same time. One AI account connects to one HubSpot account. To switch, disconnect and connect the other one.
```

```cta
Want a sales CRM that AI apps can read from day one? Try Omniscient free for 14 days.
```
