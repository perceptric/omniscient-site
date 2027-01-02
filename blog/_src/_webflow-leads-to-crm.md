---
title: "How to Send Webflow Form Leads to Your CRM? 4 Ways (2027)"
slug: webflow-leads-to-crm
target_keyword: "webflow crm"
meta_description: "Four ways to send Webflow form leads to your CRM: an app, Zapier, your CRM's own form or a webhook. Steps for HubSpot, Pipedrive, Salesforce, Attio and others."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Four ways to get Webflow form entries into a CRM, the steps for each, and a ten-minute test before you trust it."
---

# How to Send Webflow Form Leads to Your CRM? 4 Ways (2027)

Webflow saves your form entries and can email them to you, but it doesn't track who replied or what happens next. If nobody watches the inbox those emails go to, a good lead can wait for days.

Connecting your form to a CRM solves this, and it takes between ten minutes and an afternoon. This guide covers four ways to do it, with the steps for popular CRMs. You'll also find advice on preparing the form, handling each new lead and testing the connection.

**If you use HubSpot, install its app from the Webflow Marketplace and map your form to it. For most other CRMs, use Zapier: choose "New Form Submission" in Webflow as the trigger and "create contact" in your CRM as the action. You can also paste your CRM's own form into Webflow, or have a developer connect both with a webhook.**

## Which way is right for you?

| Way | Good for | You keep the Webflow form's design? | Effort |
|---|---|---|---|
| 1. An app from the Webflow Marketplace | HubSpot, Salesforce | Yes | Ten minutes to half an hour |
| 2. Zapier or a similar tool | Pipedrive, Attio, most others | Yes | Half an hour |
| 3. Your CRM's own form, pasted in | Teams that want no tool in between | No, it's the CRM's form | Half an hour, plus time to match the style |
| 4. A webhook and some code | Special rules, lots of leads | Yes | An afternoon, and a developer |

Say you build padel courts. A club owner fills in your form with a name, an email, a phone number, the number of courts and a city. You want that entry to become a person, a company and a deal, with one colleague responsible for it, so the club hears from you quickly.

## Prepare your form first

A few minutes here will prevent most problems later, whichever way you choose.

