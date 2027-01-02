---
title: "Twenty CRM MCP: Setup, Tools and 4 Alternatives"
slug: twenty-mcp
target_keyword: "twenty crm mcp"
meta_description: "Set up the Twenty CRM MCP server on Cloud or your own server. The config to copy, OAuth or API key, which mode to use, the tools to block, and 4 alternatives."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Twenty's MCP server can change records, fields, workflows and roles. Here's how to connect it, which mode to pick and which tools to switch off first."
---

# Twenty CRM MCP: Setup, Tools and 4 Alternatives

Twenty is an open source CRM that teams choose because they can change almost everything about it. Its MCP server carries that over to your AI app. You can ask Claude or ChatGPT to find a deal, and you can also ask it to add a field, build a workflow or set up a dashboard.

That range makes the server very useful, and it means the permissions deserve some thought. This guide covers what the tools do, how to connect on Twenty Cloud or your own server, and which tools to restrict before your team starts using it. If Twenty turns out to be more than you need, there are four alternatives at the end.

**Twenty has an MCP server in every Cloud workspace, and self-hosted ones have it too. The address is your own workspace address with `/mcp` at the end, such as `https://yourcompany.twenty.com/mcp`. Paste the config from Settings → AI → MCP into Claude, Cursor or another AI app, sign in, and the AI gets the same access as your role in Twenty.**

MCP, or Model Context Protocol, is a shared standard that lets AI apps read and update other software.

## What Twenty's MCP server can do

There are about a hundred tools in the standard mode. They fall into five groups:

```graphic
kind: rows
# Twenty's tools, grouped by how much care they need
Look | [+ Let it run] | Find, group and search records, read the schema and fields
Write | [~ Ask first] | Create, update, upsert and merge records
Send and file | [~ Ask first] | Email, calendar and file tools
Rebuild | [~ Admins only] | Create fields, workflows, dashboards, views, webhooks, roles and agents
Remove | [- Block destroy] | Delete goes to the trash and can be restored. Destroy is permanent
```

The labels on the right are recommendations. They aren't Twenty's default settings. The tools you see depend on your role, so a rep with limited access gets a shorter list.

Two features are especially helpful:

- **Totals from the CRM:** With `group_records`, the AI can ask Twenty to do the counting. "Pipeline by owner" comes back as totals, which is more reliable than having the AI add up hundreds of deals itself.
- **Shared skills:** If your workspace has skills, such as how your team prepares for a meeting, Claude can load them from the server. Everyone's AI then follows the same steps.

## How to set up Twenty MCP

### On Twenty Cloud

```steps
1. Copy the config: In Twenty, go to Settings → AI → MCP and choose OAuth. The snippet already has your workspace address in it.
2. Paste it: Put it in your AI app's config file. The table below says where that is.
3. Restart the app: Quit it fully, then open it again.
4. Sign in: A browser window opens. Log in to Twenty and allow access.
```

The snippet looks like this:

```
{
  "mcpServers": {
    "twenty": {
      "type": "streamable-http",
      "url": "https://yourcompany.twenty.com/mcp"
    }
  }
}
```

Here's where it goes in each app:

| App | Where to put it |
|---|---|
| Claude Desktop, Mac | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Code | `.mcp.json` in the project, or `~/.claude.json` for you alone |
| Cursor | `.cursor/mcp.json` in the project, or `~/.cursor/mcp.json` |
| ChatGPT | No file. Turn on Developer Mode in Settings → Apps & Connectors → Advanced settings, then use Create |

If the file already lists other servers, add the `twenty` part next to them inside the same `mcpServers` block. Check the commas before you save, because one missing comma can stop the whole file from loading.

### On your own server

Use the same snippet with your own domain. Sign-in depends on one setting: `SERVER_URL` has to match the public address of your Twenty exactly.

```
SERVER_URL=https://crm.yourcompany.com
```

Twenty builds its sign-in addresses from that line. If it still says `localhost` from the first install, the browser window will open an address that doesn't work.

Think about where your AI app runs as well. Claude on the web connects to your server from Anthropic's side, over the public internet, so it can't reach a Twenty that's only available on your office network. Claude Code or Cursor on a laptop inside that network can.

### OAuth or an API key?

**Choose OAuth for people.** There's no secret stored in a file, and each person's own role applies.

**Choose an API key for a script** or an app that can't open a browser. Create it at Settings → Developers → API, then give the key its own role at Settings → Members → Roles. Limit that role to what the script needs, so a mistake in the script can't affect the rest of your CRM.

## Pick the right mode

Twenty's server has three modes. They differ in how many tools the AI sees at once, which affects how quickly and accurately it works.

![Twenty MCP has three modes: standard with about a hundred tools, direct with several hundred, and meta with only a few](/assets/blog/twenty-mcp/modes.svg)

Each tool comes with a description the AI has to read. A hundred is fine for apps that load tools as they need them, which Twenty says Claude, Claude Code, Codex and ChatGPT do by default. An app that loads the full list at the start has less room left for your question.

