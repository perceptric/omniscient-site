---
title: "How to Connect n8n to Your CRM? (2027)"
slug: n8n-crm
target_keyword: "n8n crm"
meta_description: "Connect n8n to your CRM: which CRMs have a ready-made node, what to do if yours doesn't, a first workflow you can paste in, and how to hear when it breaks."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Which CRMs n8n already knows, how to connect one it doesn't, and a small workflow you can paste in today: website form in, one tidy contact out."
---

# How to Connect n8n to Your CRM? (2027)

On Sunday evening, a hotel manager in Porto fills in your website form. She'd like two saunas on the roof by spring. The form sends an email to info@, where it sits between a parking fine and an offer for printer ink.

On Tuesday somebody finds it. By then she's been to see a man in Braga, who also sells saunas, and who called her on Monday morning.

n8n is a tool for fixing that kind of thing. It's a canvas where you join boxes with lines: when *this* happens, do *that*. A form arrives, a contact appears in your CRM, your phone buzzes. This guide gets you to your first one.

**To connect n8n to your CRM, look for your CRM's node in n8n first. HubSpot, Salesforce, Pipedrive, Zoho CRM, Copper and others have one: add it, sign in, choose an action. If yours doesn't, use the HTTP Request node with your CRM's API key to send data in, and a Webhook node to get news out.**

## Is Your CRM on the List?

In n8n, each box is called a node. A **normal node** does something, such as "create a contact". A **trigger node** waits for something, such as "a deal has changed", and starts the workflow.

Some CRMs have both. Some have one. Some have none, and that's less of a problem than it sounds.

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

That's from n8n's own documentation in December 2026. There are more, including Freshworks, Microsoft Dynamics, monday.com, Keap and HighLevel. You may also find nodes made by other users. They can be good, but you're handing a stranger's code the key to your customer list, so look at who wrote it.

```graphic
kind: rows
# Does n8n have a node for your CRM?
Yes, and it does what I need | [+ Use the node] | Sign in and pick an action
Yes, but my action is missing | [+ HTTP Request] | With the sign-in you already made
No, but my CRM has an API | [~ HTTP Request] | Plus a Webhook node to hear back
No, and there's no API | [- Stuck] | A file once a week, or a different CRM
```

The second row is a nice trick. If the HubSpot node can't do the one thing you want, the HTTP Request node can borrow the HubSpot sign-in you already made. Under **Authentication**, choose **Predefined Credential Type**, then HubSpot.

## Cloud or Your Own Computer?

You can use n8n Cloud, where they run it for you, or put it on your own server.

The self-hosted Community edition is free, and it has nearly everything. So people say "n8n is free", and it is, in the way a puppy is free. Somebody has to update it, back it up and notice when the server is full.

My advice: start with Cloud. There's a free trial, and you'll know by the end of it if you like n8n. Download your workflows before it ends, because the trial deletes itself. Move to your own server later if you have someone who enjoys that. There's always one.

## Build the First One: Website Form to CRM

Say you're six people who build saunas for hotels and gyms. You get about 15 inquiries a week, and Tiago copies each one into the CRM when he's back from a site. It takes him four minutes. That's an hour a week, and the hour isn't the real cost. The real cost is Porto.

The first workflow has three boxes.

![Three n8n nodes: a webhook receives the form, a small code step tidies the email, and an HTTP request adds the person to the CRM](/assets/blog/n8n-crm/first-workflow.svg)

This one uses Attio, because it has no node of its own, so you see the harder way. If you're on HubSpot, it's easier: keep the first two boxes and replace the third with the HubSpot node, action **Create/Update a contact**. HubSpot keeps first and last names apart, so give it each one from the form.

Copy this, click on an empty n8n canvas and paste. All three boxes appear, already joined up:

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

Then do the parts nobody can paste for you:

```steps
1. Add your key: Open the third box. Under Bearer Auth, create a new credential and paste your CRM's API key. In Attio it needs permission to read and write records, and to read the object configuration.
2. Listen: Open the first box, select Listen for test event, and copy the Test URL. It stays awake for 120 seconds.
3. Send one form: Point your form at the Test URL and fill it in as yourself. The fields should be called first_name, last_name and email. If yours have other names, change them in the second box.
4. Look in the CRM: Are you there, once, with your name the right way round?
5. Send it again: Same email. You should still be there once. This is the test people skip.
6. Go live: Select Publish, and give your form the Production URL instead of the test one.
```

Step 6 catches everybody. There are two addresses. The test one works only while you're looking at it. If your form was fine yesterday and dead today, it's almost certainly still using the test one.

Also, n8n saves your changes by itself, but they don't go live until you publish again. So if you fix something and nothing changes, press the button.

### What the Middle Box Is For

It takes the spaces off and makes the email small letters, so "Ines@HotelMarlin.com " and "ines@hotelmarlin.com" are one person. It also writes the name as "Duarte, Ines", because that's how Attio wants it. Without the comma, the whole name goes in the first name box.

It's boring, and it's the difference between a CRM and a pile.

### Why It Says PUT and Not POST

`POST` means "make a new one". `PUT`, with `matching_attribute=email_addresses` at the end, means "find this person, or make them if they're not there". When Ines fills in the form three times because she's excited about saunas, you get one Ines.

In the ready-made nodes, look for the same idea under names like "Create/Update" or "upsert".

