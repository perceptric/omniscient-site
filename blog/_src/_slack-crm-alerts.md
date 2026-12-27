---
title: "CRM Alerts in Slack: How to Set Them Up (2027)"
slug: slack-crm-alerts
target_keyword: "slack crm alerts"
meta_description: "Set up CRM alerts in Slack for HubSpot, Pipedrive, Attio or Omniscient: which three alerts to start with, message templates to copy and how to avoid noise."
type: how-to
topic: crm
updated: 2026-12-27
summary: "The three CRM alerts worth having in Slack, how to set them up in four CRMs, and how to write messages people act on."
---

# CRM Alerts in Slack: How to Set Them Up (2027)

There's a channel in your Slack called #crm-updates. It has 1,400 unread messages. Everyone muted it in the second week, including the person who made it.

It started with good intentions. Connect the CRM, tick all the boxes, and now the whole team will know everything. And they did, for about three days. "Contact updated." "Contact updated." "Note added." "Contact updated." Somewhere in there was "New lead: hospital, 40 signs, needs them by June", and nobody saw it until Monday.

So before the how-to, the one opinion this article has: you want three alerts. Maybe four. Everything else belongs in the CRM, where people can look when they feel like it.

**To set up CRM alerts in Slack, connect the Slack app in your CRM's settings, then create an automation that posts a message when something specific happens, such as a new website lead, a big deal closing or a deal that has gone quiet. Send each alert to the person who should act, include what they need to act on it, and leave routine changes out.**

## The Test: Would You Tap Someone on the Shoulder?

Picture walking over to a colleague's desk and interrupting her. For a new lead from a hospital, yes, obviously. Because someone fixed a typo in a phone number? You'd be asked to leave.

A good alert passes three questions:

1. Does somebody need to do something?
2. Is it better done now than tomorrow morning?
3. Do we know who that somebody is?

If the second one is no, put it in a daily summary. If the first one is no, don't send it.

## The Three to Start With

Say you make signs. Shopfronts, hospitals, parking garages. Five people sell, and the CRM has about 160 open deals. If you forward everything, Slack gets something like this in a normal week:

![290 messages a week when every CRM change goes to Slack, 16 when only new leads, closed big deals and stuck quotes do](noise.svg)

The 16 are these:

**1. A new lead from the website.** Nine a week. The faster someone answers, the better your chances, and this is the only alert on the list where minutes count. It goes to a channel, with the owner's name in it.

**2. A big deal won or lost.** Three a week, for deals over $10,000. Won, because people deserve a party emoji. Lost, because the reason is worth more than the emoji. If you only announce the wins, the team learns that losing is something to hide.

**3. A quote with no answer.** Four a week. The sign company sends a quote, and if nothing has happened for 14 days, the owner gets a direct message. Not the channel. Nobody likes being reminded in front of an audience.

A possible fourth is an existing customer whose contract ends in 60 days. Add it when the first three have survived a month.

## Write Messages People Can Use

Here's a message nobody can use:

> Deal "Riverside - signs" was updated by Tom.

You now know that Tom exists. To find out anything else, you have to open the CRM, and you won't.

Compare:

> **Quote waiting 14 days: Riverside Medical, $38,000**
>
> Sent to Carla Mendes on March 3. She last wrote "checking with facilities".
>
> @Tom, worth a call today?

It names the deal and the money, says what happened last, and ends with a question for one person. Most CRMs let you put fields like these into the message. Three templates to copy:

```
NEW LEAD
New lead: {company}, {what they asked for}
{name}, {job title}. Came from {source}.
{owner}, can you answer within the hour?

BIG DEAL CLOSED
{Won or Lost}: {company}, {amount}
Reason: {reason}
{owner} ran this one. Ask them how.

QUOTE GONE QUIET
Quote waiting {days} days: {company}, {amount}
Last contact: {date}, {last note}
{owner}, call, email or close it?
```

"Can you answer within the hour?" does more than "Please follow up". And "call, email or close it" lets people close it, which is often the honest answer.

## How to Set It Up

### HubSpot

For alerts about your own work, like tasks and mentions, go to Settings, then Notifications, and click the Other apps tab. Switch on Slack and tick the topics you want.

For the three alerts above you need a workflow, and that takes a Professional or Enterprise subscription. In the workflow editor, click the plus icon, open the Slack section under Integrated apps and choose **Send a Slack notification**. You pick users or channels and write the message. You can add buttons too, so someone can create a task or update the deal without leaving Slack.

