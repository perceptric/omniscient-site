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

If you often paste stack traces, table names or documentation into Claude Code, an MCP server can save you that step. It gives Claude direct access to a tool, so it can look at an error in Sentry, check a table in your database or test a page in a real browser.

There are far more servers available than you need. This guide covers 12 that solve common development problems. For each one, you'll get the command to add it, the main features, the pros and cons, what it costs, and when you can do without it. You'll also learn how scopes work and how to keep secrets and production data safe.

These three are good places to start:

- **Context7** for current library documentation
- **Sentry** for errors in a live app
- **Playwright** for checking that a feature works in the browser

## Do you need an MCP server at all?

Not always. Claude Code can already read your files, run commands and use git. If a tool has a good command line and you're logged in, Claude can often use that directly.

The Playwright team makes the same point. Its README says a CLI with skills uses fewer tokens than its MCP server, and suggests that route for coding agents.

This comparison can help you decide:

```graphic
kind: cols
# MCP server or command line?
> Worth checking before every install
col: Use the command line | [= Skip the server]
+ Files, folders, and git
+ A tool with a good CLI you're logged in to
+ Something you'll do once
col: Add the server | [+ Worth it]
+ It lives in the cloud and needs a sign-in
+ It keeps something open, like a browser
+ You copy and paste from it every day
```

Context use is less of a concern than it might seem. Claude Code has tool search on by default, so it looks up a server's tools when it needs them. The answers still take up room, though, so ask narrow questions.

## What to look for in an MCP server for Claude Code

- **Who runs it:** Choose the vendor's own server where there is one. The company that makes the tool is responsible for it, and you already trust them with your data.
- **Remote or local:** A remote (HTTP) server is just a URL. A local (stdio) one runs on your machine, usually through `npx`, with your permissions.
- **How you sign in:** OAuth through your browser is the simplest. If a server needs a token, you'll have to store that safely.
- **How far you can limit it:** Look for read-only modes, access to one project at a time, and restricted tokens.
- **Whether it's still maintained:** Some packages have been retired, such as Stripe's and Notion's older ones, and tutorials may still recommend them.

## 12 best MCP servers for Claude Code in 2027

Here's the full list, with where each server runs and how you sign in:

```tools
Tool | Domain | Best for | Where it runs | How you sign in
GitHub | github.com | Issues and pull requests | Cloud | Access token
Context7 | context7.com | Up-to-date library docs | Cloud | None to start
Omniscient | tryomniscient.com | What customers asked for, and when | Cloud | Browser
Playwright | playwright.dev | Clicking through your app | Your machine | None
Chrome DevTools | developer.chrome.com | Slow pages | Your machine | None
Sentry | sentry.io | Production errors | Cloud | Browser
DBHub | dbhub.ai | Tables and queries | Your machine | Database user
Stripe | stripe.com | Payments | Cloud | Browser
Firecrawl | firecrawl.dev | Reading websites | Cloud | None to start
Exa | exa.ai | Searching the web | Cloud | None to start
Notion | notion.com | Specs and docs | Cloud | Browser
Slack | slack.com | Old decisions | Cloud | Browser
```

The examples in the reviews use one project: an appointment booking app for pet groomers.

### 1. GitHub

- **Best for:** Reviewing pull requests and turning bugs into issues
- **Pricing:** You use your own GitHub account and a personal access token

GitHub is a platform where developers store code and work on it together. Its official MCP server lets Claude work with your repositories, issues and pull requests. You can ask, "Review PR 212 and check if it handles two bookings at the same time", and Claude reads the diff, the comments and the surrounding code.

You'll need a [fine-grained token](https://github.com/settings/personal-access-tokens). Give it access only to the repositories you're working on, then run this in your terminal:

```
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ \
  --header "Authorization: Bearer YOUR_GITHUB_PAT"
```

Claude Code doesn't check the token when you add it, so type `/mcp` afterward to confirm the connection works.

