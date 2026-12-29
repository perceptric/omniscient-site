---
title: "12 Best MCP Servers for Claude Code (2027)"
slug: best-mcp-servers-claude-code
target_keyword: "mcp servers claude code"
meta_description: "Compare 12 MCP servers for Claude Code, with the command for each: GitHub, Playwright, Sentry, Context7, databases and more. Plus which ones you can skip."
type: best-of
topic: crm
updated: 2026-12-27
summary: "Twelve MCP servers worth adding to Claude Code, the command for each, and an honest word on when you don't need one at all."
---

# 12 Best MCP Servers for Claude Code (2027)

There's a moment in every Claude Code session when you become the assistant.

It says: "Can you paste the error from Sentry?" You go and get it. "What does the users table look like?" You go and get it. "Does the button work now?" You go and *click* it. You're a very expensive clipboard.

MCP servers fix that. Each one lets Claude Code go and get the thing itself.

It's tempting to install thirty. Please don't. Here are 12 that earn their place, with the command to paste and the moment you'll be glad you did. We make a sales tool, so there's one from us near the end, for a reason that might surprise you.

## First: do you even need one?

Claude Code already reads files, runs commands and uses git. If a tool has a good command line, Claude can often just use that. Playwright's own page says so: for coding agents, their command line with skills takes fewer tokens than their MCP server.

```graphic
kind: cols
# MCP or just the command line?
> Ask this before every install
col: Skip the server | [- Not needed]
+ Files, folders and git
+ Anything with a good CLI you're logged in to
+ Something you'll use once
col: Add the server | [+ Worth it]
+ The tool lives in the cloud and needs a login
+ It keeps something open, like a browser
+ You paste from it every day
```

Good news on clutter: Claude Code uses tool search by default. It looks up a server's tools when it needs them, so a few quiet servers won't fill up the conversation.

## The 12 best MCP servers for Claude Code

### 1. GitHub

**The moment:** "Review PR 456 and leave your comments on the lines."

GitHub runs this one itself. Issues, pull requests, code search, comments. You'll need a fine-grained access token. Give it only the repositories you're working on.

```
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ \
  --header "Authorization: Bearer YOUR_GITHUB_PAT"
```

**Skip it if:** you use the `gh` command and it does all you need.

### 2. Context7

**The moment:** Claude writes perfect code for a version from two years ago.

Context7 fetches the current docs for the library and version you're using. It's the quickest fix for made-up function names. It works without a key up to a monthly limit, and signing in gives you 1,000 free calls a month.

```
claude mcp add --scope user --transport http context7 https://mcp.context7.com/mcp
```

**Skip it if:** your stack is old, stable and boring. Lucky you.

### 3. Playwright

**The moment:** "Does the signup form actually work?"

It opens a browser, clicks through your app and tells you what happened. It reads the page's structure instead of guessing from screenshots, so it's quick and picks the right button.

```
claude mcp add playwright -- npx @playwright/mcp@latest
```

**Skip it if:** you want tests that run by themselves. For those, use their command line and skills.

### 4. Chrome DevTools

**The moment:** "Why does this page take six seconds?"

Made by the Chrome team. Claude records a trace, reads the network requests and the console, and tells you it's the 4 MB hero image. It's always the hero image.

```
claude mcp add chrome-devtools -- npx chrome-devtools-mcp@latest
```

**Good to know:** it can see everything in that browser, so don't log in to your bank there. It also sends usage statistics to Google. Add `--no-usage-statistics` to switch that off.

### 5. Sentry

**The moment:** production is on fire and you're reading a stack trace on your phone.

Ask "What's the most common error since yesterday's deploy?" and Claude finds it, opens the right file and suggests the fix. This is the one that makes people message their friends.

```
claude mcp add --transport http sentry https://mcp.sentry.dev/mcp
```

Then type `/mcp` and sign in.

### 6. DBHub

**The moment:** "Which column is the plan stored in?"

DBHub connects Claude to your database, and speaks to several kinds. It can look at the tables and run queries.

```
claude mcp add --transport stdio db -- npx -y @bytebase/dbhub \
  --dsn "postgresql://readonly:pass@localhost:5432/app"
```

