---
title: "How to Connect n8n to Your CRM? (2027)"
slug: n8n-crm
target_keyword: "n8n crm"
meta_description: "Connect n8n to your CRM: which CRMs have a ready-made node, what to do if yours doesn't, a first workflow you can paste in, and how to hear when it breaks."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Which CRMs n8n already supports, how to connect one it doesn't, and a small workflow you can paste in: website form in, one clean contact out."
---

# How to Connect n8n to Your CRM? (2027)

If someone on your team still copies website inquiries into your CRM, leads can wait for days before anyone calls them. n8n can take over that step, so each new inquiry shows up as a contact right away.

n8n is an automation tool. You place steps on a canvas and join them with lines: when *this* happens, do *that*. In this guide, you'll check whether your CRM connects directly, paste in a working first workflow, test it for duplicates, and set up an alert for when something fails.

**To connect n8n to your CRM, look for your CRM's node in n8n first. HubSpot, Salesforce, Pipedrive, Zoho CRM, Copper and others have one: add it, sign in, choose an action. If yours doesn't, use the HTTP Request node with your CRM's API key to send data in, and a Webhook node to get news out.**

## Does n8n support your CRM?

In n8n, each step is called a node. A **normal node** does something, such as "create a contact". A **trigger node** waits for something, such as "a deal has changed", and starts the workflow.

Some CRMs have both kinds, and some have only one. If yours has neither, you can still connect it through its API, as long as it has one.

```graphic
kind: table
# What n8n has for each CRM
| CRM | Do something | Start when something happens
HubSpot | [+ Yes] | [+ Yes]
Salesforce | [+ Yes] | [+ Yes]
Pipedrive | [+ Yes] | [+ Yes]
Copper | [+ Yes] | [+ Yes]
Affinity | [+ Yes] | [+ Yes]
Zoho CRM | [+ Yes] | [~ Use a webhook]
Attio | [~ Use HTTP Request] | [~ Use a webhook]
Close | [~ Use HTTP Request] | [~ Use a webhook]
Omniscient | [~ Use HTTP Request] | [~ Use a webhook]
```

This table is based on n8n's documentation in December 2026. n8n also has nodes for Freshworks, Microsoft Dynamics, monday.com, Keap and HighLevel, among others. You may find community nodes made by other users too. Check who wrote one before you install it, because it will have access to your customer data.

```graphic
kind: rows
# Which connection method should you use?
There's a node and it does what you need | [+ Use the node] | Sign in and pick an action
There's a node, but your action is missing | [+ HTTP Request] | With the sign-in you already made
There's no node, but the CRM has an API | [~ HTTP Request] | Plus a Webhook node to receive updates
There's no node and no API | [- No direct link] | Import a file once a week, or consider a different CRM
```

The second row can save you some setup. If the HubSpot node doesn't offer the action you want, the HTTP Request node can reuse the HubSpot sign-in you've already saved. Under **Authentication**, choose **Predefined Credential Type**, then HubSpot.

## Should you use n8n Cloud or host it yourself?

n8n Cloud is run for you. With the self-hosted version, you install n8n on your own server and look after it.

| | n8n Cloud | Self-hosted Community edition |
|---|---|---|
| Cost | Paid, after a free trial of 14 days | Free, plus your server |
| Features | Depend on your plan. The trial has the Pro features | Almost the complete feature set |
| Updates, hosting and scaling | n8n handles them | You handle them |
| A good fit if | You want to start today, or nobody on the team manages servers | You have technical help and want full control |

For a first project, Cloud is the easier choice, because you can find out whether n8n suits you without managing a server. The trial includes 1,000 workflow runs. If you don't plan to upgrade, download your workflows before it ends, because n8n deletes the trial instance afterward.

Self-hosting saves the subscription, but somebody has to install updates, make backups and watch the server. Choose it if you already have a person for that.

## Build your first workflow: website form to CRM

Say your team of six builds saunas for hotels and gyms. You get about 15 inquiries a week, and a colleague spends four minutes copying each one into the CRM. That's an hour a week. The bigger cost is the delay, since a buyer who writes on Sunday evening may not be in the CRM until Tuesday.

This workflow closes that gap with three nodes.

![Three n8n nodes: a webhook receives the form, a small code step tidies the email, and an HTTP request adds the person to the CRM](/assets/blog/n8n-crm/first-workflow.svg)

The example uses Attio, which doesn't have its own n8n node, so you can see how the API method works. HubSpot is simpler: keep the first two nodes and replace the third with the HubSpot node, using the action **Create/Update a contact**. HubSpot stores first and last names separately, so pass it each one from the form.

Copy the code below, click on an empty n8n canvas and paste. All three nodes appear, already connected:

```
{
  "name": "Quote form to CRM",
  "nodes": [
    {
      "name": "Form arrives",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 2,
      "position": [0, 0],
      "parameters": { "httpMethod": "POST", "path": "quote-form" }
    },
    {
      "name": "Tidy up",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [220, 0],
      "parameters": {
        "jsCode": "const form = $input.first().json.body;\nreturn [{ json: {\n  name: `${form.last_name.trim()}, ${form.first_name.trim()}`,\n  email: form.email.trim().toLowerCase()\n} }];"
      }
    },
    {
      "name": "Add person to CRM",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [440, 0],
      "parameters": {
        "method": "PUT",
        "url": "https://api.attio.com/v2/objects/people/records?matching_attribute=email_addresses",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "={{ JSON.stringify({ data: { values: { name: $json.name, email_addresses: [$json.email] } } }) }}"
      }
    }
  ],
  "connections": {
    "Form arrives": { "main": [[{ "node": "Tidy up", "type": "main", "index": 0 }]] },
    "Tidy up": { "main": [[{ "node": "Add person to CRM", "type": "main", "index": 0 }]] }
  }
}
```

Next, add your own details and test it:

```steps
1. Add your key: Open the third node. Under Bearer Auth, create a new credential and paste your CRM's API key. In Attio it needs permission to read and write records, and to read the object configuration.
2. Listen: Open the first node, select Listen for test event, and copy the Test URL. It stays active for 120 seconds.
3. Send one form: Point your form at the Test URL and fill it in with your own details. The fields should be called first_name, last_name and email. If yours have other names, change them in the second node.
4. Check the CRM: You should appear once, with your first and last name in the right places.
5. Send it again: Use the same email. You should still appear only once, which shows that duplicates are handled.
6. Go live: Select Publish, and give your form the Production URL instead of the test one.
```

Step 6 is a common source of problems, because the workflow has two addresses. The test address only works while you're listening for a test event. If your form worked during setup and then stopped, check that it uses the Production URL.

n8n saves your edits automatically, but they don't go live until you publish again. If you've fixed something and nothing changes, select Publish once more.

### What the second node does

The "Tidy up" node removes extra spaces and puts the email in lowercase, so "Ines@HotelMarlin.com " and "ines@hotelmarlin.com" are treated as the same person. It also writes the name as "Duarte, Ines", which is the format Attio expects. Without the comma, Attio would put the full name in the first name field.

This cleanup is worth keeping in any workflow that creates contacts, since small differences like these can lead to duplicate records.

### Why the request uses PUT instead of POST

`POST` always creates a new record. `PUT`, with `matching_attribute=email_addresses` at the end, looks for a person with that email first. It updates the record if there is one and creates it if there isn't. If the same person fills in your form three times, you still get one contact.

In ready-made nodes, look for an action called "Create/Update" or "upsert", which does the same thing.

## Send updates from your CRM to other tools

You can also start a workflow from a change in the CRM. For example, when a deal is won, n8n can send the size and delivery date to your workshop.

If your CRM has a trigger node, use that. There's one limit to know about with HubSpot: its trigger allows one webhook at a time, so publishing a second workflow with a HubSpot Trigger stops the first. The solution is to build one workflow that receives every event and then splits them by type.

If there's no trigger node, use a **Webhook** node. Copy its Production URL into your CRM's webhook settings and choose the events you want. If your CRM can send a secret with each message, turn on **Header Auth** in the node. This stops anyone else who finds the address from sending false data into your workflow.

## What to automate next

Once your first workflow is stable, these are useful additions. The order goes from easiest to hardest:

```graphic
kind: rows
# Workflows to build after the first one
Tell the workshop when a deal is won | [+ Easy] | Trigger: deal changes. If the stage is Won, post the size and date in Slack
List open quotes with no recent activity | [+ Easy] | Trigger: Monday at 8. Find open deals with no activity for 14 days and send them to the owner
Sort new inquiries with AI | [~ Medium] | An AI step labels each one as hotel, gym or home. A person checks the first 30
Two-way sync with accounting | [- Hard] | Both systems can change the same record, so plan for conflicts and get technical help
```

The first three send information to your own team, which makes them good places to learn. If something goes wrong, a colleague will notice and no customer is affected. Before you automate messages to customers, run the workflow internally for about a month and check what it would have sent.

## Get an alert when a workflow fails

Every automation can stop working at some point. A key expires, somebody renames a field, or the website form changes. n8n can alert you when that happens, but you have to set it up first.

You only need to build this once:

```steps
1. Make a new workflow: Use Error Trigger as the first node.
2. Add a message: Send a Slack message or an email with the workflow's name and the error.
3. Name it: Something clear, such as "Error Handler".
4. Connect it: In each of your other workflows, open Settings, find Error workflow, and choose it.
```

It's also a good idea to keep the form's original email notification switched on. If n8n is ever down, the inquiry still reaches your inbox and you can add it by hand.

## When you don't need n8n

Check your CRM's own features first. If it has a web form or simple automations, using those means one less tool to maintain.

