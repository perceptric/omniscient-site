---
title: "Salesforce MCP: Features, Setup and Best Alternatives"
slug: salesforce-mcp
target_keyword: "salesforce mcp"
meta_description: "How to set up Salesforce MCP in Claude and ChatGPT, who has to do each step, what the AI can change, what it needs from your edition, and four alternatives."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Salesforce MCP takes two admins and one rep to set up. Here's who does what, what the AI can touch, and how to roll it out without a mess."
---

# Salesforce MCP: Features, Setup and Best Alternatives

It usually starts with a rep. She sees a video of someone typing "prep me for my 2 o'clock" into Claude, with a neat page of Salesforce history coming back. She wants that by Friday. She opens Claude, finds Salesforce, clicks, and hits a wall that says to ask her admin.

She did nothing wrong. Salesforce MCP works well once it's on, but turning it on takes three people: someone who runs Salesforce, someone who runs your AI app, and then the rep. Most guides are written for one of the three, which is why it stalls.

This one covers all three jobs, plus the part nobody mentions until later: one tool in the list is the difference between "it can look" and "it can change things".

**Salesforce MCP is a server, run by Salesforce, that lets AI apps such as Claude and ChatGPT work with your Salesforce records. A Salesforce admin turns it on, an admin of your AI app adds it, and each person signs in with their own Salesforce account. For Claude, you need Enterprise Edition or higher and a Claude Team or Enterprise plan.**

## What Is Salesforce MCP?

MCP stands for Model Context Protocol. It's an open standard that lets an AI app use other software. Salesforce hosts its own MCP server, so you don't install or run anything.

You'll see two names for it, and it helps to know they're layers of the same thing:

- **The server** is the plumbing. It has an address, and it hands records back and forth.
- **Salesforce in Claude** and **the Salesforce plugin in ChatGPT** are the finished packages. They use the connection and add ready-made skills for things like call prep and pipeline review.

If you're a sales team, you want the package. The bare address is for companies that manage their AI apps centrally, or build their own agents.

## What Can It Do?

In Claude, Salesforce's sales skills cover a daily briefing, call prep, follow-up drafts and reviews of your pipeline and renewals. There are also skills for quotes and orders, marketing campaigns, and B2B stores. Each set needs the matching Salesforce license, so a team with only Sales Cloud won't get the campaign planner.

Say you sell commercial kitchen equipment. You have eight reps, a few hundred restaurants in Salesforce, and an ice machine deal that has been "closing this week" since October. Here's what a normal day could look like:

| When | What you type | What comes back |
|---|---|---|
| 8:30 | "Give me my briefing for today" | Your meetings, plus deals that close soon or look shaky |
| 10:45 | "Prep me for the Harlow Hotels call" | Open deals, history, and questions left from last time |
| 11:50 | "Here are my notes. Draft the follow-up and update the deal" | An email to check, and field changes to approve |
| Friday | "Review my pipeline" | A dashboard by stage, with the deals most likely to slip |

The 11:50 one is where the hours are. Everyone likes the briefing in the demo, but reps don't skip briefings. They skip updating the deal.

## Who Does What

![Four steps to turn on Salesforce MCP: the Salesforce admin turns it on, the AI admin adds the plugin, each rep signs in with their own account, and the team tests with a read-only question](/assets/blog/salesforce-mcp/who-does-what.svg)

Send this picture to your two admins before you do anything else. If one person holds both jobs, congratulations, it's a much shorter project.

## How to Set Up Salesforce MCP in Claude

### 1. The Salesforce admin turns it on

Before you start, check two things: your org is on **Enterprise Edition or higher**, and it has **Flex Credits**, its credits for usage-based features. You can get those through Salesforce Foundations, and your account executive can sort it out if they're missing.

Then, following Salesforce's setup guide:

```steps
1. Turn it on: In Salesforce Go, turn on Salesforce in Claude.
2. Give people access: Assign the permissions to the reps who will use it.
3. Register Claude as an agent: This creates the connection. You'll get a consumer key and a consumer secret.
4. Pass them on: Share both with an Owner of your Claude organization, the way you'd share a password.
```

If you find an older tutorial that has you build an External Client App, close it. That was the beta way, and registering an agent replaced it.

