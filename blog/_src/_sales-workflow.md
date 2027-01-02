---
title: "Sales Workflow: How to Map Yours and Automate the Dull Parts (2027)"
slug: sales-workflow
target_keyword: "sales workflow"
meta_description: "Map your sales workflow from new lead to handover, see which steps take the most hours, and copy five automations, plus advice on what a person should keep."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Map what really happens to a new lead, find the hours it costs, and automate five parts of it."
---

# Sales Workflow: How to Map Yours and Automate the Dull Parts (2027)

Many deals are lost between the steps of a sale. A new lead waits two days for a reply, or a quote goes out and nobody follows up. These delays are easy to miss, because each person involved has done their own part well.

This guide helps you find the gaps in your sales workflow and close them. You'll map what happens to a real lead, add up the hours each step takes, and set up five small automations you can copy.

**A sales workflow is the chain of small actions that moves a lead through your sales: who does what, in what order, and what sets off each step.** Once it's on paper, you can see which steps need a person's judgment and which are routine work that software can handle.

## Workflow, process and pipeline: what's the difference?

People often use these words for the same thing, but they answer different questions:

- **Sales process:** the main stages and what you want to achieve in each one, such as finding out whether a lead is a good fit.
- **Pipeline:** where each deal stands right now.
- **Sales workflow:** the detail that connects the stages, such as the email that goes out, the person who's told, and the reminder on day three.

You can have a well-designed process and still lose deals if the workflow has gaps. The good news is that those gaps are usually inexpensive to fix.

## Step 1: Follow three real leads

Map what actually happens, even if it differs from what you've planned. Choose three leads from last month: one you won, one you lost, and one that stopped without a clear reason. Go through the emails, calendar and notes, and write down each event with its time.

Say you run a document shredding service. Offices put paper in your locked bins, and your truck comes to shred it on site. Here's what happened with a law firm that contacted you last month:

| When | What happened | Who |
|---|---|---|
| Mon 9:12 | Form filled in | Law firm |
| Mon 10:40 | Email forwarded to two people | Office |
| Wed 11:05 | Someone asks whether the lead was called | Office |
| Wed 15:30 | First call | Mike |
| Thu 16:00 | Quote written and sent | Mike |
| ... | No contact for 11 days | |
| Mon 9:30 | Follow-up email | Mike |
| Tue 14:00 | Reply: they've chosen another company | Law firm |

The call went well and the quote was fair. The deal was lost during the two waits: more than two days before the first call, and 11 days after the quote. Better sales training wouldn't have changed either of them.

In your own map, mark these three things:

- **Gaps,** where nothing happened for a day or more
- **Handovers,** where the work passed from one person to another
- **Double typing,** where someone copied information that already existed elsewhere

## Step 2: Count the hours

Next, estimate how much time each step takes in a normal month. The shredding company gets 90 inquiries. About 60 lead to a phone call, 40 to a quote and 15 to a new customer.

| Step | Times a month | Minutes each | Hours |
|---|---|---|---|
| Copy the form, decide who gets it | 90 | 4 | 6 |
| First reply | 90 | 6 | 9 |
| Phone call | 60 | 15 | 15 |
| Write the quote | 40 | 18 | 12 |
| Follow up on the quote | 40 | 12 | 8 |
| Hand over to route planning | 15 | 16 | 4 |
| **Total** | | | **54** |

Only 15 of the 54 hours are spent talking to customers. The other 39 go to admin around those conversations.

Some of that admin is necessary, so don't expect to remove all of it. The table simply shows where to look first. In this example, first replies, quotes and follow-ups offer the biggest savings, while the calls should stay as they are.

## Step 3: Decide what a person should keep

For each step, ask whether it's the same every time, and whether a mistake would upset the customer. Steps that are always the same and low in risk are the best ones to automate.