n8n makes the most sense when you're connecting tools that have no direct link, or when you need an extra step in the middle, such as cleaning data or checking it against another system. If you only have a couple of simple jobs and nobody on the team enjoys technical setup, [Zapier](https://zapier.com/) is likely to be easier to live with. Its free plan covers two-step automations, up to 100 tasks a month.

### What Omniscient covers without n8n

[Omniscient](/) is an agentic CRM for B2B sales teams. It stores your people, companies and deals, runs outreach, and has an AI agent called Otto. Several of the workflows in this guide are built into it, so you'd only need n8n for the steps that reach into other systems.

#### The website form, without the three nodes

Take the sauna builder's inquiry form. In Omniscient, you make a form with Work email, Name, Company and "How can we help?", then embed it on your site. Each submission creates the person and the company, and your source and UTM tags are saved with them. If you want the six people to share the work, set the owners to "Take turns", or to "Fewest open opportunities". The new owner gets an email with the person's name and the form they filled in.

![Lead capture settings in Omniscient with owners taking turns, a website demo request form, and a webhook address that other tools send leads to](/assets/blog/product/lead-capture.webp "Forms and incoming webhook addresses are on one page, above the same owner rules")

You can also keep the form you have. Typeform, Tally, Jotform and Webflow connect to lead capture directly. Anything else can post JSON, a simple text format for data, to a webhook address that Omniscient gives you. In n8n, that means the last node is an HTTP Request that sends the tidied name and email to that address.

#### The follow-up and the alert

[Workflows](/product/workflows/) are Omniscient's own automations. The one below starts when a deal moves to Proposal and waits 3 days. If the buyer replied, it notifies the owner in the app. If they didn't, it sends an email in the same thread. Triggers can also be a booked meeting, a changed field or a schedule, and one workflow can have up to 50 steps.

![A workflow in Omniscient that starts when an opportunity moves to Proposal, waits 3 days, then notifies the owner if there was a reply or sends an email if there wasn't](/assets/blog/product/workflow.webp "The quote follow-up as one workflow, with the reply check built in")

#### Where n8n still helps

Use n8n when a won deal has to reach a system Omniscient doesn't connect to, such as the workshop's own planning software. In Omniscient, add a webhook, paste the Production URL of your n8n Webhook node, and pick the events. `opportunity.closed` is the one for a finished deal. n8n then receives it and passes on the size and delivery date.

![The New webhook window in Omniscient, with an address field and events such as contact.created, opportunity.stage_changed, opportunity.closed and meeting.booked](/assets/blog/product/new-webhook.webp "Paste the n8n address here and choose which changes it should hear about")

To write data into Omniscient, call its [REST API](/developers/) from the HTTP Request node with your API key. It accepts 600 requests a minute per key, and each key can have up to 10 webhooks. There's no ready-made n8n node, so HubSpot or Pipedrive will be quicker if you'd like to build without reading API documentation.

Here's what each job needs in Omniscient:

- **Website forms (Starter):** hosted or embedded, with the source saved and an owner assigned
- **Workflows (Starter):** emails, waits, branches, field updates and Slack alerts
- **API and webhooks (Starter):** events for new people, stage changes, closed deals and booked meetings
- **Connected apps (Starter):** about 100, including Slack, Google Sheets and QuickBooks, each usable as a "Send to app" step
- **AI step in a workflow (AI add-on):** takes 10 of the 1,000 monthly credits each time it runs
- **LinkedIn steps (Growth):** connection requests and messages in the same workflow as your emails

Starter is $19 a month for the whole team with 1 connected inbox, Growth is $69 with 3, and the AI add-on is $20 for each person who uses it. Connected apps send and look things up when asked, so a two-way sync with your accounting system is still a job for n8n or a developer.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=n8n-crm&start=crm
```

## Conclusion

Start with the form workflow above. Paste in the three nodes, add your key and submit the form twice with the same email. If you see a single contact in your CRM, it's ready to publish. Then set up the error alert before you build anything else.

From there, add one workflow at a time and give each a week or two to prove itself. We hope your next inquiry gets a call back the same day.

```faq
Q: Does n8n have a CRM?
A: No. n8n moves information between tools. You need a CRM as well, and n8n connects it to your forms, chat, email and accounting.
Q: Which CRMs work with n8n?
A: HubSpot, Salesforce, Pipedrive, Zoho CRM, Copper, Affinity, Freshworks and several more have their own nodes. Any CRM with an API works through the HTTP Request node.
Q: Is n8n free?
A: The self-hosted Community edition is free, and you look after the server. n8n Cloud is paid, with a free trial.
Q: Can you connect n8n to HubSpot?
A: Yes. Use a HubSpot service key or OAuth for the normal node. The HubSpot Trigger needs a developer API key instead.
Q: Do you need to know how to code?
A: Not if your CRM has a node. For the HTTP Request node, it helps if you or a colleague can read API documentation.
```

```cta
Would you rather have the form, the owner and the follow-up already built? Try Omniscient free.
```
