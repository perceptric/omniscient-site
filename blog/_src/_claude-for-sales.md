---
title: "Claude for Sales: Set It Up and Use It Every Week (2027)"
slug: claude-for-sales
target_keyword: "claude for sales"
meta_description: "Set up Claude for sales in about an hour: a project, your email and CRM, the Sales plugin and one skill of your own, then a weekly routine you'll actually keep."
type: how-to
topic: crm
updated: 2026-12-27
summary: "An hour of setup, a week-by-week plan for getting the team to use it, and what a normal week with Claude looks like for one salesperson."
---

# Claude for Sales: Set It Up and Use It Every Week (2027)

Nadia sells packaging to small food brands. Granola bags, sauce labels, the box a birthday brownie comes in. Her first call today is at 9:30 with a hot sauce maker she last spoke to in October, and at 8:55 she's standing in her kitchen reading one page on her phone.

It says who'll be on the call, what they asked for in October, that she promised a sample and it went out nine days late, and that the brand got into a supermarket chain last week. She didn't ask for the page. It comes every morning.

This is a guide to getting there. It isn't a list of prompts, because a prompt only helps on the days you remember it. It's about an hour of setup and then a routine.

**To use Claude for sales, create a project with facts about your business, connect your email, calendar and CRM, and add Anthropic's Sales plugin, which prepares calls, writes up notes and reviews your pipeline. Then write one skill of your own for the job you repeat most, and schedule a morning brief. Projects, connectors, skills and plugins work on every plan. Scheduled tasks need a paid one.**

## What You're Building

Claude has five parts that matter for sales, and people mix them up all the time. I do it like this:

![Five parts of Claude for a sales team: project, connectors, Sales plugin, your own skill and a scheduled task](/assets/blog/claude-for-sales/five-parts.svg)

The project knows your business. The connectors let it see what's going on. The plugin knows how sales work is usually done. Your skill knows how *you* do it. And the schedule means it happens without you.

You can stop after any of them. Even the first two are worth having.

## The First Hour

### Minutes 0 to 15: The Project

A project keeps instructions, files and chats together, so you don't explain your business each morning. Free accounts can have up to five.

Put in what a new colleague would need in their first week. For Nadia's team of four, that's:

- Who buys: food brands with 1 to 30 people, usually the founder
- What they order: 2,000 to 20,000 pieces, and the first order is always a small one
- What goes wrong: food safety questions, artwork in the wrong format, late samples
- What you may never promise: a delivery date before the artwork is approved
- Three emails that got a good answer, copied in full

Those three emails do more than any description of your "tone of voice". Nobody has ever described their own tone correctly.

### Minutes 15 to 30: Connect Your Tools

Email and calendar first. Then the CRM. Anthropic lists connectors for Salesforce, HubSpot, Gong, Clay, Apollo, Outreach, Docusign and others, and if yours isn't there, you may be able to add it by its address.

Then try one question that you know the answer to: "When did I last write to Red Kettle Sauces, and what about?" If it's right, go on. If it's wrong, find out why now, before you believe it about something you don't know.

For now, only let it read. Changing things comes later.

### Minutes 30 to 40: Add the Sales Plugin

A plugin is a bundle of ready-made skills. Anthropic makes one for sales. Open **Customize** in the left sidebar, go to **Discover**, choose **Sales** and click **Add**.

You get skills for account research, call prep, call summaries, outreach, pipeline review and forecasting. Type `/` in the message box to see them. They work with your tools connected, or with notes and a CSV file you paste in, so you can try them before anyone from IT has answered your email.

Start with two and ignore the rest for a month: call prep and call summary. They're the ones you'd use every day.

### Minutes 40 to 60: Teach It One Thing of Your Own

The plugin knows how sales teams work in general. It doesn't know that when a food brand asks for a quote, you always check four things first.

That's a *skill*: a short set of instructions Claude picks up whenever the job comes along. It's written in a file, and it can be this simple:

```
---
name: Packaging quote check
description: Use when someone asks for a quote, or when I say
  "check this inquiry". Checks we have what we need to quote.
---
Look for these four things in the email or notes:
1. Size and material
2. Number of pieces, and whether it's a first order
3. Does the food touch the packaging? If yes, say so in bold
4. Is the artwork ready, and in what format?

List what we have. Then write one friendly email under 80 words
asking only for what's missing. Never guess a price or a date.
```

The description matters most, because that's how Claude decides when to use it. Write it in the words you'd really say.

Save it as `skill.md` in a folder, zip the folder, and upload it from the **Plugins** page under **Add**. If you'd rather not write at all, on a Mac with a paid plan you can record your screen while you do the job once, and Claude writes the skill from what it saw. On Team and Enterprise plans you can share it with colleagues.

## A Normal Week With It

Here's Nadia's week, a month in. Look at how little of it is typing.

