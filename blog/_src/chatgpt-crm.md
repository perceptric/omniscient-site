---
title: "How to Use ChatGPT With Your CRM? (2027)"
slug: chatgpt-crm
target_keyword: "chatgpt crm"
meta_description: "Connect ChatGPT to HubSpot, Attio, Pipedrive, Close, folk or Omniscient. Follow the setup steps for each CRM, then copy 10 prompts for deals, calls and data."
type: how-to
topic: crm
summary: "How to connect ChatGPT to six popular CRMs, 10 prompts to copy, and the settings to check so your customer data stays safe."
published: 2026-12-28
updated: 2026-12-30
---

# How to Use ChatGPT With Your CRM? (2027)

When ChatGPT is connected to your CRM, you can ask questions such as "Which of my deals close this month?" or "What did we promise this customer?" and get answers from your real records. There's no need to export a list and paste it into the chat, and the information is current each time you ask.

This guide shows you how to connect ChatGPT to HubSpot, Attio, Pipedrive, Close, folk and Omniscient. You'll also get 10 prompts to copy, the settings to check before your whole team connects, and advice on which jobs are better left to the CRM itself.

For most CRMs, setup is short: find the CRM in ChatGPT's plugin directory, sign in, and choose what ChatGPT may do.

```callout
These steps come from each company's own help pages, read on December 27, 2026. ChatGPT's menus change often, so if a guide says "Plugins" you may see "Apps" instead.
```

## What can ChatGPT do with your CRM?

ChatGPT can look up records, sum up the history with a customer, write messages, and create or update records. What it may do depends on what your CRM allows and on your own permissions there.

The connection uses MCP, short for Model Context Protocol. It's a standard way for a CRM to give an AI app a set of tools, such as "search deals" or "add a note". ChatGPT then picks the right tool for your question, so you can write in plain words.

![How ChatGPT works with your CRM in four steps: you ask in plain words; ChatGPT calls your CRM through its plugin or MCP server; the CRM checks your permissions and sends back live records; you approve any change before it saves](how-it-works.svg "One question, four steps")

It's especially useful for these jobs:

- **Before a call:** It reads your notes, emails and open deals, and writes a one-page brief.
- **After a call:** You paste in rough notes, and it saves a clean version to the right deal.
- **During a pipeline review:** It finds deals with no next step, or deals with no activity in two weeks.
- **For data cleanup:** It lists contacts with no job title, so you can fill them in.

Your CRM still holds the data. ChatGPT gives you another way to reach it.

## Which CRMs work with ChatGPT?

All six CRMs in this guide have an official connection, and it's included on every plan of the first five and on both paid plans of Omniscient. They differ in how you add the connection and in what ChatGPT can change:

| CRM | How you connect | What ChatGPT can change | CRM plan you need |
|---|---|---|---|
| HubSpot | Plugin directory | Create and update records, no deleting | Any plan |
| Attio | Plugin directory | Create and update records | Any plan |
| Pipedrive | Plugin directory or server address | Create and update records | Any plan |
| Close | Plugin directory | You choose: read, write or delete | Any plan |
| folk | Server address | Create and update records | Any plan |
| Omniscient | Server address | You choose: read only, or read and write | Starter or Growth |

If you use a different CRM, search for it in ChatGPT's plugin directory first. If it isn't there, look for "MCP" in your CRM's help center, since some CRMs offer a server address without a plugin.

## How to connect ChatGPT to your CRM

There are two ways to connect. A plugin takes a few clicks. A server address takes a little longer, because you first turn on a setting in ChatGPT called developer mode.

![Two ways to connect ChatGPT to a CRM. A plugin suits HubSpot, Attio and Close: search, connect and sign in. A server address suits folk and Omniscient: turn on developer mode, paste the address, then sign in](ways-to-connect.svg "Start with the plugin directory")

### HubSpot

HubSpot's connector works on every plan, including the free one. If you don't have permission to install apps, a Super Admin has to approve it first, so it's worth asking before you start.

```steps
1. Open the directory: In ChatGPT's left sidebar, click Plugins, then search for HubSpot.
2. Install it: Click Install plugin, then Continue to HubSpot.
3. Sign in: Log in and choose the HubSpot account you want to use.
4. Pick permissions: Select what ChatGPT may see and change, then click Connect App.
```

Here's what to know once it's connected:

- ChatGPT can create or update 10 records at a time, so large updates are better done in HubSpot itself
- It can't delete anything
- Including the word "HubSpot" in your prompt turns the connector on

