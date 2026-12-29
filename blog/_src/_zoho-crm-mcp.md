---
title: "Zoho CRM MCP: Features, Setup and 3 Alternatives"
slug: zoho-crm-mcp
target_keyword: "zoho crm mcp"
meta_description: "Zoho CRM has six kinds of MCP server and two places to find them. Which one to pick, how to connect Claude, Cursor or VS Code, and what to ask on day one."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Zoho CRM gives you five ready MCP servers and lets you build more. Here's which one to connect first, and the clicks for Claude, Cursor and VS Code."
---

# Zoho CRM MCP: Features, Setup and 3 Alternatives

Zoho has an app for everything. It has an app for invoices, an app for running events, an app for building apps. So it shouldn't surprise you that when you go looking for "the Zoho CRM MCP server", there isn't one. There are five, waiting in your account. Plus the ones you can make yourself. Plus a separate product called Zoho MCP.

People give up around here. That's a shame, because behind the menu it's one of the most careful setups of any CRM. You can connect a server that can only read, and leave the one that rebuilds your CRM alone.

**Zoho CRM MCP is a set of servers from Zoho that let AI apps like Claude work with your CRM. Start with `crm-data-insights`, which is read only. You'll find it in Zoho CRM under Setup, then Developer Hub, then MCP for AI Agents. In Claude you can also add Zoho CRM from the directory.**

## Which Server Is Which

Forget the technical names for a second. Picture the people you'd let into your office.

```graphic
kind: rows
# Six servers, six visitors
crm-data-insights | [+ Start here] | The analyst. Reads records and fields, changes nothing
crm-data-operations | [~ Week two] | The assistant. Creates, updates and deletes records, in bulk too
crm-automation | [~ Admins] | The process person. Builds and edits workflow rules
crm-module-customisation | [~ Admins] | The builder. Changes modules, fields and page layouts
Global server | [- Careful] | Someone with every key. All the tools, and you can't remove any
Custom server | [= Later] | Whoever you design. You pick each tool
```

For each one, you decide two things in Zoho: **which tools** it has, and **who** may connect to it. (The global server is the exception. Its tools are fixed, and you only choose who.) Zoho also keeps a log of what happens through each server. I'd call that log the best feature here, because in week three somebody will ask who changed the price on the Hendricks deal, and you'll have an answer.

You can connect more than one. The AI picks the right server for each request.

### And what's "Zoho MCP", then?

