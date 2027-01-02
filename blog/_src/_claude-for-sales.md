---
title: "Claude for Sales: Set It Up and Use It Every Week (2027)"
slug: claude-for-sales
target_keyword: "claude for sales"
meta_description: "Set up Claude for sales in about an hour: a project, your email and CRM, the Sales plugin and one skill of your own, then a weekly routine you'll actually keep."
type: how-to
topic: crm
updated: 2026-12-30
summary: "An hour of setup, a week-by-week plan for getting the team to use it, and what a normal week with Claude looks like for one salesperson."
---

# Claude for Sales: Set It Up and Use It Every Week (2027)

Claude can prepare your sales calls, write up your notes and point out deals that have gone quiet. To get that help every week, you need more than a collection of prompts, because prompts only work on the days you remember to use them.

This guide walks you through a setup that takes about an hour, then a weekly routine and a six-week plan for bringing in your team. At the end, we look at the limits of this approach and when a CRM is the better place for the same work.

**To use Claude for sales, create a project with facts about your business, connect your email, calendar and CRM, and add Anthropic's Sales plugin, which prepares calls, writes up notes and reviews your pipeline. Then write one skill of your own for the job you repeat most, and schedule a morning brief. Projects, connectors, skills and plugins work on every plan. Scheduled tasks need a paid one.**

## What you're setting up

Claude has five parts that matter for sales, and each has a separate job:

![Five parts of Claude for a sales team: project, connectors, Sales plugin, your own skill and a scheduled task](/assets/blog/claude-for-sales/five-parts.svg)

- **The project** holds what Claude should know about your business.
- **Connectors** let it read your email, calendar and CRM.
- **The Sales plugin** adds ready-made instructions for common sales tasks.
- **Your own skill** teaches it a task you do in a particular way.
- **The schedule** runs a task at a set time without you.

Add them in this order. You can stop after any step, and the first two are already useful without the rest.

## The first hour

We'll use one example throughout. Say you're one of four people selling packaging to small food brands, such as pouches, jar labels and gift boxes.

### Minutes 0 to 15: create the project

A project keeps instructions, files and chats together, so you don't have to explain your business in each new conversation. Free accounts can have up to five.

Include what a new colleague would need in their first week. For the packaging team, that's:

- Who buys: food brands with 1 to 30 people, usually the founder
- What they order: 2,000 to 20,000 pieces, starting with a small first order
- What goes wrong: food safety questions, artwork in the wrong format, late samples
- What you can't promise: a delivery date before the artwork is approved
- Three emails that got a good answer, copied in full

The sample emails are especially valuable. It's hard to describe your own tone accurately, and real examples show Claude what you mean.

### Minutes 15 to 30: connect your tools

Start with email and calendar, then add your CRM. Anthropic lists connectors for Salesforce, HubSpot, Gong, Clay, Apollo, Outreach, Docusign and others. If yours isn't listed, you may be able to add it by its address.

Next, ask a question you already know the answer to, such as "When did we last write to Red Kettle Sauces, and what about?" If the answer is right, continue. If it's wrong, find the cause now, before you rely on Claude for something you can't check from memory.

At this stage, give it permission to read only. You can allow changes once you've seen how it handles your data.

### Minutes 30 to 40: add the Sales plugin

A plugin is a bundle of ready-made skills, and Anthropic makes one for sales. Open **Customize** in the left sidebar, go to **Discover**, choose **Sales** and click **Add**.

It includes skills for account research, call prep, call summaries, outreach, pipeline review and forecasting. Type `/` in the message box to see them. They work with your connected tools, and also with notes or a CSV file you paste in, so you can try them while you wait for IT to approve a connection.

For the first month, use just two: call prep and call summary. They apply to nearly every working day, which makes it easier to build the habit.

### Minutes 40 to 60: write one skill of your own

The plugin covers how sales teams work in general. It can't know the details of your business, such as the four things you check whenever a food brand asks for a quote.

You can teach it with a *skill*, which is a short set of instructions that Claude uses whenever that task comes up. It's a plain text file, and it can be as simple as this:

```
---
name: Packaging quote check
description: Use when someone asks for a quote, or says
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

Take care with the description, because Claude reads it to decide when to use the skill. Write it in the words you'd naturally use when you ask for that task.

Save the file as `skill.md` in a folder, zip the folder, and upload it from the **Plugins** page under **Add**. If you'd prefer to show Claude the task, on a Mac with a paid plan you can record your screen while you do it once, and Claude writes the skill from the recording. On Team and Enterprise plans, you can share skills with colleagues.

## A normal week with Claude

After about a month, a week for one salesperson on the packaging team could look like this:

```graphic
kind: table
# A week with Claude
| When | What happens | Who starts it
Every day, 7:45 | [+ Morning brief] | The schedule
Before each call | [= Call prep] | You, from your phone or computer
After each call | [= Call summary] | You, with your notes
When a quote request comes | [= Your own skill] | You, with one line
Friday, 15:00 | [+ Pipeline review] | The schedule
```

### The morning brief

The brief reads your calendar and email and gives you one page. For a 9:30 call, it might tell you that the customer asked about new labels in October, that their sample went out nine days late, and that they've just been listed by a supermarket chain. You'd open the call by acknowledging the delay and congratulating them, which is a much better start than asking for an update.

Here's an instruction you can adapt:

> Every weekday at 7:45, look at today's calendar. For each meeting with someone from outside the company, give me: who they are, what we last agreed and when, anything we promised and haven't done, and one thing that's new with them. Keep it to one screen. If there's no outside meeting, tell me the one customer I should call today and why.

You can create it from a chat: describe the task, check the plan Claude shows you, then click **Schedule**. It runs even when your laptop is closed. If a tool is set to always ask for permission, the brief may wait for your answer, so allow it to read email and calendar without asking.

### After each call

Paste your notes and run the call summary. You get a follow-up email and the changes for your CRM. Read both and correct them before you send or save anything. It's best to do this right after the call, while you can still spot a missing detail.

### The Friday review

The pipeline review lists deals that have gone quiet. Suppose it finds 9 of your 34 deals. You might reply to six, close two as lost and leave one alone because the founder told you she'd be on leave until spring.

That last decision depends on something only you know. Treat the list as a prompt for your own judgment, and add what you know to the CRM so that next week's review is more accurate.

## How to bring in the rest of the team

Often one person uses a new tool every day while the others try it once. A gradual start gives everyone time to see the benefit:

```steps
1. Week 1: One person does the setup and uses it alone. They write down each time it's wrong.
2. Week 2: They show the others one task on a real deal, in ten minutes. Call prep works well, because most people have a call coming up.
3. Week 3: Everybody uses call prep and call summary, and nothing else yet.
4. Week 4: Each person writes one skill, or asks for one. Now let Claude update the CRM, with approval.
5. Week 6: Look at which skills are still used, and delete the others.
```

When someone reports a mistake, such as a wrong customer name, look into it together. The cause is often in the source data, such as two CRM records for the same company, and fixing it helps every tool that uses those records.

## Time, preparation and privacy

**Time.** Expect an hour to set up and about an hour a month to maintain. Prices and products change, so a project goes out of date. Add a line such as "Last checked: January 2027" to the instructions and review it regularly.

**Preparation.** A finished brief can make you feel ready before you are. After you read it, put it away and say what you want from the call in one sentence. If that's difficult, take a few more minutes with the notes.

**Customer data.** On Team and Enterprise plans, Anthropic says it doesn't train on your data by default. On a personal plan, check your privacy settings before you connect your inbox, and ask whoever is responsible for IT at your company.

## Should you use Claude or a CRM for this?

Claude works best when your records are already complete. It reads your email and CRM and answers from what it finds. If nobody recorded that a sample went out late, and it isn't in an email either, the brief can't mention it.

So look at your CRM first. If your team keeps it up to date, stay with it and connect Claude. If much of it is empty, better records will improve your results more than better prompts.

### Omniscient

**[Omniscient](/)** is an agentic CRM for B2B sales teams. It files emails and meetings on the right customer, and its AI agent, Otto, writes briefs, call notes and suggested deal changes from them. It covers most of the weekly routine in this guide without a prompt, and you can connect Claude to it for wider questions.

#### The morning brief

Each weekday, one email lists today's meetings, the emails to answer and the deals that need attention. A team version can go to Slack at 8 AM. You don't write or schedule anything, although you also can't change what it covers the way you can with a Claude prompt.

![A morning digest email from Omniscient with 2 meetings today, 3 emails to answer and 2 deals that need attention](/assets/blog/product/morning-digest.webp "The morning email, with the day's meetings and the replies waiting on you")

For each meeting, Otto also prepares a page up to a day ahead. It says why you're meeting, who's coming, where the deal stands and what's still open. For the packaging team, that page would mention that the last sample went out nine days late, as long as someone wrote it in an email or said it on a call.

![Meeting prep in Omniscient with the reason for the meeting, two attendees, two open items and three questions to ask](/assets/blog/product/meeting-prep.webp "A brief made from the emails and meetings already on the record")

#### After each call

Otto writes the notes from the transcript that Google Meet, Zoom or Teams makes, and suggests deal changes with the buyer's sentence beside them. If a customer says, "Send the new label quote by Tuesday and we'll order 20,000", you'd see that as the suggested next step. You press the check mark to save it, which replaces pasting notes and typing the result into the CRM.

#### The Friday review

Type / in Ask Otto and pick Review the pipeline, or ask "Which deals have had no reply in two weeks?" If you prefer Claude for this, paste `https://app.tryomniscient.com/api/mcp` as a connector, sign in and press Allow. Claude can then read the same deals on its own Friday schedule.