Here are GitHub's main features:

- **Repositories:** browse code, search files, and look through commits
- **Issues:** create, update, and manage them
- **Pull requests:** read, review, and update them
- **GitHub Actions:** check workflow runs and failed builds, if you turn on that toolset
- **Toolsets:** switch groups of tools on or off
- **Read-only mode:** look without touching

**Pros**

- **Maintained by GitHub:** You don't have to trust a third-party package with your code.
- **Access per repository:** A fine-grained token keeps the server away from everything else.
- **Read-only mode:** Claude can review work without being able to change it.
- **Tools you can switch off:** Toolsets let you keep only the parts you use.

**Cons**

- **A token to manage:** You have to create it, store it safely and replace it when it expires.
- **Overlaps with the CLI:** If Claude already uses the `gh` command, you may notice little difference.

Add GitHub's server if you review often or work across several repositories. If `gh` is installed and covers what you need, you can skip this one.

### 2. Context7

- **Best for:** Projects that use fast-changing libraries
- **Pricing:** Free with 1,000 calls a month, then Pro is $10 per seat a month

Context7 is an MCP server that gives Claude current documentation and code examples for the libraries you use. AI models can suggest a function that was removed or renamed in a newer version of a library. Context7 reduces that problem by looking up the version you're on.

Add "use context7" to a prompt when you want it, or put a line in your `CLAUDE.md` so it's used automatically.

```
claude mcp add --scope user --transport http context7 https://mcp.context7.com/mcp
```

That works without a key until you reach a monthly limit. For the full 1,000 calls, sign in or add a free API key. There's also a setup command, `npx ctx7 setup --claude`, that handles the steps for you.

Here are Context7's main features:

- **Current docs:** for the library and version you ask about
- **Code examples:** pulled from the docs along with the text
- **Every public library:** included on Free
- **Private repositories:** from Pro, at $1 per 100 pages
- **A CLI:** if you'd rather not use MCP

**Pros**

- **Docs for your version:** Claude is less likely to write code for an old release.
- **No account to start:** One command is enough to try it.
- **Public libraries are free:** You can look up any of them on the Free plan.
- **A CLI option:** You can use it without MCP if you prefer.

**Cons**

- **Low allowance after the limit:** Once you've used the free calls, you get 20 a day until the next month.
- **Limited to indexed libraries:** It can't help with documentation it doesn't have.
- **Private code costs extra:** Private repositories need Pro and cost $1 per 100 pages.

Context7 is the best first server if you use libraries that change often, because it helps Claude avoid outdated API calls. If your project uses older, stable libraries that rarely change, you may not need it.

### 3. Omniscient

- **Best for:** Developers at companies that sell to other businesses
- **Pricing:** MCP and the API are on [both paid plans](/pricing/), from $19 a month for the whole team, so a developer's access costs nothing extra. Otto, the CRM's AI agent, is an optional $20 a month for each person who uses it

Omniscient is an agentic CRM for B2B sales teams. It holds the company's customers, deals, emails and meeting notes, and "agentic" means an AI agent does part of the sales work in it. It won't help you write or test code. Its [MCP server](/product/mcp/) gives Claude Code the customer side of a feature: who asked, what they said and when they need it.

#### Add it to Claude Code

Run this in your terminal, then type `/mcp` inside Claude Code to sign in through your browser:

```
claude mcp add --transport http omniscient https://app.tryomniscient.com/api/mcp
```

An owner or admin of the workspace has to approve the connection. On the approve page, they can turn off adding and updating records, which leaves you with read access only. Reading and sending email are separate switches, and both start off. For looking up what a customer needs, read-only is enough.

![The page that approves a Claude connection in Omniscient, with the three things it may do and an Allow button](/assets/blog/product/connect-claude.webp "Your admin sees this page once, when you connect")

#### Find out what a vague ticket means

