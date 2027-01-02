---
title: "CRM Webhooks: What They Are and How to Use Them"
slug: crm-webhooks
target_keyword: "crm webhook"
meta_description: "A CRM webhook tells your other tools the moment a deal changes. See how one works, five worth setting up, code you can copy, and how four CRMs handle them."
type: how-to
topic: crm
updated: 2026-12-30
summary: "What a CRM webhook is, five to set up first, a small receiver you can copy, and the rules that prevent duplicate orders and missed messages."
---

# CRM Webhooks: What They Are and How to Use Them

When a deal is won, other people usually need to act: someone plans the project, someone sends an invoice, someone books a visit. If they only hear about it when a colleague remembers to tell them, work starts late. A webhook lets your CRM tell the right tool at once.

This guide explains webhooks in plain words and shows you how to set up your first one, with or without code. You'll also see how HubSpot, Attio, Twenty and Pipedrive behave when a message fails, so you can plan for it.

**A CRM webhook is an automatic message your CRM sends to another tool when something happens, such as a new contact or a won deal. You give the CRM a web address and choose the events. When one happens, the CRM sends the details to that address, usually within moments. Your other tool then does something with them: makes a task, sends an invoice or updates a sheet.**

## What's the difference between an API and a webhook?

Both let two tools share data. They differ in which side starts the conversation.

With an API, your tool asks the CRM for information whenever it needs it. That's ideal for looking something up. To notice a change quickly, though, it would have to ask again every few minutes, and most of the time the answer would be that nothing is new.

With a webhook, your tool waits, and the CRM contacts it when something changes.

![With an API your tool keeps asking the CRM; with a webhook the CRM tells your tool once, when the deal is won](/assets/blog/crm-webhooks/ask-or-tell.svg)

Many setups use the two together. The webhook reports that deal 4417 was won. Your tool then uses the API to fetch the rest, such as the address, the order details and the contact person.

## What's in the message

A webhook message is usually short. Here's an example of what one might look like:

```
{
  "event": "deal.stage_changed",
  "deal_id": "4417",
  "name": "The Copper Pan, bar aquarium",
  "from": "Quote sent",
  "to": "Won",
  "at": "2027-02-11T16:42:08Z"
}
```

It says what happened, to which deal and when. Every CRM uses its own names and structure, and some send only the ID. Look at a real message from your CRM before you build anything that depends on it.

## Five webhooks worth setting up first

Say your company installs large aquariums in restaurants and offices. You have six people and win about 15 deals a month. Before each installation, a technician has to check that the floor can carry the weight, which can be 900 kilos of water. These five webhooks would help the most:

| When this happens | Tell | So that |
|---|---|---|
| Deal is won | The project board and the technician | The floor check is booked the same day |
| Deal is won | The invoicing tool | The deposit invoice is ready to send |
| New contact from the website | Slack | Someone calls within the hour |
| Deal is lost | A spreadsheet | You can read the reasons once a month |
| Contract end date changes | The service calendar | The cleaning visits continue as long as the contract does |

Set up the first one and use it for two weeks before you add another. If something goes wrong, you'll know where to look, which is much harder when five of them went live on the same day.

## Two ways to receive a webhook

The web address you give your CRM has to belong to a service that's always running. You have two choices.

### Without code

Zapier, Make and n8n each give you an address to paste into your CRM. You then choose what should happen with each message in a visual editor. We'd suggest this for small teams without a developer, since a simple one can be ready in under an hour.

### With code

If you have a developer, a basic receiver is short. This one runs on Node with nothing else to install. It checks that the message really came from your CRM, replies quickly and ignores repeats:

```
import http from "node:http";
import crypto from "node:crypto";

const SECRET = process.env.WEBHOOK_SECRET;
const seen = new Set();

function signedByCrm(body, signature = "") {
  const ours = crypto.createHmac("sha256", SECRET).update(body).digest("hex");
  return ours.length === signature.length &&
    crypto.timingSafeEqual(Buffer.from(ours), Buffer.from(signature));
}

http.createServer((req, res) => {
  let body = "";
  req.on("data", (part) => (body += part));
  req.on("end", () => {
    if (!signedByCrm(body, req.headers["attio-signature"])) {
      return res.writeHead(401).end();
    }
    res.writeHead(200).end();           // confirm receipt first

    const id = req.headers["idempotency-key"];
    if (seen.has(id)) return;           // already handled
    seen.add(id);
    console.log("Do the work here:", body);
  });
}).listen(3000);
```

The two header names are Attio's. Other CRMs use their own, and some calculate the signature in a slightly different way, so check the vendor's page. For everyday use, keep the list of handled messages in a database, because this version loses it when it restarts.

The code was run on Node with four messages: a valid one, the same one again, one with a wrong signature and one without a signature. It did the work once and refused the last two.