![The Connect Claude to Northwind screen in Omniscient, listing what Claude may read, update and add, with an Allow button](/assets/blog/product/connect-claude.webp "Claude works from the same records once you press Allow")

Here are Omniscient's main features for this routine:

- **Email and calendar sync (Starter):** up to a year of Gmail or Outlook history, from 1 inbox on Starter or 3 on Growth
- **Morning digest (Starter):** by email to each person, and to Slack for the team
- **Meeting briefs and call notes (AI add-on):** for external meetings only, or for all of them
- **Skills (AI add-on):** the plain-text steps you'd write for Claude, shared with the whole team
- **Lead finding (free):** one list for your ideal customer, such as purchasing managers at US food companies with 50 to 500 employees. Otto searches for others with the AI add-on
- **Claude connection (Starter):** more than 80 tools, with switches for reading and changing records
- **Chrome extension (free):** past emails and meetings with someone beside their LinkedIn profile

Omniscient starts at [$19 a month for the whole team](/pricing/), and the briefs, notes and skills come with its AI add-on, at $20 a month for each person who uses it. A team of four would pay $149 a month on Growth with the add-on for everyone. Growth connects 3 inboxes, so the fourth person's email wouldn't be synced.

It's worth considering if your records are incomplete and you also want lead finding and outreach in the same place. If your CRM is in good shape, or you mainly want help with writing, Claude on its own may be enough, and you won't have to move your data.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=claude-for-sales&start=crm
```

## Conclusion

You can start today with the project and your email connection. Tomorrow, add the Sales plugin and use call prep before one real call. Give it about a week before you turn on the schedule, so you know how far you can rely on the answers.

If you adopt only one part of this routine, choose the morning brief. A few minutes of reading each day means you arrive at each call knowing what was agreed and what you still owe the customer. We hope it makes your calls easier and more enjoyable.

```faq
Q: Is Claude good for sales?
A: Yes, for preparing calls, writing them up and spotting deals that have gone quiet. It's less reliable at judging whether a customer will buy, because much of that never gets written down.
Q: Do you need a paid Claude plan for sales work?
A: Not to begin. Projects, connectors, skills and plugins are on the free plan too. Scheduled tasks need a paid plan, and sharing skills with colleagues needs Team or Enterprise.
Q: What's in Claude's Sales plugin?
A: Skills for account research, call prep, call summaries, outreach, account plans, pipeline review and forecasts. It's made by Anthropic and works with your tools or with files you paste in.
Q: What's the difference between a prompt, a project and a skill?
A: A prompt is one request. A project keeps facts and files for many chats. A skill is a task you've explained once and Claude can repeat.
Q: Can Claude update your CRM?
A: If the connector allows changes and your own CRM login does too. Begin with reading only, then switch on changes with approval.
```

```cta
See your next meetings prepared from your own inbox and calendar.
```
