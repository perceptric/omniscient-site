---
title: "How to Send Webflow Form Leads to Your CRM? 4 Ways (2027)"
slug: webflow-leads-to-crm
target_keyword: "webflow crm"
meta_description: "Four ways to send Webflow form leads to your CRM: an app, Zapier, your CRM's own form or a webhook. Steps for HubSpot, Pipedrive, Salesforce, Attio and others."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Four ways to get Webflow form entries into a CRM, the steps for each, and a ten-minute test before you trust it."
---

# How to Send Webflow Form Leads to Your CRM? 4 Ways (2027)

The new website is live. It's beautiful, there's a photo that moves when you scroll, and the form at the bottom says "Get a quote".

Nine days later somebody finds out that the form has been working perfectly. Every entry was saved in Webflow and emailed to the freelancer who built the site.

Webflow collects your leads. It doesn't do anything with them, because that's a CRM's job. So the last step of any Webflow project is connecting the two, and it takes between ten minutes and an afternoon.

**If you use HubSpot, install its app from the Webflow Marketplace and map your form to it. For most other CRMs, use Zapier: choose "New Form Submission" in Webflow as the trigger and "create contact" in your CRM as the action. You can also paste your CRM's own form into Webflow, or have a developer connect both with a webhook.**

## Which Way Is Yours?

| Way | Good for | You keep the Webflow form's design? | Effort |
|---|---|---|---|
| 1. An app from the Webflow Marketplace | HubSpot, Salesforce | Yes | Ten minutes to half an hour |
| 2. Zapier or a similar tool | Pipedrive, Attio, most others | Yes | Half an hour |
| 3. Your CRM's own form, pasted in | People who want no tool in between | No, it's the CRM's form | Half an hour, plus arguing about the font |
| 4. A webhook and some code | Special rules, lots of leads | Yes | An afternoon, and a developer |

Say you build padel courts. A club owner fills in the form with a name, an email, a phone number, the number of courts and a city. You want that to become a person, a company and a deal, with somebody's name on it, before the club owner fills in the next builder's form.

## Before You Start: Tidy the Form

Do this first, whichever way you pick. It saves the most trouble later.

