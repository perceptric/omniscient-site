---
title: "12 Best MCP Servers for Claude Code (2027)"
slug: best-mcp-servers-claude-code
target_keyword: "mcp servers claude code"
meta_description: "Compare 12 MCP servers for Claude Code, with the command for each: GitHub, Playwright, Sentry, Context7, databases and more. Plus which ones you can skip."
type: best-of
topic: crm
updated: 2026-12-30
summary: "The 12 best MCP servers for Claude Code, the exact command for each one, and when the command line is the better choice."
---

# 12 Best MCP Servers for Claude Code (2027)

On a good day with Claude Code, you feel like a very productive manager. On a bad day, you're its intern.

"Can you paste the stack trace?" Sure, one second. "What columns does the bookings table have?" Let me look. "Does the button work now?" You click it. It doesn't. You report back, like a kid sent to check if the oven's hot.

MCP servers get you out of that job. Each one lets Claude Code go and look for itself, whether that's in Sentry, your database, or a real browser.

It's tempting to install every one you see on GitHub. I wouldn't. So here are 12 that solve a problem you probably have, with the command for each, what it costs, and when you can skip it. I'll also cover scopes, secrets, and staying safe around production.

One heads up: we make a CRM called Omniscient, and it's number 12. That's an odd thing to find in your terminal, I know. I'll explain when we get there.

## Do you need an MCP server at all?

Maybe not. Claude Code can already read your files, run commands, and use git. If a tool has a good command line and you're logged in, Claude can often just use that.

Even the Playwright team says so. Their README points out that a CLI with skills uses fewer tokens than their own MCP server, and suggests it for coding agents.

Here's how I'd decide:

```graphic
kind: cols
# MCP server or command line?
> Worth ten seconds before every install
col: Use the command line | [= Skip the server]
+ Files, folders, and git
+ A tool with a good CLI you're logged in to
+ Something you'll do once
col: Add the server | [+ Worth it]
+ It lives in the cloud and needs a sign-in
+ It keeps something open, like a browser
+ You copy and paste from it every day
```

And don't worry too much about filling up your context. Claude Code has tool search on by default, so it looks up a server's tools when it needs them. The answers still take up room, though, so ask narrow questions.

## What to look for in an MCP server for Claude Code

- **Who runs it:** I'd pick the vendor's own server over somebody's weekend project with the same name.
- **Remote or local:** A remote (HTTP) server is just a URL. A local (stdio) one runs on your machine, usually through `npx`, with your permissions.
- **How you sign in:** OAuth through your browser is the nicest. If it needs a token, you'll have to keep that somewhere safe.
- **How small you can make it:** Look for read-only modes, one project at a time, and limited tokens.
- **Whether it's looked after:** A few well-known packages have been retired, and old tutorials still recommend them.

## 12 best MCP servers for Claude Code in 2027

Here's the whole list at a glance:

```tools
Tool | Domain | Best for | Where it runs | How you sign in
GitHub | github.com | Issues and pull requests | Cloud | Access token
Context7 | context7.com | Up-to-date library docs | Cloud | None to start
Playwright | playwright.dev | Clicking through your app | Your machine | None
Chrome DevTools | developer.chrome.com | Slow pages | Your machine | None
Sentry | sentry.io | Production errors | Cloud | Browser
DBHub | dbhub.ai | Tables and queries | Your machine | Database user
Stripe | stripe.com | Payments | Cloud | Browser
Firecrawl | firecrawl.dev | Reading websites | Cloud | None to start
Exa | exa.ai | Searching the web | Cloud | None to start
Notion | notion.com | Specs and docs | Cloud | Browser
Slack | slack.com | Old decisions | Cloud | Browser
Omniscient | tryomniscient.com | What customers need | Cloud | Browser
```

To make this less abstract, let's say you're building a booking app for dog groomers. I'll use it for the examples below.

### 1. GitHub

- **Best for:** Reviewing pull requests and turning bugs into issues
- **Pricing:** You use your own GitHub account and a personal access token
- **What I like:** GitHub makes and runs it

