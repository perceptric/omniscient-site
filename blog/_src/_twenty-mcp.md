---
title: "Twenty CRM MCP: Setup, Tools and 4 Alternatives"
slug: twenty-mcp
target_keyword: "twenty crm mcp"
meta_description: "Set up the Twenty CRM MCP server on Cloud or your own server. The config to copy, OAuth or API key, which mode to use, the tools to block, and 4 alternatives."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Twenty's MCP server can change records, fields, workflows and roles. Here's how to connect it, which mode to pick and which tools to switch off first."
---

# Twenty CRM MCP: Setup, Tools and 4 Alternatives

Most CRMs hand your AI a reading lamp and a pencil. Twenty hands it the keys to the building.

That's not a complaint. Twenty is the open source CRM, the one people pick because they want to change everything about it. So its MCP server doesn't stop at "find a contact" and "add a note". It can create fields, build workflows, set up dashboards and edit roles. You can sit in Claude, describe the CRM you wish you had, and watch it appear.

You can also ask it to tidy up some duplicates and find out what `destroy_records` means.

So this guide has the setup, which is short, and then the part I'd read twice: what to switch off.

**Twenty has an MCP server in every Cloud workspace, and self-hosted ones have it too. The address is your own workspace address with `/mcp` at the end, such as `https://yourcompany.twenty.com/mcp`. Paste the config from Settings → AI → MCP into Claude, Cursor or another AI app, sign in, and the AI gets the same access as your role in Twenty.**

## What It Can Do

About a hundred tools, which sounds like a lot until you see that they fall into five piles:

```graphic
kind: rows
# Twenty's tools, from harmless to permanent
Look | [+ Let it run] | Find, group and search records, read the schema and fields
Write | [~ Ask first] | Create, update, upsert and merge records
Send and file | [~ Ask first] | Email, calendar and file tools
Rebuild | [~ Admins only] | Create fields, workflows, dashboards, views, webhooks, roles and agents
Remove | [- Block destroy] | Delete goes to the trash and can be restored. Destroy is for good
```

The labels on the right are my advice, not Twenty's settings. Which tools you see depends on your role, so a rep with a modest role gets a modest list.

Two things here are unusual for a CRM.

One is `group_records`. The AI can ask Twenty to do the counting, so "pipeline by owner" comes back as totals rather than as three hundred deals the AI has to add up itself. AI apps are poor at adding up three hundred of anything.

The other is skills. If you've written skills in your Twenty workspace, such as how you prepare for a meeting, Claude can load them straight from the server. Write it once, and everybody's AI does it your way.

## How to Set It Up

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

And here's where it goes:

| App | Where to put it |
|---|---|
| Claude Desktop, Mac | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Code | `.mcp.json` in the project, or `~/.claude.json` for you alone |
| Cursor | `.cursor/mcp.json` in the project, or `~/.cursor/mcp.json` |
| ChatGPT | No file. Turn on Developer Mode in Settings → Apps & Connectors → Advanced settings, then use Create |

If the file already has other servers in it, add the `twenty` part next to them. Don't paste a second `mcpServers` block underneath. One missing comma in there and nothing loads, which has ruined more afternoons than any bug in the CRM.

### On your own server

It's the same snippet with your own domain. One setting decides whether sign-in works: `SERVER_URL` has to match the public address of your Twenty, exactly.

```
SERVER_URL=https://crm.yourcompany.com
```

Twenty builds its sign-in addresses from that line. If it still says `localhost` from the day somebody installed it, the browser window will send you somewhere that isn't there.

Remember where the AI app sits, too. Claude in the browser reaches your server from Anthropic's side, over the public internet. A Twenty that's only visible on your office network won't answer it. Claude Code or Cursor on a laptop inside that network will do fine.

### OAuth or an API key?

Pick OAuth for people. Nothing secret sits in a file, and each person's own role applies.

Pick an API key for a script or an app that can't open a browser. Create it at Settings → Developers → API, then give the key its own role at Settings → Members → Roles. **Do that second step.** Think about what the script needs, and give it that and no more.

## Pick the Right Mode

Twenty's server speaks in three ways, and the wrong one makes your AI slow and forgetful.

![Twenty MCP has three modes: standard with about a hundred tools, direct with several hundred, and meta with only a few](/assets/blog/twenty-mcp/modes.svg)

Every tool comes with a description the AI has to read. A hundred is fine for apps that fetch tools as they need them, which Twenty says Claude, Claude Code, Codex and ChatGPT do by default. An app that reads the full list at the start will spend its attention on the menu instead of on your question.

So: start with the plain address. If your app gets vague or complains about too many tools, add `?mode=meta`. Use `?mode=direct` when you want exact tools for each object, or when you need the functions of apps you've installed in Twenty.

## A First Hour With It

Say you rent out sound and lighting for festivals. Two of you share a Twenty workspace, there are 300 deals in it, and "Festival" has been typed into the company name because nobody made a field for it.

**Minutes 0 to 10. Read only.**

> Describe my Twenty workspace: every object, how many records each has, and which fields are mostly empty. Don't change anything.

