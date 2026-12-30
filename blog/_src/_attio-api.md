---
title: "Attio API: What You Can Build and How to Start (2027)"
slug: attio-api
target_keyword: "attio api"
meta_description: "The Attio API is on every plan, free included. Get a key, make your first two requests, see six things worth building, and dodge the mistakes that cost a day."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Get an Attio key, copy two working requests, choose from six useful builds, and avoid the mistakes that leave you with 400 duplicate companies."
---

# Attio API: What You Can Build and How to Start (2027)

It usually starts with a form. Someone fills in "Get a quote" on your website, an email arrives in a shared inbox, and a person copies the name, the company and the phone number into Attio. Four minutes. Then another one arrives.

By the twentieth form you think: surely a computer can do this. It can, in about fifteen lines. That's what the Attio API is for, and it's one of the friendlier ones to start with.

This guide is for the person who can copy a command into a terminal, or has a colleague who can. We'll get a key, send two real requests, and then look at what's worth building and what isn't.

**The Attio API is a REST API that lets your own code read and write everything in your Attio workspace: companies, people, deals, lists, notes, emails, meetings and more. It's included on every plan, even Free. An admin creates a key under Workspace settings, Developers. You can read up to 100 times and write up to 25 times a second.**

## Do You Need the API at All?

Attio gives you four ways in, and the API is the third one I'd try.

```tree
What do you want to happen?
  Ask questions in Claude or ChatGPT: Use Attio's MCP server
  Join two well-known apps: Try a ready-made integration or Zapier
  Move data your own way, on your terms: The API
  Add a button or panel inside Attio: The App SDK
```

If you only want answers in a chat, stop here and read up on MCP. There's no code in it at all. If you want a well-known form tool to make a person in Attio, look at the integrations first. Somebody has probably written that already.

Come to the API when the data comes from something of your own: your website, your product, the odd little system in the warehouse.

## Get a Key

You have to be an admin.

```steps
1. Open the settings: Click the arrow beside your workspace name, then Workspace settings.
2. Go to Developers: Click + New access token.
3. Name it after its job: "Website quote form" is good. "Test 2" is how you'll end up afraid to delete it.
4. Choose the scopes: These say what the key may do. For the form, it needs to read and write records, and to read the object configuration.
```

Attio's keys don't expire, so a forgotten one works forever. Give each project its own key with as few scopes as it needs, and when the project ends, delete it.

To see that it works:

```
curl https://api.attio.com/v2/self \
  -H "Authorization: Bearer YOUR_KEY"
```

You'll get back your workspace and the list of things the key may do. It's the "is this thing on?" of the Attio API, and it settles a lot of later arguments.

## Your First Two Requests

Say you rent quiet work pods to hotels. The Hotel Marlin fills in your form, and the person's name is Ines.

**First, the company:**

```
curl -X PUT \
  "https://api.attio.com/v2/objects/companies/records?matching_attribute=domains" \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "data": {
      "values": {
        "domains": ["hotelmarlin.com"],
        "name": "Hotel Marlin"
      }
    }
  }'
```

Look at the end of the address: `matching_attribute=domains`. That's the most useful bit of the whole API. It means "if there's already a company with this domain, update it. If not, make one." Send the same form ten times and you still have one Hotel Marlin.

**Then the person, tied to the company:**

```
curl -X PUT \
  "https://api.attio.com/v2/objects/people/records?matching_attribute=email_addresses" \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "data": {
      "values": {
        "email_addresses": ["ines@hotelmarlin.com"],
        "name": "Duarte, Ines",
        "company": [{
          "target_object": "companies",
          "domains": [{ "domain": "hotelmarlin.com" }]
        }]
      }
    }
  }'
```

You didn't need the company's ID. You pointed at it by its domain. That saves the step where most APIs have you look up an ID, store it, and lose it.

Those two requests are the quote form. Everything else you build is a variation.

## Six Things Worth Building

I've put these in the order I'd do them, by how much they give back for the work.

![Six Attio API projects from an afternoon to a week: web form, product usage, order history, won deals, Friday export and a nightly check](/assets/blog/attio-api/builds.svg)

**1. Your website form.** You've nearly done it. Half a day with testing.

**2. What customers do in your product.** If you sell software, send "last logged in" and "seats used" to the company once a night. Then a rep can open a list called "bought five seats, using one" and call them before the renewal does.

**3. Orders from your shop or billing system.** The pod company adds "pods rented" and "contract ends". Two fields, and nobody asks finance any more.

**4. A won deal that sets things in motion.** This goes the other way: Attio tells you. You add a *webhook*, which is an address Attio calls when something changes. Deal won, and the warehouse gets a pick list.

**5. A Friday export.** Your boss likes a spreadsheet. Bosses do. Pull the deals and write them to one, and let that be the end of it.