```graphic
kind: rows
# Who should do each step?
Decide who gets the lead | [+ Software] | A simple rule based on zip codes
Confirm you received the request | [+ Software] | The same short message for everyone, sent within a minute
Find out what they need | [- A person] | Details such as an office move in May can change the whole order
Write the quote | [~ Both] | A template fills in the prices, and a person adds what's specific to the customer
Follow up on the quote | [~ Both] | Software sends the first note, and a person makes the call
Decline a request or handle a complaint | [- A person] | These conversations need care
```

If you're unsure about a step, let software send a reminder to your colleague and leave the customer message to them. A wrong internal reminder is easy to ignore, while a wrong email to a customer is much harder to put right.

## Step 4: Set up five small workflows

You don't need a large project to see a benefit. Each of these workflows has a start, a few actions and a condition that stops it. Give the stop condition as much thought as the start, because without it, customers can receive follow-ups after they've already replied.

### 1. Send each new lead to the right person

```
START  A form is filled in
DO     Set the owner by area
       Tell the owner in Slack
       Send "Thanks, Mike will call you today"
STOP   When the owner logs a call or a reply
IF NOT Nothing after 4 hours: tell the manager
```

This closes the first gap in the law firm example, since the lead has an owner within a minute.

### 2. Follow up on each quote

```
START  Deal moves to "Quote sent"
DO     Wait 3 days. No reply? Send a short note
       Wait 4 days. No reply? Tell Mike to call
STOP   They reply, or the deal changes stage
```

If you only have time for one, choose this one. Every quote already represents 18 minutes of work and a buyer who's shown real interest.

### 3. Remind people about a meeting

```
START  A meeting is booked
DO     The day before: send the time, the place
       and one question to think about
STOP   The meeting is moved or canceled
```

The question helps the buyer prepare, which makes the meeting more useful for both of you.

### 4. Hand over a new customer

```
START  Deal moves to "Won"
DO     Tell route planning, with the address,
       number of bins and first date
       Send the customer a welcome with a name
       and a phone number
STOP   First pickup is booked
```

New customers know who to contact, and nobody has to type the same details twice.

### 5. Return to deals lost on timing

```
START  Deal is lost with the reason "timing"
DO     Wait until the month they named
       Remind the owner, with what they said
STOP   Someone opens a new deal
```

A buyer who has a contract until October has told you exactly when to call back. This reminder makes sure you do.

## What can you expect to save?

Here's how the shredding company's month could look afterward, using cautious estimates:

![Hours a month before and after: 54 before, 25.5 after](hours.svg "The same 90 inquiries, with 28.5 hours saved")

| Step | Before | After | What changed |
|---|---|---|---|
| Decide who gets it | 6 h | 0 h | A rule does it |
| First reply | 9 h | 1.5 h | Sent automatically, and Mike checks the unusual ones |
| Phone call | 15 h | 15 h | No change, because these conversations matter most |
| Quote | 12 h | 6 h | A template with prices filled in |
| Follow-up | 8 h | 2 h | The first note goes out automatically, and Mike calls the rest |
| Handover | 4 h | 1 h | The details are already on the deal |
| **Total** | **54 h** | **25.5 h** | **28.5 hours saved** |

The faster response may be worth even more than the hours. With these workflows, the law firm would have had a confirmation at 9:13 and a call the same day.

Allow an hour or so each month for maintenance. Prices change and people leave, so check that your templates are current and that leads aren't being assigned to a former colleague.

## Tips for automation that customers appreciate

- **Stop messages when someone replies.** Test this with your own email address before you go live, since it's the mistake customers notice most.
- **Use plain, personal wording.** "Thanks, Mike will call you today" tells the reader what happens next. A general statement about how much you value their inquiry doesn't.
- **Only promise what you can keep.** If the message says "today", make sure someone is available to call.
- **Give each workflow an owner.** That person keeps it up to date and is the one to ask before making changes.
- **Begin with internal alerts.** Run the workflow for two weeks with messages going only to your team, then switch on the customer emails.
- **Keep a list of your workflows.** Note the name, purpose and owner of each, so you can spot two that contact the same person.