**Important:** look at the word `readonly`. Make a database user that can only read, and use that. DBHub has a read-only mode, and says itself that it isn't a replacement for real permissions.

### 7. Stripe

**The moment:** "Why was this customer charged twice?"

Stripe hosts its own server. Look up customers, invoices and subscriptions, and search their docs while you build. Use a test key while you're developing. Use a restricted key always.

```
claude mcp add --transport http stripe https://mcp.stripe.com
```

**Good to know:** the old npm package is retired. If a tutorial tells you to install `@stripe/mcp`, close the tutorial.

### 8. Firecrawl

**The moment:** "Read their whole docs site and write us a client."

It turns web pages into clean text and can work through a whole site. Searching and reading single pages works with no key at all, up to a limit. Crawling needs one.

```
claude mcp add --transport http firecrawl https://mcp.firecrawl.dev/v2/mcp
```

**Skip it if:** Claude Code's own web fetch gets the page. Try that first.

### 9. Exa

**The moment:** "Has anyone else hit this exact error?"

A search engine made for AI. It gives back the useful part of the page instead of ten blue links. Good for research before you build.

```
claude mcp add --transport http exa https://mcp.exa.ai/mcp
```

**Skip it if:** you have Firecrawl. One of the two is plenty.

### 10. Notion

**The moment:** the spec is in Notion and you're describing it from memory.

Claude reads the spec, builds it, and then writes down what it did in the same place. Your product manager will think you've changed.

```
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

**Good to know:** use this hosted one. The self-hosted package isn't maintained any more.

### 11. Slack

**The moment:** "What did we decide about retries in that thread last week?"

It searches messages and reads threads, so the reason behind a decision ends up in the code comment where it belongs. It can post, too. Set it up from Slack's list of partner apps.

**Skip it if:** your workspace needs an admin's approval and the admin's on holiday.

### 12. Omniscient

**The moment:** "Which customers asked for this, and what did they say?"

Here's the surprise. We're a CRM. We've got no business in a terminal, and if you're not at a company that sells something, skip us.

But if you are, somebody in sales knows exactly why the export feature matters, and you're building it from a ticket that says "improve export". Ask Omniscient instead: "Who's asked for a better export, in their own words?" You'll get names, quotes and dates from real emails, and from calls on the Pro plan. It's remarkable how much better a feature gets when you know Dana needs it by the 18th for her auditors.

```
claude mcp add --transport http omniscient https://app.tryomniscient.com/api/mcp
```

Make it [read only](/product/mcp/) when you connect. You're here to listen.

![Quotes from a customer's calls and emails in Omniscient](/assets/blog/product/facts-with-quotes.webp "What customers said, ready for the person building it")

For the sales team, there's a Chrome extension with the same history, right next to Gmail and LinkedIn.

![The Omniscient side panel next to an open email in Gmail, listing the people in it](/assets/blog/product/extension-gmail.webp "Who's in this email, and who you already know")

Here are Omniscient's main features:

- **Lead lists:** describe your buyer in a sentence and get people with verified work emails, on every plan
- **AI agents for leads:** they look for new people around the clock, with 1 per seat, 2 on Pro, and 5 on Enterprise
- **Verified contacts:** 750 a month per seat on Email, 1,000 on Multichannel, and 1,500 on Pro
- **Chrome extension:** save people from LinkedIn, Gmail, and company websites, and see their record beside the page, on every plan
- **Email outreach:** unlimited emails from your own mailboxes, with follow-ups that stop when someone replies, on every plan
- **Sorted replies:** interested, not interested, and out of office, on every plan
- **LinkedIn automation:** connection requests and messages, included from Multichannel
- **Email and calendar sync:** works with Gmail and Outlook, and goes back up to a year, on every plan
- **Pipeline board:** drag deals from the first call to won, on every plan
- **Custom objects and fields:** track whatever your business needs, on every plan
- **Clean data:** merges duplicates, fills in missing details, and lets you undo changes, on every plan
- **Easy import:** from HubSpot, Salesforce, Attio, Pipedrive, or a file, on every plan
- **MCP, API, and about 100 apps:** use your CRM from Claude, ChatGPT, or Cursor, and connect tools like Slack, on every plan
- **Call notes and meeting briefs:** from Zoom, Google Meet, and Teams, with no bot in the call, on Pro
- **Ask Otto and deal updates:** answers about any customer, and suggested changes to your deals, on Pro
- **Sales forecast and deal reviews:** see what's likely to close and what each deal needs next, on Pro
- **Website visitors:** see which companies are looking at your site, on Pro

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=best-mcp-servers-claude-code&start=crm
```