**6. A nightly check.** Count companies with no owner and deals with no next step, and post the number in Slack. It's boring, and it's the one that keeps the rest honest.

If you have the Ultra plan, 5 and 6 get easier, because you can send the API a SQL query instead of paging through records.

## The Mistakes That Cost a Day

**Creating instead of matching.** There are two ways to add a record. `POST` always makes a new one, or complains. `PUT` with a matching attribute updates or creates. Use `POST` in a loop and forget the domain, and on Monday you have 400 Hotel Marlins.

**Writing names the friendly way.** Attio reads a name as "Last, First". Send "Ines Duarte" without the comma and it files the whole thing under her first name. Then your lovely email starts "Hi Ines Duarte".

**Expecting deals to match by themselves.** Companies have domains and people have emails. A deal has nothing unique by default. Attio suggests adding your own field, such as the quote number, and matching on that. Do it before the first import, not after.

**Wiping a list of tags.** If a field holds several values, an update replaces them all unless you say otherwise. Add `multiselect_values=add` to the address to keep what's there.

**Fighting enrichment.** Attio fills in some company facts on its own, and the API can't overwrite those. If your number is better than theirs, make your own field.

**Forgetting Deals is off.** The Deals object exists in every workspace, but an admin has to switch it on. If the API says it can't find deals, that's why.

**Going too fast.** 25 writes a second sounds slow. It's 90,000 an hour. If you do go over, you get a "429" reply with a time to try again. Wait, retry, carry on.

## Webhooks: Let Attio Call You

You can ask Attio "anything new?" every minute, or you can have it tell you. The second is better for everyone. Create a webhook in the same Developers settings or through the API, choose events like `record.updated`, and give it an https address.

Four rules will save you a weekend:

```graphic
kind: rows
# If you listen to Attio's webhooks
Answer fast | [~ 5 seconds] | Say "got it" first, then do the work. Slower than that counts as a failure
Expect repeats | [~ Check the key] | The same message can come twice. Its Idempotency-Key tells you
Check who's calling | [- Don't skip] | Attio signs each message. Compare the signature with your secret
Ask for less | [+ Filter] | Through the API you can filter to one list or one field
```

If your server is down, Attio tries up to ten more times over about three days. So a bad night isn't a disaster. A bad week is.

## What It Won't Be

It isn't a place to run reports from, unless you're on Ultra with SQL. Paging through 40,000 records to add up a number is slow and a bit sad. Use Attio's own reports for that.

And somebody has to own it. The form will change, the key will be rotated, a field will be renamed by a person who didn't know. Write three lines about what you built and where it runs, and put them somewhere your replacement will look.

## If You're Choosing a CRM for Its API

Attio's is among the best to work with, and if "we'll model it our way" is your team's idea of fun, it's a good pick. There's more on the rest of the product in our [Attio review](/blog/attio-review/).

We make [Omniscient](/), so weigh this accordingly. Our [API](/developers/) covers less: companies, people, deals, notes and your own record types, with the same four calls for each, plus webhooks. You won't find SQL or an app SDK. What you may find is that you need to build less, because the CRM already files emails and meetings, finds leads and suggests the updates. If your list of six things above was mostly "stop people typing", try that first and code second.

![The Companies object in Omniscient with a list of its fields and their types](/assets/blog/product/data-model.webp "The same record types you see here are the ones the API reads and writes")

If your script only adds new people, you may not need one. Omniscient's Chrome extension saves them from LinkedIn and fills in the company and work email.

![A saved person in the Omniscient side panel with their work email and job details filled in](/assets/blog/product/extension-filled-in.webp "A new contact without the typing")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=attio-api&start=crm
```

## Conclusion

Make a key today and send the `self` request. It takes five minutes and tells you whether the rest will be easy. Then do the web form with `PUT` and a matching domain, and leave it running for a week.

You'll know it worked when someone says "Hotel Marlin just asked for a quote" and nobody typed it in.

```faq
Q: Is the Attio API free?
A: It's included on every Attio plan, including Free. Some parts need a higher plan. SQL through the API is on Ultra.
Q: Where do I find my Attio API key?
A: An admin creates it under Workspace settings, then Developers, then New access token. The key belongs to the workspace, not to one person.
Q: What are the Attio API rate limits?
A: 100 read requests and 25 write requests a second. Listing large sets with heavy filters has an extra limit based on how complex the query is.
Q: Does the Attio API support webhooks?
A: Yes, for records, list entries, notes, comments, files, call recordings and more. You can set them up in the Developers settings or through the API.
Q: Should I use an API key or OAuth?
A: A key, if it's for your own workspace. Use OAuth if you're building an app that other companies will connect to their Attio.
```

```cta
Would you rather not build it? See what Omniscient fills in from your inbox on its own.
```