## Tools for sales workflows

The right tool depends on where your steps take place.

### Your CRM

If your leads and deals are in a CRM, look there first. It already knows when a stage changes or a customer replies, so it can start and stop a workflow without extra connections. The main thing to check is your plan, because many CRMs only include automation on their middle or higher plans.

### A connector such as Zapier

If your steps run across separate apps, such as a form, a spreadsheet and your accounting software, a connector like [Zapier](https://zapier.com/) can link them. It works with a very large number of apps and has a free plan with 100 tasks a month and two-step automations. Longer workflows need a paid plan, and the price rises with the number of tasks you run.

### Omniscient

[Omniscient](/product/workflows/) is an agentic CRM for B2B teams with workflows built in. You choose what starts a workflow, add steps on a canvas, and press Go live. Here's how the shredding company's five would look.

**1. New leads.** A form on your site creates the person and the company. In the assignment settings, Mike and his colleagues take turns, or the lead goes to whoever has the fewest open deals. Setting the owner by area isn't included, so Mike would change the owner for leads outside his zip codes. A workflow then alerts the owner in Slack and sends "Thanks, Mike will call you today".

**2. Quote follow-up.** This one matches the recipe above closely. It starts when a deal moves to your "Quote sent" stage, waits three days and checks for a reply. If there's a reply, Mike is notified. If there isn't, a short email goes out in the same thread.

![A workflow in Omniscient: when a deal moves to proposal, wait three days, then notify the owner if they replied or send an email in the same thread](/assets/blog/product/workflow.webp "The quote follow-up, with a different path for people who replied")

You write the email in the step itself, with fields such as {{first_name}} for the name:

![The email step of a workflow in Omniscient, with a short follow-up message and fields for the customer's and the owner's first name](/assets/blog/product/workflow-email-step.webp "The message your team wrote, next to the step that sends it")

**3. Meeting reminders.** A workflow can start when a meeting is booked and send a confirmation with your one question. For a reminder the day before, your booking tool is the better place, because the wait in a workflow counts from the booking.

**4. Handover.** When a deal moves to Won, the workflow notifies the owner and can send the details to another app, such as Google Sheets or Asana, for route planning. Add Address, Number of bins and First pickup as fields on the deal, and make them required for Won, so none of them is blank.

**5. Deals lost on timing.** Add a date field named Call back on, and save a view of lost deals with a date in this month. Each deal still has its emails and notes, so Mike can read what the customer said in October before he calls.

#### Check who's in it

The Runs tab shows each person in a workflow, the step they're on and when the next one happens. You can stop a single run, pause the whole workflow or save changes as a draft. That helps with the two-week test described above.

![The Runs tab in Omniscient with 9 emails sent, 3 replies and four people with their status and next step](/assets/blog/product/workflow-runs.webp "Who's in the follow-up, and what happens next")

It's a good match for B2B teams that want workflows, email and deals in the same system. Workflows are on both plans, which are priced for the whole team: Starter is $19 a month and sends from one inbox, and Growth is $69 and sends from three. None of the five workflows needs the AI add-on. It doesn't have a phone dialer, so calls happen outside it, and it isn't designed for newsletters or mailings to thousands of subscribers. Choose a dedicated tool if either of those is central to your work.

If you're not ready for new software, an inbox rule and a calendar reminder can close the two gaps in this example. That's a sensible way to test the idea before you spend anything.

## Conclusion

To improve your sales workflow, follow three real leads, mark the gaps, and automate the one that costs you the most. For many teams, that's the time between sending a quote and following up.

You could start with a lead that stopped without a clear reason. Find the point where contact ended, and add one reminder there this week. Small fixes like that add up quickly, and we hope they win you a few more deals.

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