You can say "Review PR 212 and check if it handles two bookings at the same time", and Claude reads the diff, the comments, and the code around it.

You'll need a [fine-grained token](https://github.com/settings/personal-access-tokens). Only give it the repositories you're working on. Then run this in your terminal:

```
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ \
  --header "Authorization: Bearer YOUR_GITHUB_PAT"
```

Claude Code doesn't check the token when you add it, so type `/mcp` afterward and look for the checkmark.

Here are GitHub's main features:

- **Repositories:** browse code, search files, and look through commits
- **Issues:** create, update, and manage them
- **Pull requests:** read, review, and update them
- **GitHub Actions:** check workflow runs and failed builds, if you turn on that toolset
- **Toolsets:** switch groups of tools on or off
- **Read-only mode:** look without touching

Here are some things I like about GitHub:

- You can limit it to a few repositories
- It comes from GitHub, so it knows GitHub

Here are some cons:

- You have to create and look after a token
- If you already use the `gh` command, you might not notice a difference

Overall, add it if you review a lot or work across several repositories. If `gh` is installed and doing the job, leave it alone.

### 2. Context7

- **Best for:** Libraries that change faster than AI models do
- **Pricing:** Free with 1,000 calls a month, then Pro is $10 per seat a month
- **What I like:** It gets the docs for the version you're using

You know this one. Claude writes a beautiful function, very confident, for a version of the library from two years ago. You then spend 20 minutes finding out that the method doesn't exist anymore.

Context7 gives Claude the current docs and code examples instead. Add "use context7" to your prompt, or put a line in your `CLAUDE.md` so you never have to think about it.

```
claude mcp add --scope user --transport http context7 https://mcp.context7.com/mcp
```

That works without a key until you reach a monthly limit. For the full 1,000 calls, sign in or add a free API key. They also have a setup command, `npx ctx7 setup --claude`, that does it all for you.

Here are Context7's main features:

- **Current docs:** for the library and version you ask about
- **Code examples:** pulled from the docs along with the text
- **Every public library:** included on Free
- **Private repositories:** from Pro, at $1 per 100 pages
- **A CLI:** if you'd rather not use MCP

Here are some things I like about Context7:

- It fixes one annoying problem really well
- You can start without an account
- It's useful in nearly every project

Here are some cons:

- When Free runs out, you get 20 calls a day until next month
- It can only help with libraries it knows about

Overall, this is the one I'd add first. If your stack is old, stable, and a bit boring, you may never need it. (I'm jealous.)

### 3. Playwright

- **Best for:** Checking if a feature works in a real browser
- **Pricing:** Free to run from npm
- **What I like:** It reads the page's structure, so it finds the right button

Tell Claude, "Open the app, book a poodle for Friday at 10, and check that the confirmation shows up." It opens a browser and does it, and you watch it happen in the window.

It works from the accessibility tree, which is the same description of the page a screen reader uses. That's more reliable than guessing from a screenshot. It also gives you a gentle hint when your buttons have no labels.

```
claude mcp add playwright -- npx @playwright/mcp@latest
```

Here are Playwright's main features:

- **Page snapshots:** a structured view of what's on the page, with no vision model needed
- **Clicks and typing:** fill in forms, use dropdowns, and upload files
- **Console and network:** see errors and requests while it works
- **Headless mode:** run it without a window
- **Extra tools:** network mocking, storage, tracing, and PDFs, when you switch them on

Here are some things I like about Playwright:

- You can see what it's doing
- Logins are remembered between sessions
- It catches the bug before your users do

Here are some cons:

- Long pages use a lot of tokens
- For everyday agent work, the team itself suggests the CLI with skills

Overall, it's great for exploring and for "does this work now?" If you want tests that run on every push, have Claude write normal Playwright tests instead.

### 4. Chrome DevTools

- **Best for:** Finding out why a page is slow
- **Pricing:** Free to run from npm
- **What I like:** It uses the same performance traces you'd record yourself

