---
title: "How to Build an MCP Server? Step-by-Step (2027)"
slug: how-to-build-an-mcp-server
target_keyword: "build mcp server"
meta_description: "Build an MCP server in about an hour with one short Python file. Copy the code, test it, connect it to Claude, and learn how to put it online for your team."
type: how-to
topic: crm
updated: 2026-12-27
summary: "One Python file, two tools and a spreadsheet: a small MCP server you can finish today, plus how to test it, share it and keep it safe."
---

# How to Build an MCP Server? Step-by-Step (2027)

Somewhere in your company there's a spreadsheet that runs everything. Nobody admits it. Stock levels, rental dates, who gets which discount. One person knows how to read it, and she's asked about it eleven times a day.

An MCP server is how you let Claude or ChatGPT read that spreadsheet for everyone else. It sounds like a job for a team of engineers. It's one file.

We'll build a real one here. Say you sell spare parts for espresso machines, and the question all day long is "do you have the gasket for a Rancilio?" By the end, a colleague types that into Claude and gets the answer, with the stock count, from your own file. The code below runs as it's printed. We ran it before we printed it.

**To build an MCP server, install an official MCP SDK, write a small function for each thing the AI should be able to do, describe each one in plain words, and test it with the MCP Inspector. Then connect it to Claude on your computer, or put it online with a login so your team can use it.**

## First, Check You Need One

Half an hour of checking can save the hour. Skip the building if:

- **Your tool already has one.** HubSpot, Salesforce, Attio, Close and most big names run their own MCP servers. Look in Claude's directory first.
- **You only want something to happen by itself.** "When a deal is won, make an invoice" is a job for a workflow or a webhook. An MCP server waits to be asked.
- **The file is small and rarely changes.** Upload it to a Claude project and you're done.

Build one when the data is yours, it changes every day, and people keep asking about it. The parts file is all three.

## What You're Making

![How an MCP server works: a person asks Claude, Claude picks a tool, your server reads the file, Claude answers](/assets/blog/how-to-build-an-mcp-server/how.svg)

Your server offers a list of *tools*. A tool is a function with a name and a description. The AI reads the descriptions, decides which tool fits the question, and calls it. Your code does the looking up and hands back the result.

So the AI never touches your file. It can do exactly what your tools do and nothing else, which is a comforting thing to know about a robot.

MCP servers can also share files and ready-made prompts. Ignore those for now. Tools do nearly all the work.

## Step 1: Set Up the Project

You need Python 3.11 or newer and `uv`, a tool that keeps Python projects tidy. If you don't have `uv`, install it from [astral.sh](https://docs.astral.sh/uv/). Then, in a terminal:

```
uv init parts
cd parts
uv add "mcp[cli]"
```

That installs the official MCP SDK for Python. If your team writes JavaScript, there's an official one for that too, and Anthropic has [a short walkthrough](https://claude.com/docs/connectors/building/quickstart).

Now put your data in the folder. Ours is a file called `stock.csv`:

```
sku,name,fits,in_stock,price
GH-058,Group head gasket 58 mm,"Rancilio, Expobar",140,4.50
PF-221,Pump 220 V,"Expobar, Bezzera",6,62.00
ST-014,Steam wand tip 4 hole,Rancilio,0,18.00
BO-330,Boiler gasket,"Bezzera, Rancilio",35,9.80
```

## Step 2: Write the Server

Make a file called `parts.py` next to it and paste this in:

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

That's the whole server. Three parts of it deserve a look.

**The words in triple quotes aren't comments.** They're what the AI reads to decide which tool to use. "Search our spare parts by name or by the machine brand they fit" is doing more work than any line of code in the file. Write them the way you'd brief a new colleague on a Monday.

**The error message says what to do next.** If the AI asks for a part number that doesn't exist, it's told to use `find_parts`. It reads that, and it does. A bare "Error" would leave it guessing, and an AI that's guessing is an AI that makes up a gasket.

**`READ_ONLY` tells the app these tools only look.** An app can use that hint to skip the "are you sure?" question. It's a hint and not a lock. The lock is that you haven't written a tool that changes anything.

## Step 3: Test It Before Any AI Sees It

The people behind MCP make a free tester called the Inspector. It needs Node.js. From the `parts` folder:

```
npx @modelcontextprotocol/inspector uv run parts.py
```

A page opens in your browser. Connect, open the list of tools, and call `check_stock` with `PF-221`. You should see:

```
Pump 220 V: 6 in stock at $62.00 each
```

Now be rude to it. Try a part number that doesn't exist. Leave the search empty. Type "GASKET" in capitals. Ten minutes of this is worth more than any amount of reading your own code, because the AI will do all of these to you in the first week.

## Step 4: Connect It to Claude

This part is for Claude's desktop app, with the server on your own computer. Open its config file, or make it if it isn't there:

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

Use the full path to the folder. Then quit Claude properly, with Cmd+Q on a Mac or Quit from the tray icon on Windows. Closing the window isn't enough, and this is the step everybody gets wrong once.

