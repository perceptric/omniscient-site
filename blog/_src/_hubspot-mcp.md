---
title: "HubSpot MCP: Features, Setup and Best Alternatives"
slug: hubspot-mcp
target_keyword: "hubspot mcp"
meta_description: "What HubSpot MCP does in Claude, ChatGPT, Gemini and Copilot, how to approve and set it up, its limits, prompts to copy and four CRM alternatives with MCP."
type: how-to
topic: crm
updated: 2026-12-30
summary: "What HubSpot's MCP server can read and change in each AI app, how a Super Admin sets it up, where it stops, and four alternatives."
---

# HubSpot MCP: Features, Setup and Best Alternatives

HubSpot MCP lets AI apps read and update your HubSpot data. You use it through a ready-made connector for Claude, ChatGPT or Gemini, an agent for Microsoft Copilot, or by connecting another AI app to HubSpot's MCP server. It's included in every HubSpot plan.

The connectors differ in what they can do. Gemini can only read, while Claude, ChatGPT and Copilot can also change up to 10 records at a time. None of them can delete. This guide shows you what each one covers, how to set it up and eight prompts to try. It also reviews four alternatives, in case HubSpot isn't the right CRM for you.

```callout
The HubSpot details in this guide come from its own help center and website, read on December 27, 2026.
```

## What is HubSpot MCP?

**HubSpot MCP is a server that gives AI apps access to your HubSpot data through the Model Context Protocol, an open standard for connecting AI to other software.**

HubSpot runs the server, so there's nothing to host. It also powers HubSpot's own connectors. When you ask Claude about a deal, Claude calls the server, the server checks your HubSpot permissions, and the record comes back.

If you use one of those AI apps, the connector is all you need. Connecting to the server directly is for teams that build their own agents, or that use an AI app without a HubSpot connector. HubSpot explains that part in its developer documentation.

## What can HubSpot MCP do in each AI app?

What you can do depends on the AI app you use, so check yours first:

| | Claude | ChatGPT | Gemini | Copilot |
|---|---|---|---|---|
| Read records | Yes | Yes | Contacts, companies, deals | Yes |
| Create and update | Yes | Yes | No | Yes |
| Delete | No | No | No | No |
| Who approves it | HubSpot Super Admin | HubSpot Super Admin | Google Workspace admin | Microsoft 365 admin, then HubSpot admin |

Claude, ChatGPT and Copilot can all read, create and update. As an example of the range, the connector for Claude covers:

- **Sales:** contacts, companies, deals, tasks and notes, with the history of emails, calls and meetings.
- **Service:** tickets and conversations from the inbox and help desk.
- **Marketing:** campaigns, marketing emails, landing pages and blog posts.
- **Reports:** single-object and custom reports that you can create and save.

It also draws charts from your data in the chat, which is useful before a meeting.

### The HubSpot Sales Plugin for Claude