### 2. The Claude owner adds the plugin

You need to be an Owner or Primary Owner of the Claude organization.

```steps
1. Find it: Click Plugins in the sidebar and search for Salesforce. Then click Add.
2. Open it to the team: On the same page, click Make available to org members.
3. Enter the address: https://api.salesforce.com/platform/mcp/v1/platform/headless
4. Enter the keys: The consumer key goes in OAuth Client ID, the secret in OAuth Client Secret.
5. Connect: Click Connect, then choose which groups get the plugin in Organization settings.
```

Look for it as a plugin. The Salesforce connector doesn't show up when you search the connector list, and that has probably cost somebody an afternoon.

### 3. Each rep signs in

In Claude, open Plugins, find Salesforce, click Finish setup if it asks, and sign in with your own Salesforce account. Type `/`, choose Configure, and it suggests where to start.

Everyone signs in as themselves on purpose. The AI then sees what that person sees in Salesforce and nothing more. No shared logins, please, even for the test.

## How to Set It Up in ChatGPT

The shape is the same, with fewer keys to pass around. Salesforce's updated ChatGPT plugin is in beta, so expect the odd change.

```steps
1. Salesforce admin: Open Setup, go to Salesforce Go, and open the Salesforce in ChatGPT (Beta) page. Turn it on.
2. Still the Salesforce admin: Assign the Salesforce in ChatGPT User permission set to the people who need it.
3. Each person: Open the Salesforce plugin in your ChatGPT workspace, click Install plugin if you see it, then Connect.
4. Everyone: Sign in, and try reading a record you can already open in Salesforce.
```

Used the older Agentforce Sales app in ChatGPT? Your workspace moves to the new plugin by itself, but the Salesforce side has to be set up again.

### And other AI apps?

Point your admin at Salesforce's [hosted MCP guide](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/setup-overview.html). If you have a sandbox, start there. It uses a slightly different address, `https://api.salesforce.com/platform/mcp/v1/sandbox/platform/headless`, and nobody's forecast is at stake.

## The One Switch to Understand: dispatch

Most CRM servers list tools you can read at a glance, like "search deals" or "add note". Salesforce went another way. Its Claude listing shows five tools with names only an engineer could love: `describe`, `discover`, `dispatch`, `dispatch_readonly` and `display_widget`.

Two of those matter to you:

```graphic
kind: rows
# Two tools decide what the AI may do
dispatch_readonly | [+ Looks things up] | Turn it on for everyone who may ask questions
dispatch | [~ Changes records] | Turn it on for people who may edit from the chat
```

So if you want a careful first month, keep `dispatch_readonly` on and `dispatch` off. In ChatGPT, a workspace admin does this in Admin Console, under Plugins, Salesforce, Tools. While you're there, open New tools and pick "Only enable new read tools", so a later update doesn't switch writing back on.

In Claude, each person gets asked before a change: Allow once, Always allow or Deny. "Always allow" on `dispatch` is a big yes. It covers every kind of change that tool can make, for any request, and because one tool does so many things, you can't say yes to notes and no to amounts. I'd tell the team to stick with Allow once.

## A Rollout That Won't Annoy Anyone

For our eight kitchen reps, I'd do it in three weeks.

**Week one, two reps, reading only.** They ask about accounts they know by heart. If the answer is wrong, the record itself is usually the culprit, and now you know about it.

**Week two, the same two reps, with changes.** Allow once every time. On Friday, open ten changed records and see if you'd have written the same.

**Week three, everybody.** The two reps show the others what they use. That demo beats anything you could send around.

One thing to say out loud in week two: if someone starts an email cadence from Claude, its automatic emails go to everyone enrolled, with no further question. Read the whole cadence before you activate it.

## What Goes Wrong

- **"Ask your admin."** One of the first two steps isn't finished. Find out which before you open a ticket.
- **A record is missing.** Open it in Salesforce with the same login. If you can't, the AI can't.
- **A change fails.** Your validation rules and approvals still apply. That required field everyone hates is required here too.
- **It worked in the summer and now it's odd.** You may still be on the beta. Existing beta connections run until March 2027, then you need the new setup. Tool limits don't carry over, so set them again.
- **The answers are thin.** The AI reads what's in Salesforce. Eight reps who log one call in five get briefings built on one call in five.