[HubSpot's guide](https://knowledge.hubspot.com/integrations/connect-your-hubspot-account-to-chatgpt) lists everything the connector can access.

### Attio

To connect Attio, open Apps in ChatGPT, search for Attio and click Connect. Then sign in, pick your workspace and click Confirm. ChatGPT gets the same access you have, so it only sees records you can already open.

The [Attio plugin](https://attio.com/apps/chatgpt) also comes with ready-made skills, which save you from writing your own prompts for common jobs:

- Meeting prep
- Pipeline reviews
- Follow-ups
- `/end-of-day`, which goes through the day's calls and emails and suggests updates for your pipeline

The last one is a good daily habit, because it catches updates while the conversations are still fresh.

### Pipedrive

Pipedrive is in ChatGPT's directory, and its [MCP page](https://www.pipedrive.com/en/features/mcp-server) says every plan is included. Your questions count toward a token limit, which is a cap on how much text the connection can process. The size of the limit depends on your Pipedrive plan.

You can also add it with a server address. For this route, [Pipedrive's ChatGPT guide](https://support.pipedrive.com/en/article/mcp-chatgpt) says you need a Pro, Business, Enterprise or Edu ChatGPT plan:

```steps
1. Turn on developer mode: In ChatGPT's settings, open Security and login, scroll down and enable Developer mode.
2. Create the plugin: Go to Plugins, click +, and name it Pipedrive MCP.
3. Paste the address: In the Connection field, enter https://mcp.pipedrive.ai/mcp and click Create.
4. Approve access: Review the permissions in the Pipedrive window and click Allow and install.
```

### Close

Search for Close in the plugin directory, where it's listed as Close CRM for ChatGPT, and click Connect. After you sign in, [Close asks how much ChatGPT can do](https://help.close.com/integrations/chatgpt):

- **Read:** it can only look at your data
- **Write safe:** it can also create new things, like notes, tasks and email drafts
- **Write destructive:** it can also edit and delete what's already there

Write safe is a sensible choice for most teams. ChatGPT can add a note after your call, but it can't overwrite an existing record by mistake.

If you've been using the older Close CRM GPT, switch to the plugin, because it replaces the GPT.

### folk

folk connects through a server address. In ChatGPT, go to Settings, then Apps, then Advanced settings, and turn on Developer mode. Click Add Connector, enter `https://mcp.folk.app/mcp`, and sign in to folk.

The connection is included in [every folk plan](https://www.folk.app/pricing), so there's nothing extra to buy.

### Omniscient

Omniscient is an agentic CRM for B2B sales teams. It combines a contact database, email and LinkedIn outreach, and a CRM that files your emails and meetings on the right customer. It has its own AI agent, Otto, and it connects to ChatGPT through one address. The connection comes with Starter and Growth:

```steps
1. Turn on developer mode: It's the same ChatGPT setting as for Pipedrive and folk.
2. Paste the address: Add a new connector and enter https://app.tryomniscient.com/api/mcp.
3. Sign in: An owner or admin of your workspace signs in, checks what the connection may do and presses Allow.
4. Choose access: Pick read only, or read and write. You can turn it off at any time.
```

You can copy the address from Omniscient's settings, where it's listed as the MCP server. MCP is the standard that lets an AI app use other tools.

![The MCP server section in Omniscient's settings with the address https://app.tryomniscient.com/api/mcp and a copy button](/assets/blog/product/mcp-address.webp "The address to paste into ChatGPT")

#### What you can ask for

ChatGPT gets more than 80 tools, so it can search, open and update records, add notes, read emails and prepare one to send. Say you have a call with Lumen Health, a clinic group that wants more seats. You could type:

> Using Omniscient, tell me what Lumen Health asked for in the last month, who was involved, and what we still need to send them.

ChatGPT opens the company's record and answers from it. Here's what it finds there: a request for pricing by Friday, a board meeting on the 16th and an open question about sign-on with Okta, each with the customer's own sentence.

![The Lumen Health record in Omniscient with a brief at the top and three facts, each with the customer's own words and how long ago they said them](/assets/blog/product/company-record.webp "The record ChatGPT reads, with the customer's sentence under each fact")

Follow with "Set the amount on their deal to $48,000 and add a note about the board date", and ChatGPT changes the deal in Omniscient. It can update up to 100 records at once, and it can send up to 20 emails an hour.

#### When to use the built-in agent instead

Some jobs are quicker without switching apps. Otto answers the same kind of question inside the CRM, and you can type a search for people who aren't in your records yet. In the example below, someone asked what a customer agreed to, and Otto answered and offered to save the next step.

![Otto answering what Brightline agreed to on the last call, with a card to set the next step and a Confirm button](/assets/blog/product/otto-what-they-agreed.webp "The answer and the change to the deal appear in the same chat")

Here are Omniscient's main features for someone who works from ChatGPT:

- **ChatGPT, Claude and Cursor connection (Starter):** one address, up to 600 calls a minute
- **Email and calendar sync (Starter):** up to a year of Gmail or Outlook history, from 1 inbox on Starter or 3 on Growth
- **Email outreach (Starter):** follow-ups that stop when someone replies, books a meeting or unsubscribes
- **Lead finding (free):** one list that follows your ideal customer, with 100 new contacts a month on Starter and 1,000 on Growth. The AI add-on lets you type other searches to Otto
- **Call notes and deal updates (AI add-on):** from Google Meet, Zoom or Teams transcripts
- **Pipeline, custom fields and views (free):** several pipelines, each with its own stages
- **Chrome extension (free):** a person's record beside their LinkedIn profile or Gmail message

There are limits to plan for. Omniscient isn't in ChatGPT's plugin directory, so setup takes a few more steps than HubSpot or Attio. The free version holds 25 contacts and doesn't include the ChatGPT connection. Growth syncs 3 inboxes at most, so ChatGPT won't see everyone's email on a larger team.

Starter is [$19 a month for the whole team](/pricing/), and Otto adds $20 a month for each person who uses it. If you already have a CRM your team likes, connecting that one is usually easier than moving.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=chatgpt-crm&start=crm
```

## 10 ChatGPT prompts for your CRM

Copy these prompts and replace the words in brackets. The first three are a good place to start, because they only read your data.

**Check the connection**

1. "Which [CRM] workspace is this connected to? Find [company] and tell me what we know about them."

**Look things up**

2. "In [CRM], show my open deals that close this month, sorted by amount. Mark the ones with no next step."
3. "Which of my open deals have had no email or meeting in the last 14 days? List the owner and the last thing that happened."

**Prepare and follow up**

4. "Help me prepare for my meeting with [company] at [time]. Read our notes, emails and open deals, then write a one-page brief. End with three questions to ask."
5. "Here are my notes from today's call with [company]: [notes]. Add a clean summary to the deal. Show it to me before you save it."
6. "Draft a follow-up email to [person]. Use what we agreed on the last call, and keep it under 120 words."

**Find patterns**

7. "Read the notes on the last 10 deals we lost. What reasons come up more than once? Quote the notes."
8. "Which objections about price came up this month, and in which deals?"

**Clean up your data**

9. "Find contacts at [company] with no job title. List them, but don't change anything."
10. "Show me open deals with a close date in the past. Suggest a new date for each and wait for my OK."

Prompt 7 is worth running every few months. Few teams have time to reread the notes on lost deals, and the repeated reasons can show you what to change in your pitch or your pricing.

Prompts 5, 9 and 10 tell ChatGPT to wait before it changes anything. It helps to keep that wording in your own prompts, because a wrong update is easy to make and hard to spot later.

### How to write a better CRM prompt

A clear prompt names the record, the field and the action. Here's the same request written two ways:

```graphic
kind: cols
# The same request, written two ways
col: Vague | [- Guesses]
- "Add Brightline to the CRM"
- Could mean a company, a person or a deal
- May create a duplicate
col: Clear | [+ Works]
+ "Create a deal for Brightline Freight, brightline.io"
+ "Stage: Discovery. Owner: me"
+ "Show me the record before you save it"
```

Adding a website or an email address helps too, because it identifies one exact record. [Attio's guide](https://attio.com/help/reference/how-to-guides/attio-mcp-prompts-and-best-practices), for example, says it lets Attio update the record you already have instead of creating a second one.

## How to keep your CRM data safe in ChatGPT

Your CRM holds names, email addresses and private notes. Before the whole team connects, set aside ten minutes for these checks:

```graphic
kind: rows
# Check these before your team connects
Access | [= Start with read only] | Add write access once you trust the answers
Approvals | [= Ask every time] | HubSpot suggests setting write tools to Needs Approval
Training | [= Turn it off] | On personal plans, look under Settings, Data controls
People | [= Own logins] | Each person signs in, so each sees only what they can open in the CRM
Exit | [= Know the off switch] | You can disconnect from ChatGPT or from the CRM
```

Training is the easiest one to miss. It decides whether your conversations may be used to improve OpenAI's models. [HubSpot's FAQ](https://knowledge.hubspot.com/integrations/frequently-asked-questions-ai-connectors) says data from its connector isn't used for training on ChatGPT's Business, Enterprise and Education plans. On Free, Go, Plus and Pro, each person has to opt out in the settings. If your team works with customer data every day, a business plan is the safer choice, since it doesn't depend on everyone changing a setting.

It's also a good time to review who can see what in your CRM. ChatGPT follows each person's permissions, so a new hire who can see every deal can also ask for a list of every deal.

## When ChatGPT isn't the right tool

ChatGPT works when you ask it something. Unless you set that up yourself, it won't watch your inbox or write up a meeting on its own. For anything that should happen every time, use a feature of your CRM instead:

| Job | Better place to do it |
|---|---|
| A one-off question or a summary | ChatGPT |
| A brief that mixes CRM data with other sources | ChatGPT |
| Logging every email and meeting | Your CRM's email and calendar sync |
| A follow-up three days after each demo | A workflow in your CRM |
| Changing hundreds of records | Your CRM's import or bulk edit |

Call notes are a good example. You could paste a transcript into ChatGPT after every call, but it's an easy step to skip on a busy day. A CRM that writes the notes for you is more reliable. With Omniscient's AI add-on, Otto writes them from the transcript that Google Meet, Zoom or Teams makes. In this one, it recorded that the CFO wants a security questionnaire before he signs, and listed three next steps with a name beside each. It suggests the matching next step on the deal as well:

![Call notes in Omniscient from a Google Meet transcript, with a summary, what was learned and next steps for each side](/assets/blog/product/call-notes.webp "Notes from a 30-minute call, written without a prompt")

The two work well together. The CRM keeps the record of what happened, and ChatGPT helps you ask questions about it. For more on the CRM side, see the guide to [AI CRMs](/blog/what-is-an-ai-crm/).

## Fixes for common problems

If something isn't working, one of these is a likely cause:

- **ChatGPT gives a generic answer:** The connector may be off. Click + in the chat, pick your CRM, and use its name in your prompt.
- **It can't find a record you know exists:** Check whether you can open that record in the CRM with the same login. If you can, try searching for the company's website instead of its name.
- **You can't install the plugin:** An admin may have to allow it first, in your CRM or in ChatGPT.
- **It's connected to the wrong workspace:** Disconnect, connect again, and pick the right one when you sign in.
- **A number looks wrong:** Ask "which records did you use?" and open two of them. If your CRM's own report counts things in a different way, go by the report.

## Should you connect ChatGPT to your CRM?

For most teams, yes. Setup is short, there's no extra fee for the connection on any of these six CRMs, and asking questions in plain words makes your records easier to use. Try read-only questions for the first week. Once you trust the answers, let ChatGPT start adding notes.

If the answers come back thin, the CRM may not have enough information in it. In that case, look for one that saves emails and meetings automatically. In [Omniscient](/), you connect a Gmail or Outlook inbox and pick up to a year of history, and past threads are filed under each customer before you ask ChatGPT your first question. It [works with ChatGPT, Claude and Cursor](/product/mcp/) from [$19 a month](/pricing/) for the whole team, with 1 inbox connected.

Your next step can be as small as the first prompt on the list. Connect your CRM, ask it about one customer you know well, and compare the answer with what you remember. Enjoy trying it out.

```faq
Q: Can ChatGPT connect to a CRM?
A: Yes, if the CRM has a ChatGPT plugin or an MCP server. HubSpot, Attio, Pipedrive, Close, folk and Omniscient all do. You sign in with your CRM account and pick what ChatGPT can see and change.
Q: Can ChatGPT replace a CRM?
A: No. ChatGPT is good at answering questions and writing messages, but your team still needs one shared place for contacts, deals and history. That's the CRM.
Q: Do you need a paid ChatGPT plan to use it with a CRM?
A: It depends on how you connect. To add Pipedrive with its address, Pipedrive says you need a Pro, Business, Enterprise or Edu plan. For plugins, open the plugin's page while you're signed in and see if it lets you install it.
Q: Can ChatGPT delete records in a CRM?
A: It depends on the CRM. With HubSpot, it can't. With Close, it can only do that if you give it the Write destructive permission. If you're not sure, start with read only.
Q: Is CRM data used to train ChatGPT?
A: HubSpot says connector data isn't used for training on ChatGPT Business, Enterprise and Education plans. On Free, Go, Plus and Pro, you can opt out in ChatGPT's settings. Do that before you connect real customers.
```

```cta
Ask ChatGPT about your customers, with emails and meetings already on each record. Start free in Omniscient with the CRM and 25 contacts.
```