HubSpot offers a [plugin for Claude](https://www.hubspot.com/claude) with ready-made skills on top of the connector. They cover the jobs a rep repeats each day: a brief before a call, a morning summary, a follow-up draft, a debrief after a call and a check for stalled deals. If you're new to this, start with the plugin, because you'll get useful results without having to write your own prompts.

## How to set up HubSpot MCP

There are two parts. A Super Admin approves the connector once, and then each person connects their own account.

![How to set up HubSpot MCP in four steps: a Super Admin approves the connector, chooses which data it may use, each person signs in with their own HubSpot login, and write tools are set to ask first](/assets/blog/hubspot-mcp/setup.svg)

### 1. Approve the connector

Super Admins and people with App Marketplace access can connect without approval. For everyone else, a Super Admin approves the connector first. During approval, they choose which data it may use and who may install it.

Two choices deserve some thought. Conversations from the inbox may contain private messages, and access to them depends on a permission only Super Admins have. If your account stores Sensitive Data, the connector can be given read-only access to it, but only if a Super Admin turns that on.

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

These prompts make use of HubSpot's marketing, sales and support data together. Replace the words in brackets with your own:

1. "How long did contacts spend in each lifecycle stage last quarter? Show it as a chart."
2. "Which campaign brought in the most revenue last month?"
3. "Which marketing email subject lines got the most clicks last month?"
4. "Give me the full conversation history with [contact] across email, chat and calls. What are they waiting for?"
5. "List the open tickets for [company]. What needs to be settled before our call about the renewal?"
6. "Create a follow-up task for each contact who opened my email this week. Show me the list first."
7. "Move [deal] to [stage] and add a note with the reason: [reason]."
8. "What are the most common questions in our help desk this month?"

Prompt 5 shows where HubSpot is strong. Sales and support share a database, so a rep can see an unhappy customer before asking for a renewal.

## What are the limits of HubSpot MCP?

- **Ten records at a time.** A bulk change to 300 contacts would take 30 rounds, so an import or a workflow in HubSpot is faster.
- **No deleting.** This includes single details, such as a phone number on a contact.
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

If you already use HubSpot for marketing, its server is a good reason to stay. If you mainly need a sales CRM, these four also have an official MCP server:

```tools
Name | Domain | What it is | Starting price | Best for
Omniscient | tryomniscient.com | An agentic CRM for the whole sales motion | [From $19 a month for the whole team](/pricing/) | B2B sales teams that want leads, outreach and records in one place
Attio | attio.com | A CRM with a flexible data model | [$0 for up to three seats](https://attio.com/pricing) | Teams with their own record types
Pipedrive | pipedrive.com | A visual sales CRM | [See Pipedrive's pricing](https://www.pipedrive.com/en/pricing) | Teams that want a simple pipeline
Close | close.com | A CRM with calling built in | [$9 a month for one user, billed yearly](https://www.close.com/pricing) | Teams that sell by phone
```

### 1. Omniscient

- **Best for:** B2B sales teams that want lead finding, outreach and deals in one CRM that Claude, ChatGPT and Cursor can use
- **Pricing:** [From $19 a month](/pricing/) for the whole team, MCP included. Growth is $69, and the AI agent is $20 a month for each person who uses it

[Omniscient](/) is an agentic CRM for B2B teams. It keeps companies, people and deals, finds new leads, sends outreach from your own mailbox, and has an AI agent called Otto for notes, drafts and deal updates. Its [MCP server](/product/mcp/) has more than 80 tools, so an AI app can do most of what you'd do in the CRM itself.

Compared with HubSpot, it covers sales only. There are no tickets, landing pages or campaigns for Claude to read.

#### Connecting Claude, ChatGPT or Cursor

There's one address for every app: `https://app.tryomniscient.com/api/mcp`. You paste it in the AI app's connector settings and sign in to Omniscient. An approval page then lists what the connection may do, and you press **Allow**.

![Omniscient's approval page for connecting Claude, listing search and read, add and update records, and add notes, with an Allow button](/assets/blog/product/connect-claude.webp "Each permission is listed before you press Allow")

Switches set what the connection may read and what it may change. A sales manager could start with reading only, ask for "every open deal over $20,000 with no meeting booked", and compare the answer with the pipeline before turning on changes.

#### Updating many records from one chat

HubSpot's connector works on 10 records at a time. Omniscient's takes up to 100 at once. Say 60 companies on your list need a new owner because a rep has changed territory. You can ask Claude to list them first, check the names, and then have it make the change in one round. Otherwise you can tick the same rows on the Companies screen and use bulk edit.

There are limits here as well: 600 calls a minute, and 20 emails an hour sent through the connection.

#### Answers with the customer's own words

An AI app can only repeat what the CRM holds. Omniscient reads connected inboxes and files each email on the right company and deal. Otto then lists the facts that matter, each with its sentence.

In the record below, a next step says to send pricing for 80 more seats by Friday. Under it is what the customer wrote: "if we can have the pricing by Friday we can get it on the agenda". When you ask Claude, "What is Lumen Health waiting for?", it can give you the request and the quote.

![The Lumen Health record in Omniscient with a brief and three facts ringed, each with the customer's own words behind it](/assets/blog/product/company-record.webp "A next step, a date and an open question, each with its sentence")

#### Trying it with your HubSpot data

Under Settings, Imports, you press **Connect HubSpot**. The import brings companies, people, pipelines with their stages, deals and notes. It only reads from HubSpot, so you can keep both while you compare the answers Claude gives from each one.

![The Imports page in Omniscient with HubSpot selected, a Connect HubSpot button and two finished imports](/assets/blog/product/import-hubspot.webp "A finished HubSpot import shows how many accounts, opportunities and notes came over")

Here are Omniscient's main features for a team that works from an AI app:

- **MCP server (Starter):** more than 80 tools for reading and changing records, notes and emails
- **Email and calendar sync (Starter):** up to a year of past Gmail or Outlook mail, with 1 inbox on Starter and 3 on Growth
- **Lead finding (free):** one list that follows your ideal customer, with 25 verified contacts in total on Free, 100 a month on Starter and 1,000 on Growth. More lists, typed to Otto as a sentence, need the AI add-on
- **Outreach (Starter):** unlimited emails from your own mailbox, which stop when someone replies or books
- **Chrome extension (free):** a person's or company's record beside LinkedIn, Gmail and company websites
- **Ask Otto (AI add-on):** the same kind of question, typed or by voice
- **Call notes (AI add-on):** from Zoom, Google Meet and Teams transcripts, so Claude can also use what was said on calls
- **Audit log (Starter):** who changed what, and when

**Pros**

- **MCP from $19 a month:** One price covers the whole team, so adding a rep to the connection doesn't raise the bill.
- **Up to 100 records at once:** A change to a long list takes fewer rounds than HubSpot's 10 at a time.
- **Leads and outreach included:** You can find buyers and email them without adding another tool.
- **Import from HubSpot:** Companies, people, deals and notes come over through a direct connection.

**Cons**

- **No marketing or support tools:** It has no bulk marketing email, no landing pages and no help desk, so it can't replace all of HubSpot.
- **MCP isn't on the free plan:** HubSpot and Attio let you connect an AI app for free. Omniscient's free plan has the CRM, the Chrome extension and one lead list with 25 contacts.
- **Otto and call notes cost extra:** They're an add-on at $20 a month for each person who uses them. You don't need it to use Claude with your records.
- **Three inboxes at most:** Growth connects 3 for the whole team, so in a team of five, two people's emails won't be there to ask about.

Choose Omniscient if sales is your main use for a CRM and you want lead finding in the same place. Stay with HubSpot if marketing emails or tickets run your business. Pick Attio if your data needs unusual record types, or Close if your reps are on the phone all day. Five people pay $69 a month on Growth and connect their own Claude or ChatGPT, or $169 with Otto for everyone. That's a little less than Attio Plus, at $180, and much less than Attio Pro, at $416.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=hubspot-mcp&start=crm
```

### 2. Attio

Attio is a CRM you can shape around your own business. It builds contact and company records from your email and calendar, and from the Pro plan you can add record types of your own, such as projects or partners. Its MCP server works with those records too, and it's listed in the directories of Claude and ChatGPT.

**Pros**

- **MCP on the free plan:** Up to three people can connect an AI app without paying for the CRM.
- **Flexible records:** The AI app reads the same custom records your team sees.
- **SQL access on Ultra:** An AI app can query your data directly, which helps with detailed reports.

**Cons**

- **Fewer marketing tools than HubSpot:** You'd need a separate product for landing pages and campaigns.
- **Custom objects start on Pro:** That's $100 a month with one seat, then $79 per extra seat, billed yearly.

Attio suits teams whose data doesn't fit the usual contacts, companies and deals. Five people pay $180 a month on Plus or $416 on Pro, billed yearly. Our [Attio vs HubSpot](/blog/attio-vs-hubspot/) comparison goes through the details.

### 3. Pipedrive

Pipedrive is a sales CRM built around a visual pipeline, where you drag deals from one stage to the next. Its MCP server lets an AI app read and update those deals, and it comes with ready-made Skills for sales tasks.

**Pros**

- **MCP on every plan:** You don't need an upgrade to connect an AI app.
- **A record of AI changes:** Actions are saved in the change log, so you can check them later.
- **No limit on contacts:** Your list can grow without a contact fee.

**Cons**

- **Token limits by plan:** How much you can use the server depends on your plan, so check the limit if your whole team will use it.
- **Email sync starts on Growth:** On Lite, the AI app won't find emails unless someone logs them by hand.

It's a good choice if your team wants a clear pipeline and doesn't need marketing or support in the same system. What five people pay depends on the plan, so compare the current prices on [Pipedrive's pricing page](https://www.pipedrive.com/en/pricing).

### 4. Close

Close is a CRM for teams that sell by phone, with calling and texting built in. When you connect its MCP server, you choose one of three access levels: read, write safe or write destructive. That lets you decide how much the AI app may do before it sees any data.

**Pros**

- **Clear access levels:** You can allow updates while still blocking the most serious changes.
- **Calling on every plan:** You don't need a separate phone system.
- **MCP on every plan:** That includes Solo, at $9 a month for one user, billed yearly.

**Cons**

- **The highest level allows deleting:** HubSpot's connectors don't, so choose write safe unless you need more.
- **Calls and texts cost extra:** They're billed on top of every plan.

Choose Close if your reps spend most of the day on calls. Teams that mostly email have less reason to. Five people pay $175 a month on Essentials, billed yearly, plus usage.

## Should you use HubSpot MCP?

If your data is already in HubSpot, it's well worth trying. It's included in your plan, it follows your permissions and it leaves a clear log. Start with one rep and one manager, and keep approval on for changes. After a couple of weeks, share the prompts they use most often with the rest of the team.

```graphic
kind: rows
# Stay with HubSpot, or look around?
Marketing emails and landing pages | [+ Stay] | Claude can work on them through the connector
Sales and support share customers | [+ Stay] | Tickets and deals sit in one database
You mainly need leads and outreach | [= Compare] | Omniscient finds people with work emails and sends the outreach
Your reps call all day | [= Compare] | Close has calling built in
```

Remember that the connector can only find what's in HubSpot. If answers are often incomplete, check whether calls and emails are being logged before you look at other tools. When you're ready to compare, see our [HubSpot alternatives](/blog/hubspot-crm-alternatives/) and [Omniscient vs HubSpot](/blog/omniscient-vs-hubspot/). Whichever you choose, try one prompt before your next meeting and see how much preparation it saves you.

```faq
Q: Does HubSpot have an MCP server?
A: Yes. HubSpot runs an MCP server that also powers its connectors for AI apps. You can use the ready-made connectors for Claude, ChatGPT and Gemini, or the agent for Copilot.
Q: Is HubSpot MCP free?
A: The connectors are available on every HubSpot plan, including the free one. You may need a paid plan for the AI app. HubSpot's guide asks for a paid Claude plan, for example.
Q: Can Claude update HubSpot?
A: Yes. Claude can create and update records and log notes and tasks, up to 10 records at a time. Set Write tools to Needs Approval, so you see each change before it's saved.
Q: Can HubSpot MCP delete contacts?
A: No. HubSpot's connectors don't support deleting, and they can't clear a single field either.
Q: Can you connect several HubSpot accounts?
A: Not at the same time. One AI account connects to one HubSpot account. To switch, disconnect and connect the other one.
```

```cta
Import your HubSpot deals into Omniscient, connect Claude, and ask both CRMs the same question.
```