Begin with the plain address. If your app gives vague answers or complains about too many tools, add `?mode=meta`. Use `?mode=direct` when you want exact tools for each object, or when you need functions from apps you've installed in Twenty.

## How to spend your first hour

Say you rent out sound and lighting for events. Two people share a Twenty workspace with 300 deals in it. Event types have been typed into the company name, because nobody made a field for them. Here's a safe order to work in.

**Minutes 0 to 10: look around without changing anything.**

> Describe my Twenty workspace: every object, how many records each has, and which fields are mostly empty. Don't change anything.

This confirms the connection works, and it often shows you fields you can remove.

**Minutes 10 to 25: ask one question you can check.**

> Group my open opportunities by stage and give me the count and total for each. Then list the ones with no activity in 30 days.

Compare the totals with Twenty. If they match, you can move on to changes with more confidence.

**Minutes 25 to 45: make one change to the setup.**

> I want an "Event type" field on opportunities with the options Festival, Corporate, Wedding and Theater. Show me exactly what you'd create. Wait for my yes.

Changing the structure of the CRM from a chat is where Twenty's server goes further than many others, so it's worth trying early.

**Minutes 45 to 60: update a few records.**

> Fill in Event type for the 10 most recent opportunities, using the company name and the notes. Show me a table first: deal, your choice, why.

Ten is a number you can check properly. Once those are right, continue with the next fifty.

## Which tools to restrict

In Claude, open the connector's settings, where each tool can be set to allow, ask or block. Make these four changes before you give colleagues access:

- **Block `destroy_records`.** It removes records for good. Use `delete_records` instead, because those can be restored from the trash.
- **Ask before `merge_records`.** Two contacts with the same name can be two different people.
- **Ask before anything that sends email.** The message goes out under your name, so read it first.
- **Keep roles, fields and workflows with one person.** When several people change the setup through separate chats, it soon becomes inconsistent.

Export your data first as well. It takes little time, and it gives you a copy to go back to if a bulk change goes wrong.

## When it doesn't connect

```graphic
kind: rows
# Three common connection problems
401 or "Unauthorized" | [~ Sign-in] | Clear the saved login in your AI app and connect again, or check the key hasn't expired
No browser window | [~ The app] | It may not support OAuth. Use an API key
It times out | [~ The address] | Open the address from the same machine. On your own server, check SERVER_URL
```

## 4 Twenty CRM MCP alternatives

Twenty is a good choice if you want to own your CRM and shape it yourself. Cloud plans start at $9 per user a month billed annually, and self-hosting the Pro version is free. Twenty is also open about who it isn't for, and names "teams that want a CRM they never have to think about." If that describes your team, these four are worth comparing.

```tools
Tool | Domain | What it is | Plans with MCP | Best for
Omniscient | tryomniscient.com | An agentic CRM with lead finding and outreach | Starter and Growth | Finding leads, outreach and deals in one place
Twenty | twenty.com | An open source CRM | Every Cloud plan | Owning and reshaping everything
Attio | attio.com | A flexible CRM, hosted for you | Every plan | Custom data without a server
HubSpot | hubspot.com | Sales, marketing and service in one | Every plan | One system for several teams
Close | close.com | A CRM with calling inside | Every plan | A team on the phone all day
```

### Attio

- **Best for:** teams that want custom data without running a server
- **Pricing:** free for up to 3 people, then from $40 a month for the workspace and first user, billed yearly

Attio is a cloud CRM with a structure you can customize. Of these options, it's the closest to Twenty in approach. You can design your own objects and connect them to each other, and its MCP server is on every plan. Attio hosts everything for you, so there's no server to look after.

**The drawback** is that you can't host it yourself, and custom objects start on Pro, at $100 a month for the workspace and first user, billed yearly. Our [Attio review](/blog/attio-review/) covers the plans in detail.

### HubSpot

- **Best for:** companies where sales, marketing and support share one system
- **Pricing:** free for up to 2 users, and Sales Hub Starter from $20 a seat a month

HubSpot is a CRM platform that keeps sales, marketing and customer service on one database. Its AI connector works on every HubSpot plan, including Free. That makes it a practical choice once several departments need the same customer records.

**The drawback** for someone leaving Twenty is less freedom to change how the CRM works, and a big jump in price from Starter. Professional is $90 to $100 a seat a month, plus a one-time $1,500 onboarding fee.

### Close

- **Best for:** sales teams that work mainly by phone
- **Pricing:** from $9 a month for one user, or $35 per user a month for a team, both billed annually

Close is a sales CRM with email, texting and phone calls built in. Calling is part of every plan. Its MCP server offers three levels of access when you sign in: read only, adding new items, and editing or deleting. That makes it simple to give a new user limited access.

**The drawback** is the cost of phone use, because calls, texts and numbers are billed on top of the plan. See [our Close review](/blog/close-crm-review/) for examples.

### Omniscient

- **Best for:** B2B teams that want one CRM from the first lead to the closed deal
- **Pricing:** [Starter is $19 a month](/pricing/) and Growth $69, for the whole team. Email connects from 1 inbox on Starter and 3 on Growth, and the AI agent adds $20 a month for each person who uses it

