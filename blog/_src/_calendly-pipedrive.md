---
title: "How to Connect Calendly to Pipedrive (2027)"
slug: calendly-pipedrive
target_keyword: "calendly pipedrive"
meta_description: "Three ways to get Calendly bookings into Pipedrive, with setup steps for each, a field map to copy, and the test bookings to run before you trust the link."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Zapier, a Marketplace app or no Calendly at all: how to get every booking onto the right deal in Pipedrive."
---

# How to Connect Calendly to Pipedrive (2027)

A stranger books a call with you for Thursday at 2. Lovely. Calendly emails you, your calendar has it, and Pipedrive has no idea.

So two minutes before the call you add the person by hand, spell their company wrong, and promise yourself you'll fill in the rest afterwards. You won't. I've never met anyone who does.

Connecting the two fixes that in under an hour. The clicks are easy. What takes a little thought is deciding what a booking should turn into, because "create a deal for everything" is how you end up with a pipeline full of your own existing customers.

**There are three ways to connect Calendly to Pipedrive. Build a Zap in Zapier if you want to control what gets created. Install an app from the Pipedrive Marketplace, such as Outfunnel's Calendly Sync, if you'd rather map fields on one screen. Or skip Calendly and use Pipedrive's own meeting scheduler, which puts bookings on your activity calendar by itself.**

## Decide What a Booking Should Create

Do this first, on paper. Say you fit ventilation in restaurant kitchens. You have three Calendly events: a site survey, a quote walk-through and a yearly service check. All three are "a meeting", and all three mean something different in Pipedrive.

| Calendly event | Who books it | What it should do in Pipedrive |
|---|---|---|
| Site survey | Someone new | Add the person, open a deal, log the meeting |
| Quote walk-through | Someone with an open deal | Log the meeting on that deal. No new deal |
| Yearly service check | A customer | Log the meeting on the person. No deal at all |

If you connect all three with the same rule, every service check opens a "new deal" worth nothing. Your win rate then drops for no reason, and somebody asks about it in a meeting.

One event, one rule. Two or three rules is normal.

## Which Way Should You Pick?

```graphic
kind: rows
# Three ways to get Calendly bookings into Pipedrive
{zapier.com} Zapier | [+ Most control] | Different rules for different events, and the other apps you use can join in
Marketplace app | [= One screen] | You choose the event, map the fields and pick the action
{pipedrive.com} Pipedrive scheduler | [= Nothing to connect] | Bookings land in your activities, if your Pipedrive plan has it
```

I'd start with Zapier when you have more than one kind of meeting. It's also where Calendly's own directory sends you when you click on Pipedrive. I'd take the Marketplace app when one person on the team will look after this and has never enjoyed Zapier. And if you only bought Calendly for a single booking link, look at the third option before you connect anything.

## Option 1: Connect Them With Zapier

You need a Calendly account, a Pipedrive account and a Zapier account. If you want the Zap to run for a whole team's bookings, you also need to be an admin or owner in Calendly.

```steps
1. Book a fake meeting: Use your own Calendly link and a second email address. Zapier needs a recent booking to test with.
2. Connect the accounts: In Calendly, open Integrations & apps, find Zapier and select Connect Zapier. Log in to Zapier.
3. Start the Zap: Select Create a new Zap, choose Calendly, and pick the trigger Invitee Created. It may be called Invitee Created or Rescheduled.
4. Choose whose meetings count: Sign in to Calendly, then pick the scope. User covers one person. Organization covers everyone.
5. Test the trigger: Zapier pulls in the booking from step 1.
6. Add Pipedrive: Create or update a person, then add a step for the deal or the activity. Map the fields and test again.
```

Then add a filter between Calendly and Pipedrive, so this Zap only continues when the event is "Site survey". Filters, and Zaps with more than two steps, need a paid Zapier plan. For the kitchen company that's worth it. If a booking only ever has to add a person, a two-step Zap does the job.

Not in the mood to click through an editor? Zapier can also be connected to Claude or ChatGPT, and then you describe the Zap in a sentence. Read what it built before you switch it on.

### Don't forget cancellations

This is the part people skip. Somebody books, a deal appears, they cancel on Wednesday, and the deal stays there looking healthy.

Calendly has separate triggers for a canceled invitee and for a no-show. Build one small second Zap: when an invitee cancels, add a note or a "Call to rebook" activity in Pipedrive. I wouldn't mark the deal as lost automatically. Half the people who cancel just have a sick kid.

## Option 2: Use an App From the Pipedrive Marketplace

Two apps in the Marketplace do this, and neither one is made by Calendly or Pipedrive.

**Calendly Sync, by Outfunnel.** It creates contacts, leads, deals, activities or notes from a Calendly meeting, and updates the existing record when it finds a match. It can also show the first source and the pages someone visited, if you care where bookings come from.

