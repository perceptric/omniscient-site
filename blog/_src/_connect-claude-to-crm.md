---
title: "How to Connect Claude to Your CRM? (2027)"
slug: connect-claude-to-crm
target_keyword: "claude crm"
meta_description: "Connect Claude to HubSpot, Attio, Pipedrive, Close, Clarify, folk or Omniscient. Set it up for one person or a whole team, then build a weekly sales routine."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to connect Claude to your CRM alone or for a whole team, set what it may change, and use it in a normal sales week."
---

# How to Connect Claude to Your CRM? (2027)

To connect Claude to your CRM, open Customize in Claude, go to Connectors, search for your CRM and click Connect. If your CRM isn't listed, you can add it as a custom connector with its server address. Either way, you sign in with your CRM account, and Claude can then read your records and save changes you approve.

The setup takes a few minutes for one person. A team takes one more step, because an owner has to add the connector first. After that, the choices that matter are what Claude may change and what you'll use it for each week.

This guide covers all three: the setup, the permissions and a routine you can copy.

```callout
The steps come from Claude's help center and each CRM's own guide, read on December 27, 2026. Some guides still say "Settings, Connectors" where Claude now shows "Customize, Connectors".
```

## What can Claude do in your CRM?

**Once connected, Claude can find records, read the history of a customer, add notes and tasks, and update deals, within the permissions you already have in the CRM.**

It also works across your other apps. If you connect Gmail and your calendar as well, one request can use all three: "Look at tomorrow's meetings, find each company in the CRM, and write me a short brief for each."

Some CRMs show more than text. In Claude, Close can display a lead, a contact or a task as a card with a link to the record. The connection works in Claude on the web, on the desktop and on your phone, once it's set up.

## Directory or custom connector: which one do you need?

There are two ways to add a CRM. The directory is quicker, so check it first.

![Two ways to connect Claude to a CRM. The directory has HubSpot, Attio, Pipedrive, Close, Clarify and Day AI: search, connect and sign in. A custom connector suits folk, Omniscient and any CRM with an MCP server: paste the address, check the sign-in method and connect](/assets/blog/connect-claude-to-crm/two-ways.svg)

A few things differ between them:

| | Directory connector | Custom connector |
|---|---|---|
| What you need | The CRM's name | The CRM's server address |
| Who can use it | All Claude plans, though some CRMs ask for a paid one | All Claude plans. Free is limited to one |
| Who checked it | Listed in Claude's directory | Not verified by Anthropic, so use only vendors you trust |
| CRMs | HubSpot, Attio, Pipedrive, Close, Clarify, Day AI | folk, Omniscient and others with an MCP server |

MCP is the open standard behind both. It lets an AI app use the tools another app offers.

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
4. Check the sign-in method: Claude fills this in. For most CRMs it's OAuth, which means you log in as usual.
5. Add and connect: Click Add, sign in to your CRM and approve the access.
```

These are two addresses from CRMs in this guide:

- **Omniscient:** `https://app.tryomniscient.com/api/mcp`
- **folk:** `https://mcp.folk.app/mcp`

In Omniscient, an owner or admin of your workspace approves the connection and picks read only, or read and write. Every plan includes it. You can test it by asking which deals have gone two weeks without a reply, and Claude reads the answer from your live CRM.

Need to change the address later? You can't edit a custom connector. Remove it and add it again.

If you use Omniscient, there's a Chrome extension as well. It shows a person's record next to their LinkedIn profile or email, which is quicker than a chat when you only need one fact.