Suppose your grooming app gets a ticket that only says "improve export". You could ask Claude:

> "Search Omniscient for customers who mentioned export in the last three months. Who are they, what did they ask for, and is there a date?"

Claude searches the notes and meetings and opens the matching companies. Say it finds a chain of 14 salons that needs its appointments as a CSV for an audit on the 18th, on a deal worth $24,000. Now you know the format and the deadline, and you can leave the PDF version for later.

The answer is as detailed as the record. When the sales team uses Otto, each company has a brief with facts taken from emails and calls, such as a next step, a timeline or an open question, with the customer's sentence under each one. In this example, a customer asks whether SAML sign-on with Okta is available, which is the wording you'd want before you start on single sign-on.

![Three facts about a customer in Omniscient, including an open question about SAML single sign-on with Okta, each with a quote from an email](/assets/blog/product/facts-with-quotes.webp "The requirement in the customer's own words")

#### Tell sales when it ships

If your connection may add records, you can finish the job from the terminal: "Add a note to the grooming chain that CSV export is live, with the filter for date ranges." The note appears on the company's timeline under your name, so the account's owner can tell the customer that day.

#### Send events to your own code

The API and webhooks help when you want data to move without a chat. A webhook posts to an address of yours when something happens in the CRM, such as `opportunity.closed`. Your app could use that event to create the new customer's workspace. The REST API takes 600 requests a minute for each key, and each key can have up to 10 webhooks.

![The New webhook window in Omniscient with an address field and events such as contact.created, opportunity.stage_changed and opportunity.closed](/assets/blog/product/new-webhook.webp "Pick the events your app needs to hear about")

Here are Omniscient's main features for a development team:

- **MCP server (Starter):** more than 80 tools, with up to 600 calls a minute
- **REST API (Starter):** companies, people, deals and your own record types
- **Webhooks (Starter):** contact, deal, meeting and record events
- **Email and calendar sync (Starter):** conversations from Gmail or Outlook, filed under the right customer
- **Call notes (AI add-on):** what was asked for on a call, written from the Google Meet, Zoom or Teams transcript
- **Connected apps (Starter):** a workflow can send a request on to Linear, Jira or Slack
- **Custom objects (free):** a Feature requests object, for example, linked to the companies that asked. You set up its fields by hand

**Pros**

- **Customer context in your terminal:** You can find out who asked for a feature without waiting for a meeting.
- **Real read-only access:** With updates turned off, the connection has no tools for changing sales data.
- **No charge per developer:** Starter and Growth cover unlimited teammates.
- **More than MCP:** The API and webhooks are on the same plan, so you can automate the parts you repeat.

**Cons**