You'll learn something. Usually that several of your fields were a good idea once.

**Minutes 10 to 25. One real question.**

> Group my open opportunities by stage and give me the count and total for each. Then list the ones with no activity in 30 days.

Check the totals against Twenty. If they match, you can trust it with the next one.

**Minutes 25 to 45. One change to the shape of things.**

> I want an "Event type" field on opportunities with the options Festival, Corporate, Wedding and Theater. Show me exactly what you'd create. Wait for my yes.

This is what Twenty's server is for. In most CRMs that's a settings page and a video. Here it's a sentence and a yes.

**Minutes 45 to 60. Ten records, not 300.**

> Fill in Event type for the 10 most recent opportunities, using the company name and the notes. Show me a table first: deal, your choice, why.

Ten, because you'll read ten. When those are right, let it do the next fifty.

## What to Switch Off

In Claude, open the connector's settings, where each tool can be set to allow, ask or block. Do these four before a colleague gets access:

- **Block `destroy_records`.** There's no trash behind it. Delete with `delete_records`, which can be undone.
- **Ask before `merge_records`.** Two people called Tom Bauer are sometimes two people called Tom Bauer.
- **Ask before anything that sends email.** It goes out with your name on it.
- **Keep roles, fields and workflows with one person.** If three people reshape a CRM through three chats, you get three CRMs.

And do a real export first. It takes a minute, and you'll be braver afterward.

## When It Doesn't Connect

```graphic
kind: rows
# The three usual suspects
401 or "Unauthorized" | [~ Sign-in] | Clear the saved login in your AI app and connect again, or check the key hasn't expired
No browser window | [~ The app] | It may not support OAuth. Use an API key
It times out | [~ The address] | Open the address from the same machine. On your own server, check SERVER_URL
```

## 4 Twenty CRM MCP Alternatives

Twenty itself says it isn't for "teams that want a CRM they never have to think about." I like a vendor who writes that down. If you read it and thought "that's me", here's where to look.

```tools
Tool | Domain | What it is | Plans with MCP | Best for
Omniscient | tryomniscient.com | A CRM that fills itself in | Every plan | Selling, with little upkeep
Twenty | twenty.com | An open source CRM | Every Cloud plan | Owning and reshaping everything
Attio | attio.com | A flexible CRM, hosted for you | Every plan | Custom data without a server
HubSpot | hubspot.com | Sales, marketing and service in one | Every plan | One system for several teams
Close | close.com | A CRM with calling inside | Every plan | A team on the phone all day
```

**Attio** is the nearest in spirit. You get your own objects and a long tool list, and somebody else runs the servers. You can't host it yourself. There's more in our [Attio review](/blog/attio-review/).

**HubSpot** makes sense once marketing and support want in as well. Its server covers a lot of ground, though you bend to HubSpot's shape more than it bends to yours.

**Close** is for people who dial. Its server has three levels of access you choose at sign-in, from read only up to deleting, which is a tidy idea I wish more would copy. See [our Close review](/blog/close-crm-review/).

**[Omniscient](/)** is ours, and it's close to the opposite of Twenty. You don't build it. You connect your inbox and calendar, and it adds the people, companies and deals, then suggests what to do next. [Its MCP server](/product/mcp/) is small on purpose: search, open, list, update, add a note. No tool deletes anything. Stay with Twenty if you want the code, your own server or an AI that can redesign the CRM. We don't offer those.

![A list of companies in Omniscient, added from the inbox and calendar](/assets/blog/product/companies-list.webp "The list fills in from email and meetings, so there's no building phase")

For a quick look without a prompt, Omniscient also has a Chrome extension that keeps your CRM in a side panel.

![The People tab of the Omniscient side panel, listing people in the CRM](/assets/blog/product/extension-people-tab.webp "Your CRM in a side panel")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=twenty-mcp&start=crm
```

## Conclusion

Twenty's MCP server is one of the most powerful in any CRM, and "powerful" is a compliment and a warning. Export your data, connect with OAuth, block the destroy tool, and spend the first hour the way the sound and lighting people did.

After that, go and make the field you've been typing into the company name.

```faq
Q: Does Twenty CRM have an MCP server?
A: Yes. Every Twenty Cloud workspace has one, and self-hosted workspaces can use it at their own address.
Q: What is the Twenty MCP server URL?
A: It's your workspace address followed by /mcp, for example https://yourcompany.twenty.com/mcp. There's no shared address for all customers.
Q: Can I use Twenty MCP on a self-hosted instance?
A: Yes. Use your own domain with /mcp and make sure SERVER_URL matches your public address, because the sign-in depends on it.
Q: Can the AI delete my data?
A: If your role allows it, yes. Deleted records go to the trash and can be restored. Destroyed records can't, so block that tool.
Q: How is it different from Twenty's own AI chat?
A: Twenty's chat lives inside Twenty and sees the page you're on. MCP brings Twenty to the AI app you already use, next to your other tools.
```

```cta
Prefer a CRM that builds itself from your inbox? Have a look at Omniscient.
```
