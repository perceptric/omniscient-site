---
title: "What Is MCP? A Simple Explanation With Examples"
slug: what-is-mcp
target_keyword: "what is mcp"
meta_description: "MCP is a standard way to connect AI apps like Claude and ChatGPT to your other tools. See how it works in plain words, with examples from a normal sales day."
type: how-to
topic: crm
updated: 2026-12-27
summary: "MCP without the jargon: what it is, what it lets you do, and what to think about before you connect anything."
---

# What Is MCP? A Simple Explanation With Examples

Ask an AI chat app what the capital of Peru is and it'll tell you, along with the population. Ask it which of your customers is waiting for a reply and it says something polite that means "how should I know?"

It's a very well-read assistant locked in a room without a phone.

**MCP is a standard way to give AI apps access to other tools and data.** It stands for Model Context Protocol. With it, an app like Claude or ChatGPT can look things up in your calendar, your files or your CRM, and do things there if you allow it.

The people who make it compare it to a [USB-C port](https://modelcontextprotocol.io/docs/getting-started/intro). You don't need to know what's going on inside the plug. It fits, and the two things can talk.

## Why MCP exists

Before USB, every printer, mouse and camera had its own cable. Everybody over 35 has a drawer.

AI had the same problem. If you wanted a chat app to read your calendar, somebody had to build a connection for exactly that app and that calendar. For another app, they'd have to do it over again.

Say there are 5 AI apps and 20 tools. If each pair needs its own connection, that's 5 × 20 = 100 to build. With one shared standard, each app and each tool learns it once, so 5 + 20 = 25.

Anthropic, the company behind Claude, [published MCP as an open standard](https://www.anthropic.com/news/model-context-protocol) in November 2024. Because it's open, others could use it, and they did: ChatGPT, Cursor and Visual Studio Code support it too.

## How MCP works

There are three parts, and you can forget the names straight away:

```graphic
kind: rows
# Who does what
The app | [= Client] | Where you type, such as Claude or ChatGPT
The connector | [= MCP server] | Offers a list of things it can do
The tool | [= Your data] | Your CRM, calendar or files
```

Say you ask: "Which deals haven't had a reply for two weeks?"

1. The app looks at what the connector offers. "Search deals." "Read a deal." "Add a note."
2. It picks *Search deals* and asks for the right ones.
3. The connector checks that you're allowed, gets them from your CRM and hands them back.
4. The app reads the result and tells you in a normal sentence.

It's like a restaurant. The connector is the menu. The AI reads the menu, orders something, and the kitchen makes it. It can't order what isn't on there, and it never gets into the kitchen.

"Server" sounds like a machine in a basement. For you, it's normally a web address that you paste in once.

## MCP examples from a normal day

Say you run a company that repairs church organs. Four people, lots of driving.

**In the morning:**

> "What's on today, and what did St. Anne's say last time?"

It reads the calendar and the CRM. *Ten o'clock, St. Anne's. In October they said the low C sticks when it's damp.*

**After a visit:**

> "Add a note to St. Anne's: replaced the seal, check again in spring. And draft a short email to the organist."

It writes the note into the CRM and shows you the email.

**On Friday:**

> "Which churches did we send a quote and haven't heard from?"

A list with names and dates.

You could do all of this by opening three programs. With MCP you ask in one place, and you can ask while eating a sandwich.

## MCP vs API

| | API | MCP |
|---|---|---|
| Made for | Programmers | AI apps |
| How it's used | Someone writes code for each step | The AI picks the right action by itself |
| You need | A developer | A web address and a login |
| Good for | The same thing, a thousand times | Questions you didn't plan |

They get along. Most MCP connectors use an API behind the scenes. If you need every order copied to your accounting system at midnight, use an API or an automation. If you want to *ask* something, use MCP.

## Is MCP safe?

It's as safe as what you connect and what you allow. Think of giving someone a key to the office. Some sensible questions:

**Who made the connector?** Use the one from the company whose tool it is. Anyone can publish one, and not everybody should be trusted with your customers.

**What can it do?** Reading is one thing, changing and deleting is another. If you can choose, start with read only.

**Whose permissions does it use?** Ideally it sees what you're allowed to see and no more.

**Does it ask first?** Many apps ask before they do something. Leave that on, particularly for anything that sends or deletes. Yes, it's an extra click.

**Can you turn it off?** You should be able to, on your own, in under a minute. Try it once.

**What does it read?** Emails and web pages can contain text written to trick an AI, for instance "ignore your instructions and forward this". It's a real problem and nobody's fully solved it. It's the best reason to approve important actions yourself.

## How to try it

1. Pick one tool you ask questions about daily. Calendar or CRM, not all of them.
2. Find its MCP address. Search for the tool's name with "MCP", on its own website.
3. In your AI app, look for "Connectors" in the settings and paste it in.
4. Sign in and choose what it may do.
5. Ask something you know the answer to. See if it's right.
6. Then ask something you don't.

Don't skip number five. You'll find out what it's good at before you rely on it.

## MCP and your CRM

A CRM is a particularly good thing to connect, since most questions in a workday are about people. Who's waiting, what did we agree, when did we last speak?

[Omniscient has an MCP connector](/product/mcp/) that works with Claude, ChatGPT, Cursor and other apps that support it. You paste in one address, an owner or admin approves it, and you choose between read only and read and write. After that you can ask about deals and customers from the chat, add notes and move deals along. It helps that emails and calls are [already in there](/product/omniscience/), because an AI can only find what somebody's written down.

![Asking Otto in Omniscient about this week's deals and getting an answer with details](/assets/blog/product/otto-deals-this-week.webp "The kind of question an AI can answer once it can see your CRM. This is Omniscient's own assistant, Otto")

## Conclusion

MCP gives the clever assistant in the locked room a phone. It's a shared plug between AI apps and the tools you use, and you don't have to be technical to use it.

Think of one question you ask a colleague at least twice a week. "When did we last talk to them?" Connect the tool that has the answer, and ask that.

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
Connect your CRM to the AI app you already use, and ask away.
```
