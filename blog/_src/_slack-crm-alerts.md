---
title: "CRM Alerts in Slack: How to Set Them Up (2027)"
slug: slack-crm-alerts
target_keyword: "slack crm alerts"
meta_description: "Set up CRM alerts in Slack for HubSpot, Pipedrive, Attio or Omniscient: which three alerts to start with, message templates to copy and how to avoid noise."
type: how-to
topic: crm
updated: 2026-12-30
summary: "The three CRM alerts worth having in Slack, how to set them up in four CRMs, and how to write messages people act on."
---

# CRM Alerts in Slack: How to Set Them Up (2027)

Slack alerts from your CRM can help your team answer new leads sooner and follow up on quotes before they go cold. They only work while people read them, though. When every small change gets posted, people start to mute the channel, and an urgent lead can go unseen along with the rest.

This guide shows you which alerts to start with, how to write messages that lead to action, and how to set everything up in HubSpot, Pipedrive, Attio and Omniscient. You'll also find templates to copy and fixes for the usual problems.

**To set up CRM alerts in Slack, connect the Slack app in your CRM's settings, then create an automation that posts a message when something specific happens, such as a new website lead, a big deal closing or a deal that has gone quiet. Send each alert to the person who should act, include what they need to act on it, and leave routine changes out.**

## How to decide what deserves an alert

An alert interrupts someone's work, so it should be worth the interruption. Before you add one, ask three questions:

1. Does somebody need to do something?
2. Is it better done now than tomorrow morning?
3. Do we know who that person is?

If the answer to the first question is no, leave the change in the CRM, where people can look it up when they need it. If the answer to the second is no, put it in a daily summary. If the third is unclear, agree on an owner first, because a message for everyone often gets no reply from anyone.

A new lead from a hospital passes all three. A corrected phone number doesn't pass the first.

## Three alerts to start with

Say your company makes signs for shopfronts, hospitals and parking garages. Five people sell, and the CRM holds about 160 open deals. If you forward every change, Slack receives something like this in a normal week:

![290 messages a week when every CRM change goes to Slack, 16 when only new leads, closed big deals and stuck quotes do](noise.svg)

The 16 messages come from three alerts.

**1. A new lead from the website (nine a week).** A quick answer improves your chances, and this is the one alert here where minutes count. Post it in a channel with the owner's name, so a colleague can step in if the owner is busy.

**2. A big deal won or lost (three a week).** In this example, "big" means over $10,000. Wins deserve recognition, and losses teach the team something if you include the reason. Sharing both also shows people that it's fine to talk about a lost deal.

**3. A quote with no answer (four a week).** If nothing has happened for 14 days after a quote goes out, the owner gets a direct message. Keep this one private, because a reminder in front of the whole team can feel like criticism.

A useful fourth is a customer whose contract ends in 60 days. Add it once the first three have worked well for a month.

## Write messages people can use

Here's an alert that doesn't help much:

> Deal "Riverside - signs" was updated by Tom.

It doesn't say what changed or whether anyone should respond. To find out, you'd have to open the CRM.

This version is much easier to act on:

> **Quote waiting 14 days: Riverside Medical, $38,000**
>
> Sent to Carla Mendes on March 3. She last wrote "checking with facilities".
>
> @Tom, worth a call today?

It names the deal and the amount, says what happened last, and ends with a question for one person. Many CRMs let you insert fields like these into the message. Here are templates for the three alerts:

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

The closing questions are specific on purpose. "Can you answer within the hour?" sets a clear expectation that "Please follow up" doesn't. Offering "close it" as an option helps too, since some quiet quotes really are finished, and closing them keeps your forecast accurate.

## How to set up Slack alerts in your CRM

### HubSpot

**Best for:** teams on a Professional or Enterprise plan that want buttons inside the alert.

For alerts about your own work, such as tasks and mentions, go to Settings, then Notifications, and click the Other apps tab. Switch on Slack and tick the topics you want.

The three alerts above need a workflow, and workflows require a Professional or Enterprise subscription. In the workflow editor, click the plus icon, open the Slack section under Integrated apps and choose **Send a Slack notification**. Then pick the users or channels and write your message. You can add buttons, so someone can create a task or update the deal from Slack.