A different product, with [its own page](https://www.zoho.com/mcp/). It's a workshop for building servers that reach across Zoho's apps, so CRM plus Mail plus Projects, and hundreds of outside ones. Go there if your question needs CRM and Desk in the same breath. If you only want the CRM, stay with the servers above. They're ready.

## How to Set It Up

### In Claude, the quick way

Open the directory, search for **Zoho CRM**, click Connect and sign in.

Zoho keeps customer accounts in separate regions, and its Claude listing has a different address for each: United States, Europe, India, Australia, Canada, Saudi Arabia, Japan and the UAE. Choose the one your Zoho account belongs to. If you're not sure, look at the web address when you're logged in: `zoho.com`, `zoho.eu`, `zoho.in` and so on. If sign-in fails and you can't see why, check this first.

This listing comes with a wide set of tools, including deleting records and creating fields. So visit its settings in Claude and block the ones you don't want.

### In Claude, the careful way

This connects the read-only server and nothing else.

```steps
1. Find the server: In Zoho CRM, go to Setup, then Developer Hub, then MCP for AI Agents.
2. Copy its address: Choose crm-data-insights and copy the name and the server URL.
3. Add it to Claude: In Claude Desktop, go to Plugins, then Connectors, click Add and choose Add Custom Connector.
4. Paste and sign in: Paste the name and URL, click Add, and log in to your Zoho CRM organization.
```

It's two minutes longer, and there's nothing to block afterward because there's nothing in there that bites. This is the one I'd do.

### In Cursor and VS Code

On the same screen in Zoho, click **Install** next to a server and pick your editor from the list. It opens with the details filled in. Click Install there too, and sign in.

One warning about those server addresses. They're long, they belong to your organization, and they aren't for sharing. Treat them like a spare key.

## Say You Sell Tiles

Say you distribute tiles, with two showrooms and six reps. Zoho CRM has been there for years. So have 87 fields on the Deals page, and nobody remembers what "Status 2" was for.

![A month with Zoho CRM MCP: read in week one, fix records in week two, add a rule in week three, share it in week four](/assets/blog/zoho-crm-mcp/month.svg)

**Week 1, read only.** Connect `crm-data-insights` and ask it the things you've been too busy to click for.

> Which deals over $5,000 haven't changed in 30 days? Group them by rep and showroom. Give me the last note on each.

> Look at the Deals module. Which fields are empty on almost every deal from this year?

The second answer will be a long list, and "Status 2" will be on it.

**Week 2, fix the records.** Add `crm-data-operations`, for yourself and one other person.

> Find contacts at the same company with slightly different company names, like "Hendricks Build" and "Hendricks Building Ltd". Show me the pairs. Don't change anything yet.

Then approve them a few at a time. If one goes wrong and a record is deleted, it sits in Zoho's recycle bin, where you can restore it.

**Week 3, one rule.** Now `crm-automation`, for whoever runs your Zoho.

> Create a workflow rule: when a deal stays in "Samples sent" for 10 days, create a task for the owner to call. Explain it to me before you save it.

Building a workflow rule by hand in Zoho takes most people a coffee and a help page. Saying it takes one breath, and that's the server's best trick.

**Week 4, share it.** Give the reps the read-only server. Only that one. They'll want it most, on the way to a customer: "what did we last quote Hendricks, and did they like the gray?"

I'd leave `crm-module-customisation` off until you've cleaned those 87 fields. Then use it once, with someone watching, and switch it off again.

## The Honest Downsides

**The choice comes first.** Other CRMs give you one server and one button. Here you read a page before you get to ask a question.

**The names and menus don't always match.** Zoho's page for Claude, its page for editors and the menu in your account can use different words for the same thing. If a step looks wrong, look for anything called MCP in Setup.

**Access follows the person.** The AI can do what your Zoho profile allows and no more. That's right, but if everybody in your company is an administrator, and in small companies they are, then so is everybody's AI. Fix the profiles first.

**It isn't clear about plans.** We didn't find a line in Zoho's MCP pages that says which CRM editions include it. Look for "MCP for AI Agents" in your own Setup menu. If it isn't there, ask Zoho.

## 3 Zoho CRM MCP Alternatives

If Zoho already runs your invoices and your help desk, stay where you are. These are for people who are choosing a CRM, or who read about six servers and felt tired.

```tools
Tool | Domain | What it is | Plans with MCP | Best for
Omniscient | tryomniscient.com | A CRM that fills itself in | Every plan | One small server, little to set up
Zoho CRM | zoho.com | A CRM in a big family of apps | Check your account | Teams already on Zoho
HubSpot | hubspot.com | Sales, marketing and service | Every plan | One connection across departments
Attio | attio.com | A CRM you shape yourself | Every plan | Custom data with less menu
```

**HubSpot** has one connector for sales, marketing and service records, and you're connected in a few clicks. The price climbs as you add seats and features, though, so do that sum before you move. See [HubSpot CRM pricing](/blog/hubspot-crm-pricing/).

**Attio** lets you design your own records, like Zoho does, in a cleaner place. It has fewer sister apps, so your invoices stay elsewhere.

**[Omniscient](/)** is ours. Its [MCP server](/product/mcp/) is one address with five tools, read only if you want, and nothing in it can delete. The CRM fills itself in from your inbox and calendar, so there's a lot less of week 2. What it isn't is a suite. It won't do your invoicing, your stock or your help desk, and if you've got tiles to count, you'll need something that counts them.

![A morning view in Omniscient of the deals to look at this week](/assets/blog/product/otto-deals-this-week.webp "The week 1 question, asked inside Omniscient")

Omniscient has a Chrome extension as well, which shows past emails and meetings next to a person's LinkedIn profile.

![Past emails and meetings with a person in the Omniscient side panel](/assets/blog/product/extension-activity.webp "The history with one person, in one place")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=zoho-crm-mcp&start=crm
```

## Conclusion

Go to Setup, Developer Hub, MCP for AI Agents, and connect `crm-data-insights`. Ignore the other five for a week. Once you trust the answers, add one server at a time and one person at a time.

And if you find out what "Status 2" was for, write it down.

```faq
Q: Does Zoho CRM have an MCP server?
A: Yes, several. Each organization gets a global server and four ready-made ones for reading, records, automation and customizing. You can also create your own.
Q: What's the difference between Zoho CRM MCP and Zoho MCP?
A: Zoho CRM MCP is a set of ready servers for the CRM. Zoho MCP is a separate product for building servers that reach many Zoho apps and outside tools.
Q: Can I connect Zoho CRM to Claude?
A: Yes. Add Zoho CRM from Claude's directory, or copy a server's URL from your Zoho Setup and add it as a custom connector.
Q: Can the AI delete my Zoho records?
A: Only if the server has the tool and your profile allows it. Deleted records go to the recycle bin first. The crm-data-insights server can't delete anything.
Q: Do I need a developer to set it up?
A: No. For Claude it's a matter of copying an address and signing in. An admin should decide which servers are on and who can use them.
```

```cta
Want a CRM with less to set up? See how Omniscient looks with your own inbox.
```