## How to set up your first webhook

```steps
1. Pick one event and one result: For example, "When a deal is won, make a card on the project board." If you want two results, set up two webhooks, so each one is easy to check.
2. Get an address: From Zapier, Make, n8n or your developer. Use one that starts with https, so the data is encrypted on the way.
3. Add it in your CRM: Usually under Settings, in a section called Developers, Apps or Webhooks. Paste the address and choose the event.
4. Send a real one: Make a test deal called TEST and move it to Won. Look at the message that arrives.
5. Connect the action: Use the details from the message to fill in the card, the invoice or the Slack message.
6. Test a failure: Switch the receiver off, win another test deal and switch it on again. Check whether the message is sent again.
```

It's tempting to skip the last step. It shows you what will happen if your receiver is down one night, and whether you'd need to catch up by hand.

## How four CRMs handle webhooks

This comparison is based on each vendor's own documentation, read in December 2026. Pay special attention to the third column, because it tells you how much time you have to fix a problem before messages are lost.

| CRM | Where you set it up | If your side is down | How you know it's really them |
|---|---|---|---|
| **HubSpot** | In a developer app. There's also a webhook action in workflows, on Professional and Enterprise | Up to 10 more tries over 24 hours | Signature header |
| **Attio** | Developer settings, or through the API | Up to 10 more tries over about 3 days | Signature header |
| **Twenty** | Settings, Developers, Webhooks | Logged as a failure | Signature header |
| **Pipedrive** | Settings, Tools and apps, Webhooks | 3 more tries within about 3 minutes | A username and password you set for your address |

**HubSpot** waits 5 seconds for a reply. If yours takes longer, it counts as a failure and the message is sent again, even though you received it. HubSpot also groups events, so a large import can arrive in batches of up to 100. Your receiver should expect a list. It doesn't promise to deliver events in order, so use the time inside each one.

**Attio** has the same 5-second limit and gives you the longest time to recover. When all its tries fail, it marks the webhook as degraded and sends you an email. It's a good choice if your receiver may be offline for a weekend.

**Twenty** is simple to set up, with one address and a signature. Its documentation doesn't mention repeat attempts, so ask before you use it for anything that can't be missed. It sends every type of event to your address, and your receiver has to filter them.

**Pipedrive** allows 10 seconds for a reply, then tries again after 3, 30 and 150 seconds. It's stricter about repeated problems: after 10 failed first attempts it pauses the webhook for 30 minutes, and events during that pause are lost. It also deletes one that hasn't succeeded for 3 days in a row. Set up an alert on your side if you depend on it.

## Five rules for reliable webhooks

Suppose a webhook arrives and your tool starts to create an order, which takes eight seconds. The CRM gets no reply in time and sends the message again, so your tool creates a second order, and then a third. The customer could end up with three aquariums on the way. These rules prevent that and other common problems:

```graphic
kind: rows
# The five rules
Reply first | [+ Under 5 seconds] | Confirm that you received the message, then do the slow work
Expect repeats | [+ Check the ID] | If you've already handled this message, do nothing
Check the sender | [+ Signature] | Anyone who finds your address can send to it
Don't rely on the order | [~ Look at the time] | "Won" can arrive before "Quote sent". Fetch the deal to see how it is now
Tell a person when it fails | [~ One alert] | Someone can then fix it before customers notice
```

The second rule is the most important when money or stock is involved, because a repeated message could mean a repeated invoice.

Watch for loops as well. If a change in the CRM updates your spreadsheet, and a change in the spreadsheet updates the CRM, the two can keep triggering each other. To stop this, have your webhook skip any change made by your own integration.

## When you don't need a webhook

Check your CRM's built-in automation first. Many CRMs can post to Slack, send an email or create a task when a deal moves, using a workflow you build without code. There's no address to protect and no receiver to maintain.

You also don't need one for anything that can wait until the next morning. If a report can be a day old, a nightly export does the job with fewer parts that can fail.

### Omniscient

[Omniscient](/) is an agentic CRM for B2B teams, which means it keeps your companies, people and deals and has an AI agent, Otto, that helps to keep them current. It gives you both options from this guide: workflows that run inside the CRM, and [webhooks](/developers/) for the tools outside it. Both are on the paid plans.

#### Jobs a workflow can do without a webhook

In the aquarium company's case, the first webhook in the list tells people when a deal is won. In Omniscient you could build that as a workflow:

1. Open Workflows and start a new one with the trigger "When an opportunity moves to Won".
2. Add a **Notify owner** step, so the person who owns the deal gets a message in the app and in Slack.
3. Add a **Make a record** step that creates a Project, with the company and the installation date. Projects is a custom object you'd add by hand first, with fields such as Floor check and Installation date.
4. Add a **Send to app** step to make a card in Trello, Asana or monday.com, after you've connected that app.

