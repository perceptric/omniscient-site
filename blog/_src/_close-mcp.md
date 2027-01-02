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
Omniscient | tryomniscient.com | An agentic CRM with lead lists, email outreach and call notes | Starter and Growth | Teams that sell by email and meetings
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
- **Pricing:** [From $19 a month](/pricing/) for the whole team, while Close charges by user. Growth is $69 a month, and the optional AI agent is $20 a month a person

[Omniscient](/) is an agentic CRM for B2B sales teams. It combines a contact database, email and LinkedIn outreach, and a CRM that files emails and meetings on the right customer. Where Close is built around the phone call, Omniscient is built around the inbox and the calendar.

#### What an AI app can do with it

Its [MCP server](/product/mcp/) works with Claude, ChatGPT and Cursor. You paste `https://app.tryomniscient.com/api/mcp`, sign in and press Allow. Instead of Close's three named levels, you get switches for what the connection may read and what it may change.

![The Connect Claude to Northwind screen in Omniscient, listing search and read, add and update records, and add notes, with an Allow button](/assets/blog/product/connect-claude.webp "You see what Claude may do before you allow it")

With more than 80 tools, it can search, update and add records, and send up to 20 emails an hour. If you sold roof inspections by email, you could ask "Which landlords asked for a quote and haven't heard from us in 14 days? Draft a short email to each." Deleted records go to Trash, where you can restore them for 30 days.

#### What it does with a conversation

Close reads your phone calls. Omniscient reads the transcript that Google Meet, Zoom or Teams makes, so the same questions work for online meetings. Otto, its built-in agent, answers "What did Brightline agree to on the last call?" with the rollout order, the open items and who owes what. It then offers to save the next step on the deal.

![Otto in Omniscient answering what Brightline agreed to on the last call, with a card to set the next step and a Confirm button](/assets/blog/product/otto-what-they-agreed.webp "An answer from a recorded meeting, with a next step to confirm")

#### How follow-ups go out

In place of a call list, you'd use a workflow. For example: when a deal moves to Proposal, wait 3 days, check for a reply, then send a second email in the same thread or alert the owner. Each person leaves the workflow when they reply, book a meeting or unsubscribe.

![A workflow in Omniscient that starts when an opportunity moves to Proposal, waits 3 days, checks for a reply, then notifies the owner or sends an email](/assets/blog/product/workflow.webp "A proposal follow-up that runs by email, with an alert if the buyer answers")

Here are Omniscient's main features for a team comparing it with Close:

- **MCP server (Starter):** up to 600 calls a minute and 100 records updated at once
- **Email outreach (Starter):** unlimited emails on the plan, at 100 a day by default for each work mailbox
- **Lead finding (free):** one list for your ideal customer, such as owners of property management companies in Texas, with more searches through Otto on the AI add-on
- **Call notes and deal updates (AI add-on):** from online meetings or a recording you upload
- **LinkedIn automation (Growth):** connection requests and messages, from 1 account
- **Aircall and Dialpad connections (Starter):** Otto looks up calls when you ask, without copying them onto records
- **Pipeline and Chrome extension (free):** deals by stage, and records beside LinkedIn and Gmail

**The drawback** is that Omniscient has no phone dialer. Growth also connects 3 inboxes at most, so in a team of five, two people's emails wouldn't be synced. If your team makes 80 calls a day, stay with Close.

If a typical day is closer to 8 meetings and 60 emails, Omniscient is worth a look. Five people pay $69 a month on Growth, or $169 with the AI agent for everyone.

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
Do you sell mostly by email and meetings? See your past year of conversations on the right customers in Omniscient.
```