- **Not a developer tool:** It has nothing to offer a side project or a consumer app.
- **Your company has to use it:** It only works if sales keeps its customers there.
- **Quotes from calls cost extra:** The notes and facts need the AI add-on. Without it, Claude reads what the team typed, plus meetings and emails if they're allowed.
- **You can't approve it yourself:** Unless you're an owner or admin, you'll need one of them for the first connection.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=best-mcp-servers-claude-code&start=crm
```

Add it if your sales team uses Omniscient or is choosing a CRM. A company of ten pays $19 a month on Starter for everyone, developers included. If sales uses a different CRM, check whether it has an MCP server, because HubSpot, Attio, Close and Pipedrive do.

### 4. Playwright

- **Best for:** Checking that a feature works in a real browser
- **Pricing:** Free to run from npm

Playwright is Microsoft's framework for automating and testing websites in a browser. Its MCP server lets Claude control a browser. You can say, "Open the app, book an appointment for Friday at 10, and check that the confirmation shows up." Claude goes through the steps while you watch in the browser window.

It reads the page through the accessibility tree, the same structure a screen reader uses. That's more dependable than working from screenshots. It can also point you to buttons and fields that are missing labels.

```
claude mcp add playwright -- npx @playwright/mcp@latest
```

Here are Playwright's main features:

- **Page snapshots:** a structured view of what's on the page, with no vision model needed
- **Clicks and typing:** fill in forms, use dropdowns, and upload files
- **Console and network:** see errors and requests while it works
- **Headless mode:** run it without a window
- **Extra tools:** network mocking, storage, tracing, and PDFs, when you switch them on

**Pros**

- **Tests the real interface:** You find out whether a feature works for a user, beyond whether the code compiles.
- **Reliable clicks:** It identifies elements by structure, so it doesn't have to guess from an image.
- **Keeps you logged in:** Sessions are remembered, which saves time on apps with accounts.
- **Shows errors as they happen:** Console messages and network requests are available during the run.

**Cons**

- **Long pages use many tokens:** Each snapshot describes the whole page.
- **The CLI may suit agents better:** Playwright's own team recommends it with skills for everyday coding work.

Playwright is a strong choice for exploring an app and confirming a change. For checks that should run on every push, ask Claude to write standard Playwright tests, because those don't depend on an AI session.

### 5. Chrome DevTools

- **Best for:** Finding out why a page is slow
- **Pricing:** Free to run from npm

Chrome DevTools is a set of tools for web developers built into the Chrome browser. This MCP server comes from the DevTools team. With it, Claude can record a performance trace, read it and explain what's slowing the page down. That's especially useful if you don't read traces often. On the booking app, for example, it might point to a 4 MB photo on the home page.

It also shows console errors and network requests, so you can use it for general debugging.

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

**Pros**

- **Made by the Chrome team:** It uses the same performance tools you'd open yourself.
- **Speed, errors and network in one place:** You can investigate slow pages, failed requests and error messages with a single server.
- **Readable stack traces:** Source maps point Claude to your original code.

**Cons**

- **It sees everything in that browser:** Use a separate profile, and don't sign in to personal accounts there.
- **Sends usage statistics to Google:** Add `--no-usage-statistics` to the end of the command to turn that off.

Choose Chrome DevTools for performance and debugging, and Playwright for walking through your app. You can run both, but it's simpler to start with the one that matches today's problem.

### 6. Sentry

- **Best for:** Fixing errors in a live app
- **Pricing:** Free for one user, or $29 a month for a team

Sentry is a monitoring service that records errors from your app. Its MCP server lets Claude read them. You could ask, "What's the most common error since yesterday's deploy?" Claude finds the issue, opens the file it came from and suggests a fix.

```
claude mcp add --transport http sentry https://mcp.sentry.dev/mcp
```

Then type `/mcp` and sign in. Sentry recommends limiting the connection to one project when you can. To do that, add your organization and project to the end of the address, like `https://mcp.sentry.dev/mcp/my-org/my-project`.

Here are Sentry's main features:

- **Error search:** ask about issues in plain words
- **Performance analysis:** look into what's slow
- **Issue triage:** sort and update issues
- **Limited access:** connect one organization or one project
- **MCP and CLI access:** included on the free Developer plan

**Pros**

- **From error to fix in one place:** Claude can read the stack trace and your code together.
- **No token to store:** You sign in through your browser.
- **Easy to limit:** Connecting one project also hides tools you don't need.
- **On the free plan:** One developer can use it at no cost.

**Cons**

- **Needs Sentry in your app:** It has nothing to show until your app reports errors there.
- **Free covers one user:** A team needs the $29 plan.

If your app already uses Sentry, this is one of the most valuable servers you can add. If you haven't launched yet, wait until you have real errors to look at.

### 7. DBHub

- **Best for:** Letting Claude see your real tables
- **Pricing:** Free to run from npm

DBHub is an MCP server that connects Claude to your databases. Claude can guess your database structure from your code, but the guess may miss a renamed column or an old index. With DBHub, it can check. It can explore tables, columns and indexes, and run queries to confirm its work.

