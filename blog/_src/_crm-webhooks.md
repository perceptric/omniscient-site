---
title: "CRM Webhooks: What They Are and How to Use Them"
slug: crm-webhooks
target_keyword: "crm webhook"
meta_description: "A CRM webhook tells your other tools the moment a deal changes. See how one works, five worth setting up, code you can copy, and how four CRMs handle them."
type: how-to
topic: crm
updated: 2026-12-27
summary: "What a CRM webhook is, five to set up first, a small receiver you can copy, and the rules that stop one from ordering three fish tanks."
---

# CRM Webhooks: What They Are and How to Use Them

A restaurant orders a fish tank. Two meters long, for the wall behind the bar. The salesperson marks the deal as won, does a small dance, and goes home.

Eleven days later the restaurant calls to ask when somebody's coming to check if the floor can take 900 kilos of water. Nobody knew. The person who does the floor checks doesn't have a CRM login, and no one told him.

You can fix that with a rule that says "always email Dave". It works until someone's in a hurry. Or the CRM can tell Dave's calendar itself, in the same second the deal is won. That's a webhook.

**A CRM webhook is an automatic message your CRM sends to another tool when something happens, such as a new contact or a won deal. You give the CRM a web address and choose the events. When one happens, the CRM sends the details to that address, usually within moments. Your other tool then does something with them: makes a task, sends an invoice or updates a sheet.**

## API or Webhook? Think of the Post

The two get mixed up, so here's how I keep them apart.

An API is you walking to the mailbox to see if there's anything. You can go whenever you like and take whatever you want, but if you want news quickly, you'll be walking all day.

A webhook is the doorbell. You do nothing until it rings.

![With an API your tool keeps asking the CRM; with a webhook the CRM tells your tool once, when the deal is won](/assets/blog/crm-webhooks/ask-or-tell.svg)

Most real setups use both. The webhook says "deal 4417 was won". Then your tool uses the API to go and fetch the rest: the address, the size of the tank, who to call.

## What's in the Message

It's smaller than you'd think. Something like this:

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

What happened, to which deal, and when. Every CRM words it differently, and some send only the ID, so look at a real one before you build anything on top.

## Five Worth Setting Up First

These are for our aquarium company: six people, about 15 deals won a month. Yours will be close.

| When this happens | Tell | So that |
|---|---|---|
| Deal is won | The project board and Dave | The floor check is booked the same day |
| Deal is won | The invoicing tool | The deposit invoice is ready to send |
| New contact from the website | Slack | Someone calls within the hour |
| Deal is lost | A spreadsheet | You can read the reasons once a month |
| Contract end date changes | The service calendar | The cleaning visits don't stop too soon |

Do the first one, live with it for two weeks, and then add another. It's tempting to do all five on a Friday. Then on Monday something is sent twice and you've got five places to look.

## Two Ways to Receive One

The address has to belong to something that's awake and listening. You've got two choices.

**Without code.** Zapier, Make and n8n all give you an address to paste into your CRM. You then say what should happen, by clicking. For most small teams this is the right answer, and it takes under an hour.

