---
title: "Close MCP: Features, Setup and 3 Alternatives"
slug: close-mcp
target_keyword: "close crm mcp"
meta_description: "Close CRM MCP connects your leads, calls and deals to Claude, ChatGPT and Cursor. Which of the three access levels to pick, how to set it up, and what to ask."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Close asks one question when you connect an AI app: read, write safe or write destructive? This guide answers it for each person on a small phone team."
---

# Close MCP: Features, Setup and 3 Alternatives

Connect most CRMs to Claude and you get a polite pop-up: "Allow access?" Yes or no. Close gives you three choices, and one of them is called **write destructive**.

I admire that. Somebody at Close could have named it "full access" or "power mode", and instead they named it after what happens on a bad day.

It also stops people cold. You came here to ask your CRM a question, and now you're choosing how destructive you'd like to be. So most of this guide is about that one choice, because once you've made it, the rest takes two minutes.

**Close MCP is Close's own server for connecting your CRM to Claude, ChatGPT, Cursor and other AI apps. It's on every Close plan. In Claude or ChatGPT, search for Close in the directory, sign in and pick an access level. For most people the right first level is Read, and Write safe a week later. The address, if you need it, is `https://mcp.close.com/mcp`.**

## The Three Levels, in Plain Words

![The three access levels of Close MCP: read looks, write safe adds, write destructive edits and deletes](/assets/blog/close-mcp/levels.svg)

**Read** looks at your leads, contacts, deals, emails, calls and texts. The worst it can do is tell you something you'd rather not know.

**Write safe** also adds things: a note, a new lead, a draft email. It can't touch what's already there.

**Write destructive** also edits and deletes. The surprise is how ordinary some of this is. Correcting a lead's website needs it. So does ticking off a task on a card in the chat.

That's my one complaint. Editing a phone number and deleting a lead are very different things, and Close puts them on the same level. Luckily you can split them again in Claude: open the connector's settings and set the delete tools to "blocked" while leaving the update tools on "ask".

## Which Level for Whom?

Say you run a team of five that sells roof inspections to landlords. Four people phone all day. One of them is also the person who "does the CRM", because there's always one.

```graphic
kind: table
# A sensible setup for five people
Person | Level | Why
Three callers | Write safe | They want notes and drafts, and they're in a hurry
You, the owner | Read | You ask questions. You've no business editing leads
The one who does the CRM | Write destructive | Someone has to fix things, with deletes blocked in Claude
A script or a dashboard | Read | No one's watching it at night
```

Each person signs in with their own Close login, so the AI also stays inside what that person can see in Close.

Start everyone on Read for a week anyway. To change the level later you disconnect and connect again, which takes a minute.

## How to Set It Up

### In Claude

```steps
1. Open the directory: In a chat, click +, then Add connectors. If you already have some, choose Manage connectors, then Browse connectors.
2. Find Close: Search for it and click Connect.
3. Choose: Sign in to Close, pick your organization and the access level.
4. Turn it on: Back in the chat, click +, then Connectors, and switch Close on.
```

On a free Claude plan, Close says to do this in the desktop app. On Team and Enterprise, an owner may have to add Close for the organization first.

### In ChatGPT

Search the plugin directory for Close. It's listed as **Close CRM for ChatGPT**. Click Connect, sign in, choose the organization and the level. If you used the old Close GPT, this has replaced it.

### In Cursor, VS Code or Claude Code

Close's [MCP page](https://help.close.com/docs/mcp-server) has a button for Cursor and a block to paste for VS Code. For Claude Code you use a Close API key and set the level in the command itself:

```
claude mcp add --scope user --transport http close https://mcp.close.com/mcp \
  --header "Close-API-Key: YOUR_KEY" \
  --header "Close-Scope: mcp.read"
```

Swap `mcp.read` for `mcp.write_safe` when you're ready. An API key works like a password, so keep it out of anything you share.

### In n8n

You can also give an n8n chatbot access to Close. Close says n8n only works with the Read level for now.

## What to Ask It

Close holds something other CRMs often don't: what was said on the phone. These make use of that.

**Before the first call of the day:**

> Which leads did I talk to last week and promise to call back? Check the call notes, not only the tasks. Give me the promise in their words and the date.

**When a landlord goes quiet:**

