---
title: "How to Connect Claude to Your CRM? (2027)"
slug: connect-claude-to-crm
target_keyword: "claude crm"
meta_description: "Connect Claude to HubSpot, Attio, Pipedrive, Close, Clarify, folk or Omniscient. Set it up for one person or a whole team, then build a weekly sales routine."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to connect Claude to your CRM alone or for a whole team, set what it may change, and use it in a normal sales week."
---

# How to Connect Claude to Your CRM? (2027)

To connect Claude to your CRM, open Customize in Claude, go to Connectors, search for your CRM and click Connect. If your CRM isn't listed, you can add it as a custom connector with its server address. Either way, you sign in with your CRM account, and Claude can then read your records and save changes you approve.

The setup takes a few minutes for one person. A team needs one more step, because an owner has to add the connector first. After that, you'll want to decide what Claude may change and how you'll use it each week.

This guide walks you through the setup, the permissions and a weekly routine you can copy.

```callout
The steps come from Claude's help center and each CRM's own guide, read on December 27, 2026. Some guides still say "Settings, Connectors" where Claude now shows "Customize, Connectors".
```

## What can Claude do in your CRM?

**Once connected, Claude can find records, read the history of a customer, add notes and tasks, and update deals, within the permissions you already have in the CRM.**

It also works across your other apps. If you connect Gmail and your calendar as well, one request can use all three: "Look at tomorrow's meetings, find each company in the CRM, and write me a short brief for each."

Some CRMs show more than text. In Claude, Close can display a lead, a contact or a task as a card with a link to the record. Once it's set up, the connection works in Claude on the web, on the desktop and on your phone.

## Directory or custom connector: which one do you need?

There are two ways to add a CRM. The directory is quicker, so check it first.

![Two ways to connect Claude to a CRM. The directory has HubSpot, Attio, Pipedrive, Close, Clarify and Day AI: search, connect and sign in. A custom connector suits folk, Omniscient and any CRM with an MCP server: paste the address, check the sign-in method and connect](/assets/blog/connect-claude-to-crm/two-ways.svg)

Here's how they compare:

| | Directory connector | Custom connector |
|---|---|---|
| What you need | The CRM's name | The CRM's server address |
| Who can use it | All Claude plans, though some CRMs ask for a paid one | All Claude plans. Free is limited to one |
| Who checked it | Listed in Claude's directory | Not verified by Anthropic, so use only vendors you trust |
| CRMs | HubSpot, Attio, Pipedrive, Close, Clarify, Day AI | folk, Omniscient and others with an MCP server |

MCP (Model Context Protocol) is the open standard behind both. It lets an AI app use the tools another app offers.

HubSpot's guide says you need a paid Claude plan. Close says the same for the web, but its connector also works in the Claude desktop app on the free plan.

## How to connect Claude to a CRM in the directory

The first steps are the same for every CRM:

```steps
1. Open Connectors: In Claude's sidebar, click Customize, then Connectors.
2. Find your CRM: Click +, then search for its name.
3. Connect: Click Connect and sign in with your CRM account.
4. Choose the workspace: If you have more than one, check that you pick the right one.
5. Turn it on in a chat: Click + under the message box, then Connectors, and switch your CRM on.
```

What you see after signing in depends on the CRM:

- **HubSpot:** You choose the permissions on HubSpot's page, then click Connect app. If you aren't allowed to install apps, a Super Admin has to approve the connector first. Here is [HubSpot's guide](https://knowledge.hubspot.com/integrations/set-up-and-use-the-hubspot-connector-for-claude).
- **Attio:** Choose your workspace and click Confirm access. Claude sees [what you can see in Attio](https://attio.com/apps/claude).
- **Pipedrive:** Click Allow and install. If a tool seems to be missing, turn on the setting that loads all tools, as [Pipedrive's guide](https://support.pipedrive.com/en/article/mcp-claude) explains.
- **Close:** Choose your organization and one of three levels: read, write safe or write destructive. [Close's guide](https://help.close.com/docs/mcp-server) lists what each one allows.
- **Clarify:** Add it from the directory, click Connect, then choose your organization. [Clarify's page](https://www.clarify.ai/integrations/mcp) has the details.

## How to add your CRM as a custom connector

Use this when your CRM has an MCP server but isn't in the directory. You need its address, which is on the vendor's MCP page.

```steps
1. Open Connectors: Click Customize, then Connectors, then + Add.
2. Choose custom: Select Add custom connector.
3. Paste the address: Enter it exactly as the vendor writes it, including everything after the slash.
4. Check the sign-in method: Claude fills this in. It's often OAuth, which means you log in as usual.
5. Add and connect: Click Add, sign in to your CRM and approve the access.
```

These are the addresses for two CRMs in this guide:

- **Omniscient:** `https://app.tryomniscient.com/api/mcp`
- **folk:** `https://mcp.folk.app/mcp`

In Omniscient, an owner or admin of your workspace signs in, checks a short list of what Claude may do and presses Allow. They can pick read only, or read and write. In folk, Claude gets the same access that you have.

You can test either one with a question you know the answer to, such as when you last spoke to a certain customer.

If the address changes later, remove the connector and add it again. Claude doesn't let you edit a custom connector.

### In Claude Code

If you work in a terminal, one command adds the server. For Day AI, it looks like this:

`claude mcp add day-ai --transport http https://day.ai/api/mcp`

Change the name and address for another CRM. Then start Claude Code and type `/mcp` to check that it's there.

## How to set it up for a whole team

On Claude's Team and Enterprise plans, an owner does the first part and each person finishes with their own login:

![Setting up a CRM connector for a team in four steps: an owner adds the connector in Organization settings, the owner sets what each tool may do, each person connects with their own CRM login, and the team tests with one read-only question](/assets/blog/connect-claude-to-crm/team-setup.svg)

1. **An owner adds the connector.** Go to Organization settings, then Connectors, and add your CRM from the list or as a custom connector.
2. **The owner sets the limits.** Open the connector's Tools tab. Each tool can be Always allow, Always ask or Blocked, and members can't override this for themselves.
3. **Each person connects.** They open Connectors, find the CRM and sign in with their own login.

The third step protects your data. Because everyone uses their own login, a new rep can't see more in Claude than in the CRM. A shared API key gives everyone the access of that key, so it's best avoided for a CRM.

If you're not an owner, open the CRM's page in the directory and click Request. On Team plans, requests are on by default.

## What should Claude be allowed to change?

Start with little access and add more as you see that the answers are right. Here's a careful order to follow:

```graphic
kind: rows
# Open up access one step at a time
Week 1 | [= Read only] | Ask questions and compare the answers with your CRM
Week 2 | [= Add] | Let Claude add notes and tasks, with Always ask on
Week 3 | [= Update] | Let it change deal fields, still with Always ask on
Later | [= Allow some] | Use Always allow for reading. Keep asking for changes
Not yet | [- Delete] | Block tools that delete records
```

HubSpot gives similar advice. It suggests setting write tools to Needs Approval, so Claude shows you each change first. Its connector can't delete records and changes up to 10 at a time, which limits the damage from a wrong request.

It's also worth knowing that emails and notes in your CRM can contain text written by strangers, and some of it could try to give Claude instructions. Read what Claude proposes before you approve it, especially when it has just read an email from someone you don't know.

## A weekly sales routine with Claude and your CRM

It's easier to keep using the connection when it's tied to moments you already have in your week. Here's an example for one rep:

| When | What to ask Claude |
|---|---|
| Monday, 9:00 | "List my open deals in [CRM] that close this month. For each, tell me the last contact and the next step." |
| Before each call | "Read everything we have on [company]. What did they ask for that we haven't answered?" |
| After each call | "Add this to the [company] deal as a note: [notes]. Create a task for the next step. Show me both first." |
| Wednesday | "Which deals have had no reply for a week? Draft a short message for each, based on our last email." |
| Friday, 16:00 | "What changed in my pipeline this week? Write five lines for my manager." |

Save the ones you like in a Claude project, with a few lines about your sales stages and what counts as a good next step. Then you don't have to explain it every time.

For longer questions, HubSpot suggests using Claude's latest models. It also helps to ask for the source: "Link each answer to the record it came from."

## When your CRM should do the work instead

Claude helps when you open it and ask. If you want something to happen after every call, or as soon as an email arrives, set it up in the CRM. Most of the CRMs in this guide have workflows or AI features for this, and the plan they start on varies.

### How this works in Omniscient

[Omniscient](/) is one example. It's an agentic CRM for B2B sales teams, which means it has a built-in AI agent, Otto, that works on your records without a prompt. Claude can then read the results. Here's how the two share the weekly routine above.

**After each call, Otto does the writing.** It takes the transcript that Google Meet, Zoom or Teams makes and writes the notes on the deal. Say the buyer mentions that the CFO needs a security questionnaire by Friday. Otto suggests a next step and a new close date, and you press the check mark on each one:

![A $96,000 deal in Omniscient with two suggestions ringed, a close date of December 18 and a next step to send the security answers to Tom by Friday](/assets/blog/product/suggested-updates.webp "Two suggestions on the deal after a call, with no note to paste")

**On Monday, Claude reads the results.** Your question about deals that close this month now returns "Send the security answers to Tom by Friday" as the next step, because the field was filled in. To connect it, paste the address from earlier and approve this screen:

![The Connect Claude to Northwind screen in Omniscient, listing search and read, add and update records, and add notes, with Cancel and Allow buttons](/assets/blog/product/connect-claude.webp "The approval screen an owner or admin sees")

**On Wednesday, a workflow sends the reminders.** In place of asking Claude for deals with no reply, you set a rule once. When a deal moves to Proposal, it waits three days, checks for a reply and sends a short email in the same thread if there isn't one.

![The Runs tab of an Omniscient workflow called Follow up on proposals, with 9 emails sent, 3 replies and four people at different steps](/assets/blog/product/workflow-runs.webp "Nine follow-ups sent and three replies, with each person's next step")

Here are Omniscient's main features for a team that uses Claude:

- **Claude connection (Starter):** more than 80 tools, and up to 100 records updated at once
- **Email and calendar sync (Starter):** up to a year of history, from 1 inbox on Starter or 3 on Growth
- **Workflows (Starter):** emails, waits, branches, field updates and Slack alerts, with up to 50 steps
- **Call notes, briefs and deal updates (AI add-on):** for external meetings only, or for all of them
- **Lead finding (free):** people who fit your ideal customer arrive in one list, up to your plan's contacts. Searching for other buyers in a sentence needs the AI add-on
- **Chrome extension (free):** a person's record beside their LinkedIn profile, for a quick fact without opening a chat

Omniscient is [$19 a month for the whole team](/pricing/) on Starter and $69 on Growth, plus $20 a month for each person who uses Otto. It's a good fit if you want lead finding, outreach and deals in one place.

There are a few reasons to choose something else. Omniscient has no built-in phone dialer, so Close suits teams that call all day. It doesn't send newsletters or other bulk marketing email, which HubSpot does. And because it isn't in Claude's directory, you add it with the server address above.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=connect-claude-to-crm&start=crm
```

## Why Claude can't connect to your CRM

- **Your CRM isn't in the list on a Team plan.** An owner has to add it for the organization first.
- **Sign-in fails.** Disconnect the connector and connect it again in a private window. If that doesn't work, remove Claude's access in your CRM's settings and start over.
- **Claude says it can't see the CRM.** Open + in the chat, then Connectors, and check that the switch is on.
- **A custom connector times out.** Claude connects from Anthropic's servers, even when you use the desktop app. A CRM on a private network or behind a VPN can't be reached that way.
- **"You already have a connector with this URL."** The address was added before. Look for it in your list, or ask an owner.
- **A record is missing.** Check that you can open it in the CRM with the same login. Claude follows your permissions.
- **New permissions don't show up.** In HubSpot, each person has to reconnect after a Super Admin changes what the connector may access.

## Conclusion

Connecting Claude to your CRM takes only a few minutes for one person. Search the directory first, use a custom connector if your CRM isn't there, and let each person sign in with their own account. Keep Claude on read only for the first week, and add changes one type at a time.

The quality of the answers depends on what's in the CRM. If yours is often out of date, look for one that records emails and meetings on its own. Omniscient reads new mail every few minutes and files it on the right customer, and it [connects to Claude](/product/mcp/) on both paid plans, from $19 a month for the whole team. If you're still choosing a CRM, [what an AI CRM is](/blog/what-is-an-ai-crm/) is a helpful place to start.

Once you're connected, try the Monday question from the routine above. It only reads your data, and it'll quickly show you how useful this can be for your team.

```faq
Q: Can Claude connect to your CRM?
A: Yes, if your CRM is in Claude's Connectors Directory or has an MCP server. HubSpot, Attio, Pipedrive, Close, Clarify and Day AI are in the directory. You can add folk and Omniscient with their server address.
Q: Is the Claude connection to a CRM free?
A: Claude allows one custom connector on its Free plan. Some CRMs ask for a paid Claude plan, including HubSpot. On the CRM side, HubSpot, Attio, Pipedrive, Close and folk include the connection in every plan. Omniscient includes it in Starter and Growth.
Q: Can Claude update deals in a CRM?
A: Yes, if you give it write access. Set write tools to Always ask, so Claude shows you the change before it saves. In Omniscient, you can also choose a read-only connection when you approve it.
Q: Can a whole team use one connection?
A: An owner adds the connector once for a Team or Enterprise plan, then each person signs in with their own CRM login. This keeps everyone inside their own permissions.
Q: Does Claude work with Salesforce or Zoho CRM?
A: Search Claude's directory for the name first. If it isn't there, check the vendor's help center for an MCP server address and add it as a custom connector.
```

```cta
Give Claude a CRM where emails, meetings and next steps are already filled in. Start free in Omniscient with the CRM and 25 contacts.
```