Reading a performance trace is a skill, and it's one most of us keep meaning to learn. With this server, Claude records the trace and tells you what's holding things up.

On our dog grooming app, it might point to the 4 MB photo of a golden retriever on the home page. It's a very good photo. It still has to go.

```
claude mcp add chrome-devtools --scope user -- npx chrome-devtools-mcp@latest
```

Here are Chrome DevTools' main features:

- **Performance traces:** record one and get suggestions from it
- **Network requests:** see what's loading and what's failing
- **Console messages:** with source-mapped stack traces
- **Screenshots:** see what the page looks like
- **Automation:** clicks and typing that wait for the result
- **A CLI:** control the browser from your terminal without MCP

Here are some things I like about Chrome DevTools:

- It's made by the Chrome DevTools team
- It covers speed, errors, and network problems in one place

Here are some cons:

- It can see everything in that browser, so don't log in to your bank there
- It sends usage statistics to Google unless you add `--no-usage-statistics` to the end of the command

Overall, choose this for speed and debugging, and Playwright for clicking through your app. You can have both, but start with the one you need today.

### 5. Sentry

- **Best for:** Fixing errors that are happening to real people
- **Pricing:** Free for one user, or $29 a month for a team
- **What I like:** You can go from the error to the fix without leaving the terminal

It's Saturday morning, bookings are failing, and you've got a stack trace on your phone and a toddler on your arm.

With Sentry connected, you can ask "What's the most common error since yesterday's deploy?" Claude finds it, opens the file it came from, and suggests a fix.

```
claude mcp add --transport http sentry https://mcp.sentry.dev/mcp
```

Then type `/mcp` and sign in. Sentry recommends limiting the connection to one project when you can. Just add your organization and project to the end, like `https://mcp.sentry.dev/mcp/my-org/my-project`.

Here are Sentry's main features:

- **Error search:** ask about issues in plain words
- **Performance analysis:** look into what's slow
- **Issue triage:** sort and update issues
- **Limited access:** connect one organization or one project
- **MCP and CLI access:** included on the free Developer plan

Here are some things I like about Sentry:

- There's no token to copy, since you sign in through your browser
- Limiting it to one project also hides tools you don't need

Here are some cons:

- It's only useful if your app already reports to Sentry
- The free plan is for one user

Overall, if you use Sentry, connect it today. I think it's the quickest win on this list after Context7.

### 6. DBHub

- **Best for:** Letting Claude see your real tables
- **Pricing:** Free to run from npm
- **What I like:** It works with a lot of databases

Claude can guess your schema from your code. It'll be mostly right, and then you find out the column is called `groomer_id2` for reasons nobody remembers.

DBHub lets it look. It can explore your tables, columns, and indexes, and run queries to check its work.

```
claude mcp add --transport stdio db -- npx -y @bytebase/dbhub@latest \
  --dsn "postgresql://readonly:pass@localhost:5432/app"
```

Please notice the user in that address. DBHub can write to your database when you connect it like this, so create a database user that can only read. A read-only setting exists too, but DBHub's own docs say it can't replace real permissions.

If you'd like that setting on from the start, use their Claude Code plugin. Run `/plugin marketplace add bytebase/dbhub`, and then `/plugin install dbhub@dbhub`.

Here are DBHub's main features:

- **Ten kinds of databases:** including PostgreSQL, MySQL, SQL Server, SQLite, MongoDB, and Redis
- **Schema search:** find tables, columns, indexes, and procedures
- **SQL queries:** with row limits and timeouts you can set
- **Custom tools:** save a query and let Claude run only that
- **Several databases at once:** from one config file

Here are some things I like about DBHub:

- It's one server for everything from SQLite to Oracle
- The docs are honest about what read-only mode can't do

Here are some cons:

- You need Node 22.5 or newer
- Safety is up to you, because the simple setup can write

Overall, it's really helpful for debugging and writing queries. Point it at a local or test database first. Your production customers can wait to meet Claude.

