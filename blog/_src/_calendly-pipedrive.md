---
title: "How to Connect Calendly to Pipedrive (2027)"
slug: calendly-pipedrive
target_keyword: "calendly pipedrive"
meta_description: "Three ways to get Calendly bookings into Pipedrive, with setup steps for each, a field map to copy, and the test bookings to run before you trust the link."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Zapier, a Marketplace app or Pipedrive's own scheduler: how to get every booking onto the right deal in Pipedrive."
---

# How to Connect Calendly to Pipedrive (2027)

When someone books a call through Calendly, the meeting appears in your calendar, but Pipedrive won't know about it until the two are connected. Until then, someone has to add the person, the company and the meeting by hand.

You can usually set up the connection in under an hour. This guide compares three ways to do it, gives you the setup steps for each, and includes a field map and five test bookings. It starts with the decision that affects your data most, which is what each booking should create in Pipedrive.

**There are three ways to connect Calendly to Pipedrive. Build a Zap in Zapier if you want to control what gets created. Install an app from the Pipedrive Marketplace, such as Outfunnel's Calendly Sync, if you'd rather map fields on one screen. Or skip Calendly and use Pipedrive's own meeting scheduler, which puts bookings on your activity calendar by itself.**

## Decide what a booking should create

It helps to write this down before you open any settings. Say you install ventilation in restaurant kitchens, and you have three Calendly events: a site survey, a quote walk-through and a yearly service check. Each one needs a different result in Pipedrive.

| Calendly event | Who books it | What it should do in Pipedrive |
|---|---|---|
| Site survey | Someone new | Add the person, open a deal, log the meeting |
| Quote walk-through | Someone with an open deal | Log the meeting on that deal, with no new deal |
| Yearly service check | A customer | Log the meeting on the person, with no deal |

If all three follow the same rule, every service check opens a new deal that was never a sales opportunity. Those deals end up marked as lost, which lowers your win rate and makes your reports harder to trust.

Plan one rule for each event. Two or three rules is a manageable number for a small team.

## Which way should you pick?

```graphic
kind: rows
# Three ways to get Calendly bookings into Pipedrive
{zapier.com} Zapier | [+ Most control] | Different rules for different events, and the other apps you use can join in
Marketplace app | [= One screen] | You choose the event, map the fields and pick the action
{pipedrive.com} Pipedrive scheduler | [= Nothing to connect] | Bookings land in your activities, if your Pipedrive plan has it
```

- **Choose Zapier** if you have more than one kind of meeting. It's also the route Calendly's own directory sends you to when you click on Pipedrive.
- **Choose a Marketplace app** if you'd like to set everything on one screen and don't need to involve other apps.
- **Choose Pipedrive's scheduler** if you only need a simple booking link and your plan includes it. There's no connection to maintain.

## Option 1: Connect them with Zapier

Zapier links apps through small automations called Zaps. Each one has a trigger, such as a new booking, and one or more actions, such as adding a person in Pipedrive.

You need a Calendly account, a Pipedrive account and a Zapier account. To run the Zap for a whole team's bookings, you also need to be an admin or owner in Calendly.

```steps
1. Book a test meeting: Use your own Calendly link and a second email address. Zapier needs a recent booking to test with.
2. Connect the accounts: In Calendly, open Integrations & apps, find Zapier and select Connect Zapier. Log in to Zapier.
3. Start the Zap: Select Create a new Zap, choose Calendly, and pick the trigger Invitee Created. It may be called Invitee Created or Rescheduled.
4. Choose whose meetings count: Sign in to Calendly, then pick the scope. User covers one person. Organization covers everyone.
5. Test the trigger: Zapier pulls in the booking from step 1.
6. Add Pipedrive: Create or update a person, then add a step for the deal or the activity. Map the fields and test again.
```

Next, add a filter between Calendly and Pipedrive, so this Zap only continues when the event is "Site survey". Filters, and Zaps with more than two steps, need a paid Zapier plan. The ventilation company would need one, because its site survey adds a person, a deal and an activity. If a booking only has to add a person, a two-step Zap on the free plan is enough.

You can also connect Zapier to Claude or ChatGPT and describe the Zap in a sentence. Check each step and field it sets up before you switch the Zap on.

