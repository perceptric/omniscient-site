---
title: "Salesforce MCP: Features, Setup and Best Alternatives"
slug: salesforce-mcp
target_keyword: "salesforce mcp"
meta_description: "How to set up Salesforce MCP in Claude and ChatGPT, who has to do each step, what the AI can change, what it needs from your edition, and four alternatives."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Salesforce MCP takes two admins and one rep to set up. Here's who does what, what the AI can change, and how to roll it out step by step."
---

# Salesforce MCP: Features, Setup and Best Alternatives

With Salesforce MCP, your team can ask Claude or ChatGPT to prepare a call, review a pipeline or update a deal, using live Salesforce records. It works well once it's running. Getting there takes some coordination, because the setup involves a Salesforce admin, an admin of your AI app and each rep.

This guide covers all three roles, so you can plan the setup before you start. You'll also learn which permission lets the AI change records, how to introduce it to your team over three weeks, and which four CRMs are easier to connect if you're a smaller team.

**Salesforce MCP is a server, run by Salesforce, that lets AI apps such as Claude and ChatGPT work with your Salesforce records. A Salesforce admin turns it on, an admin of your AI app adds it, and each person signs in with their own Salesforce account. For Claude, you need Enterprise Edition or higher and a Claude Team or Enterprise plan.**

## What Is Salesforce MCP?

MCP stands for Model Context Protocol. It's an open standard that lets an AI app use other software. Salesforce hosts its own MCP server, so you don't install or run anything.

You'll come across two names for it, and they're two layers of the same thing:

- **The server** is the connection itself. It has a web address, and it passes records back and forth.
- **Salesforce in Claude** and **the Salesforce plugin in ChatGPT** are the finished packages. They use the connection and add ready-made skills for tasks such as call prep and pipeline review.

For a sales team, the package is the better starting point. The server address is mainly for companies that manage their AI apps centrally or build their own agents.

## What Can It Do?

In Claude, Salesforce's sales skills cover a daily briefing, call prep, follow-up drafts and reviews of your pipeline and renewals. There are also skills for quotes and orders, marketing campaigns, and B2B stores. Each set needs the matching Salesforce license, so a team with only Sales Cloud won't get the campaign planner.

Say you sell commercial kitchen equipment, with eight reps and a few hundred restaurants in Salesforce. Here's how a rep might use it during the week:

| When | What you type | What comes back |
|---|---|---|
| 8:30 | "Give me my briefing for today" | Your meetings, plus deals that close soon or are at risk |
| 10:45 | "Prep me for the Harlow Hotels call" | Open deals, history, and questions left from last time |
| 11:50 | "Here are my notes. Draft the follow-up and update the deal" | An email to check, and field changes to approve |
| Friday | "Review my pipeline" | A dashboard by stage, with the deals most likely to slip |

The third request may save the most time. Updating the deal after a call is easy to postpone, and here it's done in the same step as the follow-up email.

## Who Does What

![Four steps to turn on Salesforce MCP: the Salesforce admin turns it on, the AI admin adds the plugin, each rep signs in with their own account, and the team tests with a read-only question](/assets/blog/salesforce-mcp/who-does-what.svg)

Share this picture with both admins before you begin, so they can agree on timing. In a smaller company, one person may hold both roles, which makes the setup quicker.

## How to Set Up Salesforce MCP in Claude

### 1. The Salesforce admin turns it on

First, check two things. Your org needs to be on **Enterprise Edition or higher**, and it needs **Flex Credits**, which are Salesforce's credits for usage-based features. You can get those through Salesforce Foundations, and your account executive can help if they're missing.

Then follow the steps from the setup guide:

```steps
1. Turn it on: In Salesforce Go, turn on Salesforce in Claude.
2. Give people access: Assign the permissions to the reps who will use it.
3. Register Claude as an agent: This creates the connection. You'll get a consumer key and a consumer secret.
4. Pass them on: Share both with an Owner of your Claude organization, the way you'd share a password.
```

Some older tutorials ask you to build an External Client App. That was the method during the beta, and registering an agent has replaced it, so you can skip those instructions.

### 2. The Claude owner adds the plugin

You need to be an Owner or Primary Owner of the Claude organization.

```steps
1. Find it: Click Plugins in the sidebar and search for Salesforce. Then click Add.
2. Open it to the team: On the same page, click Make available to org members.
3. Enter the address: https://api.salesforce.com/platform/mcp/v1/platform/headless
4. Enter the keys: The consumer key goes in OAuth Client ID, the secret in OAuth Client Secret.
5. Connect: Click Connect, then choose which groups get the plugin in Organization settings.
```