> Show me the leads with an active opportunity that nobody has called, emailed or texted in 14 days. Sort by deal value.

**After a good call** (needs Write safe):

> Add a note to this lead: roof is 22 years old, two leaks last winter, he needs his brother to agree. Then draft an email with the three things I promised. Save it as a draft.

The draft lands on the lead in Close, where you read it and press send.

**On Friday, for you:**

> Read this week's calls and meetings. What are the three reasons people gave for not booking? Quote one person for each.

"The roof looks fine from the street" was probably said nine times. Now you know what the first line of your next email should be about.

**For the person who does the CRM** (needs Write destructive):

> Find leads that look like the same landlord twice. Show me the pairs with the phone numbers and addresses. Don't change anything until I've been through the list.

When you ask to see a lead, a deal or a task, Claude and ChatGPT can show it as a small card with a link to open it in Close. If you get a wall of text instead, say "show me the card".

## When You Don't Need It

Close has its own assistant, Chloe, on every plan. She answers questions about your pipeline and prepares calls without any of this. If everything you want to know is in Close, start with her.

MCP is worth it when the question crosses a border. "Compare this lead's emails with the price list in Drive." "Look up the building, then write the note." Claude can hold both sides in one chat.

It also won't dial for you. The AI can prepare the call, and then somebody has to pick up the phone and be charming.

## 3 Close MCP Alternatives

If you're choosing a CRM and the MCP server matters to you, these are the three I'd put next to Close.

```tools
Tool | Domain | What it is | Plans with MCP | Best for
Omniscient | tryomniscient.com | A CRM that fills itself in | Every plan | Teams that sell by email and meetings
Close | close.com | A CRM with a phone inside | Every plan | Teams on the phone all day
Pipedrive | pipedrive.com | A visual sales pipeline | Every plan | A clear board and a record of every change
HubSpot | hubspot.com | Sales, marketing and service | Every plan | One system for the whole company
```

**Pipedrive** writes what the AI did into the deal's change log. If you're the sort who asks "who moved this?", you'll sleep better. Its plans come with limits on AI use, so check those first.

**HubSpot** covers more than sales. If the landlords also fill in forms, get newsletters and open tickets, it keeps all of that together. For five people with phones it's a lot of furniture. Our [HubSpot CRM review](/blog/hubspot-crm-review/) goes through it.

**[Omniscient](/)** is our own CRM. Its [MCP server](/product/mcp/) has two levels, read only or read and write, and no delete tool at all. The bigger difference is upkeep: emails and meetings are filed for you, and it suggests the updates to a deal. But we don't have a phone dialer. If your day is 80 calls, stay with Close. If it's 8 meetings and 60 emails, look at us.

![Omniscient answers a question about what a customer agreed to, with the source of each answer](/assets/blog/product/otto-what-they-agreed.webp "The same kind of question, asked inside Omniscient")

If you want to see a customer without opening an AI app, Omniscient's Chrome extension shows their record beside LinkedIn or Gmail.

![A person's full record in the Omniscient side panel, next to their LinkedIn profile](/assets/blog/product/extension-record.webp "A person's full record in the side panel")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=close-mcp&start=crm
```

## Conclusion

Pick Read, connect it now, and ask who you promised to call back. That one answer usually pays for the two minutes.

Move the callers to Write safe next week. Give Write destructive to one careful person, with deletes blocked. And if Close ever renames that button, I'll be a little sad.

```faq
Q: Does Close CRM have an MCP server?
A: Yes. Close runs it, and it works with Claude, ChatGPT, Cursor, VS Code, Claude Code and n8n.
Q: What is the Close MCP server URL?
A: It's https://mcp.close.com/mcp. In Claude and ChatGPT you can find Close in the directory instead.
Q: Which Close plan do I need for MCP?
A: Any of them. The server is on every Close plan. Your AI app may have its own rules about which plan can connect to other tools.
Q: Can Claude edit leads in Close?
A: Yes, if you chose Write destructive when you connected. With Write safe it can add notes, leads and drafts, but it can't change what's already there.
Q: How do I disconnect an AI app from Close?
A: In Close, go to Settings, then Accounts & Apps, then Authorized Apps, and revoke it. You can also disconnect it in the AI app.
```

```cta
More meetings than phone calls? See how Omniscient keeps up with them for you.
```