```graphic
kind: table
# Nadia's week with Claude
| When | What happens | Who starts it
Every day, 7:45 | [+ Morning brief] | The schedule
Before each call | [= Call prep] | Nadia, from her phone
After each call | [= Call summary] | Nadia, with the notes
When a quote request comes | [= Her own skill] | Nadia, one line
Friday, 15:00 | [+ Pipeline review] | The schedule
```

**The morning brief.** It reads the calendar and email and gives her one page. This is what she wrote to set it up:

> Every weekday at 7:45, look at today's calendar. For each meeting with someone from outside the company, give me: who they are, what we last agreed and when, anything we promised and haven't done, and one thing that's new with them. Keep it to one screen. If there's no outside meeting, tell me the one customer I should call today and why.

You can create it from a chat: describe it, check the plan Claude shows you, then click **Schedule**. It runs even with your laptop closed. If a tool is set to always ask for permission, though, the brief may sit there waiting for you, so let it read email and calendar without asking.

**After each call** she pastes the notes and runs the call summary. Out come a follow-up email and the changes for the CRM. She reads both, fixes a word, sends it. She does this in the car before she drives off. If it waits until the evening, it waits until Thursday.

**On Friday** the pipeline review lists what has gone quiet. Last week it was 9 deals out of 34. She replied to six, closed two as lost, and left one because the founder had just had a baby. Claude didn't know that. That's what Nadia is for.

## Getting the Rest of the Team to Use It

One keen person and three who tried it once is the normal result. You can do better if you go slowly.

```steps
1. Week 1: One person does the setup and uses it alone. They write down each time it's wrong.
2. Week 2: They show the others one thing, on a real deal, in ten minutes. Call prep is the best one, because everybody has a call tomorrow.
3. Week 3: Everybody uses call prep and call summary. Nothing else.
4. Week 4: Each person writes one skill, or asks for one. Now let Claude update the CRM, with approval.
5. Week 6: Look at what's still used. Delete the rest.
```

In week 3 somebody will say "it got the customer's name wrong". Take that seriously and look into it together. It's often a CRM with two records for the same company, and you'll be glad to know.

## What It Costs You Besides Money

An hour to set up, about an hour a month to look after. The project goes stale: prices change, someone leaves, you stop selling the round labels. Put a date in the instructions, such as "Last checked: January 2027", and look at it when it feels old.

There's also a cost you don't see. If Claude prepares every call, you can walk in having read a page and remembered nothing. Read it, close it, and say out loud the one thing you want from this call. If you can't, you're not ready, and no page will fix that.

As for customer data, on Team and Enterprise plans Anthropic says it doesn't train on your data by default. If you use a personal plan, check your privacy settings before you connect your inbox, and ask whoever runs IT.

## Claude, or a CRM That Does It?

Claude is at its best when you bring it a question. It's a visitor, though. It reads your CRM, answers, and leaves. If nobody writes down that the sample went out late, the brief won't mention it either.

So the brief is only as good as the records, and the records depend on people typing. That's the part we work on. [Omniscient](/) is our CRM. It files emails and meetings by itself, pulls out what was promised, and suggests the update. It has its own meeting prep and morning digest, and Claude can connect to it too, for the bigger thinking.

![Meeting prep in Omniscient with the people, the open questions and what was agreed](/assets/blog/product/meeting-prep.webp "The same idea as Nadia's morning page, made from records nobody had to type")

If you already have a CRM that your team keeps tidy, don't change it. Connect Claude and enjoy. If the honest answer is that it's half empty, start there, or Claude will tell you very politely that it doesn't know.

There's a Chrome extension too. It shows your past emails and meetings with someone beside their LinkedIn profile.

![Past emails and meetings with a person in the Omniscient side panel](/assets/blog/product/extension-activity.webp "Your past emails and meetings, next to their profile")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=claude-for-sales&start=crm
```

## Conclusion

Do the project and the email connection today. Tomorrow, add the plugin and use call prep before one real call. Leave the schedule until you trust it, which takes about a week.

And if you want one thing to copy from Nadia, take the brief. Reading one page in the kitchen is a very pleasant way to be the most prepared person on a call.

```faq
Q: Is Claude good for sales?
A: Yes, for preparing, writing up and spotting what's gone quiet. It's less good at knowing whether a customer will buy, because so much of that never gets written down.
Q: Do I need a paid Claude plan for sales work?
A: Not to begin. Projects, connectors, skills and plugins are on the free plan too. Scheduled tasks need a paid plan, and sharing skills with colleagues needs Team or Enterprise.
Q: What's in Claude's Sales plugin?
A: Skills for account research, call prep, call summaries, outreach, account plans, pipeline review and forecasts. It's made by Anthropic and works with your tools or with files you paste in.
Q: What's the difference between a prompt, a project and a skill?
A: A prompt is one request. A project keeps facts and files for many chats. A skill is a job you've explained once and Claude can repeat.
Q: Can Claude update my CRM?
A: If the connector allows changes and your own CRM login does too. Begin with reading only, then switch on changes with approval.
```

```cta
Want the morning page without the setup? See your meetings prepared from your own inbox.
```