## All 12 in one table

```tools
Tool | Domain | Runs | Key or login | Best for
GitHub | github.com | In the cloud | Access token | Issues and reviews
Context7 | context7.com | In the cloud | Works without | Current docs
Playwright | playwright.dev | On your machine | None | Clicking through your app
Chrome DevTools | developer.chrome.com | On your machine | None | Slow pages
Sentry | sentry.io | In the cloud | Login | Errors in production
DBHub | dbhub.ai | On your machine | Database user | Tables and queries
Stripe | stripe.com | In the cloud | Login or key | Payments
Firecrawl | firecrawl.dev | In the cloud | Works without | Reading whole sites
Exa | exa.ai | In the cloud | Works without | Research
Notion | notion.com | In the cloud | Login | Specs
Slack | slack.com | In the cloud | Login | Decisions
Omniscient | tryomniscient.com | In the cloud | Login | What customers said
```

## Start with these three

```tree
# Which one first?
What do you paste into Claude most?
  Error messages: Sentry (sentry.io)
  Docs: Context7 (context7.com)
  "It still doesn't work": Playwright (playwright.dev)
  Things customers said: Omniscient
```

Add one, use it for a week, then add the next. If you haven't touched a server in a month, take it out with `claude mcp remove`.

## Who gets it: you, the project or everywhere

This trips up nearly everyone once. Where you add a server decides who sees it.

```graphic
kind: table
# The three scopes
Scope | Who has it | Use it for
local, the default | You, in this project | Trying things out
project | Everyone who clones the repo | Sentry, docs, the test database
user | You, in all your projects | Context7, GitHub
```

Project servers go into a file called `.mcp.json`, which you commit. Claude Code asks each person to approve them the first time. So write `${GITHUB_TOKEN}` in that file, and not the token. You'd be surprised. Or you wouldn't.

## Staying safe

- **Know who made it.** The company's own server beats a stranger's version of it. An MCP server runs with your rights.
- **Give it little.** Read-only database user, restricted keys, few repositories.
- **Be careful with text from outside.** A web page, an issue or a support email can contain instructions meant for your agent. If Claude reads the web *and* can touch production in the same session, keep an eye on what it wants to run.
- **Check with `claude mcp list`.** It shows what's connected and what's broken.

## Conclusion

Most people want Context7, Sentry and either Playwright or Chrome DevTools. Add GitHub if you review a lot. Stop there for a while.

And next time you're handed a ticket with four words on it, [go and see what the customer said](/product/mcp/).

**Read more:** [What an AI-native CRM is](/blog/ai-native-crm/) and [the best CRMs for founders](/blog/best-crm-for-founders/).

```faq
Q: How do I add an MCP server to Claude Code?
A: Run `claude mcp add` with a name and either an address or a command. For a cloud server: claude mcp add --transport http notion https://mcp.notion.com/mcp. Then type /mcp inside Claude Code to sign in.

Q: Do MCP servers use up my context?
A: Less than they used to. Claude Code's tool search is on by default and loads tools when they're needed. The answers still take up room, so ask narrow questions.

Q: How many MCP servers should I use?
A: Three to five. More is harder to keep safe, and you'll forget what half of them do.

Q: What's the difference between an MCP server and a skill?
A: A server gives Claude access to something, such as your database. A skill tells it how to do something, such as your release steps. They work well together.

Q: Are these MCP servers free?
A: Many are. The browser and database ones are open packages you run yourself. The others follow the plan you have with that company.
```

```cta
Build what they asked for, in their words.
```
