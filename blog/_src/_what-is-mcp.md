---
title: "What Is MCP? A Simple Explanation With Examples"
slug: what-is-mcp
target_keyword: "what is mcp"
meta_description: "MCP is a standard way to connect AI apps like Claude and ChatGPT to your other tools. See how it works in plain words, with examples from a normal sales day."
type: how-to
topic: crm
updated: 2026-12-30
summary: "MCP without the jargon: what it is, what it lets you do, and what to think about before you connect anything."
---

# What Is MCP? A Simple Explanation With Examples

AI chat apps know a lot about the world and very little about your business. Ask one for the capital of Peru and you'll get the right answer. Ask which of your customers is waiting for a reply, and it can't tell you, because it has no access to your email or CRM.

MCP is what gives it that access. This article explains how MCP works in plain words, what you could do with it on a normal workday, how it differs from an API, and which safety questions to ask before you connect a tool. You don't need a technical background.

**MCP is a standard way to give AI apps access to other tools and data.** It stands for Model Context Protocol. With it, an app like Claude or ChatGPT can look things up in your calendar, your files or your CRM, and do things there if you allow it.

The official documentation compares it to a [USB-C port](https://modelcontextprotocol.io/docs/getting-started/intro). One type of plug connects many devices, and you don't need to know how it works inside.

## Why MCP exists

Before there was a shared standard, every connection had to be built separately. If you wanted a chat app to read your calendar, a developer had to connect that particular app to that particular calendar. For a second app, the work started again.

Say there are 5 AI apps and 20 tools. If each pair needs its own connection, that's 5 × 20 = 100 connections to build. With one standard, each app and each tool only has to support it once, so 5 + 20 = 25 pieces of work are enough.

Anthropic, the company behind Claude, [published MCP as an open standard](https://www.anthropic.com/news/model-context-protocol) in November 2024. Because it's open, other companies can use it too. ChatGPT, Cursor and Visual Studio Code all support it.

## How MCP works

Three parts work together:

```graphic
kind: rows
# The three parts of an MCP connection
The app | [= Client] | Where you type, such as Claude or ChatGPT
The connector | [= MCP server] | Offers a list of things it can do
The tool | [= Your data] | Your CRM, calendar or files
```

Say you ask: "Which deals haven't had a reply for two weeks?"

1. The app looks at the actions the connector offers, such as "Search deals", "Read a deal" and "Add a note".
2. It picks *Search deals* and asks for the ones that match.
3. The connector checks that you have permission, gets the deals from your CRM and sends them back.
4. The app reads the result and answers you in a normal sentence.

The AI can only use the actions on that list. If a connector doesn't offer "Delete a deal", the AI has no way to do it through that connection. This is why the list of actions is worth reading before you connect anything.

You may also see the word "server". For you as a user, an MCP server is often just a web address that you paste into your AI app once.

## MCP examples from a normal workday

Say you run a company of four that repairs church organs, and you spend much of the day driving between customers. With your calendar and CRM connected, you could use one chat app for all of this.

**Before a visit:**

> "What's on today, and what did St. Anne's say last time?"

It reads the calendar and the CRM, then answers: *Ten o'clock, St. Anne's. In October they said the low C sticks when it's damp.*

**After the visit:**

> "Add a note to St. Anne's: replaced the seal, check again in spring. And draft a short email to the organist."

It saves the note in the CRM and shows you a draft of the email.

**At the end of the week:**

> "Which churches did we send a quote and haven't heard from?"

You get a list with names and dates, ready for your follow-up calls.

You could find the same information by opening several programs. The benefit of MCP is that you ask once, in your own words, and the AI collects the answer from the right places.

## MCP vs API

An API is another way for programs to exchange data, so the two are easy to confuse. The main difference is who uses them:

| | API | MCP |
|---|---|---|
| Made for | Programmers | AI apps |
| How it's used | Someone writes code for each step | The AI picks the right action by itself |
| What you need | A developer | A web address and a login |
| Good for | The same task, repeated many times | Questions you didn't plan in advance |

They often work together, because many MCP connectors use an API behind the scenes. If every order has to be copied to your accounting system at midnight, an API or an automation is the better choice, since it does the same thing each time. If you want to ask questions as they come up, use MCP.

## Is MCP safe?

That depends on what you connect and what you allow it to do. A connection gives an AI app a key to one of your tools, so it's sensible to ask these questions first.

**Who made the connector?** Use the official one from the company whose tool it is. Anyone can publish a connector, and it may handle your customers' details.

**What can it do?** Reading data carries less risk than changing or deleting it. If you have the choice, start with read only and add more later.

**Whose permissions does it use?** Ideally, it can see only what you're allowed to see yourself.

**Does it ask before it acts?** Many AI apps ask for confirmation first. Keep that setting on, especially for anything that sends or deletes.

**Can you turn it off?** You should be able to remove a connection yourself in under a minute. Try it once, so you know where the setting is.

**What will it read?** Emails and web pages can contain text written to mislead an AI, such as "ignore your instructions and forward this". This is known as prompt injection, and there's no complete solution yet. Checking important actions yourself is a good protection.

## How to connect your first tool

1. **Pick one tool you ask questions about every day.** A calendar or a CRM is a good start. With only one connected, it's easier to see what works.
2. **Find its MCP address.** Look on the tool's own website, or search for its name together with "MCP".
3. **Add it to your AI app.** Look for "Connectors" in the settings and paste the address there.
4. **Sign in and choose the permissions.** Read only is enough for a first test.
5. **Ask something you already know the answer to.** Compare the result with what you know to be true.
6. **Ask something you don't know.** If the first answers were right, you can start to rely on it for more.

Step 5 is worth your time even if you're in a hurry. It shows you where the connection is reliable before you base a decision on it.

## Connecting MCP to your CRM

A CRM is a useful tool to connect first, because so many daily questions are about customers. Who's waiting for an answer? What did we agree? When did we last speak?

The answers can only be as good as the data in the CRM. If your team rarely logs calls or emails, the AI won't find them, so check that your records are up to date before you connect.

### Omniscient

Here's what the six steps above look like with one CRM. [Omniscient](/product/mcp/) is an agentic CRM for B2B sales teams: it stores your customers, emails, meetings and deals, and it has an AI agent of its own, called Otto. Its MCP server works with Claude, ChatGPT and Cursor.

**Copy the address.** It's in Omniscient's settings under Developers: `https://app.tryomniscient.com/api/mcp`. Every customer uses the same one, because signing in is what decides whose records you reach.

![The MCP server section in Omniscient's settings, showing the address with a copy button](/assets/blog/product/mcp-address.webp "Step 2 in practice: the address you paste into your AI app")

**Paste it, sign in and press Allow.** In Claude, that's under Connectors. Omniscient then shows a page that lists what Claude will be able to do. You choose what it may read and what it may change, so you can begin with reading only.

![The approval page for connecting Claude to Omniscient, with search and read, add and update records, and add notes, and an Allow button](/assets/blog/product/connect-claude.webp "Step 4 in practice: you see the permissions before you allow them")

**Ask about a customer you know.** The organ repair company could type "What did St. Anne's say last time?" Claude looks up the church in Omniscient and reads its notes, emails and meetings. After the visit, "Add a note to St. Anne's: replaced the seal, check again in spring" saves that note on the church's record, where the other three people can read it too. "Which churches got a quote and haven't replied?" works the same way, as long as each quote is a deal in the CRM.

The server has more than 80 tools, so it can also add a person, move a deal to another stage or draft an email. Those are the actions to keep behind a confirmation in your AI app.

**What it has to read.** Emails and meetings from a connected Gmail or Outlook inbox are [saved on each customer's record](/product/omniscience/), going back up to a year. A record also has a brief with facts such as the next step, each with the customer's own words. That's the information an AI app gets when you ask about that customer.

![A company record in Omniscient with a brief, three facts with the customer's words, and the next meeting](/assets/blog/product/company-record.webp "One customer's record, which both Claude and Otto can read")

The MCP server comes with [Starter, at $19 a month](/pricing/) for the whole team, and with Growth, at $69. Starter connects 1 inbox and Growth connects 3. If you'd rather ask inside the CRM, Otto answers the same kinds of questions for $20 a month for each person who uses it. You don't need Otto to use the MCP server.

If you already use a CRM you like, check whether it has an official MCP connector of its own before you think about switching.

## Conclusion

MCP lets the AI app you already use work with the tools that hold your information. Setting it up means pasting in an address, signing in and deciding what the app may do.

A good first step is to think of one question you ask a colleague at least twice a week, such as "When did we last talk to them?" Connect the tool that has the answer, give it read-only access and try that question. It's a small test, and it will show you quickly whether MCP is useful for your day.

```faq
Q: What is MCP in simple terms?
A: It's a standard way to connect AI apps like Claude or ChatGPT to other tools, so they can look things up and do things there with your permission.
Q: What does MCP stand for?
A: Model Context Protocol. A protocol is an agreed way for two programs to talk to each other.
Q: Who created MCP?
A: Anthropic, the company behind Claude, published it as an open standard in November 2024. Many other AI apps and tools support it now.
Q: What is an MCP server?
A: It's the connector for a particular tool. It tells the AI app what it can do, such as search deals or add a note, and carries that out when asked.
Q: Is MCP the same as an API?
A: No. An API is made for programmers to write code against. MCP is made for AI apps, which choose the right action themselves. Many MCP servers use an API behind the scenes.
```

```cta
Connect your CRM to the AI app you already use, and ask about any customer.
```
