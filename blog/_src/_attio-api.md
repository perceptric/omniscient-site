---
title: "Attio API: What You Can Build and How to Start (2027)"
slug: attio-api
target_keyword: "attio api"
meta_description: "The Attio API is on every plan, free included. Get a key, make your first two requests, see six things worth building, and avoid the mistakes that cause duplicates."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Get an Attio key, copy your first two requests, choose from six useful builds, and avoid the mistakes that leave you with 400 duplicate companies."
---

# Attio API: What You Can Build and How to Start (2027)

The Attio API lets you move data between Attio and your other systems without anyone retyping it. A common first project is a website form: someone asks for a quote, and their company and contact details appear in Attio a moment later.

Below you can check whether you need the API, then create a key and send your first two requests. After that you'll find six projects worth building, the mistakes that most often cause trouble, and how webhooks work. You'll need to be able to run a command in a terminal, or have a colleague who can.

**The Attio API is a REST API that lets your own code read and write the data in your Attio workspace, including companies, people, deals, lists, notes and meetings. For emails, you can read details such as who wrote and when, but the content is never returned. It's included on every plan, even Free. An admin creates a key under Workspace settings, Developers. You can read up to 100 times and write up to 25 times a second.**

## Do you need the Attio API?

There are four ways to connect something to Attio, and two of them need no code. Start with what you want to happen:

```tree
What do you want to happen?
  Ask questions in Claude or ChatGPT: Use Attio's MCP server
  Join two well-known apps: Try a ready-made integration or Zapier
  Move data between Attio and your own system: The API
  Add a button or panel inside Attio: The App SDK
```

If you only want answers in a chat, the MCP server is the simplest route. If you want a well-known form tool to create a person in Attio, check the integrations first, because a ready-made one saves you from maintaining code.

The API makes sense when the data comes from something of your own, such as your website, your product or an internal ordering system.

## How to get an API key

You need to be an admin.

```steps
1. Open the settings: Click the arrow beside your workspace name, then Workspace settings.
2. Go to Developers: Click + New access token.
3. Name it after its job: "Website quote form" tells a colleague what will stop working if the key is deleted.
4. Choose the scopes: These say what the key may do. For the form, it needs to read and write records, and to read the object configuration.
```

Attio's keys don't expire, so a forgotten one keeps working. Give each project its own key with as few scopes as it needs, and delete the key when the project ends.

To see that it works:

```
curl https://api.attio.com/v2/self \
  -H "Authorization: Bearer YOUR_KEY"
```

You'll get back your workspace and the list of things the key may do. If a later request fails, run this one again first. It helps you see whether the key or one of its scopes is the cause.

## Your first two requests

Say you rent quiet work pods to hotels. Someone called Ines at Hotel Marlin fills in the form on your website. You need two requests: one for the company and one for the person.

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

Look at the end of the address: `matching_attribute=domains`. It tells Attio to update the company if one with this domain already exists, and to create it if not. You can send the same form ten times and still have one record for Hotel Marlin.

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

This request points to the company by its domain, so you don't have to look up and store Attio's ID for it first.

Those two requests cover the quote form, and most other projects use the same pattern with different fields.

## Six things worth building

They're in a suggested order, with the ones that give back the most for the work at the top.

![Six Attio API projects in a suggested order: web form, product usage, order history, won deals, Friday export and a nightly check](/assets/blog/attio-api/builds.svg)

### 1. A website form

The two requests above do most of this already. Allow about half a day with testing. It removes the copying, and new inquiries reach your reps sooner.

### 2. Product usage

If you sell software, send "last logged in" and "seats used" to the company record once a night. A rep can then open a list of customers who bought five seats and use one, and offer help well before the renewal.

### 3. Orders from your shop or billing system

The pod company could add two fields, "pods rented" and "contract ends". Reps can then see what a customer has and when to call, without asking finance.

### 4. An alert when a deal is won

Here the information goes the other way, from Attio to your system. You add a *webhook*, which is an address Attio calls when something changes. When a deal is won, the warehouse can receive its pick list straight away.

### 5. A Friday export

If a manager prefers a spreadsheet, pull the open deals once a week and write them to one. It saves someone from building the same report by hand.

### 6. A nightly check

Count the companies with no owner and the deals with no next step, and post the numbers in Slack. It shows you which records need attention, and your other reports get more accurate as you fix them.

If you have the Ultra plan, 5 and 6 get easier, because you can send the API a SQL query instead of paging through records.

## Common mistakes and how to avoid them