**Where Zapier fits best:** It gives you the most control, with ready templates for creating deals, leads and people from new bookings. The trade-offs are the paid plan for anything beyond two steps, and one more account to look after.

### Plan for cancellations

A canceled meeting can leave an open deal behind, which makes your pipeline look fuller than it is. Calendly has separate triggers for a canceled invitee and for a no-show, so you can handle both.

Build a second small Zap: when an invitee cancels, add a note or a "Call to rebook" activity in Pipedrive. Avoid marking the deal as lost automatically, because someone who cancels may still want to talk and only need another day.

## Option 2: Use an app from the Pipedrive Marketplace

Two apps in the Marketplace connect Calendly and Pipedrive. Both come from separate companies, so Calendly and Pipedrive don't make or run them.

### Calendly Sync, by Outfunnel

Calendly Sync creates contacts, leads, deals, activities or notes from a Calendly meeting. When it finds a matching record, it updates that one. It can also show the first source and the pages someone visited, which helps if you want to know where your bookings come from.

```steps
1. Install it: Open Calendly Sync in the Pipedrive Marketplace and click Proceed to Install.
2. Give access: Sign in with Pipedrive and let Outfunnel use your data.
3. Create the connection: Open App connector and connect Pipedrive with Calendly.
4. Set the rules: Choose the Calendly meeting, map its fields and pick what gets created.
```

It's the closer match for this guide's goal, because it turns new bookings into records and deals.

### Calendly Events for Pipedrive, by Ulgebra

Ulgebra's app is built for working from the Pipedrive side. From a contact, you can book a Calendly appointment for them, see past and upcoming ones, and copy a teammate's booking link. You connect it with a personal access token from Calendly, which is a private key that gives the app access to your account.

Choose it if your team often books meetings on a customer's behalf. If you mainly want new bookings to open deals, Calendly Sync or Zapier is a better fit.

Both apps have their own terms and prices. Read them before you connect, since each app will be handling your customer data.

## Option 3: Let Pipedrive take the bookings

Pipedrive has its own meeting scheduler. You set your availability, then share a link or embed the page on your site. When someone books, an activity appears in your Pipedrive calendar.

It's available on Pipedrive's Growth plan and higher, or with the LeadBooster add-on. On Growth you get one active general link, while higher plans have no limit on them.

To set it up, go to **Activities > Meeting scheduler > Manage availability**, add your meeting length and hours, then share the link.

Calendly is the fuller booking tool, with payments, routing forms and no-show tracking. If you use those, keep Calendly and connect it. If the ventilation company only needed one link for site surveys, Pipedrive's scheduler would cover it without a second tool.

## The field map to copy

With Zapier or a Marketplace app, you'll match Calendly fields on one side to Pipedrive fields on the other. Filling in this table beforehand makes that step quicker:

| From Calendly | To Pipedrive | What to check |
|---|---|---|
| Invitee email | Person, email | Match on this field, because people type their names in different ways |
| Invitee name | Person, name | |
| "What's your company called?" | Organization | Calendly only asks if you add the question |
| Event name | Deal title, plus the company | "Site survey: Pasta Rosa" is easier to find than "New deal" |
| Start time | Activity, date and time | Check the time zone in the test |
| Host | Owner | The person in the meeting should own the deal |
| "How did you hear about us?" | A source field | Use a dropdown, so the answers can be counted |

If you add only one question to your Calendly form, ask for the company name. A booking from a personal address such as sam.the.chef@gmail.com doesn't tell you which restaurant it's for.

## Run five test bookings

A single test only shows that the simplest case works. These five cover the situations that tend to cause problems:

```graphic
kind: rows
# Five test bookings, and what should happen in Pipedrive
1. Someone new | [+ New person] | One person, one deal and one activity
2. The same person again | [= No duplicate] | Still one person, with the second meeting added
3. Someone with an open deal | [= Same deal] | The meeting is logged on the deal they already have
4. A booking you move | [= New time] | The activity shows the new day, and the old one is gone
5. A booking you cancel | [- Follow-up] | Your cancellation note or "Call to rebook" activity appears
```

After each one, look at the person, the deal and the activity. Check tests 2 and 4 with extra care. The second booking can create a duplicate person, and the moved meeting can leave the old one in the calendar.