### 7. Stripe

- **Best for:** Building and debugging payments
- **Pricing:** You use your Stripe account
- **What I like:** It can search Stripe's docs while it writes the code

"Why was this customer charged twice?" is a terrible question to get on a Monday. Claude can look up the customer, their invoices, and their subscription, and walk you through what happened.

```
claude mcp add --transport http stripe https://mcp.stripe.com/
```

Type `/mcp` to sign in. Stripe lets you choose which accounts and sandboxes to connect, and what's allowed in each. While you're building, I'd only connect a sandbox.

If you've been using an API key here, check it now. From January 11, 2027, Stripe's server won't accept full-access secret keys or normal restricted keys. You'll need to sign in, or create one of their new agent keys.

Here are Stripe's main features:

- **Search and read:** look up customers, invoices, subscriptions, and more
- **Make changes:** create or update things through the API
- **Docs search:** answers from Stripe's documentation and support articles
- **Integration planner:** helps you choose the right Stripe products
- **Permissions per environment:** separate ones for live mode and sandboxes

Here are some things I like about Stripe:

- No API key needed when you sign in
- You can keep it in a sandbox

Here are some cons:

- You'll have to sign in again every 14 days
- It can change real payments data if you let it, so turn on approvals

Overall, get it if you're working on billing. If a tutorial tells you to install the `@stripe/mcp` package, close the tab, because that one isn't maintained anymore.

### 8. Firecrawl

- **Best for:** Turning websites into text Claude can read
- **Pricing:** Free with 1,000 credits a month, then from $16 a month billed yearly
- **What I like:** You can try it without an account

Let's say our groomers want to import appointments from some older calendar tool. Its docs are spread over 60 pages, and there's no client library.

Firecrawl can read those pages and hand Claude clean text to work from. Without a key, you can search, read single pages, and parse files.

```
claude mcp add --transport http firecrawl https://mcp.firecrawl.dev/v2/mcp
```

To crawl a whole site, you need an account. Use `https://mcp.firecrawl.dev/v2/mcp-oauth` as the address instead, and you can sign in through your browser.

Here are Firecrawl's main features:

- **Scrape:** get one page as clean text
- **Search:** find pages on the web
- **Parse:** read PDFs, spreadsheets, and documents
- **Map:** list the pages on a site, with an account
- **Crawl:** go through a whole site or section, with an account

Here are some things I like about Firecrawl:

- You're up and running with one command
- 1,000 free credits covers about 1,000 basic pages

Here are some cons:

- Free allows two requests at the same time
- Some formats cost extra credits per page

Overall, it's the best pick here for reading a lot of pages. For just one page, try Claude Code's own web fetch first.

### 9. Exa

- **Best for:** Looking things up before you build
- **Pricing:** Free to start, with $10 of credits a month on the Starter plan
- **What I like:** You get the content of the page along with the search result

"Has anyone else had this exact error with time zones?" Yes. Somebody always has. Exa helps Claude find them.

It's a search engine for AI, so it sends back text Claude can use straight away.

```
claude mcp add --transport http exa https://mcp.exa.ai/mcp
```

Here are Exa's main features:

- **Web search:** clean results, ready to use
- **Web fetch:** read the full content of one or more pages
- **Advanced search:** filter by site or date, when you switch it on
- **Exa Agent:** research with several steps, once you've signed in
- **Free to try:** search and fetch work without a key, with a rate limit

Here are some things I like about Exa:

- It starts with only two tools, so it's easy to understand
- You don't need a payment method for the free plan

Here are some cons:

- There's a lot of overlap with Firecrawl
- You'll run into the rate limit without an account

Overall, choose Exa if you mostly search, and Firecrawl if you mostly read. You don't need both.

### 10. Notion

- **Best for:** Teams that write their specs in Notion
- **Pricing:** Free plan available, and Plus is $10 per seat a month
- **What I like:** Claude can write down what it built when it's done

