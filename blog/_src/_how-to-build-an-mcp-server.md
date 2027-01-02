---
title: "How to Build an MCP Server? Step-by-Step (2027)"
slug: how-to-build-an-mcp-server
target_keyword: "build mcp server"
meta_description: "Build an MCP server in about an hour with one short Python file. Copy the code, test it, connect it to Claude, and learn how to put it online for your team."
type: how-to
topic: crm
updated: 2026-12-30
summary: "One Python file, two tools and a spreadsheet: a small MCP server you can finish today, plus how to test it, share it and keep it safe."
---

# How to Build an MCP Server? Step-by-Step (2027)

If your team keeps asking one person to look things up in a spreadsheet, an MCP server can answer those questions through Claude or ChatGPT instead. MCP, or Model Context Protocol, is a shared standard that lets AI apps use other software and data. A small server fits in one Python file.

This guide builds a working one, step by step. Say you sell spare parts for espresso machines, and customers often ask whether you have a gasket for a Rancilio. By the end, a colleague can type that question into Claude and get the stock count from your own file. The code below was run as printed with Python 3.13, and you only need basic comfort with a terminal to follow along.

**To build an MCP server, install an official MCP SDK, write a small function for each thing the AI should be able to do, describe each one in plain words, and test it with the MCP Inspector. Then connect it to Claude on your computer, or put it online with a login so your team can use it.**

## First, check that you need one

You may be able to solve the problem without building anything. Look at these options first:

- **Your tool may already have a server.** HubSpot, Salesforce, Attio and Close all run their own, and so do many other well-known tools. Search Claude's directory before you start.
- **You may need an automation.** "When a deal is won, make an invoice" is a job for a workflow or a webhook, since an MCP server only acts when someone asks it something.
- **The file may be small and rarely change.** In that case, upload it to a Claude project.

Building your own makes sense when the data is yours, it changes often, and people ask about it regularly. The parts file in this example meets all three conditions.

## How an MCP server works

![How an MCP server works: a person asks Claude, Claude picks a tool, your server reads the file, Claude answers](/assets/blog/how-to-build-an-mcp-server/how.svg)

Your server offers a list of tools. A tool is a function with a name and a description. The AI reads the descriptions, decides which tool fits the question and calls it. Your code looks up the answer and sends it back.

The AI never opens your file directly. Through the server, it can only do what your tools allow, so you decide what it can see and change.

MCP servers can also share files and ready-made prompts. You can leave those for later, because tools cover most needs.

## Step 1: Set up the project

You need Python 3.11 or newer and `uv`, a tool that manages Python projects and their packages. If you don't have `uv`, install it from [astral.sh](https://docs.astral.sh/uv/). Then, in a terminal:

```
uv init parts
cd parts
uv add "mcp[cli]"
```

That installs the official MCP SDK for Python. If your team writes JavaScript, there's an official one for that too, and Anthropic has [a short walkthrough](https://claude.com/docs/connectors/building/quickstart).

Now put your data in the folder. This example uses a file called `stock.csv`:

```
sku,name,fits,in_stock,price
GH-058,Group head gasket 58 mm,"Rancilio, Expobar",140,4.50
PF-221,Pump 220 V,"Expobar, Bezzera",6,62.00
ST-014,Steam wand tip 4 hole,Rancilio,0,18.00
BO-330,Boiler gasket,"Bezzera, Rancilio",35,9.80
```

## Step 2: Write the server

Create a file called `parts.py` in the same folder and paste this in:

```
import csv
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

mcp = MCPServer("parts", version="1.0.0", subscriptions=False)
STOCK = Path(__file__).with_name("stock.csv")
READ_ONLY = ToolAnnotations(read_only_hint=True)


def rows():
    with STOCK.open(newline="") as f:
        return list(csv.DictReader(f))


@mcp.tool(annotations=READ_ONLY)
def find_parts(query: str) -> list[dict[str, str]]:
    """Search our spare parts by name or by the machine brand they fit.
    Use one or two words, such as "gasket" or "Rancilio". Returns up to 20 parts."""
    q = query.lower()
    return [r for r in rows() if q in f"{r['name']} {r['fits']}".lower()][:20]


@mcp.tool(annotations=READ_ONLY)
def check_stock(sku: str) -> str:
    """Say how many of one part we have. Needs the exact SKU, such as "GH-058".
    If you only know the name, call find_parts first."""
    for r in rows():
        if r["sku"] == sku.upper():
            return f"{r['name']}: {r['in_stock']} in stock at ${r['price']} each"
    raise ToolError(f"No part with SKU {sku}. Use find_parts to look it up.")


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

That's the whole server. Three parts of it are worth understanding before you adapt it.

**The words in triple quotes are instructions for the AI.** They look like comments, but the AI reads them to decide which tool to use. Write them as clearly as you would for a new colleague, and include an example of what to type.

**The error message says what to do next.** If the AI asks for a part number that doesn't exist, it's told to use `find_parts`, so it can correct itself. A plain "Error" gives it nothing to work with, and it may guess at an answer.

**`READ_ONLY` tells the app these tools only look things up.** An app can use that hint to skip its confirmation question. It's only a hint, so it doesn't block anything. What keeps your data safe here is that none of the tools can change it.

## Step 3: Test it before you connect an AI

The MCP project has a free tester called the Inspector. It needs Node.js. From the `parts` folder, run:

```
npx @modelcontextprotocol/inspector uv run parts.py
```

A page opens in your browser. Connect, open the list of tools, and call `check_stock` with `PF-221`. You should see:

```
Pump 220 V: 6 in stock at $62.00 each
```

Next, try inputs that could cause trouble. Enter a part number that doesn't exist, leave the search empty, and type "GASKET" in capitals. The AI is likely to send requests like these sooner or later, and problems are easier to fix now than after your team starts using it.

## Step 4: Connect it to Claude

This part is for Claude's desktop app, with the server on your own computer. Open its config file, or create it if it isn't there:

- **Mac:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

```
{
  "mcpServers": {
    "parts": {
      "command": "uv",
      "args": ["--directory", "/full/path/to/parts", "run", "parts.py"]
    }
  }
}
```

Use the full path to the folder. Then quit Claude fully, with Cmd+Q on a Mac or Quit from the tray icon on Windows. If you only close the window, Claude keeps running and won't load the new server.

Open it again and ask:

> Do we have a gasket for a Rancilio, and how many?

It should find two, the group head gasket and the boiler gasket, and tell you there are 140 and 35. If it does, your MCP server is working.

## Step 5: Share it with your team

A server on your laptop only works for you, and only while the laptop is on. For everyone else to use it, it has to run online. Change the last line:

```
mcp.run(transport="streamable-http")
```

The server now runs as a small web service, and Claude no longer has to start it. On your own machine it answers at `http://127.0.0.1:8000/mcp`. To share it, you need three things:

```graphic
kind: rows
# From your laptop to your team
A place to run | [= Hosting] | Any host that runs Python and gives you an https address
A login | [- Required] | Sign-in with OAuth, or at the least a secret key in the request
The address | [+ Then share] | In Claude, an owner adds it under Organization settings, Connectors, Add, Custom, Web
```