## The Other Direction: From the CRM to Everything Else

Now the CRM talks and n8n listens. A deal is won, so the workshop gets a message with the size and the date.

If your CRM has a trigger node, use it. HubSpot has a surprise here. HubSpot's trigger allows one webhook at a time, so if you publish a second workflow with a HubSpot Trigger, the first one stops. Make one workflow that receives everything, then split it by type inside.

If there's no trigger node, use a **Webhook** node. Copy its Production URL into the webhook settings of your CRM and choose the events. Turn on **Header Auth** in the node if your CRM can send a secret with each message. Otherwise anybody who learns the address can send you a pretend order for forty saunas.

## Three to Build Next, and One to Leave

```graphic
kind: rows
# After the first one works
Deal won, tell the workshop | [+ Easy] | Trigger: deal changes. If stage is Won, post size and date in Slack
Monday list of quiet quotes | [+ Easy] | Trigger: Monday at 8. Find open deals with no activity for 14 days, send to the owner
Sort new inquiries with AI | [~ Medium] | An AI step reads the message and picks hotel, gym or home. A person checks the first 30
Two-way sync with accounts | [- Not yet] | Two systems, both sure they're right. Get help for this one
```

The first three tell a person something, or put something in one place. None of them writes to a customer. An automatic message that's wrong goes out just as quickly as one that's right, so keep a person between n8n and Porto until you've watched it for a month.

## Hear About It When It Breaks

It will break. A key gets deleted, a field gets renamed, a website is redesigned by a cousin. n8n won't knock on your door about it unless you ask it to.

So build one more workflow, just once:

```steps
1. Make a new workflow: The first box is Error Trigger.
2. Add a message: Slack or email, with the workflow's name and the error.
3. Name it: "Error Handler" will do.
4. Connect it: In each of your other workflows, open Settings, find Error workflow, and choose it.
```

And leave the old email to info@ switched on. If n8n is asleep, the inquiry still arrives, between the parking fine and the printer ink, and you can add it by hand like it's 2019.

## When You Don't Need n8n

If your CRM can already do it, let it. A form that comes with your CRM is one thing to look after. A form, n8n and a CRM is three.

I'd use n8n when you're joining tools that don't know each other, or when you want a step in the middle that no form builder has. If you've got two simple jobs and no one who likes this sort of thing, Zapier asks less of you.

[Omniscient](/), our CRM, does some of these jobs without n8n. It saves emails and meetings by itself, and it has [workflows](/product/workflows/) of its own for things like follow-ups. For the rest, there's an [API with webhooks](/developers/), so it works with the HTTP Request and Webhook nodes as above. It doesn't have a ready-made n8n node, so if you want to build everything by clicking, HubSpot or Pipedrive will be quicker to connect.

![A follow-up workflow in Omniscient that waits, checks for a reply and then drafts the next email](/assets/blog/product/workflow.webp "Some of what people build in n8n is already a workflow in the CRM")

For people you find on LinkedIn, there's no scenario to build. Omniscient's Chrome extension saves them and adds them to a workflow.

![Adding a person to a workflow from the Omniscient side panel](/assets/blog/product/extension-workflow.webp "Add someone to a workflow from their profile")

Here are Omniscient's main features:

- **Lead lists:** describe your buyer in a sentence and get people with verified work emails, on every plan
- **Chrome extension:** save people from LinkedIn, Gmail, and company websites, and see their record beside the page, on every plan
- **Email outreach:** unlimited emails from your own mailboxes, with follow-ups that stop when someone replies, on every plan
- **Email and calendar sync:** works with Gmail and Outlook, and goes back up to a year, on every plan
- **Pipeline board:** drag deals from the first call to won, on every plan
- **MCP, API, and about 100 apps:** use your CRM from Claude, ChatGPT, or Cursor, and connect tools like Slack, on every plan
- **Call notes and meeting briefs:** from Zoom, Google Meet, and Teams, with no bot in the call, on Pro
- **Ask Otto and deal updates:** answers about any customer, and suggested changes to your deals, on Pro
- **Sales forecast and deal reviews:** see what's likely to close and what each deal needs next, on Pro

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=n8n-crm&start=crm
```

## Conclusion

Paste the three boxes, add your key and send yourself through the form twice. If there's one of you in the CRM, publish it. Then make the error workflow before you make anything clever.

And next Sunday, when somebody wants a sauna on their roof, Tiago can call her on Monday at nine. The man in Braga can have the printer ink.

```faq
Q: Does n8n have a CRM?
A: No. n8n moves information between tools. You need a CRM as well, and n8n connects it to your forms, chat, email and accounts.
Q: Which CRMs work with n8n?
A: HubSpot, Salesforce, Pipedrive, Zoho CRM, Copper, Affinity, Freshworks and several more have their own nodes. Any CRM with an API works through the HTTP Request node.
Q: Is n8n free?
A: The self-hosted Community edition is free, and you look after the server. n8n Cloud is paid, with a free trial.
Q: Can I connect n8n to HubSpot?
A: Yes. Use a HubSpot service key or OAuth for the normal node. The HubSpot Trigger needs a developer API key instead.
Q: Do I need to know how to code?
A: Not if your CRM has a node. For HTTP Request it helps to be able to read an API page, or to have a friend who can.
```

```cta
Would you rather have follow-ups that are already built? Connect your email and see.
```