Search under Plugins, because the Salesforce connector doesn't appear when you search the connector list.

### 3. Each rep signs in

In Claude, open Plugins, find Salesforce, click Finish setup if it asks, and sign in with your own Salesforce account. Type `/`, choose Configure, and it suggests where to start.

It's important that everyone uses their own login, including during the test. The AI then sees only what that person can see in Salesforce. A shared login would give everyone the same access and make changes harder to trace.

## How to Set It Up in ChatGPT

The process is similar, and there are no keys to pass between admins. Salesforce's updated ChatGPT plugin is in beta, so some steps may still change.

```steps
1. Salesforce admin: Open Setup, go to Salesforce Go, and open the Salesforce in ChatGPT (Beta) page. Turn it on.
2. Still the Salesforce admin: Assign the Salesforce in ChatGPT User permission set to the people who need it.
3. Each person: Open the Salesforce plugin in your ChatGPT workspace, click Install plugin if you see it, then Connect.
4. Everyone: Sign in, and try reading a record you can already open in Salesforce.
```

If you used the older Agentforce Sales app in ChatGPT, your workspace moves to the new plugin automatically. The Salesforce side has to be set up again.

### Setting it up in other AI apps

Your admin can follow Salesforce's [hosted MCP guide](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/setup-overview.html). If you have a sandbox, start there, so any mistakes stay away from your real data. It uses a slightly different address: `https://api.salesforce.com/platform/mcp/v1/sandbox/platform/headless`.

## The Permission to Understand: dispatch

Many CRM servers have tools with descriptive names, such as "search deals" or "add note". Salesforce's listing for Claude shows five tools with more technical names: `describe`, `discover`, `dispatch`, `dispatch_readonly` and `display_widget`.

Two of them decide what the AI may do with your data:

```graphic
kind: rows
# Two tools decide what the AI may do
dispatch_readonly | [+ Looks things up] | Turn it on for everyone who may ask questions
dispatch | [~ Changes records] | Turn it on for people who may edit from the chat
```

For a careful first month, keep `dispatch_readonly` on and `dispatch` off. In ChatGPT, a workspace admin does this in Admin Console, under Plugins, Salesforce, Tools. On the same screen, open New tools and choose "Only enable new read tools", so a later update doesn't turn writing back on.

In Claude, each person is asked before a change and can pick Allow once, Always allow or Deny. Think carefully before you choose Always allow for `dispatch`. That one tool makes every kind of change, so you can't approve notes in advance while still being asked about amounts. Allow once is the safer habit.

## How to Roll It Out Over Three Weeks

Here's a plan for the eight reps in our example. Starting small gives you time to fix problems before they affect everyone.

**Week one: two reps, reading only.** Ask them about accounts they know well. When an answer is wrong, check the record in Salesforce first, since outdated data could be the cause.

**Week two: the same two reps, with changes.** Have them choose Allow once every time. On Friday, open ten changed records together and check whether each update is what the rep would have written.

**Week three: everyone.** Let the two reps show their colleagues which requests save them time. Examples from their own accounts are more convincing than a general introduction.

Tell the team about one more thing in week two. If someone starts an email cadence from Claude, its automatic emails go to everyone enrolled without asking again. Read the whole cadence before you activate it.

## Common Problems and How to Fix Them

- **You're told to ask your admin.** One of the two admin steps isn't finished. Find out which one before you open a support ticket.
- **A record is missing.** Try to open it in Salesforce with the same login. If you can't see it there, the AI can't either.
- **A change fails.** Your validation rules and approvals still apply, so check for an empty required field.
- **An earlier setup behaves differently.** You may still be on the beta. Existing beta connections run until March 2027, and then you need the new setup. Tool limits don't carry over, so set them again.
- **The answers are thin.** The AI can only use what's in Salesforce. If reps log one call in five, the briefings will miss the other four.

The last one takes more than a setting to fix. Agree with the team on what gets logged after each call, or use a tool that logs calls automatically.

## What Does Salesforce MCP Cost?

Salesforce says there's no separate access fee, because some agent use is included with the editions customers already have. The requirements around it are what you pay for:

- **Salesforce Enterprise Edition or higher:** The Enterprise plan is now sold as Core, at $195 per user a month, billed annually. For eight reps, that's $1,560 a month.
- **Flex Credits:** Ask your account executive how your team's use will be counted.
- **A paid AI plan:** For Claude, that means a Team or Enterprise plan.