When you've finished, delete the test records so that nobody contacts them later and they don't affect your reports.

## What the connection doesn't cover

A booking gives you a name, a time and a deal. What was said in the meeting still has to be written down, and your next step depends on it.

### What happens to a booking in Omniscient

**[Omniscient](/)** is an agentic CRM for B2B sales teams, and it's an option if you're open to using something other than Pipedrive. You keep your Calendly links. Calendly puts each booking on your Google or Outlook calendar, and Omniscient reads that calendar every few minutes, so there's no Zap to build.

Say a restaurant group books a quote walk-through with you. The meeting is saved on the person, their company and the open deal. If the person is new, they're added, and a work address such as maria@pastarosa.com also creates the company. Personal Gmail addresses are left out unless you turn them on in the sync settings, which restaurant owners often make worthwhile.

![Mail and calendar settings in Omniscient, with Add people with personal addresses ticked, Calendar set to External meetings only and How far back set to 3 months](/assets/blog/product/sync-settings.webp "Personal addresses are turned on here, and only meetings with people outside the company count")

A [booked meeting can also start a workflow](/product/workflows/). For the ventilation company, it could alert the owner in Slack and send the client a short email asking for the kitchen's floor plan.

**Before the meeting,** Otto, the built-in AI agent, writes a one-page brief up to a day ahead. It says why you're meeting, who's coming, what the deal looks like and which questions are still open.

![A prep brief in Omniscient for a 45-minute expansion review, with who is coming, a $36,000 deal in Proposal, two open items and three questions to ask](/assets/blog/product/meeting-prep.webp "A brief for a booked meeting, written from past emails and the deal")

**After the meeting,** Otto [writes the notes and suggests deal changes](/product/meetings/) from the transcript that Google Meet, Zoom or Teams makes. If the client says, "We can close the kitchen on April 6 for the install", it suggests a next step and a close date with that sentence beside them. You press the check mark to save each one. Site surveys done in person have no transcript, so for those you'd upload a phone recording or type a note.

![Call notes in Omniscient with a summary, three things learned and next steps for each side](/assets/blog/product/call-notes.webp "What was said, and who does what next")

Calendar sync and workflows start on [Starter, at $19 a month for the whole team](/pricing/), with 1 inbox and its calendar. Growth is $69 with 3. Briefs, notes and suggestions need the AI add-on, at $20 a month for each person who uses it, so a team of three would pay $129 on Growth.

Moving means changing your CRM, although Omniscient imports companies, people, deals and notes from Pipedrive. If Pipedrive suits you and bookings are the only gap, a Zap is a much smaller change. For a closer look at what Pipedrive does well, read the [Pipedrive review](/blog/pipedrive-review/).

## Conclusion

Zapier suits teams with several meeting types, a Marketplace app keeps the setup on one screen, and Pipedrive's scheduler works well for one simple link.

Whichever you choose, start with one event. Write down what it should create, connect it and run the five tests. Once a few real bookings have come through correctly, add the next event. You can also add the company question to your booking form today, since it helps with every option. Good luck with the setup!

```faq
Q: Does Calendly have a native Pipedrive integration?
A: Calendly lists Pipedrive in its integrations directory, and that entry takes you to Zapier. The other routes are the two Marketplace apps from Outfunnel and Ulgebra.
Q: Can a Calendly booking create a deal in Pipedrive automatically?
A: Yes. Zapier has ready templates for it, and Outfunnel's Calendly Sync can create deals too. Use a filter so that meetings with existing customers don't open new deals.
Q: Will it create duplicate contacts?
A: It can, if you always create a person. Use an action that finds or updates the person by email first, and test it by booking twice with the same address.
Q: Do you need a paid Zapier plan?
A: A simple Zap with one trigger and one action works on the free plan. You need a paid plan for filters and for Zaps that do several things, such as adding a person, a deal and an activity.
Q: Can you use Pipedrive without Calendly for bookings?
A: Yes. Pipedrive's meeting scheduler makes booking links and logs each appointment as an activity. It's on the Growth plan and higher, or with the LeadBooster add-on.
```

```cta
Get a brief before each booking, and the notes and next step after it. Try Omniscient free.
```