```
claude mcp add --transport stdio db -- npx -y @bytebase/dbhub@latest \
  --dsn "postgresql://readonly:pass@localhost:5432/app"
```

The user in that address matters. Connected this way, DBHub can write to your database, so create a database user that can only read. There's a read-only setting too, but DBHub's docs say it can't replace real permissions.

If you'd like that setting on from the start, use their Claude Code plugin. Run `/plugin marketplace add bytebase/dbhub`, and then `/plugin install dbhub@dbhub`.

Here are DBHub's main features:

- **Ten kinds of databases:** including PostgreSQL, MySQL, SQL Server, SQLite, MongoDB, and Redis
- **Schema search:** find tables, columns, indexes, and procedures
- **SQL queries:** with row limits and timeouts you can set
- **Custom tools:** save a query and let Claude run only that
- **Several databases at once:** from one config file

**Pros**

- **Works with ten databases:** You can use the same server for SQLite, PostgreSQL, Oracle and others.
- **Limits you can set:** Row limits and timeouts help prevent a slow or oversized query.
- **Custom tools:** You can let Claude run only the queries you've saved.
- **Clear documentation:** It explains what read-only mode can and can't protect.

**Cons**

- **Writes are possible by default:** With the simple setup, safety depends on the database user you create.
- **Needs a recent Node version:** You'll need 22.5 or newer.
- **Credentials on your machine:** The connection address includes a password, so keep it out of shared files.

DBHub is very helpful for debugging and for writing accurate queries. Start with a local or test database. If you do need production, use a copy or a user with read access only.

### 8. Stripe

- **Best for:** Building and debugging payments
- **Pricing:** You use your Stripe account

Stripe is a platform for accepting online payments and managing billing. Its MCP server gives Claude access to your Stripe data and documentation. If a customer was charged twice, Claude can look up their invoices and subscription and explain what happened. While you're building, it can search Stripe's docs and suggest which products fit your integration.

```
claude mcp add --transport http stripe https://mcp.stripe.com/
```

Type `/mcp` to sign in. You can choose which accounts and sandboxes to connect and what's allowed in each. During development, connect only a sandbox.

If you use an API key with this server, check it now. From January 11, 2027, Stripe's server won't accept full-access secret keys or normal restricted keys. You'll need to sign in or create one of the new agent keys.

Here are Stripe's main features:

- **Search and read:** look up customers, invoices, subscriptions, and more
- **Make changes:** create or update things through the API
- **Docs search:** answers from Stripe's documentation and support articles
- **Integration planner:** helps you choose the right Stripe products
- **Permissions per environment:** separate ones for live mode and sandboxes

**Pros**

- **Account data and docs together:** Claude can compare what happened with how Stripe says it should work.
- **Separate permissions:** Live mode and sandboxes can have different access.
- **No key needed:** Signing in through the browser avoids storing a secret.

**Cons**

- **You sign in again every 14 days:** Sessions don't last longer than that.
- **It can change payment data:** If you allow changes in live mode, turn on approvals and read each one.

Add Stripe's server while you're working on billing, and keep it in a sandbox where possible. Avoid tutorials that use the `@stripe/mcp` package, because it's no longer maintained.

### 9. Firecrawl

- **Best for:** Turning websites into text Claude can read
- **Pricing:** Free with 1,000 credits a month, then from $16 a month billed yearly

Firecrawl is a web scraping service that reads web pages and returns clean text. It's useful when documentation is spread over many pages. If the booking app needed to import data from an older calendar tool, Firecrawl could collect its 60 pages of docs for Claude to work from.

Without a key, you can search, read single pages and parse files:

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

**Pros**

- **Quick to try:** One command is enough, with no account.
- **Handles whole sites:** Map and crawl can collect documentation that has no single download.
- **Reads files as well:** PDFs, spreadsheets and documents are supported.
- **A useful free plan:** 1,000 credits cover about 1,000 basic pages a month.