HubSpot also lets you [link one record to a channel](https://knowledge.hubspot.com/integrations/manage-your-notifications-in-slack) from the Slack card on a deal or company. New calls, notes and meetings on that record then appear there. It works well for a large deal that several people share. Use it for a few deals only, because linking all of them brings the noise back.

If a private channel is missing from the list, add the HubSpot app to that channel first.

### Pipedrive

**Best for:** teams that want a ready-made app with simple switches, plus automations when they need more control.

Go to Tools and apps, then Marketplace apps, and install [Dealbot for Slack](https://support.pipedrive.com/en/article/pipedrive-integration-slack). In its settings, you choose which channels receive updates and which actions trigger them. Start with only the few that match your three alerts.

For more control, use Automations. You can begin from one of the Slack templates, or build your own and choose a Slack action as the last step. It can post to a channel or send a direct message, so the quiet-quote reminder can go straight to the owner.

### Attio

**Best for:** teams that like building their own workflows from blocks.

Connect Slack in Workspace settings, under Apps and integrations, and invite the app to the channel you want to use. Then build a workflow. Attio's [template for won deals](https://attio.com/templates/sales/won-deal-slack-message) shows the pattern: it starts when the deal stage changes, a filter lets only "Won" through, and the last block posts to a channel. Change the filter and you have the alert for lost deals as well.

Keep an eye on credits, since most workflow blocks use one each time they run. A workflow that starts on every stage change will use more than one with a narrow trigger.

### Omniscient

**Best for:** B2B teams that want to act on an alert and ask about the deal in the same Slack thread.

In [Omniscient](/integrations/), click Add to Slack in Settings, under Apps. Then create a [workflow](/product/workflows/). You choose what starts it (a new lead, a stage change or a schedule), add a wait or a condition if you need one, and finish with a Slack alert to the owner or a channel.

![A workflow in Omniscient: an opportunity moves to Proposal, waits 3 days, then either notifies the owner or sends a follow-up](/assets/blog/product/workflow.webp "A workflow that waits three days, checks for a reply, then tells the owner")

The team also receives a digest each weekday morning, which suits updates that can wait a day.

![A morning digest email from Omniscient with today's meetings, the emails to answer and the deals that need attention](/assets/blog/product/morning-digest.webp "The weekday digest, with meetings, emails to answer and deals that need attention")

You can ask questions in the channel too. Type "@Omniscient who signs off on this one?" under an alert, and it answers with the email the name came from.

Plans start at $19 a month for the whole team, and the AI agent that answers questions is $20 a month for each person who uses it. If you're happy with your current CRM, there's no need to switch for alerts alone, since the other tools here handle the basic ones well.

### Other CRMs

Many CRMs have a Slack app, and others can send a webhook, which is an automatic message to another tool when a deal changes. Zapier or Make can turn that into a Slack post. The setup follows the same order: one trigger, one filter and one message.

## Where should each alert go?

| Alert | Channel or direct message | Why |
|---|---|---|
| New lead | #new-leads, naming the owner | A colleague can answer if the owner is away |
| Big deal won or lost | #sales | The whole team can learn from it |
| Quote gone quiet | Direct message | It's a reminder for one person |
| Weekly numbers | #sales, Monday morning | One post a week is enough |

Before you post customer details in a channel, check who's in it. Membership grows over time and can include contractors or a former agency. If deal amounts are sensitive, use a private channel.

## Common problems and how to fix them

- **An alert arrives twice.** The CRM's own notification and your workflow are probably both switched on. Turn one of them off.
- **Hundreds arrive at once.** An imported list can count as new leads, so 300 rows become 300 messages. Add a filter such as "source is website" before your next import.
- **An alert never arrives.** Compare the filter with the exact stage name. A filter for "Won" won't match a stage called "Closed won".
- **Nobody responds.** Look at the last ten messages. If seven were ignored, the alert probably isn't useful in its current form. Turn it off for a while and see whether anyone misses it.

It's worth repeating that last check once a month for every alert. Count how many led to somebody taking action, and change or remove any that fall below half.

## Conclusion

A few well-chosen alerts can do more for your team than a full feed of changes. Start with new leads, closed big deals and quiet quotes, and send each one to the person who can act. When you want to add another later, consider removing one at the same time, so the total stays small enough to read.

The new lead alert is the best place to begin, because it's quick to set up and you'll know within a week whether it's helping. Your next good lead will appreciate the quick answer.

```faq
Q: Can you get CRM alerts in Slack for free?
A: It depends on your CRM. The Slack app itself is often included, while the automations that send your own alerts may need a paid plan. In HubSpot, for example, workflows need Professional or Enterprise.
Q: What CRM alerts are most useful for a sales team?
A: New leads from your website, big deals won or lost, and quotes that got no answer. Each one has a clear next step, which is what makes an alert useful.
Q: Can you update the CRM from Slack?
A: In some CRMs, yes. HubSpot can put buttons in its Slack messages to create tasks or update a record, and Attio lets you ask it to update records from a chat.
Q: How do you stop CRM notifications from flooding Slack?
A: Turn off all the default ones, then switch on one at a time. Add a filter for size or source, and move anything that isn't urgent to a daily summary.
Q: Should alerts go to a channel or to one person?
A: Send it to one person when only they can act on it. Use a channel when somebody else could step in, or when the whole team can learn from it.
```

```cta
Know when a deal moves, and ask about it in the same thread. Try Omniscient free.
```