The login is the most important of the three. Without one, anyone who finds the address can read your stock, prices and customers. If you haven't set up sign-in before, this is a good point to ask a developer for help. Anthropic's [guide to signing in](https://claude.com/docs/connectors/building/authentication) says which kinds Claude supports.

Check where you host it, too. Claude on the web calls your server from Anthropic's side, so it can't reach one that only works on your office network.

## How to design tools an AI can use

The way you design your tools has a big effect on the quality of the answers. These changes make a server easier for an AI to use:

```graphic
kind: table
# The same job, two ways
Instead of | Try | Because
get_data(table, filter) | find_parts(query) | The AI picks by name, so the name should be the job
20 tools, one per column | 2 or 3 that answer questions | Every extra tool is one more thing to choose between
Returning 4,000 rows | The best 20, and say so | Long answers get cut off or skimmed
"Error" | "No such SKU. Use find_parts" | It can fix its own mistake
delete_part(sku) | Leave it out | A wrong call could remove data you need
```

Start with the questions people ask, written down the way they ask them. "Do we have it?" "What fits this machine?" "When's the next delivery?" Each question becomes a tool, or part of one. If a tool doesn't answer a question on the list, leave it out.

**When you add a tool that writes,** keep its job narrow. `reserve_part(sku, quantity, customer)` is safer than `update_row`, because it can only do one thing. Have the tool check the numbers itself too. If only six pumps are in stock, it should refuse to reserve seven.

## Can AI write it for you?

Yes, and it works well for a small server. Give Claude Code or Cursor the five steps above along with your own file, and ask for the same thing with your columns. Anthropic also has a plugin for Claude Code, `mcp-server-dev`, made for this job.

Write the tool descriptions yourself, though. An AI can produce the Python, but it doesn't know the terms your team uses, such as "GH" for group head.

## Connecting your CRM

If you mainly want customer data in Claude, use your CRM's own MCP server where there is one. Contacts, deals and permissions get complicated quickly, and the vendor has already done that work and keeps it up to date.

[Omniscient](/) is an agentic CRM for B2B sales teams, and it comes with [a ready MCP server](/product/mcp/) of more than 80 tools. They cover the same kinds of job you've just built for the parts file: search, open a record, add a note, update a field. The connection uses a sign-in, so the login from step 5 is done for you.

#### Connecting Claude to it

1. Copy `https://app.tryomniscient.com/api/mcp` from Settings, under Developers.
2. In Claude, add it as a custom connector, in the same place you'd add your own server.
3. Sign in to Omniscient when your browser opens. An approval page lists what Claude may do, such as search and read companies, people and opportunities, add and update records, and add notes.
4. Press **Allow**.

![Omniscient's approval page titled Connect Claude to Northwind, with three permissions and an Allow button](/assets/blog/product/connect-claude.webp "The permissions are listed in plain words before you press Allow")

Switches let you limit what the connection can read or change. It's the same idea as leaving `delete_part` out of your own server: the AI can't do what it has no tool for.

#### Using both servers together

The CRM's server knows the customer, and your own server knows the stock, so you can ask Claude a question that needs both:

> Bar Lucca wants two pumps for their Bezzera. Do we have them, and what did they buy last time?

Claude calls your `find_parts` tool for the stock count, then opens Bar Lucca's record in Omniscient for past deals, emails and notes. If you've turned on changes, you can follow up with "Add a note that we've set aside two pumps for them until Friday", and the note appears on the record for everyone.

Records are more useful to Claude when they hold what the customer said. Omniscient reads your connected inbox every few minutes and files each email on the right company. Otto, its AI agent, then lists facts with the sentence behind each one.

![A brief by Otto on Lumen Health with a next step, a timeline and an open question, each with a quoted sentence](/assets/blog/product/facts-with-quotes.webp "Claude can quote these sentences when it answers a question about the customer")

#### Building something of your own on top

If the ready tools don't cover a job, use the [API](/developers/). It handles companies, people, deals, notes and your own record types, at up to 600 requests a minute for each key. You could write a tool called `parts_this_customer_bought(company)` that reads a custom object named Orders and returns the last 20, which is easier for an AI to use than a general query. A custom object is a record type you add by hand, with fields such as SKU, Quantity and Delivered on.

To be told when something changes, add a webhook. You give Omniscient an https address and pick events such as `opportunity.closed` or `record.updated`.

![The New webhook window in Omniscient with an address field and nine events to choose from](/assets/blog/product/new-webhook.webp "Events your own code can react to, such as a closed deal")

Here are the Omniscient features a developer would use most:

- **MCP server (Starter):** more than 80 tools, 600 calls a minute, and up to 100 records updated at once
- **REST API (Starter):** named keys, at 600 requests a minute for each one
- **Webhooks (Starter):** up to 10 webhooks for each key, with the last response shown in Settings
- **Custom objects and fields (free):** up to 50 objects, with relations, formulas and totals
- **Email and calendar sync (Starter):** Gmail, Outlook or IMAP, with 1 inbox for the team on Starter and 3 on Growth
- **Briefs and call notes (AI add-on):** $20 a month for each person who uses them
- **Audit log and roles (Starter):** who changed what, and who may see each field

Starter costs $19 a month for the whole team. Omniscient won't hold your stock levels the way an inventory system does, and it only makes sense if you're looking for a CRM too. If your need is one spreadsheet, the small server in this guide is the cheaper answer.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=how-to-build-an-mcp-server&start=crm
```

## Conclusion

An MCP server can be a small project with a useful result. Choose a file your team asks about often, write down the three most common questions, and build a tool for each one. Test it with the Inspector, then connect it to your own Claude.

Use it yourself for a week before you share it. You'll find which descriptions need clearer wording, and you'll have time to set up the login properly. Good luck with your first server.

```faq
Q: What language should you use to build an MCP server?
A: Whichever your team knows. There are official SDKs for Python and TypeScript, among others. Python is the shortest route for a small internal tool.
Q: How long does it take to build an MCP server?
A: A small one that reads a file or a table takes about an hour. Putting it online with a proper login is the longer part, usually a day or more with a developer.
Q: Can you build an MCP server without coding?
A: You can get close by asking an AI coding tool to write it from your description. Have someone who codes look at the login and the permissions before others use it.
Q: Does an MCP server work with ChatGPT as well as Claude?
A: Yes. MCP is an open standard, so an online server can be added to any app that supports it. The menus differ, and so do the plans that allow it.
Q: Is it safe to connect my database to an MCP server?
A: It can be. Use a database login that can only read, return only the columns people need, and require sign-in before you put it online.
```

```cta
Connect Claude to your customer records with Omniscient's ready MCP server, and keep your own server for the rest.
```