Open it again and ask:

> Do we have a gasket for a Rancilio, and how many?

It should find two, the group head gasket and the boiler gasket, and tell you there are 140 and 35. If it does, you've built an MCP server. Go and show somebody.

## Step 5: Share It With Your Team

A server on your laptop works for you, while your laptop is open. For everyone else it has to live online. Change the last line:

```
mcp.run(transport="streamable-http")
```

Now it's a small website instead of a program Claude starts. On your own machine it answers at `http://127.0.0.1:8000/mcp`. To share it you need three things:

```graphic
kind: rows
# From your laptop to your team
A place to run | [= Hosting] | Any host that runs Python and gives you an https address
A login | [- Don't skip] | Sign-in with OAuth, or at the least a secret key in the request
The address | [+ Then share] | In Claude, an owner adds it under Organization settings, Connectors, Add, Custom, Web
```

Please read the middle row again. An MCP server with no login is a public web page with your stock, prices and customers on it. It doesn't matter that nobody knows the address. If this is the step where you ask a developer for an afternoon, that's an afternoon well spent. Anthropic's [guide to signing in](https://claude.com/docs/connectors/building/authentication) says which kinds Claude supports.

One more catch: Claude in the browser calls your server from Anthropic's side, so a server that only works on the office network won't be reachable.

## How to Design Tools an AI Can Use

The code is the easy half. This is where good servers and annoying ones part ways.

```graphic
kind: table
# The same job, two ways
Instead of | Try | Because
get_data(table, filter) | find_parts(query) | The AI picks by name, so the name should be the job
20 tools, one per column | 2 or 3 that answer questions | Every tool is something to read and choose between
Returning 4,000 rows | The best 20, and say so | Long answers get cut off or skimmed
"Error" | "No such SKU. Use find_parts" | It can fix its own mistake
delete_part(sku) | Nothing at all | You'll be glad, one day
```

Start with the questions people ask, written down as they ask them. "Do we have it?" "What fits this machine?" "When's the next delivery?" Each question is a tool, or part of one. If a tool doesn't answer a question from the list, leave it out.

**When you add a tool that writes,** make it a small one: `reserve_part(sku, quantity, customer)` rather than `update_row`. Have it check the numbers itself. If only six pumps are in stock, the tool should refuse to reserve seven, however nicely the AI asks.

## Could AI Write It for You?

Yes, and it's a good use of it. Give Claude Code or Cursor the five steps above and your own file, and ask for the same thing with your columns. Anthropic also has a plugin for Claude Code, `mcp-server-dev`, made for exactly this.

Still write the tool descriptions yourself. The AI knows Python better than you do. It doesn't know that your team says "GH" for group head.

## If It's Your CRM You Want in There

Customer data is the most common reason people start down this road, and usually the wrong thing to build yourself. Contacts, deals and permissions get complicated quickly, and your CRM's own server has already dealt with them.

We make one of those CRMs. [Omniscient](/) has [a ready MCP server](/product/mcp/) with five tools, which is about as many as we think an AI needs: search, open a record, list, update, and add a note. If you want to build something of your own on top, the [API](/developers/) covers companies, people, deals, notes and your own record types.

![A company record in Omniscient with its facts, contacts and recent activity](/assets/blog/product/company-record.webp "Data like this comes with permissions already sorted out")

A nice pairing is one of each. The CRM's server knows the customer and your little server knows the stock. Then you can ask Claude:

> Bar Lucca wants two pumps for their Bezzera. Do we have them, and what did they buy last time?

Neither tool could answer that alone.

And if you only want to see customer records next to your work, Omniscient's Chrome extension shows them in a side panel, with nothing to build.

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=how-to-build-an-mcp-server&start=crm
```

## Conclusion

Pick the spreadsheet everyone asks about. Write down the three questions they ask. Make a tool for each, test them rudely, and connect it to your own Claude first. Use it for a week before you put it online for anyone else.

And tell the person who's asked eleven times a day. She may want to name it.

```faq
Q: What language should I use to build an MCP server?
A: Whichever your team knows. There are official SDKs for Python and TypeScript, among others. Python is the shortest route for a small internal tool.
Q: How long does it take to build an MCP server?
A: A small one that reads a file or a table takes about an hour. Putting it online with a proper login is the longer part, usually a day or more with a developer.
Q: Can I build an MCP server without coding?
A: You can get close by asking an AI coding tool to write it from your description. Have someone who codes look at the login and the permissions before others use it.
Q: Does an MCP server work with ChatGPT as well as Claude?
A: Yes. MCP is an open standard, so an online server can be added to any app that supports it. The menus differ, and so do the plans that allow it.
Q: Is it safe to connect my database to an MCP server?
A: It can be. Use a database login that can only read, return only the columns people need, and require sign-in before you put it online.
```

```cta
Want your customer data ready for Claude without building anything? Try Omniscient.
```