**Cons**

- **Two requests at a time on Free:** Large crawls will be slow.
- **Some formats use more credits:** Your allowance may not go as far as the page count suggests.

Firecrawl is the best choice here for reading many pages. For a single page, try Claude Code's built-in web fetch first, since it doesn't need another server.

### 10. Exa

- **Best for:** Researching a problem before you build
- **Pricing:** Free to start, with $10 of credits a month on the Starter plan

Exa is a search engine designed for AI tools. It returns the content of each page along with the search result, so Claude can use it right away. It works well for finding out how other developers solved an error, or for comparing libraries.

```
claude mcp add --transport http exa https://mcp.exa.ai/mcp
```

Here are Exa's main features:

- **Web search:** clean results, ready to use
- **Web fetch:** read the full content of one or more pages
- **Advanced search:** filter by site or date, when you switch it on
- **Exa Agent:** research with several steps, once you've signed in
- **Free to try:** search and fetch work without a key, with a rate limit

**Pros**

- **Search and content in one step:** Claude doesn't need a second request to read each result.
- **Simple by default:** It starts with only two tools, which keeps it easy to manage.
- **No payment method for Starter:** You can use the free credits without a card.

**Cons**

- **Overlaps with Firecrawl:** Both can search and read pages.
- **Rate limit without an account:** You'll need to sign in for regular use.

Choose Exa if you mainly search, and Firecrawl if you mainly read known sites. Since they overlap, start with one.

### 11. Notion

- **Best for:** Teams that write their specs in Notion
- **Pricing:** Free plan available, and Plus is $10 per seat a month

Notion is a workspace for documents, wikis and databases. Its MCP server lets Claude read a specification directly, so it always works from the current text. If the spec says cancellations are free up to 24 hours before an appointment, Claude can build exactly that. It can then update the page to describe what changed.

```
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

Type `/mcp` and sign in to finish the setup.

Here are Notion's main features:

- **Read and write pages:** in Markdown, which suits an agent well
- **Search by meaning:** find the right page without the exact title
- **Your own permissions:** it can open what you can open
- **A Claude Code plugin:** adds skills and slash commands along with the server
- **Admin controls:** choose which AI apps can connect, on Enterprise

**Pros**

- **Works from the current spec:** There's less risk of building an old requirement.
- **Documentation gets updated:** Claude can write up its work in the same session.
- **Finds pages by meaning:** You don't need to know the exact title.
- **Normal sign-in:** You use your existing account and permissions.

**Cons**

- **It has all of your access:** That includes editing pages you may not want it to change.
- **It can't spot an outdated spec:** Check the page first, or Claude will follow it as written.

Notion is an easy addition if your specs are already there. Use this hosted version, because Notion no longer maintains the package you run yourself. If your docs are Markdown files in the repository, Claude Code can read them without a server.

### 12. Slack

- **Best for:** Finding out why something was built a certain way
- **Pricing:** Free plan available, and Pro is $7.25 per user a month billed yearly

Slack is a team messaging app. The reason for an unusual line of code may be in one of your old threads. With Slack's MCP server, Claude can search messages and read the full discussion. If your code waits three seconds before it sends a reminder, for example, you can ask Claude to look for the explanation before you remove it.

Slack comes as a plugin for Claude Code:

```
claude plugin install slack
```

You'll then be asked to sign in to your workspace.

Here are Slack's main features:

- **Search:** messages, files, people, and channels
- **Threads and channels:** read the full conversation
- **Messages:** send, schedule, or draft them
- **Canvases:** create and read longer documents
- **Skills:** included in the plugin, next to the server

**Pros**

- **Finds undocumented decisions:** It can search messages, files and whole threads.
- **One command to install:** The plugin includes skills as well as the server.
- **Drafts are possible:** You can review a message before it's posted.

**Cons**

- **Needs admin approval:** Your workspace admin has to allow it first.
- **It can post as you:** Read anything it writes before you let it send.

Slack is worth adding if your team makes technical decisions in chat. When Claude finds the answer, ask it to add a comment to the code, so the next person doesn't need to search for it.

## Which MCP server should you add first?

Think about the last few things you pasted into Claude Code. They'll point you to the right one:

```tree
# Which one first?
What do you paste into Claude the most?
  Error messages: Sentry
  Library docs: Context7
  Reports that something doesn't work: Is it broken or slow?
    Broken: Playwright
    Slow: Chrome DevTools
  Table names: DBHub