- **Give every field a clear name in Webflow.** "Email", "Phone", "Courts". If they're called "Field 3" and "Field 4", you'll be guessing in every tool that follows.
- **Ask only what you'll use.** Five fields is plenty for a quote request.
- **Publish the site and send one test entry.** Zapier only shows Webflow forms that are [published and have at least one entry](https://webflow.com/integrations/zapier). If your form is missing from the list, start here.

## 1. Use an App From the Webflow Marketplace

### HubSpot

This is the easy one. HubSpot's app is [listed in Webflow's marketplace](https://webflow.com/integrations/hubspot) and can send entries from a form you've already designed.

```steps
1. Install the app: Find HubSpot in the Webflow Apps Marketplace and install it on your site.
2. Connect the account: Sign in to HubSpot and allow the connection.
3. Open the app in Webflow: You'll find forms, chat and tracking settings there.
4. Map your form: Match each Webflow field to a HubSpot contact property.
5. Publish and test: Send yourself an entry and look for the new contact.
```

HubSpot can also pick up forms it doesn't know through its tracking code. In HubSpot, go to the settings icon, then **Marketing > Forms > Non-HubSpot Forms**, and turn on **Collect data from website forms**. It works, with [some catches from HubSpot's own list](https://knowledge.hubspot.com/forms/use-non-hubspot-forms):

- The form needs a real email field.
- Hidden fields aren't collected.
- If a visitor presses the button with a field missing and tries again, you'll get two entries.
- Two people on the same browser can end up as one contact.

So I'd use the app and its mapping when I can, and the tracking code only as a safety net.

### Salesforce

For plain form entries, Webflow's page describes [Form Connector](https://webflow.com/integrations/salesforce), an app made by another company. You install it, connect Salesforce, choose the form, match the fields, publish and send a test. The entries stay in Webflow too, and it can tell somebody when one fails. Since a third party makes it, read its listing first.

## 2. Use Zapier

For Pipedrive, Attio and most other CRMs, this is the normal route. Zapier waits for a new entry in Webflow and creates something in your CRM. Webflow lists [the same kind of connection](https://webflow.com/integrations/pipedrive) for Make, n8n and viaSocket, if you already use one of those.

```steps
1. Connect Webflow: In Zapier, add a connection, search for Webflow and approve access when it opens.
2. Choose the trigger: Start a new Zap and pick "New Form Submission" from Webflow.
3. Pick the form: Select the site and the form, then run the test. Your test entry should show up.
4. Add your CRM: Choose the action, such as "create person" or "create or update record".
5. Match the fields: Email to email, city to city, courts to the field you made for it.
6. Test, then publish: Check that the new record looks right in the CRM, and switch the Zap on.
```

Two things to get right here.

**Choose "create or update", not "create", if your CRM has it.** The club owner who asked in March asks again in June. With "create", you now have two of him. With "create or update", matched by email, you have one with a longer story.

**Create things in the right order.** In Pipedrive, a lead has to belong to a person or an organization, so the Zap makes the person first and the lead second. That's three steps. Webflow's guide says two-step Zaps are in Zapier's free plan and longer ones need a paid one, so check that before you build.

If the Zap stops one day, look for a renamed form or page. It's the usual reason, and you fix it by choosing the form again in the trigger.

## 3. Paste Your CRM's Own Form Into Webflow

Many CRMs can make a form. You build it there, copy a bit of code, and paste it into a Code Embed element in Webflow. The entry goes straight to the CRM with nothing in between to break.

In Pipedrive it goes like this, and [Pipedrive's help page](https://support.pipedrive.com/en/article/web-forms) covers each part:

```steps
1. Make the form: Go to Leads > Web Forms > New Web Form, pick a template and click Create form.
2. Add your blocks: One for each question. The submit button comes last.
3. Set the submit options: Decide how the entry is saved and what the thank-you message says.
4. Copy the code: Under Share and embed, choose the option to embed it and click Copy to clipboard.
5. Paste it in Webflow: Add a Code Embed element where the form should be, paste, and publish.
```

Web Forms belong to Pipedrive's LeadBooster add-on, so look at your plan first. HubSpot, Attio (through form tools such as Fillout) and Salesforce (with Web-to-Lead) have versions of the same idea.

The drawback is looks. You can choose colors and fonts, but it's still a guest in your design. Also, entries won't be stored in Webflow, since they never go through it.

## 4. Use a Webhook

A webhook is a message that Webflow sends to an address the moment someone submits the form. A developer writes a small program at that address, and it does whatever you like: check for an existing club, choose the salesperson by city, refuse the entries from "asdf@asdf".

Hand your developer these three facts from [Webflow's page](https://webflow.com/integrations/pipedrive), and they'll be happy:

- The event is called `form_submission`, and you register it for a site through Webflow's API.
- Each message is signed, so check the signature before you trust it.
- Search the CRM for the email before creating anything.

It's worth the afternoon if you get a lot of leads or have odd rules. With four quote requests a week, it's a hobby.

## What Should the CRM Do With It?

Getting a name into the CRM is half the job. The other half is somebody calling the club.

```graphic
kind: flow
# From "Get a quote" to a phone call
> The whole thing should take minutes
from: Webflow form | Ana Duarte, 4 courts, Porto, Wants to open in May
person | A person and a deal | Source: website
team | One owner, by name | The next in line. Sends the first email
```

Decide these four things before you switch it on:

1. **Who owns it?** One name. "The team" isn't one.
2. **What does the client get, and when?** A short email from a real person, the same day.
3. **What's the source called?** Write "website" into a field. In half a year you'll want to know where your customers come from.
4. **What if nobody reacts?** Somebody gets a nudge after one working day.

In [Omniscient](/), the CRM we make, one [workflow](/product/workflows/) takes care of the owner, the first email and the alert. It can start from a form or a webhook, gives the lead to the next person in line, posts in Slack and sends the first email from that person's own mailbox. We don't have an app in Webflow's marketplace, so you'd connect it with a webhook, and that takes somebody who isn't scared of one. If you want a one-click app inside Webflow, HubSpot has that and we don't.

![A workflow in Omniscient with a trigger, waits and emails](/assets/blog/product/workflow.webp "One workflow from the first trigger to the follow-up")

![A deal board in Omniscient](/assets/blog/product/pipeline-board.webp "Where a quote request should end up: in a column, with an owner")

## Test It Like a Stranger

Before you tell anyone it's done, spend ten minutes on this:

- Fill in the form on your phone, not on your laptop.
- Use a private email address, so you see what a new person would see.
- Enter a name with an accent, such as "Zoë". You'll find out if it survives the trip.
- Send it twice. Do you get one contact or two?
- Leave an optional field empty.
- Check the time between pressing the button and the record showing up.

Then put a reminder in your calendar to do it again on the first of each month. Forms break quietly. Someone renames a field, a password changes, and the only symptom is a nice calm week.

## Conclusion

With HubSpot, install the app. With nearly anything else, build one Zap today and send yourself a test entry. Leave the webhook until you know which rule you're missing.

And go and look at the entries that are already sitting in Webflow. Somebody in there may still want a padel court.

```faq
Q: Does Webflow have a CRM?
A: No. Webflow stores form entries and can email them to you, but it doesn't manage contacts, deals or follow-ups. You connect it to a CRM for that.
Q: Which CRM works best with Webflow?
A: For a direct connection without extra tools, HubSpot, because its app maps Webflow forms to contacts. Pipedrive, Attio, Salesforce and most others work well through Zapier or another connecting tool.
Q: Can I send Webflow forms to my CRM for free?
A: Sometimes. HubSpot's basic form mapping is part of its lower plans, and Zapier's free plan covers simple two-step Zaps. Longer Zaps and some CRM forms cost extra.
Q: Why doesn't my Webflow form show up in Zapier?
A: Publish the site and send at least one test entry. Zapier lists only forms that already have an entry.
Q: How do I stop duplicate contacts?
A: Use "create or update" and match by email address. If you use a webhook, search for the email first and only create a contact when nothing comes up.
```

```cta
Give every website lead an owner within minutes. Try Omniscient free.
```