[Omniscient](/) is an agentic CRM for B2B sales teams, hosted for you. It comes with the sales work already built in: a lead database, email and LinkedIn outreach, deal stages, and an AI agent called Otto. You'd choose it when you'd rather use a finished system than design one.

#### Connecting your AI app

Every customer uses the same address, `https://app.tryomniscient.com/api/mcp`. You paste it in Claude, ChatGPT or Cursor, sign in and press Allow, so there's no config file to edit and no mode to pick. [The server](/product/mcp/) has more than 80 tools. Switches on the connection decide what the AI may read and what it may change, which takes the place of restricting tools one by one.

![The approval screen for connecting Claude to Omniscient, with search and read, add and update records, and add notes, above Cancel and Allow buttons](/assets/blog/product/connect-claude.webp "One approval screen, where you see what Claude will be able to do")

The first-hour prompts from this guide work here too. "Group my open opportunities by stage and give me the count and total for each" is a good one to start with, because you can compare the answer with the totals at the top of the pipeline board. If a record is deleted by mistake, you can restore it from Trash for 30 days. A merge can't be undone, so keep the habit of reviewing pairs first.

#### The Event type example

For the sound and lighting company, you'd open Settings, Data model, Opportunities and press New field. Name it "Event type", choose Select and type the options Festival, Corporate, Wedding and Theater. Then select deals in the table and use bulk edit to fill in the field for several at a time.

![The data model page for Companies in Omniscient, listing fields such as Relationship, Health and ARR with their types, and a New field button](/assets/blog/product/data-model.webp "Fields are added from a settings page. Deals have the same page")

You can also let Otto fill a field. Each one can be set to Off, Suggest or Fill when empty. On Suggest, an email that mentions "the closing stage at our summer festival" leads to a suggested value of Festival on that deal, and you accept it with a check mark.

#### Finding the next customers

Omniscient also has its own lead database, so you don't need a separate tool for lists. On every plan, one list follows your ideal customer. Set it to event managers at conference venues in Texas with 50 to 500 employees, and people who fit arrive with verified work emails until the plan's contacts run out. You pick the ones you want and add them to a workflow: an email, a 3-day wait, then a follow-up for anyone who hasn't replied. If you also rent to theaters, the AI add-on lets you ask Otto for a second list in a sentence.

![A workflow in Omniscient with a 3-day wait and a branch that notifies the owner after a reply or sends another email](/assets/blog/product/workflow.webp "A follow-up that checks for a reply before it sends again")

Here are Omniscient's main features, with the plan each one needs:

- **Email and calendar sync (Starter):** people and companies are added from Gmail or Outlook, going back up to a year
- **New contacts:** 25 in total on the free plan, 100 a month on Starter and 1,000 on Growth
- **Custom objects and fields (free):** up to 50 objects, such as Events or Equipment
- **Chrome extension (free):** saves people from LinkedIn and shows their record beside Gmail
- **Outreach (Starter):** unlimited emails, and LinkedIn steps from 1 account on Growth
- **Call notes and deal updates (AI add-on):** from Zoom, Google Meet and Teams transcripts
- **Ask Otto (AI add-on):** questions about any customer, answered with the source
- **API and webhooks (Starter):** 600 requests a minute per key

**The drawback** is ownership. Omniscient isn't open source, and you can't host it yourself or change its code. One person also pays more to start, at $19 a month compared with $9 on Twenty's Cloud, and Otto adds another $20. For the two people in the example, Growth with Otto for both is $109 a month. Stay with Twenty if owning the code matters to you, or look at Attio if you want to shape the data without running a server.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=twenty-mcp&start=crm
```

## Conclusion

Twenty's MCP server can do much more than look up records, and it suits teams that like to shape their own CRM. The same reach means you should decide on permissions before you share it.

Start by exporting your data, connecting with OAuth and blocking `destroy_records`. Then follow the first-hour plan, and add one field your team has been missing. By the end, you'll know how far you want to take it. Enjoy building your setup.

```faq
Q: Does Twenty CRM have an MCP server?
A: Yes. Every Twenty Cloud workspace has one, and self-hosted workspaces can use it at their own address.
Q: What is the Twenty MCP server URL?
A: It's your workspace address followed by /mcp, for example https://yourcompany.twenty.com/mcp. There's no shared address for all customers.
Q: Does Twenty MCP work on a self-hosted instance?
A: Yes. Use your own domain with /mcp and make sure SERVER_URL matches your public address, because the sign-in depends on it.
Q: Can the AI delete my data?
A: If your role allows it, yes. Deleted records go to the trash and can be restored. Destroyed records can't, so block that tool.
Q: How is it different from Twenty's own AI chat?
A: Twenty's chat lives inside Twenty and sees the page you're on. MCP brings Twenty to the AI app you already use, next to your other tools.
```

```cta
Want your lead lists, outreach and deals in one CRM? Have a look at Omniscient.
```