```

Add one and use it for a week before you add the next. If you haven't used a server in a month, remove it with `claude mcp remove` and its name. A shorter list is easier to keep secure.

## Where should you add an MCP server?

A server you add in one project may not appear in another. That's because Claude Code has three scopes, and the default covers only the project you're in:

```graphic
kind: table
# The three MCP scopes in Claude Code
Scope | Who gets it | Good for
local (default) | You, in this project | Trying something out
project | Everyone who works in the repo | Sentry, Notion, a test database
user | You, in all your projects | Context7, GitHub
```

You choose one with `--scope`. A project server is saved in a file called `.mcp.json`, which you commit so your team gets it too. Claude Code asks each person to approve it before using it.

Because that file goes into git, never put a real token in it. Use a variable instead:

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

Each person sets `GITHUB_PAT` on their own machine, and the token stays out of your commit history.

## How to keep MCP servers safe

An MCP server gives an agent real access to your tools, so a few habits are worth keeping:

- **Give it the minimum access.** Connect one project, a few repositories, and a database user that can only read.
- **Be careful with outside text.** A web page or GitHub issue can contain hidden instructions for your agent, which is called prompt injection.
- **Keep risky work separate.** If Claude is reading unknown websites, don't have production connected in the same session.
- **Read each approval.** It's easy to accept requests without looking after the first few.
- **Review what's connected.** Run `claude mcp list` from time to time, and remove anything you no longer use.

## Which MCP server is best for Claude Code?

Context7 is the best first choice if you work with libraries that change often. Add Sentry once you have an app in production, and Playwright if you build user interfaces. Together, they cover documentation, errors and what happens in the browser.

After that, choose by task: DBHub for databases, Stripe for payments, Chrome DevTools for speed, and Notion or Slack for team knowledge.

If you build features for business customers and want more context on what they need, [Omniscient keeps that in one CRM](/) that you can query from the terminal. Ask who requested a feature and when they need it, and Claude reads the deal, the notes and the meetings.

For the business side of AI tools, these guides may be useful:

- [What is an AI-native CRM?](/blog/ai-native-crm/)
- [Best CRMs for founders](/blog/best-crm-for-founders/)

Pick the one problem that interrupts you most this week and add the server that solves it. We hope it gives you more time for the work you enjoy.

```faq
Q: How do you add an MCP server to Claude Code?
A: Run `claude mcp add` in your terminal with a name and an address, or a name and a command. For example: claude mcp add --transport http notion https://mcp.notion.com/mcp. Then type /mcp inside Claude Code to sign in.
Q: Do MCP servers use up context in Claude Code?
A: Less than you might expect. Tool search is on by default, so Claude Code loads tools when it needs them. The answers still take up room, so ask narrow questions.
Q: How many MCP servers should you use?
A: There's no fixed number. Start with one, and add another when you have a clear use for it. A short list is easier to review and keep safe.
Q: What's the difference between an MCP server and a skill?
A: A server gives Claude access to something, such as your database. A skill tells it how to do something, such as your release steps. You can use both together.
Q: Are MCP servers for Claude Code free?
A: Many are. Playwright, Chrome DevTools and DBHub are packages you run yourself. Context7, Firecrawl and Exa have free allowances, and the others go with the account you have with that company.
```

```cta
See which customers asked for the feature you're building, from your terminal.
```
