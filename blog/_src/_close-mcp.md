---
title: "Close MCP: Features, Setup and 3 Alternatives"
slug: close-mcp
target_keyword: "close crm mcp"
meta_description: "Close CRM MCP connects your leads, calls and deals to Claude, ChatGPT and Cursor. Which of the three access levels to pick, how to set it up, and what to ask."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Close offers three access levels when you connect an AI app: read, write safe and write destructive. This guide helps you choose one for each person on a small phone team."
---

# Close MCP: Features, Setup and 3 Alternatives

Close keeps your calls, texts, emails and deals in one CRM. With its MCP server, you can ask Claude or ChatGPT about them, have a note written after a call, or find the leads nobody has contacted lately.

When you connect, Close asks you to choose one of three access levels. That choice decides what the AI can change, so this guide explains each level and suggests one for every role on a small team. You'll also find the setup steps, prompts to copy and three alternatives.

**Close MCP is Close's own server for connecting your CRM to Claude, ChatGPT, Cursor and other AI apps. It's on every Close plan. In Claude or ChatGPT, search for Close in the directory, sign in and pick an access level. For most people the right first level is Read, and Write safe a week later. The address, if you need it, is `https://mcp.close.com/mcp`.**

MCP is short for Model Context Protocol, a standard way for AI apps to work with other software.

## The three access levels

![The three access levels of Close MCP: read looks, write safe adds, write destructive edits and deletes](/assets/blog/close-mcp/levels.svg)

**Read** lets the AI look at your leads, contacts, deals, emails, calls and texts. It can't change anything.

**Write safe** also lets it add things, such as a note, a new lead or a draft email. It can't change what's already there.

**Write destructive** also lets it edit and delete. Some everyday jobs need this level, including correcting a lead's website and completing a task from a card in the chat.

The clear labels are a strength, since you know what you're agreeing to. **The drawback** is that editing a phone number and deleting a lead share the same level. In Claude, you can separate them again: open the connector's settings, set the delete tools to "blocked" and leave the update tools on "ask".

## Which level should each person get?

Say you run a team of five that sells roof inspections to landlords. Three people call all day, one manages the CRM, and you own the business. Here's a sensible setup:

```graphic
kind: table
# Access levels for a team of five
Person | Level | Why
Three callers | Write safe | They need to add notes and drafts quickly between calls
You, the owner | Read | You mostly ask questions and don't need to edit leads
The person who manages the CRM | Write destructive | They correct records, with deletes blocked in Claude
A script or a dashboard | Read | It runs without anyone checking each step
```

Each person signs in with their own Close login, so the AI only sees what that person can see in Close.

Put everyone on Read for the first week. People learn how to ask good questions, and the AI can't change your data. To change the level later, disconnect and connect again.

## How to set up Close MCP

### In Claude

```steps
1. Open the directory: In a chat, click +, then Add connectors. If you already have some, choose Manage connectors, then Browse connectors.
2. Find Close: Search for it and click Connect.
3. Choose: Sign in to Close, pick your organization and the access level.
4. Turn it on: Back in the chat, click +, then Connectors, and switch Close on.
```

On a free Claude plan, Close says to do this in the desktop app. On Team and Enterprise, an owner may have to add Close for the organization first.

### In ChatGPT

Search the plugin directory for Close. It's listed as **Close CRM for ChatGPT**. Click Connect, sign in, then choose the organization and the level. If you used the old Close GPT, this has replaced it.

### In Cursor, VS Code or Claude Code

Close's [MCP page](https://help.close.com/docs/mcp-server) has a button for Cursor and a block to paste for VS Code. For Claude Code you use a Close API key and set the level in the command itself:

```
claude mcp add --scope user --transport http close https://mcp.close.com/mcp \
  --header "Close-API-Key: YOUR_KEY" \
  --header "Close-Scope: mcp.read"
```

Swap `mcp.read` for `mcp.write_safe` when you're ready. An API key works like a password, so keep it out of anything you share.

### In n8n

You can also give an n8n chatbot access to Close. Close says n8n only supports the Read level for now.

## What to ask it

Phone conversations are where Close has more to offer than many CRMs, so start with questions that use them.

**Before the first call of the day:**

> Which leads did I talk to last week and promise to call back? Check the call notes, not only the tasks. Quote what I promised and give me the date.

**To find leads that have gone quiet:**

> Show me the leads with an active opportunity that nobody has called, emailed or texted in 14 days. Sort by deal value.

**After a good call** (needs Write safe):

> Add a note to this lead: roof is 22 years old, two leaks last winter, he needs his brother to agree. Then draft an email with the three things I promised. Save it as a draft.

The draft is saved on the lead in Close, where you can read it and send it yourself.

**For a weekly review:**

> Read this week's calls and meetings. What are the three reasons people gave for not booking? Quote one person for each.

If the same objection keeps coming up, answer it early in your next email or call script.

**To clean up duplicates** (needs Write destructive once you make the changes):

> Find leads that look like the same landlord twice. Show me the pairs with the phone numbers and addresses. Don't change anything until I've been through the list.

When you ask to see a lead, a deal or a task, Claude and ChatGPT can show it as a small card with a link to open it in Close. If you get a text answer, ask for the record directly.

## When you don't need MCP

Close has its own assistant, Chloe, on every plan. She can answer questions about your pipeline and help you prepare for calls. If everything you want to know is already in Close, she may be all you need.