If you're already on Enterprise Edition, the extra cost may be small. If you're on a lower edition, compare the price of upgrading with the alternatives below.

## 4 Salesforce MCP Alternatives

If your company runs on Salesforce, use Salesforce's own server. Changing your CRM is a large project, and an easier AI connection isn't a strong enough reason by itself.

A smaller team that's still choosing a CRM may prefer something with fewer requirements. These four connect without a special edition, credits or a registered agent:

```tree
# Which one fits a smaller team?
What do you want most from it?
  Calls and emails written up for you: Omniscient (tryomniscient.com)
  Marketing and sales together: HubSpot (hubspot.com)
  Your own kinds of records: Attio (attio.com)
  A simple deal pipeline: Pipedrive (pipedrive.com)
```

### 1. Omniscient

[Omniscient](/) is an agentic CRM for B2B sales teams. A CRM stores your customers and deals. "Agentic" means it also has an AI agent, Otto, that finds new customers, writes up calls and suggests deal updates. You can use Otto inside the CRM, connect Claude or ChatGPT to the same records, or do both.

For the eight reps selling kitchen equipment, that covers the four requests in the table above without Enterprise Edition, Flex Credits or a registered agent.

#### Connecting Claude, ChatGPT or Cursor

The setup has one address and no keys to pass between admins. Copy `https://app.tryomniscient.com/api/mcp` from the Developers section in Settings, paste it in [Claude, ChatGPT or Cursor](/product/mcp/), sign in and press Allow. Switches decide what the connection may read and what it may change. For the same careful first month as with `dispatch_readonly`, you'd allow reading and leave changes off.