- **Give every field a clear name in Webflow.** Use names such as "Email", "Phone" and "Courts". If they're called "Field 3" and "Field 4", it's hard to match them correctly in the next tool.
- **Ask only for what you'll use.** Five fields are plenty for a quote request.
- **Publish the site and send one test entry.** Zapier only shows Webflow forms that are [published and have at least one entry](https://webflow.com/integrations/zapier), so this step also makes your form appear in its list.

## 1. Use an app from the Webflow Marketplace

### HubSpot

HubSpot has the simplest setup of the CRMs in this guide. Its app is [listed in Webflow's marketplace](https://webflow.com/integrations/hubspot) and can send entries from a form you've already designed.

```steps
1. Install the app: Find HubSpot in the Webflow Apps Marketplace and install it on your site.
2. Connect the account: Sign in to HubSpot and allow the connection.
3. Open the app in Webflow: You'll find forms, chat and tracking settings there.
4. Map your form: Match each Webflow field to a HubSpot contact property.
5. Publish and test: Send yourself an entry and look for the new contact.
```

HubSpot can also collect entries from other forms through its tracking code. In HubSpot, go to the settings icon, then **Marketing > Forms > Non-HubSpot Forms**, and turn on **Collect data from website forms**. HubSpot's help page [lists some limits](https://knowledge.hubspot.com/forms/use-non-hubspot-forms):

- The form needs a real email field.
- Hidden fields aren't collected.
- If a visitor submits the form with a required field missing and then tries again, you may get two entries.
- Two people who use the same browser can end up as one contact.

Because of these limits, choose the app and its field mapping when you can. The tracking code works best as a backup.

### Salesforce

For plain form entries, Webflow's page describes [Form Connector](https://webflow.com/integrations/salesforce), an app made by another company. You install it, connect Salesforce, choose the form, match the fields, publish and send a test.

The entries stay in Webflow too, and the app can notify someone when one fails. Since a third party makes it, read its listing and check its terms before you install it.

## 2. Use Zapier

Zapier is the usual route for Pipedrive, Attio and most other CRMs. It waits for a new entry in Webflow and then creates a record in your CRM. If you already use Make, n8n or viaSocket, Webflow lists [the same kind of connection](https://webflow.com/integrations/pipedrive) for those.

```steps
1. Connect Webflow: In Zapier, add a connection, search for Webflow and approve access when it opens.
2. Choose the trigger: Start a new Zap and pick "New Form Submission" from Webflow.
3. Pick the form: Select the site and the form, then run the test. Your test entry should show up.
4. Add your CRM: Choose the action, such as "create person" or "create or update record".
5. Match the fields: Email to email, city to city, courts to the field you made for it.
6. Test, then publish: Check that the new record looks right in the CRM, and switch the Zap on.
```

Two choices affect how well this works.

**Pick "create or update" if your CRM offers it.** Say a club owner asks for a quote in March and again in June. A "create" action gives you two contacts for the same person. "Create or update", matched by email, adds the second request to the record you already have.

**Create the records in the right order.** In Pipedrive, a lead has to belong to a person or an organization, so the Zap needs to create the person first and the lead second. That makes three steps. Webflow's guide says two-step Zaps are in Zapier's free plan and longer ones need a paid plan, so check the cost before you build it.

If the Zap stops working later, first check whether someone renamed the form or the page. You can fix that by choosing the form again in the trigger.

## 3. Paste your CRM's own form into Webflow

Many CRMs have a form builder. You create the form there, copy a short piece of code and paste it into a Code Embed element in Webflow. Entries go straight to the CRM, so there's no extra tool to maintain.

Here's how it works in Pipedrive. [Pipedrive's help page](https://support.pipedrive.com/en/article/web-forms) covers each part in more detail:

```steps
1. Make the form: Go to Leads > Web Forms > New Web Form, pick a template and click Create form.
2. Add your blocks: Use one for each question. The submit button comes last.
3. Set the submit options: Decide how the entry is saved and what the thank-you message says.
4. Copy the code: Under Share and embed, choose the option to embed it and click Copy to clipboard.
5. Paste it in Webflow: Add a Code Embed element where the form should be, paste, and publish.
```

Web Forms belong to Pipedrive's LeadBooster add-on, so check whether your plan includes it. Other CRMs offer something similar: HubSpot has its own forms, Salesforce has Web-to-Lead, and Attio works with form tools such as Fillout.

There are two drawbacks. You can change colors and fonts, but the form may not match your site's design exactly. Entries also won't be stored in Webflow, because they never pass through it, so your CRM holds the only copy.

## 4. Use a webhook

A webhook is a message that Webflow sends to an address you choose when someone submits a form. A developer writes a small program to receive it, and that program can follow your own rules. It could look for an existing customer, choose a salesperson by city or filter out spam entries.

These three details from [Webflow's page](https://webflow.com/integrations/pipedrive) will help your developer get started:

- The event is called `form_submission`, and you register it for a site through Webflow's API.
- Each message is signed, so check the signature before you accept it.
- Search the CRM for the email address before you create a contact.

A webhook makes sense if you receive a lot of leads or need rules that a ready-made app can't handle. With around four quote requests a week, Zapier or an app will cost you less time to set up and maintain.

## Decide what happens after the lead arrives

Getting the entry into your CRM is only useful if someone responds to it. This is the path a quote request should follow:

```graphic
kind: flow
# From a quote request to a reply
> The whole path should take minutes
from: Webflow form | Ana Duarte, 4 courts, Porto, Wants to open in May
person | A person and a deal | Source: website
team | One owner, by name | The next in line. Sends the first email
```

Answer these four questions before you switch the connection on:

1. **Who owns each lead?** Assign one person by name, so nobody assumes a colleague has replied.
2. **What does the buyer receive, and when?** A short email from a real person on the same day is a good standard.
3. **How will you record the source?** Fill in a field with "website", so you can see later which channels bring in customers.
4. **What happens if nobody responds?** Set a reminder for the owner after one working day.

Some CRMs can handle most of this for you, and the next part shows one example.

### How to do this in Omniscient

[Omniscient](/) is an agentic CRM for B2B sales teams. It stores people, companies and deals, sends follow-ups, and has an AI agent called Otto. Webflow is one of the form tools that connects to its lead capture directly, so you keep your own form and its design. Here's the padel court request from start to finish:

```steps
1. Add your fields: In Settings, Data model, add Courts and City to People, with the same names as in your form.
2. Connect Webflow: Open Settings, then Capture. Press the plus sign beside Connected forms, choose Webflow, tick the quote form and press Add.
3. Choose who gets the lead: Set Owners to Take turns or Fewest open opportunities, and pick the people who answer quotes. Tick Account owner first if a club you already know should go to its usual contact.
4. Write the first email: Make a workflow that starts when a deal is created. Add a Send email step with the person's first name filled in, then a wait of 1 day.
5. Turn it on: Send a test entry from your phone and check that the person, the company and the deal are there.
```

![Omniscient's capture settings, with owners set to Take turns, a website demo request form, and a list of webhook addresses that receive leads](/assets/blog/product/lead-capture.webp "Website requests are shared out between the people you pick here")

When Ana Duarte asks for 4 courts in Porto, she becomes a person, her club becomes a company, and a deal opens in the first stage of your pipeline. The next colleague in line owns it and gets an email with her name and the form she used. The source and any UTM tags stay on her record, so you can later see whether your clubs come from search, ads or an AI assistant. The [workflow](/product/workflows/) sends the first email from your connected inbox, and it stops when she answers. If she hasn't after a day, it can notify the owner in the app and in Slack.

![Omniscient's pipeline board, where every card shows the company, amount, date and owner, and each stage shows its total](/assets/blog/product/pipeline-board.webp "Each quote request becomes a card with an owner and an amount")

If you'd rather not use a Webflow form at all, you can build one in Omniscient and paste its embed code into a Code Embed element, as in option 3.

![The New form window in Omniscient with tick boxes for each field, a Required setting, a button label and a thank-you message](/assets/blog/product/new-form.webp "Omniscient's own form, for pages where you don't need Webflow's design")

Forms, workflows and owner rules come with [Starter, at $19 a month](/pricing/) for the whole team, with emails sent from 1 inbox. Growth is $69 with 3 inboxes. Otto is $20 a month for each person who uses it, and none of the steps above need it. Omniscient's setup happens in Omniscient, so if you want an app that you install from Webflow's own marketplace, HubSpot is the easier choice.

## Test the connection before you rely on it

Set aside ten minutes and go through this list:

- Fill in the form on your phone, since some of your visitors will use one.
- Use a private email address, so you see what a new contact would see.
- Enter a name with an accent, such as "Zoë", and check that it arrives correctly.
- Send the form twice, and see if you get one contact or two.
- Leave an optional field empty.
- Check how long it takes for the record to show up in your CRM.

Repeat the test once a month. A renamed field or a changed password can break the connection without any warning, and a drop in leads is easy to mistake for a slow week.

## Conclusion

If you use HubSpot, install its app. For most other CRMs, set up one Zap and send a test entry through it. You can move to a webhook later, once you know which rules a simpler setup can't handle.

Before you finish, look through the entries that are already stored in Webflow. Someone there may still be waiting for a reply, and a friendly message today could be all it takes.

```faq
Q: Does Webflow have a CRM?
A: No. Webflow stores form entries and can email them to you, but it doesn't manage contacts, deals or follow-ups. You connect it to a CRM for that.
Q: Which CRM works best with Webflow?
A: For a direct connection without extra tools, HubSpot, because its app maps Webflow forms to contacts. Pipedrive, Attio, Salesforce and most others work well through Zapier or another connecting tool.
Q: Can you send Webflow forms to a CRM for free?
A: Sometimes. HubSpot's basic form mapping is part of its lower plans, and Zapier's free plan covers simple two-step Zaps. Longer Zaps and some CRM forms cost extra.
Q: Why doesn't a Webflow form show up in Zapier?
A: Publish the site and send at least one test entry. Zapier lists only forms that already have an entry.
Q: How do you stop duplicate contacts?
A: Use "create or update" and match by email address. If you use a webhook, search for the email first and only create a contact when nothing comes up.
```

```cta
Give every website lead an owner within minutes. Start free in Omniscient with the CRM and 25 contacts.
```
