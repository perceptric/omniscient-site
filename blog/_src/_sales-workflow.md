---
title: "Sales Workflow: How to Map Yours and Automate the Dull Parts (2027)"
slug: sales-workflow
target_keyword: "sales workflow"
meta_description: "Map your sales workflow from new lead to handover, see which steps eat the hours, and copy five automations, with a clear line on what a person should keep."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Draw what really happens to a new lead, find the hours it costs, and automate five parts of it."
---

# Sales Workflow: How to Map Yours and Automate the Dull Parts (2027)

A lead fills in the form on your website at 9:12 on a Monday. What happens next?

You might say "we call them". So try to follow an actual one. The form sends an email to info@. Someone sees it at 10:40, isn't sure whose area it is, and forwards it to two people. Both think the other one has it. On Wednesday somebody asks "did anyone ring that lady about the shredding?" and there's a small silence.

That's your sales workflow. The real one, not the one in the slides.

**A sales workflow is the chain of small actions that moves a lead through your sales: who does what, in what order, and what sets off each step.** When you draw it, you'll see two kinds of steps: ones where a person makes a difference, and ones where a person is a very expensive copy and paste machine.

This guide shows how to draw yours and what to hand to software.

## Workflow, process, pipeline: which is which?

Quickly, because the words get mixed up. Your *process* is the big steps and what you want to achieve in each, such as "find out if they're a fit". Your *pipeline* shows where every deal is right now. Your *workflow* is the plumbing in between: the email that goes out, the person who gets told, the reminder on day three.

A good process with bad plumbing leaks. It's rarely anyone's fault, and it's usually cheap to fix.

## Step 1: Follow three real leads

Don't draw what should happen. Take three leads from last month, one you won, one you lost and one nobody remembers. Go through emails, calendar and notes, and write down each thing that happened with the time next to it.

Say you run a document shredding service. Offices put paper in your locked bins, your truck comes round and it's shredded in the parking lot. Here's a lead from last month, a law firm:

| When | What happened | Who |
|---|---|---|
| Mon 9:12 | Form filled in | Law firm |
| Mon 10:40 | Email forwarded to two people | Office |
| Wed 11:05 | "Did anyone ring her?" | Office |
| Wed 15:30 | First call | Mike |
| Thu 16:00 | Quote typed up and sent | Mike |
| ... | Nothing for 11 days | |
| Mon 9:30 | "Just checking in" email | Mike |
| Tue 14:00 | "Sorry, we went with someone else" | Law firm |

Mike's call was good. The quote was fair. They lost it in the two gaps, and no training in the world would have helped with those.

Look for three things in your own list: **gaps** where nothing happened, **handovers** where it went from one person to another, and **double typing** where someone copied what was already written somewhere.

## Step 2: Count the hours

Now do the sum for a normal month. The shredding company gets 90 inquiries. Around 60 turn into a phone call, 40 into a quote and 15 into a customer.

| Step | Times a month | Minutes each | Hours |
|---|---|---|---|
| Copy the form, decide who gets it | 90 | 4 | 6 |
| First reply | 90 | 6 | 9 |
| Phone call | 60 | 15 | 15 |
| Write the quote | 40 | 18 | 12 |
| Chase the quote | 40 | 12 | 8 |
| Hand over to route planning | 15 | 16 | 4 |
| **Total** | | | **54** |

Of the 54 hours, 15 are spent talking to customers. The other 39 are plumbing.

That doesn't mean all 39 should go. But it tells you where to look first, and it isn't at the calls. The calls are fine.

## Step 3: Decide what stays with a person

For every step, I ask two questions. Is it the same every time? And if it went wrong, would the customer mind?

```graphic
kind: rows
# Who should do each step?
Decide who gets the lead | [+ Software] | It's a rule about zip codes. Nobody enjoys it
Confirm we got it | [+ Software] | The same friendly note for everyone, within a minute
Find out what they need | [- A person] | "We're moving offices in May" changes the whole order
Write the quote | [~ Both] | A template fills in the prices, Mike adds the one line that matters
Chase the quote | [~ Both] | Software sends the first two, Mike makes the call
Say no, or fix a complaint | [- A person] | Always
```

When in doubt, keep the person and let software do the reminding. An automated reminder to Mike can't embarrass you. An automated email to a customer can.

## Step 4: Set up five small workflows

You don't need a big project. These five cover most of the leaks. Each one has something that starts it, a few steps and something that stops it. The last part gets forgotten a lot, and it's how people end up getting "still interested?" two days after they signed.

**1. New lead, right person**

```
START  A form is filled in
DO     Set the owner by area
       Tell the owner in Slack
       Send "Got it, Mike will ring you today"
STOP   When the owner logs a call or a reply
IF NOT Nothing after 4 hours: tell the manager
```

**2. Quote follow-up**

```
START  Deal moves to "Quote sent"
DO     Wait 3 days. No reply? Send a short note
       Wait 4 days. No reply? Tell Mike to ring
STOP   They reply, or the deal changes stage
```