The spec says cancellations are free up to 24 hours before. You remembered 48. So Claude built 48, and nobody noticed until a customer with a very muddy labradoodle did.

With Notion connected, Claude can read the page itself, build it, and then update the docs in the same session.

```
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

Type `/mcp` and sign in, and that's it.

Here are Notion's main features:

- **Read and write pages:** in Markdown, which suits an agent well
- **Search by meaning:** find the right page without the exact title
- **Your own permissions:** it can open what you can open
- **A Claude Code plugin:** adds skills and slash commands along with the server
- **Admin controls:** choose which AI apps can connect, on Enterprise

Here are some things I like about Notion:

- The docs might finally match the code
- You sign in with your normal account

Here are some cons:

- It has all of your access, so it can also edit pages you'd rather it didn't
- An outdated spec gets built just as carefully as a good one

Overall, it's an easy yes if your specs live there. Use this hosted version, since Notion has stopped maintaining the package you run yourself.

### 11. Slack

- **Best for:** Finding out why something was built that way
- **Pricing:** Free plan available, and Pro is $7.25 per user a month billed yearly
- **What I like:** It can read a whole thread, including the part where everyone changed their mind

There's a strange line in the code that waits three seconds before sending a reminder. Should you delete it?

Ask Claude to look for it in Slack first. Somebody probably explained it in a thread last March, right before going on vacation.

Slack comes as a plugin for Claude Code:

```
claude plugin install slack
```

It'll ask you to sign in to your workspace.

Here are Slack's main features:

- **Search:** messages, files, people, and channels
- **Threads and channels:** read the full conversation
- **Messages:** send, schedule, or draft them
- **Canvases:** create and read longer documents
- **Skills:** included in the plugin, next to the server

Here are some things I like about Slack:

- It finds decisions that never made it into the docs
- One command sets it up

Here are some cons:

- Your workspace admin has to approve it first
- It can post as you, so read what it wrote before it goes out

Overall, add it if your team decides things in Slack. And when Claude finds the reason for those three seconds, ask it to leave a comment in the code.

### 12. Omniscient

- **Best for:** Developers at companies that sell to other businesses
- **Pricing:** From $39 per seat a month billed yearly, with MCP on every plan
- **What I like:** You can see who's waiting for the feature you're building

Okay, so what's a CRM doing here? If you're working on a side project, nothing. Skip this one.

But say you get a ticket that reads "improve export", and that's the whole ticket. Somebody in sales knows exactly who asked for it and why. It's just not in the ticket.

[Omniscient](/product/mcp/) is where your sales team keeps its customers. With the MCP server, you can ask Claude to look up an account and read its record, right from your terminal. If the record says a customer needs the export as a CSV for an audit on the 18th, you'll build something quite different.

```
claude mcp add --transport http omniscient https://app.tryomniscient.com/api/mcp
```

An owner or admin has to approve it. Ask them to make it read only, since you're just there to look.

Inside the app, your team also gets each fact with the customer's own words behind it. That's worth a look before you start on a big feature:

![Quotes from a customer's calls and emails in Omniscient](/assets/blog/product/facts-with-quotes.webp "What the customer said, in their own words")

Your sales team also gets it next to their inbox, with the Chrome extension:

![The Omniscient side panel next to an open email in Gmail, listing the people in it](/assets/blog/product/extension-gmail.webp "Who's in this email, and who you already know")

Here are Omniscient's main features:

- **Chrome extension:** save people from LinkedIn, Gmail, and company websites, and see their record beside the page, on every plan
- **Email and calendar sync:** works with Gmail and Outlook, and goes back up to a year, on every plan
- **Pipeline board:** drag deals from the first call to won, on every plan
- **MCP, API, and about 100 apps:** use your CRM from Claude, ChatGPT, or Cursor, and connect tools like Slack, on every plan
- **Call notes and meeting briefs:** from Zoom, Google Meet, and Teams, with no bot in the call, on Pro
- **Ask Otto and deal updates:** answers about any customer, and suggested changes to your deals, on Pro

Here are some things I like about Omniscient:

- You can connect it as read only
- MCP and the API are on every plan
- It gives a two-word ticket some context

Here are some cons:

- It's built for sales teams, so it won't help with the code itself
- Notes from calls need Pro, at $139 a seat
- Your company has to use it as its CRM

Overall, it's a good idea if your sales team is on Omniscient, or looking for a CRM. If they use another one, check whether it has an MCP server too. Lots of them do.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=best-mcp-servers-claude-code&start=crm
```