![A person's full record in the Omniscient side panel, next to their LinkedIn profile](/assets/blog/product/extension-record.webp "The record beside the page you're on")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=connect-claude-to-crm&start=crm
```

### In Claude Code

If you work in a terminal, one command adds the server. For Day AI, it looks like this:

`claude mcp add day-ai --transport http https://day.ai/api/mcp`

Change the name and address for another CRM. Then start Claude Code and type `/mcp` to check that it's there.

## How to set it up for a whole team

On Claude's Team and Enterprise plans, the work is split between two people:

![Setting up a CRM connector for a team in four steps: an owner adds the connector in Organization settings, the owner sets what each tool may do, each person connects with their own CRM login, and the team tests with one read-only question](/assets/blog/connect-claude-to-crm/team-setup.svg)

1. **An owner adds the connector.** Go to Organization settings, then Connectors, and add your CRM from the list or as a custom connector.
2. **The owner sets the limits.** Open the connector's Tools tab. Each tool can be Always allow, Always ask or Blocked, and nobody can override this for themselves.
3. **Each person connects.** They open Connectors, find the CRM and sign in with their own login.

The third step protects your data. Because everyone uses their own login, a new rep can't see more in Claude than in the CRM. If you use a shared API key instead, everyone gets the access of that key, so avoid it for a CRM.

If you're not an owner, open the CRM's page in the directory and click Request. On Team plans, requests are on by default.

## What should Claude be allowed to change?

Start narrow and widen it as you gain trust. Here is a sensible order:

```graphic
kind: rows
# Open up access one step at a time
Week 1 | [= Read only] | Ask questions and compare the answers with your CRM
Week 2 | [= Add] | Let Claude add notes and tasks, with Always ask on
Week 3 | [= Update] | Let it change deal fields, still with Always ask on
Later | [= Allow some] | Use Always allow for reading. Keep asking for changes
Not yet | [- Delete] | Block tools that delete records
```

HubSpot gives the same advice. It suggests setting write tools to Needs Approval, so Claude shows you each change first. Its connector can't delete records and changes up to 10 at a time, which limits the damage from a wrong request.

One more habit helps. Emails and notes in your CRM can contain text written by strangers, and some of it could try to give Claude instructions. Read what Claude proposes before you approve it, above all when it has just read an email from someone you don't know.

## A weekly sales routine with Claude and your CRM

A connection you never use is no help, so tie it to moments you already have. The example below is a normal week for one rep:

| When | What to ask Claude |
|---|---|
| Monday, 9:00 | "List my open deals in [CRM] that close this month. For each, tell me the last contact and the next step." |
| Before each call | "Read everything we have on [company]. What did they ask for that we haven't answered?" |
| After each call | "Add this to the [company] deal as a note: [notes]. Create a task for the next step. Show me both first." |
| Wednesday | "Which deals have had no reply for a week? Draft a short message for each, based on our last email." |
| Friday, 16:00 | "What changed in my pipeline this week? Write five lines I can send to my manager." |

Save the ones you like in a Claude project, with a few lines about your sales stages and what counts as a good next step. Then you don't have to explain it every time.

For longer questions, HubSpot suggests using Claude's latest models. It's also worth asking for the source: "Link each answer to the record it came from."

### When your CRM should do it instead

Claude works when you open it. Your CRM works all day. If you want something to happen after every call, set it up in the CRM.

For example, Omniscient's Pro plan writes notes from your Google Meet, Zoom and Teams transcripts and suggests what to change on the deal. In the screenshot below, the suggestions are ringed, and each waits for a yes:

![A deal in Omniscient with suggested updates to the close date and next step ringed, each with buttons to accept or dismiss](/assets/blog/product/suggested-updates.webp "Suggestions are ready after the call, without a prompt")

With that in place, Claude has current records to read, and your Monday question gets a better answer.

## Why Claude can't connect to your CRM

- **Your CRM isn't in the list on a Team plan.** An owner has to add it for the organization first.
- **Sign-in fails.** Disconnect the connector and connect it again in a private window. If that doesn't work, remove Claude's access in your CRM's settings and start over.
- **Claude says it can't see the CRM.** Open + in the chat, then Connectors, and check that the switch is on.
- **A custom connector times out.** Claude connects from Anthropic's servers, even when you use the desktop app. A CRM on a private network or behind a VPN can't be reached that way.
- **"You already have a connector with this URL."** The address was added before. Look for it in your list, or ask an owner.
- **A record is missing.** Check that you can open it in the CRM with the same login. Claude follows your permissions.
- **New permissions don't show up.** In HubSpot, each person has to reconnect after a Super Admin changes what the connector may access.

## Conclusion

Connecting Claude to your CRM is quick. Search the directory first, use a custom connector if your CRM isn't there, and let each person sign in with their own account. Keep Claude on read only for the first week, and add changes one type at a time.

What you get back depends on what's in the CRM. If your team rarely updates it, look for one that records emails and calls on its own. [Omniscient](/) does that, and it [connects to Claude](/product/mcp/) on every plan. If you are still choosing a CRM, start with [what an AI CRM is](/blog/what-is-an-ai-crm/).

```faq
Q: Can Claude connect to my CRM?
A: Yes, if your CRM is in Claude's Connectors Directory or has an MCP server. HubSpot, Attio, Pipedrive, Close, Clarify and Day AI are in the directory. You can add folk and Omniscient with their server address.
Q: Is the Claude connection to a CRM free?
A: Claude allows one custom connector on its Free plan. Some CRMs ask for a paid Claude plan, including HubSpot. On the CRM side, HubSpot, Attio, Pipedrive, Close, folk and Omniscient include the connection in every plan.
Q: Can Claude update deals in my CRM?
A: Yes, if you give it write access. Set write tools to Always ask, so Claude shows you the change before it saves. In Omniscient, you can also choose a read-only connection.
Q: Can my whole team use one connection?
A: An owner adds the connector once for a Team or Enterprise plan, then each person signs in with their own CRM login. This keeps everyone inside their own permissions.
Q: Does Claude work with Salesforce or Zoho CRM?
A: Search Claude's directory for the name first. If it isn't there, check the vendor's help center for an MCP server address and add it as a custom connector.
```

```cta
Give Claude a CRM that's always up to date. Try Omniscient free for 14 days.
```