MCP is more helpful when a question involves other tools. For example, you could ask Claude to compare a lead's emails with a price list in Google Drive, or to look up a building online and then write a note in Close.

The server won't place calls for you. It can help you prepare, and you still make the call from Close.

## 3 Close MCP alternatives

Close is a strong CRM for teams that sell by phone, and it costs $35 per user a month billed annually on Essentials. Calls and texts are billed on top. If you do most of your selling another way, compare these three.

```tools
Tool | Domain | What it is | Plans with MCP | Best for
Omniscient | tryomniscient.com | An agentic CRM for the whole sales motion | Both plans | Teams that sell by email and meetings
Close | close.com | A CRM with a phone inside | Every plan | Teams on the phone all day
Pipedrive | pipedrive.com | A visual sales pipeline | Every plan | A clear board and a record of every change
HubSpot | hubspot.com | Sales, marketing and service | Every plan | One system for the whole company
```

### Pipedrive

- **Best for:** teams that want a simple board and a record of every change
- **Pricing:** [see Pipedrive's pricing](https://www.pipedrive.com/en/pricing)

Pipedrive is a sales CRM built around a visual pipeline. Its MCP server is on every plan, and what the AI does shows up in the change log. That makes it easy to see who or what moved a deal.

**The drawback** is that plans come with limits on AI use. Check the limit on the plan you're considering before you rely on it every day.

### HubSpot

- **Best for:** companies that also need marketing and support tools
- **Pricing:** free for up to 2 users, and Sales Hub Starter from $20 a seat a month

HubSpot is a CRM platform with tools for sales, marketing and customer service. Its AI connector works on every plan. If your customers also fill in forms, get newsletters and open support tickets, it keeps that history together.

**The drawback** for a five-person phone team is that much of it may go unused, and the free plan only covers two users. Our [HubSpot CRM review](/blog/hubspot-crm-review/) goes through the plans.

### Omniscient

- **Best for:** B2B teams that sell mainly by email and meetings
- **Pricing:** [From $19 a month](/pricing/) for your whole team, with 1 inbox connected. Growth is $69 with 3 inboxes and LinkedIn, and the AI agent is $20 for each person who uses it

[Omniscient](/) is an agentic CRM that covers lead lists, outreach and deals. Emails and meetings are filed on the right customer, and it suggests updates to your deals after a call. Its [MCP server](/product/mcp/) has two levels, read only or read and write, and there's no delete tool.

![Omniscient answers a question about what a customer agreed to, with the source of each answer](/assets/blog/product/otto-what-they-agreed.webp "An answer inside Omniscient, with its source")

Its Chrome extension shows a customer's record beside LinkedIn or Gmail, so you can check their history without opening an AI app.

![A person's full record in the Omniscient side panel, next to their LinkedIn profile](/assets/blog/product/extension-record.webp "A person's full record in the side panel")

Here are Omniscient's main features:

- **Lead lists:** describe your buyer in a sentence and get people with verified work emails
- **Chrome extension:** save people from LinkedIn, Gmail, and company websites, and see their record beside the page
- **Email outreach:** unlimited emails from your own mailboxes, with follow-ups that stop when someone replies
- **Email and calendar sync:** works with Gmail and Outlook, and goes back up to a year
- **Pipeline board:** drag deals from the first call to won
- **MCP, API, and about 100 apps:** use your CRM from Claude, ChatGPT, or Cursor, and connect tools like Slack
- **Call notes and meeting briefs:** from Zoom, Google Meet, and Teams, with no bot in the call
- **Ask Otto and deal updates:** answers about any customer, and suggested changes to your deals
- **Sales forecast and deal reviews:** see what's likely to close and what each deal needs next

**The drawback** is that Omniscient has no phone dialer. The AI agent is also a separate cost, at $20 a month for each person who uses it, on top of a plan from $19 for the whole team. If your team makes 80 calls a day, stay with Close. If a typical day is closer to 8 meetings and 60 emails, Omniscient is worth a look.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=close-mcp&start=crm
```

## Conclusion

Close's MCP server is included on every plan, and the three access levels make it easy to start carefully. If your team already works in Close, connect it with Read access and ask which leads are waiting for a call back.

After a week, move your callers to Write safe so they can add notes and drafts. Give Write destructive to the one person who looks after your data, with the delete tools blocked. Happy calling, and we hope it saves your team some time between conversations.

```faq
Q: Does Close CRM have an MCP server?
A: Yes. Close runs it, and it works with Claude, ChatGPT, Cursor, VS Code, Claude Code and n8n.
Q: What is the Close MCP server URL?
A: It's https://mcp.close.com/mcp. In Claude and ChatGPT you can find Close in the directory instead.
Q: Which Close plan do you need for MCP?
A: Any of them. The server is on every Close plan. Your AI app may have its own rules about which plan can connect to other tools.
Q: Can Claude edit leads in Close?
A: Yes, if you chose Write destructive when you connected. With Write safe it can add notes, leads and drafts, but it can't change what's already there.
Q: How do you disconnect an AI app from Close?
A: In Close, go to Settings, then Accounts & Apps, then Authorized Apps, and revoke it. You can also disconnect it in the AI app.
```

```cta
Do you sell mostly by email and meetings? See how Omniscient keeps every conversation up to date.
```