**3. Meeting tomorrow**

```
START  A meeting is booked
DO     The day before: send the time, the place
       and one question to think about
STOP   The meeting is moved or canceled
```

**4. Won, and handed over**

```
START  Deal moves to "Won"
DO     Tell route planning, with the address,
       number of bins and first date
       Send the customer a welcome with a name
       and a phone number
STOP   First pickup is booked
```

**5. Not now, but later**

```
START  Deal is lost with the reason "timing"
DO     Wait until the month they named
       Remind the owner, with what they said
STOP   Someone opens a new deal
```

The fifth one is my favorite. "We've got a contract until October" is one of the best leads you'll ever get, and it's so easy to file it under "lost" and forget it.

If you only set up one this week, take number two. Every one of those quotes has 18 minutes of work in it already.

## What do you get out of it?

Here's the shredding company afterward, with careful numbers:

![Hours a month before and after: 54 before, 25.5 after](hours.svg "The same 90 inquiries, with 28.5 hours back")

| Step | Before | After | What changed |
|---|---|---|---|
| Decide who gets it | 6 h | 0 h | A rule does it |
| First reply | 9 h | 1.5 h | Goes out by itself, Mike checks the odd ones |
| Phone call | 15 h | 15 h | Nothing, on purpose |
| Quote | 12 h | 6 h | A template with prices filled in |
| Chasing | 8 h | 2 h | Two notes go out alone, Mike calls the rest |
| Handover | 4 h | 1 h | Everything's on the deal already |
| **Total** | **54 h** | **25.5 h** | **28.5 hours back** |

The hours are nice. I'd be more excited about the law firm, though. She'd have had a reply at 9:13 and a call before lunch.

Set aside an hour or so a month for upkeep. Prices change, people leave, and one day a workflow will keep assigning leads to somebody who's been gone since August.

## Rules that keep automation from annoying people

- **Every message stops when they reply.** Test this one yourself, with your own email address, before anything goes live.
- **Write it the way you'd write it.** "Got it, Mike will ring you today" is fine. "Your inquiry is important to us" is worse than silence.
- **Don't promise what a person has to keep.** If the note says "today", Mike needs to be in today.
- **One owner for each workflow.** With a name on it. Otherwise nobody dares to change it.
- **Start with drafts or internal alerts.** Let it run for two weeks where only your team sees it, then switch on the customer part.
- **Keep a list.** Name, what it does, who owns it. After ten workflows you won't remember, and you'll find out that two of them email the same person.

## Tools for sales workflows

What you use depends on where the steps happen.

If your leads and deals are in a CRM, look there first, because it knows when a stage changes or someone replies. If you need to connect different apps, such as a form, a spreadsheet and your accounting, a connector like [Zapier](https://zapier.com/) is made for that.

In [Omniscient](/product/workflows/), our CRM, a workflow can start from a new lead, a stage change, a booked meeting, an incoming email, a schedule or a webhook. It can send your team's own templates from the owner's mailbox, wait, take a different path if they replied, and alert the owner in Slack. You can save it as a draft first, and you can always see who's in it and which step they're on.

![A workflow in Omniscient: when a deal moves to proposal, wait three days, then notify the owner if they replied or send an email in the same thread](/assets/blog/product/workflow.webp "Number two from the list above, as a picture")

Where it won't help: it doesn't ring people, since there's no phone in it, and it isn't a newsletter tool. For big mailings to thousands of subscribers, use something built for that.

And it's perfectly all right to begin with a shared inbox rule and a calendar reminder. If those two fix your law firm problem, you've saved yourself some money.

## Conclusion

Follow three leads. Mark the gaps. Automate the reminder before the message, and the message before anything clever.

The best place to start is the lead nobody remembers. Find out where it went quiet, and put a small workflow exactly there.

```faq
Q: What is a sales workflow?
A: It's the order of small actions that takes a lead from first contact to customer, including who does each one and what triggers it. For example: a form comes in, the owner is set, a reply goes out, and someone calls the same day.
Q: What is the difference between a sales workflow and a sales process?
A: A sales process describes the main steps and what each should achieve. A workflow is the detail that gets you from one step to the next: messages, reminders and handovers.
Q: Which parts of a sales workflow should you automate?
A: Start with steps that are the same every time: assigning leads, confirming you've received them, reminders after a quote and telling the next team when a deal is won. Keep conversations, complaints and special requests with a person.
Q: How do you create a sales workflow?
A: Follow three real leads and write down what happened with times. Mark the gaps, handovers and double typing, decide what a person should do, then set up one small workflow for the biggest gap.
Q: What makes a sales workflow efficient?
A: Short waits between steps, one clear owner at each point, and nothing typed twice. Measure how long a new lead waits for a first reply and how long quotes sit without an answer.
```

```cta
Set up your quote follow-up once, and let it stop by itself when they reply.
```