- **Creating instead of matching:** There are two ways to add a record. `POST` always tries to make a new one, and `PUT` with a matching attribute updates or creates. A script that uses `POST` without a domain could leave you with 400 copies of the same hotel.
- **Writing names in the wrong order:** Attio reads a name as "Last, First". If you send "Ines Duarte" without the comma, the whole name is saved as her first name, and it will show up that way in your emails.
- **Expecting deals to match by themselves:** Companies have domains and people have email addresses, but a deal has nothing unique by default. Attio suggests adding a field with an ID from your own system, such as the quote number, and matching on that. Set it up before your first import.
- **Overwriting a list of tags:** If a field holds several values, an update replaces them all unless you say otherwise. Add `multiselect_values=add` to the address to keep what's there.
- **Trying to change enriched facts:** Attio fills in some company details on its own, and the API can't overwrite those. If your figure is more accurate, store it in a field you create.
- **Forgetting to switch on Deals:** The Deals object is off by default, and an admin has to activate it. If the API can't find deals, check this first.
- **Sending requests too fast:** The limit of 25 writes a second is 90,000 an hour, which is enough for most imports. If you go over it, you get a "429" reply with a time to try again. Build in a wait and a retry.

## How Attio's webhooks work

Your code could ask Attio every minute whether anything has changed. A webhook is more efficient, because Attio contacts you only when something does. Create one in the same Developers settings or through the API, choose events like `record.updated`, and give it an https address.

Four details are worth handling from the start:

```graphic
kind: rows
# If you listen to Attio's webhooks
Answer quickly | [~ 5 seconds] | Confirm you received it, then do the work. A slower answer counts as a failure
Expect repeats | [~ Check the key] | The same message can come twice. Its Idempotency-Key tells you
Confirm the sender | [- Don't skip] | Attio signs each message. Compare the signature with your secret
Ask for less | [+ Filter] | Through the API you can filter to one list or one field
```

If your server is down, Attio tries up to ten more times over about three days. A short outage usually resolves itself. After a longer one, compare your records with Attio's, since some messages won't have arrived.

## Where the API is a poor fit

Reporting is the main one, unless you're on Ultra with SQL. Paging through 40,000 records to add up a number is slow, and Attio's own reports can do it for you.

Remember the upkeep too. Forms change, keys get replaced and fields get renamed. Write a short note that says what you built, where it runs and which key it uses, and keep it where your colleagues can find it.

## Choosing a CRM for its API

Attio's API is a good fit for a team with a developer. It's on every plan, it covers records, lists, notes, tasks, meetings and files, and matching on a domain or email helps prevent duplicates. There are limits to weigh too. SQL needs the Ultra plan, custom objects start on Pro, enriched values can't be changed and email content isn't available. Our [Attio review](/blog/attio-review/) covers the rest of the product.

### Omniscient

[Omniscient](/) is an agentic CRM for B2B teams, and its [API](/developers/) covers less ground than Attio's. It handles companies, people, deals, notes and your own record types, with the same four calls for each, plus webhooks. There's no SQL and no app SDK, so Attio is the better choice if you want to build your own tools on top of a CRM.

Omniscient may leave you with less to build. It files emails and meetings on the right record, finds leads and, on the Pro plan, suggests deal updates. If your list of projects is mostly about removing data entry, see what a CRM does by default before you write code.

![The Companies object in Omniscient with a list of its fields and their types](/assets/blog/product/data-model.webp "The Companies object in Omniscient, with its fields and their types")

If your script would only add new people, the Chrome extension may cover it. It saves them from LinkedIn and fills in the company and work email.

![A saved person in the Omniscient side panel with their work email and job details filled in](/assets/blog/product/extension-filled-in.webp "A contact saved from LinkedIn with the work email and job details added")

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

The Attio API is approachable for a first project, and you can find out today whether it suits yours. Create a key and send the `self` request, which takes about five minutes.

Then build the website form with `PUT` and a matching domain, and let it run for a week. If the records arrive complete and without duplicates, you have a pattern you can reuse for the other five projects. It's a satisfying moment when the first record shows up on its own.

```faq
Q: Is the Attio API free?
A: It's included on every Attio plan, including Free. Some parts need a higher plan. SQL through the API is on Ultra.
Q: Where do you find your Attio API key?
A: An admin creates it under Workspace settings, then Developers, then New access token. The key belongs to the workspace and isn't tied to one person.
Q: What are the Attio API rate limits?
A: 100 read requests and 25 write requests a second. Listing large sets with heavy filters has an extra limit based on how complex the query is.
Q: Does the Attio API support webhooks?
A: Yes, for records, list entries, notes, comments, files, call recordings and more. You can set them up in the Developers settings or through the API.
Q: Should you use an API key or OAuth?
A: Use a key if it's for your own workspace. Use OAuth if you're building an app that other companies will connect to their Attio.
```

```cta
See what Omniscient fills in from your inbox before you build it yourself.
```