## Which MCP server should you add first?

Think about the last three things you pasted into Claude Code. That's your answer.

```tree
# Which one first?
What do you paste into Claude the most?
  Error messages: Sentry
  Library docs: Context7
  "It still doesn't work": Is it broken or slow?
    Broken: Playwright
    Slow: Chrome DevTools
  Table names: DBHub
```

Add one and use it for a week before you add the next. If you haven't touched a server in a month, remove it with `claude mcp remove` and its name. Nobody will be offended.

## Where should you add an MCP server?

This catches nearly everyone once. You add a server, switch to another project, and it's gone.

That's because Claude Code has three scopes, and the default is only for the project you're in:

```graphic
kind: table
# The three MCP scopes in Claude Code
Scope | Who gets it | Good for
local (default) | You, in this project | Trying something out
project | Everyone who works in the repo | Sentry, Notion, a test database
user | You, in all your projects | Context7, GitHub
```

You choose one with `--scope`. A project server is saved in a file called `.mcp.json`, which you commit so your team gets it too. Claude Code asks each person to approve it before using it.

Since that file ends up in git, never put a real token in it. Use a variable like this:

```
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": { "Authorization": "Bearer ${GITHUB_PAT}" }
    }
  }
}
```

Everyone sets `GITHUB_PAT` on their own machine, and your token stays out of the commit history, where tokens love to end up.

## How to keep MCP servers safe

An MCP server gives an agent real access to real things. A few habits go a long way:

- **Give it the minimum.** One project, a few repositories, and a database user that can only read.
- **Be careful with text from strangers.** A web page or a GitHub issue can hide instructions for your agent. That's called prompt injection.
- **Don't mix the two.** If Claude is reading random websites, that's not the session to have production connected.
- **Read before you approve.** Especially when you're tired and it's the tenth prompt in a row.
- **Check what's connected.** Run `claude mcp list` once in a while. You might find a few old friends in there.

## Which MCP server is best for Claude Code?

For most people, it's Context7 first, and then Sentry if you've got an app in production. Add Playwright if you build anything with buttons. That's already enough to stop being the intern.

If you work at a company with customers and vague tickets, ask your sales team where they keep their notes. And if they're still looking for a good place, [show them Omniscient](/).

You might also like these posts:

- [What is an AI-native CRM?](/blog/ai-native-crm/)
- [Best CRMs for founders](/blog/best-crm-for-founders/)

```faq
Q: How do I add an MCP server to Claude Code?
A: Run `claude mcp add` in your terminal with a name and an address, or a name and a command. For example: claude mcp add --transport http notion https://mcp.notion.com/mcp. Then type /mcp inside Claude Code to sign in.
Q: Do MCP servers use up context in Claude Code?
A: Less than you'd think. Tool search is on by default, so Claude Code loads tools when it needs them. The answers still take up room, so ask narrow questions.
Q: How many MCP servers should I use?
A: Three to five is plenty for most projects. More than that is harder to keep safe, and you'll forget what some of them do.
Q: What's the difference between an MCP server and a skill?
A: A server gives Claude access to something, such as your database. A skill tells it how to do something, such as your release steps. You can use both together.
Q: Are MCP servers for Claude Code free?
A: Many are. Playwright, Chrome DevTools and DBHub are packages you run yourself. Context7, Firecrawl and Exa have free allowances, and the others go with the account you have with that company.
```

```cta
Find out which customer is behind that two-word ticket.
```