A workflow can also wait and check before it acts. The one below starts when a deal moves to Proposal, waits 3 days and looks for a reply. If there is one, it notifies the owner. If there isn't, it sends a follow-up in the same email thread.

![A workflow in Omniscient that starts when an opportunity moves to Proposal, waits 3 days and branches on whether the person replied](/assets/blog/product/workflow.webp "A trigger, a wait and a branch, built without an address or a receiver")

#### Setting up a webhook

For a tool that isn't in the app list, such as your own warehouse system, open the Developers part of Settings and press the plus next to Webhooks. You paste the https address and pick the events. There are nine to choose from:

- **People:** `contact.created` and `contact.updated`
- **Deals:** `opportunity.created`, `opportunity.stage_changed` and `opportunity.closed`
- **Meetings:** `meeting.booked`
- **Your own objects:** `record.created` and `record.updated`
- **Workflow rules:** `rule.fired`

![The New webhook window in Omniscient with an address field, nine events to pick from and an Add webhook button](/assets/blog/product/new-webhook.webp "One address, and only the events your receiver needs")

For the deposit invoice, `opportunity.closed` is the event to pick. It's safest to have your receiver read the deal from the API and check that it was won before it makes an invoice, since a closed deal can also be a lost one. The API allows 600 requests a minute for each key.

#### Checking that messages arrive

Each webhook has its own row in Settings. It shows the address, the events, when the last message went out and the answer your server gave. A green 200 means it was received. You can switch one off while you repair the receiver, and each API key can have up to 10 webhooks.

![The Webhooks list in Omniscient with one address, its three events, a green 200 status and a switch](/assets/blog/product/webhooks.webp "The last answer from your server, next to each address")

If your server is down or doesn't answer within 10 seconds, Omniscient tries again after 1 minute, then 5, 30 and 120 minutes, and keeps going for about 24 hours. A receiver that was offline for one night still gets its won deals in the morning. The `Omniscient-Delivery` header holds an id that stays the same on every retry, so you can skip a message you've already handled.

Each message is also signed, which lets your receiver confirm that it came from Omniscient. You check the `Omniscient-Signature` header against the secret you're shown once, when you add the webhook. "Send test" sends a `ping` event, so you can try all of this before a real deal closes.

#### Sending leads the other way

Webhooks can also bring information in. Under Lead capture, Omniscient gives you an address that accepts JSON, so a quote form on your website can post a new inquiry to it. The person and company are created, and the lead goes to the next teammate in turn. Typeform, Tally, Jotform and Webflow forms connect directly.

Here are the Omniscient features that matter most for this kind of automation:

- **Workflows (Starter):** up to 50 steps, started by a field change, a stage change, a meeting, an email or a schedule
- **Outgoing webhooks (Starter):** nine events, up to 10 webhooks for each key
- **REST API (Starter):** companies, people, deals, notes and custom records
- **About 100 apps (Starter):** look things up on request, or use one as a workflow step. They don't sync in the background, so an invoice made in QuickBooks won't copy itself onto the deal
- **Custom objects (free):** up to 50, such as Projects or Site visits
- **MCP (Starter):** read and update the CRM from Claude, ChatGPT or Cursor

Starter is $19 a month for the whole team and includes everything in this section. Otto's answers and call notes are an add-on, at $20 a month for each person who uses them. It suits a team that wants most of its automation without code and a webhook now and then. If you plan to build a large custom system around your CRM, compare it with Attio and HubSpot, which offer developers more to build with.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=crm-webhooks&start=crm
```

## Conclusion

A webhook is a small piece of setup that keeps your other tools and colleagues informed without anyone having to remember. The most important parts are a quick reply, a check for repeats and an alert when something fails.

To choose your first one, think of the person in your company who often hears about a won deal too late, and connect that event to the tool they use every day. Then test it, including a failure, and write down where it's set up so that a colleague can find it. We hope it makes the start of your next project smoother.

```faq
Q: What is a webhook in a CRM?
A: A message the CRM sends to a web address you choose when something happens, such as a new contact or a won deal.
Q: What's the difference between a webhook and an API?
A: With an API, your tool asks the CRM for data. With a webhook, the CRM tells your tool when something changes. Many setups use the webhook for the alert and the API for the details.
Q: Do you need a developer to use CRM webhooks?
A: Not always. Zapier, Make and n8n can receive a webhook and act on it without code. A developer is a good idea for anything that involves payments or stock.
Q: Are webhooks secure?
A: They can be. Use an https address, check the signature or login on each message, and keep the secret out of shared documents.
Q: Why does a webhook fire twice?
A: Often because your side took too long to answer, so the CRM tried again. Reply straight away and skip messages whose ID you've already handled.
```

```cta
Build a workflow that tells the right person when a deal moves, with no code.
```