There's also a quieter option. On a deal or company record, the Slack card lets you [link that one record to a channel](https://knowledge.hubspot.com/integrations/manage-your-notifications-in-slack). New calls, notes and meetings on it then show up there. It's great for one huge deal with six people on it. Do it for every deal and you've rebuilt #crm-updates.

If a private channel doesn't show up in the list, add the HubSpot app to that channel first.

### Pipedrive

Go to Tools and apps, then Marketplace apps, and install [Dealbot for Slack](https://support.pipedrive.com/en/article/pipedrive-integration-slack). In its settings, you choose which channels get updates and which actions trigger them. Untick most of them.

For more control, use Automations. There's a set of Slack templates to start from, or you build your own and pick a Slack action as the last step: a message to a channel or a direct message.

### Attio

Connect Slack in Workspace settings, under Apps and integrations. Then you build a workflow. Attio has a [template for won deals](https://attio.com/templates/sales/won-deal-slack-message) that shows the pattern: it starts when the deal stage changes, a filter lets only "Won" through, and the last block posts to a channel. Swap the filter and you have the lost alert too.

Remember to invite the app to the channel. And keep an eye on credits, since most workflow blocks use one each time they run.

### Omniscient

In [Omniscient](/integrations/), our own CRM, you click Add to Slack in Settings, under Apps. Then you make a [workflow](/product/workflows/): choose what starts it (a new lead, a stage change, a schedule), add a wait or a condition if you need one, and end with a Slack alert to the owner or a channel.

![A workflow in Omniscient: an opportunity moves to Proposal, waits 3 days, then either notifies the owner or sends a follow-up](/assets/blog/product/workflow.webp "Wait three days, check for a reply, then tell the owner")

The team also gets a digest each weekday morning, which is where the "can wait until tomorrow" things go. And you can ask in the same channel. Type "@Omniscient who signs off on this one?" under an alert, and it answers with the email the name came from.

Two minutes after an alert lands, that's usually the next question anyway.

### A CRM that isn't here

Most have a Slack app, and most of the rest can send a webhook when a deal changes. Tools like Zapier or Make turn that into a Slack message. It works the same way: one trigger, one filter, one message.

## Where Should Alerts Go?

| Alert | Channel or direct message | Why |
|---|---|---|
| New lead | #new-leads, naming the owner | If they're at lunch, someone else can grab it |
| Big deal won or lost | #sales | Everybody learns from it |
| Quote gone quiet | Direct message | It's a nudge, and nobody needs an audience |
| Weekly numbers | #sales, Monday morning | Once is enough |

One thing to check before you post customer details in a channel: who's in it. Slack channels collect people over time. Contractors, a former agency, somebody's intern from last summer. If deal amounts are sensitive, use a private one.

## When Alerts Go Wrong

- **It fires twice.** You have the CRM's own notification switched on and a workflow doing the same thing. Pick one.
- **It fires 300 times.** Someone imported a list, and every row counted as a new lead. Add a filter such as "source is website" before the next import.
- **It never fires.** The filter compares "Won" with a stage called "Closed won". Check the spelling.
- **Nobody reacts.** Look at the last ten. If people ignored seven of them, the alert is the problem. Turn it off and see if anyone asks.

That last one is a good habit for every alert you have. Once a month, count how many led to somebody doing something. Below half, change it or delete it.

## Before You Add a Fourth

Alerts are easy to add, and each one is reasonable by itself. That's how #crm-updates happened. So here's a rule that works: whenever you add one, remove one.

Set up the new lead alert first. It takes ten minutes, and you'll know by Friday whether it helped. Then rename the old channel to #crm-archive and enjoy the silence.

```faq
Q: Can I get CRM alerts in Slack for free?
A: It depends on your CRM. The Slack app itself is often included, while the automations that send your own alerts may need a paid plan. In HubSpot, for example, workflows need Professional or Enterprise.
Q: What CRM alerts are most useful for a sales team?
A: New leads from your website, big deals won or lost, and quotes that got no answer. Those three each have one person who should do something, which is what makes an alert useful.
Q: Can I update the CRM from Slack?
A: In some CRMs, yes. HubSpot can put buttons in its Slack messages to create tasks or update a record, and Attio lets you ask it to update records from a chat.
Q: How do I stop CRM notifications from flooding Slack?
A: Turn off all the default ones, then switch on one at a time. Add a filter for size or source, and move anything that isn't urgent to a daily summary.
Q: Should alerts go to a channel or to one person?
A: To one person when it's their job and only theirs. To a channel when somebody else could step in, or when the whole team can learn from it.
```

```cta
Know when a deal moves, and ask about it in the same thread. Try Omniscient free.
```