```steps
1. Install it: Open Calendly Sync in the Pipedrive Marketplace and click Proceed to Install.
2. Give access: Sign in with Pipedrive and let Outfunnel use your data.
3. Create the connection: Open App connector and connect Pipedrive with Calendly.
4. Set the rules: Choose the Calendly meeting, map its fields and pick what gets created.
```

**Calendly Events for Pipedrive, by Ulgebra.** This one also works the other way round. From a contact in Pipedrive you can book a Calendly appointment for them, see past and upcoming ones, and copy a teammate's booking link. You connect it with a personal access token from Calendly, so the person who sets it up should have the right role there.

Both are separate companies with their own terms and prices. Read those before you hand over your customer data, which is a boring sentence and still true.

## Option 3: Let Pipedrive Take the Bookings

Pipedrive has a meeting scheduler of its own. You set your availability, copy a link or embed the page on your site, and when someone books, an activity shows up in your Pipedrive calendar. Nothing to connect, and nothing to break in March.

It's on Pipedrive's Growth plan and higher, or with the LeadBooster add-on. On Growth you get one active general link, while higher plans have as many as you like.

To set it up, go to **Activities > Meeting scheduler > Manage availability**, add your meeting length and hours, then share the link.

Calendly is still the richer booking tool. It has payments, routing forms and no-show tracking. But the kitchen company with one site survey link could happily live without it.

## The Field Map to Copy

Whichever way you go, you'll end up on a screen with Calendly fields on one side and Pipedrive fields on the other. Fill this in beforehand:

| From Calendly | To Pipedrive | Watch out for |
|---|---|---|
| Invitee email | Person, email | The field to match on. Names are typed ten different ways |
| Invitee name | Person, name | |
| "What's your company called?" | Organization | Calendly won't ask unless you add the question |
| Event name | Deal title, plus the company | "Site survey: Pasta Rosa" beats "New deal" |
| Start time | Activity, date and time | Check the time zone in the test |
| Host | Owner | The person in the meeting should own the deal |
| "How did you hear about us?" | A source field | Keep it a dropdown, or you'll get essays |

If you add only one question to your Calendly form, make it the company name. A booking from sam.the.chef@gmail.com tells you nothing without it.

## Run Five Test Bookings

One test proves it works on a good day. These five prove a bit more:

1. A brand new person.
2. The same person again. You want one person in Pipedrive, not two.
3. Someone who already has an open deal.
4. A booking that you move to another day.
5. A booking that you cancel.

After each one, look at the person, the deal and the activity. Number 2 and number 4 are where things usually go wrong: the second booking makes a copy, or the moved meeting leaves the old one sitting in the calendar.

Then delete the test records. Everybody forgets, and in June someone calls "Test Testerson" about his ventilation.

## Where a Connection Stops Helping

A booking gets you a name, a time and a deal. It doesn't tell you what was said once the call starts, and that's the part your next step depends on. Someone still has to write it down.

That's the job we built [Omniscient](/) for, so weigh this accordingly. It's our CRM. It reads your Gmail or Outlook and your calendar, takes notes from Zoom, Google Meet and Teams calls, and [suggests the next step and stage](/product/meetings/) with the customer's words beside it. You accept or skip each change. A [booked meeting can also start a workflow](/product/workflows/), such as an alert in Slack or a first email.

![A meeting brief in Omniscient, with who is coming and what was said before](/assets/blog/product/meeting-prep.webp "The brief that's waiting before the call")

It has no booking page, so you'd keep Calendly for that. And if Pipedrive suits you and bookings are the only gap, a Zap is a much smaller change than a new CRM. For the wider picture, our [Pipedrive review](/blog/pipedrive-review/) goes through what it does well.

## Conclusion

Write down what each type of meeting should create, connect one of them, and run the five tests. Do the second event next week, once you've seen a few real bookings land properly.

If you do nothing else today, add the company question to your booking form. It takes a minute and it helps no matter how you connect the rest.

```faq
Q: Does Calendly have a native Pipedrive integration?
A: Calendly lists Pipedrive in its integrations directory, and that entry takes you to Zapier. The other routes are the two Marketplace apps from Outfunnel and Ulgebra.
Q: Can a Calendly booking create a deal in Pipedrive automatically?
A: Yes. Zapier has ready templates for it, and Outfunnel's Calendly Sync can create deals too. Use a filter so that meetings with existing customers don't open new deals.
Q: Will it create duplicate contacts?
A: It can, if you always create a person. Use an action that finds or updates the person by email first, and test it by booking twice with the same address.
Q: Do I need a paid Zapier plan?
A: Not for a simple Zap with one trigger and one action. You need a paid plan for filters and for Zaps that do several things, such as adding a person, a deal and an activity.
Q: Can I use Pipedrive without Calendly for bookings?
A: Yes. Pipedrive's meeting scheduler makes booking links and logs each appointment as an activity. It's on the Growth plan and higher, or with the LeadBooster add-on.
```

```cta
Want the notes and next step written after the meeting, too? Try Omniscient free.
```