![The MCP server address in Omniscient's settings, with a copy button and the line "Add this address to Claude, ChatGPT or Cursor"](/assets/blog/product/mcp-address.webp "The only thing to copy. There's no consumer key or secret")

The server has more than 80 tools, and it handles up to 600 calls a minute. A rep could ask Claude, "Which restaurant groups have a deal over $20,000 and no meeting booked?" and then, "Set the next step on those five to Book a site visit." One request can change up to 100 records, so it's wise to ask for the list first. Claude can also draft an email and send it through Omniscient, up to 20 an hour.

#### The Friday pipeline review, inside the CRM

Otto answers the same kind of question without a second app. Ask "Which deals need my attention this week?" and it names each deal with its amount, stage and close date, and says what the buyer is waiting for. If an email shows that a number has changed, Otto offers the change on a card. You press Confirm to save it.

![Otto in Omniscient answering which deals need attention this week, with three deals, the reason for each, and a change waiting for a click on Confirm](/assets/blog/product/otto-deals-this-week.webp "The pipeline question, answered from emails and calls, with one amount to update")

#### Records that don't depend on logging

The thin answers described under common problems come from missing records. Omniscient reads your connected Gmail or Outlook inboxes, up to a year back, and your calendar. When the buyer at Harlow Hotels writes that the board approved two kitchens, the email is saved on the buyer, the hotel and the open deal.

Calls are covered too. Otto writes notes from the transcript that Zoom, Google Meet or Teams makes, with what was learned and the next steps for each side. It then suggests the new stage, amount or close date with the sentence it came from.

![Call notes in Omniscient for a rollout meeting, with a summary, three things learned and next steps for each person](/assets/blog/product/call-notes.webp "Notes from one call, which Claude and Otto can both read later")

#### Finding more customers like the ones you have

Salesforce stores the restaurants you already know. Omniscient can also find new ones, and that's part of every plan. You describe your ideal customer once, for example heads of operations at restaurant groups with 50 to 500 employees in Illinois. People who fit keep arriving with verified work emails, up to 100 a month on Starter and 1,000 on Growth.

With the AI add-on, each rep can also type other searches to Otto, such as "Heads of food service at hotel groups in Wisconsin". It searches 808 million professionals, and you check 8 people before the list of 25 to 500 follows. Whichever way they're found, people can go into a workflow that sends an email, waits three days and sends a follow-up to anyone who hasn't replied.

Here are Omniscient's main features for a team comparing MCP servers, with the plan each one needs:

- **MCP server (Starter):** 80+ tools for Claude, ChatGPT and Cursor, with separate permission to read and to change
- **Email and calendar sync (Starter):** 1 inbox for the team, or 3 on Growth
- **Ask Otto (AI add-on):** questions in the app, answered with the email or call they came from
- **Skills (AI add-on):** saved steps such as "Prep for a meeting" and "Review the pipeline", picked by typing /
- **Call notes and briefs (AI add-on):** no bot joins the call
- **Pipelines (free):** your own stages, a win chance for each, and fields that are required before a deal moves on
- **Chrome extension (free):** a person's record, deals and notes beside LinkedIn or Gmail
- **Outreach (Starter):** unlimited emails, with LinkedIn steps on Growth
- **Import from Salesforce (free):** accounts, contacts, leads, opportunities and notes

**Pros**

- **One person can set it up:** There's an address and an approval, compared with two admins, a consumer key and a secret.
- **MCP on both paid plans:** It comes with Starter, at $19 a month for the whole team, as well as with Growth.
- **More for the AI to read:** Emails, meetings and call notes reach the record without a rep typing them in.
- **Answers you can check:** Otto shows the sentence behind a suggested change, so a rep can judge it in a few seconds.

**Cons**

- **Less depth than Salesforce:** It has no quoting, order management or B2B store.
- **Three inboxes at most:** Growth connects 3 for sync and sending together, so five of the eight reps would share records without their own mailbox connected.
- **The built-in agent costs extra:** Otto is $20 a month for each person who uses it, with 1,000 AI credits. A quick question takes 1 credit and a deep answer takes 20.
- **A shorter track record:** It's a newer product, which may matter if your company has strict buying rules.

Choose Omniscient if you're a smaller B2B team that wants one CRM for finding leads and closing deals. Stay with Salesforce if you rely on complex quoting or many departments share the system, and look at Attio below if you mostly want to design your own record types. Eight people pay [$69 a month on Growth](/pricing/), or $229 with Otto for everyone. That compares with $1,560 a month for eight on Salesforce Core.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=salesforce-mcp&start=crm
```

### 2. HubSpot

HubSpot combines a sales CRM with marketing and support tools. It has ready-made connectors for Claude and ChatGPT, so you pick HubSpot from a list and sign in. An admin may need to approve the connector first.

**Pros**

- **Available on every plan:** That includes the free CRM for up to two users.
- **Marketing and sales share one database:** You can ask about campaigns as well as deals.

**Cons**

- **No deleting:** The connectors can't remove records, so cleanup still happens in HubSpot.
- **Sales automation costs more:** Email sequences and forecasting start on Professional, from $90 a seat a month plus $1,500 for onboarding.

It's a strong choice when marketing and sales work from the same contacts. If you only need a simple pipeline, you may pay for more than you use.

### 3. Attio

Attio is a flexible CRM where you can design your own types of records. Its MCP server is on every plan, and people connect by signing in, without an API key.

**Pros**

- **Free for up to three people:** You can try the CRM and its MCP server together at no cost.
- **Records build themselves:** Contacts and companies are created from your email and calendar.

**Cons**

- **Custom objects start on Pro:** That's $100 a month with one seat, then $79 per extra seat, billed yearly.
- **Call recording and email sequences also start on Pro:** Smaller plans need other tools for both.

Attio fits teams with an unusual sales process who'd like to shape the CRM around it. Eight people pay $653 a month on Pro, billed yearly.

### 4. Pipedrive

Pipedrive is a sales CRM built around a visual pipeline. It's listed for both Claude and ChatGPT, and it suits teams that organize their work by deals and stages.

**Pros**

- **AI changes are logged:** Actions are saved in Pipedrive's change log.
- **Easy to follow:** You move deals between stages by dragging them, on every plan.

**Cons**

- **Email sync starts on Growth:** On Lite, reps log emails by hand, so the AI has less to read.
- **Automations are limited by plan:** Growth allows 50 for the whole company.

Choose it if a clear pipeline is what you need most. It's less suitable if you want marketing or support in the same system. You can see [Pipedrive's current prices](https://www.pipedrive.com/en/pricing) on its website.

## Conclusion

Setting up Salesforce MCP goes smoothly when each person knows their part. The Salesforce admin registers the agent, the Claude or ChatGPT admin adds the plugin, and the reps sign in. Share the picture above with both admins, keep `dispatch` off until the answers look right, and begin with two reps.

For a useful first question, ask for every deal whose close date has already passed. It's quick to check, and it cleans up your forecast at the same time.

If you're also wondering whether Salesforce is still the right size for your team, our [Salesforce review](/blog/salesforce-review/) looks at who it suits, and we've collected [Salesforce alternatives for startups](/blog/salesforce-alternatives-for-startups/) too. Good luck with the setup. The first well-prepared call will make it feel worthwhile.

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