**With code.** If you have a developer, or you are one, a receiver is short. This one runs on Node with nothing to install. It checks that the message really came from your CRM, answers quickly, and ignores repeats:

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
    res.writeHead(200).end();           // say "got it" first

    const id = req.headers["idempotency-key"];
    if (seen.has(id)) return;           // we've had this one
    seen.add(id);
    console.log("Do the work here:", body);
  });
}).listen(3000);
```

The two header names are Attio's. Other CRMs use their own names, and some build the signature in a slightly different way, so check their page. In real life you'd also keep the list of seen messages in a database, because this one forgets everything when it restarts.

We ran it with a good message, the same message again, one with a wrong signature and one with none. It did the work once and turned the last two away.

## Set Up Your First One

```steps
1. Pick one event and one result: "When a deal is won, make a card on the project board." If the sentence has two "ands", it's two webhooks.
2. Get an address: From Zapier, Make, n8n or your developer. It has to start with https.
3. Add it in your CRM: Usually under Settings, in a section called Developers, Apps or Webhooks. Paste the address and tick the event.
4. Send a real one: Make a test deal called TEST and move it to Won. See what arrives.
5. Do the action: Connect the message to the card, the invoice or the Slack channel.
6. Break it on purpose: Switch the receiver off, win another test deal, switch it on. Does the message come back?
```

Step 6 feels silly. It's the only way to find out what happens on the night your receiver goes down, and it's better to know in daylight.

## How Four CRMs Handle Them

I read each vendor's own pages for this. The differences matter most on a bad day.

| CRM | Where you set it up | If your side is down | How you know it's really them |
|---|---|---|---|
| **HubSpot** | In a developer app. There's also a webhook action in workflows, on Professional and Enterprise | Up to 10 more tries over 24 hours | Signature header |
| **Attio** | Developer settings, or through the API | Up to 10 more tries over about 3 days | Signature header |
| **Twenty** | Settings, Developers, Webhooks | Logged as a failure | Signature header |
| **Pipedrive** | Tools and apps, Webhooks | See its developer guide | See its developer guide |

HubSpot and Attio both wait 5 seconds for an answer. If you take longer, they count it as a failure and try again, even though you did get the message. That's a common reason for getting things twice.

One more on HubSpot: it bundles. If someone imports a big list, you'll get the new contacts in batches of up to 100, so your receiver must expect a list and not a single event.

## Five Rules So It Doesn't Order Three Fish Tanks

It happens like this. The webhook arrives, your tool starts making the order, and that takes eight seconds. The CRM hears nothing, so it sends the message again. And again. On Thursday three tanks arrive at a restaurant with one wall.

```graphic
kind: rows
# The five rules
Answer first | [+ Under 5 seconds] | Say "got it", then do the slow work
Expect repeats | [+ Check the ID] | If you've seen this message, do nothing
Check the sender | [+ Signature] | Anyone who finds your address can send to it
Don't trust the order | [~ Look at the time] | "Won" can arrive before "Quote sent". Fetch the deal to see how it is now
Tell a person when it fails | [~ One alert] | A silent failure is worse than none at all
```

Rule 2 is the one that saves the money.

And watch for loops. If a change in the CRM updates your sheet, and a change in your sheet updates the CRM, they'll talk to each other all night. Ask your webhook to skip changes made by your own integration.

## When You Don't Need One

If the CRM already has the button, press the button. Most CRMs can post to Slack, send an email or make a task when a deal moves, with a workflow you build by clicking. No address, no signature, nothing to look after. I'd check there first every time.

You also don't need one for anything that can wait until morning. A report that's a day old is fine as a nightly export, which breaks far less often.

We make [Omniscient](/), and it has both. Workflows handle the common things without any code: a Slack alert, an owner, an email from a template, a step that waits for a reply. For everything else there are [webhooks](/developers/): you choose the events, such as a stage change, a new contact or a booked meeting, and see for each one whether it was delivered. It suits a team that wants the first kind most of the time. If you plan to build a big custom system around your CRM, look closely at Attio and HubSpot too, since they offer developers more parts.

![A workflow in Omniscient with a trigger and the steps that follow](/assets/blog/product/workflow.webp "Many jobs people build a webhook for are a workflow like this one")

People can also come in from your browser. Omniscient's Chrome extension saves them from LinkedIn and can add them to a workflow on the spot.

![Adding a person to a workflow from the Omniscient side panel](/assets/blog/product/extension-workflow.webp "From a profile to your first email")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=crm-webhooks&start=crm
```

## Conclusion

Find your own Dave. Somebody in your company is always the last to hear, and there's one moment in the CRM when they should have been told. Connect those two things this week.

Then send the test deal, break it on purpose, and write down where it lives. The day it stops, someone will be very glad you did.

```faq
Q: What is a webhook in a CRM?
A: A message the CRM sends to a web address you choose when something happens, such as a new contact or a won deal.
Q: What's the difference between a webhook and an API?
A: With an API, your tool asks the CRM for data. With a webhook, the CRM tells your tool when there's news. Many setups use the webhook for the news and the API for the details.
Q: Do I need a developer to use CRM webhooks?
A: Not always. Zapier, Make and n8n can receive a webhook and act on it without code. You'll want a developer for anything with money or stock in it.
Q: Are webhooks secure?
A: They can be. Use an https address, check the signature on each message, and keep the secret out of shared documents.
Q: Why does my webhook fire twice?
A: Usually because your side took too long to answer, so the CRM tried again. Answer straight away and skip messages whose ID you've already seen.
```

```cta
Want deals to tell the right person on their own? Build the first workflow in minutes.
```