That last one can't be fixed in any settings page.

## 4 Salesforce MCP Alternatives

If your company runs on Salesforce, use Salesforce's server. Moving CRM to get a nicer chat connection would be a strange reason to move.

But if you're a smaller team, the list of things you need (the edition, the credits, the agent registration, two admins) is a fair hint about who this was built for. These CRMs connect with less ceremony:

```tree
# Which one fits a smaller team?
What do you want most from it?
  Calls and emails written up for you: Omniscient (tryomniscient.com)
  Marketing and sales together: HubSpot (hubspot.com)
  Your own kinds of records: Attio (attio.com)
  A simple deal pipeline: Pipedrive (pipedrive.com)
```

**[Omniscient](/)** is ours, so weigh this accordingly. You paste one address into [Claude, ChatGPT or Cursor](/product/mcp/), an owner or admin approves it, and picks read only or read and write. The server is on every plan. The tools have plain names: search, open a record, list, update, add a note. Before you ever ask a question, Omniscient has already put your emails and meetings on the right record, and on Pro it has suggested the next step after a call. It doesn't have Salesforce's depth, though. If you need quoting, order management or a B2B store, stay where you are.

![Otto in Omniscient answering which deals need attention this week, with three deals, the reason for each, and a change waiting for a click on Confirm](/assets/blog/product/otto-deals-this-week.webp "The same kind of question in Omniscient, asked to Otto, its built-in agent")

**HubSpot** has ready-made connectors for Claude and ChatGPT on every plan. They can't delete records. A good fit when marketing shares the database.

**Attio** lets you shape your own records, and its server is on every plan too. A person can connect it without a consumer key in sight.

**Pipedrive** is listed for both Claude and ChatGPT, and saves what the AI did in its change log. It suits a team that thinks in deals and stages.

Omniscient has a Chrome extension too, so a rep can check a record beside LinkedIn or Gmail without opening an AI app.

![A person's full record in the Omniscient side panel, next to their LinkedIn profile](/assets/blog/product/extension-record.webp "Everything you know about someone, next to their profile")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=salesforce-mcp&start=crm
```

## Conclusion

Setting up Salesforce MCP is mostly a relay race. The Salesforce admin registers the agent, the Claude or ChatGPT admin adds the plugin, and the reps sign in. Hand the picture above to the first runner today, keep `dispatch` off until the answers look right, and start with two reps instead of eight.

And the ice machine deal? Ask for every deal whose close date has already passed. It won't be alone.

If this made you wonder whether you've outgrown Salesforce or it has outgrown you, our [Salesforce review](/blog/salesforce-review/) goes through both cases, and there's a list of [Salesforce alternatives for startups](/blog/salesforce-alternatives-for-startups/).

```faq
Q: Does Salesforce have an MCP server?
A: Yes. Salesforce hosts one itself. Claude and ChatGPT use it through Salesforce's own plugins, and an admin can connect other AI apps by following Salesforce's hosted MCP guide.
Q: What is the Salesforce MCP server URL?
A: The standard production address is https://api.salesforce.com/platform/mcp/v1/platform/headless. A sandbox uses https://api.salesforce.com/platform/mcp/v1/sandbox/platform/headless. You also need the consumer key from the agent your admin registers.
Q: Is Salesforce MCP free?
A: Salesforce says there's no separate access fee, because some agent use is included with the editions customers already have. You still need Enterprise Edition or higher and Flex Credits for Salesforce in Claude, plus a Claude Team or Enterprise plan. Ask your account executive how your use will be counted.
Q: Can Claude change records in Salesforce?
A: Yes, if the person has permission in Salesforce. By default Claude asks before each change, and you can pick Allow once, Always allow or Deny.
Q: Can a small team without an admin use it?
A: Somebody has to do the admin steps, since the agent has to be registered in Salesforce. If nobody on the team is comfortable in Salesforce Setup, a CRM where you connect by signing in will be much quicker.
```

```cta
Want a CRM that connects to Claude with one address and one approval? Try Omniscient.
```
