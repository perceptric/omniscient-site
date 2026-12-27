---
title: "LinkedIn Pixel: How to Set Up the Insight Tag (2027)"
slug: linkedin-pixel
target_keyword: "linkedin pixel"
meta_description: "Set up the LinkedIn pixel, now called the Insight Tag, in about 20 minutes. Install it, check it works, track a conversion and build an audience of visitors."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Install LinkedIn's Insight Tag, confirm it's working, count one conversion and start building a retargeting audience."
---

# LinkedIn Pixel: How to Set Up the Insight Tag (2027)

You're going to look for the word "pixel" in LinkedIn's ad manager, and you won't find it where you expect. LinkedIn calls it the **Insight Tag**. Same idea, different name, and that's ten minutes of clicking around I can save you.

The next thing to know is when to do it. Install it today, and make your first audience the same day, even if your first ad is two months away. LinkedIn only starts collecting visitors from then on. Everyone who came by last month is gone.

**The LinkedIn pixel is a small piece of code called the LinkedIn Insight Tag. To set it up, open Campaign Manager, go to Measure, then Signals manager, click Insight Tag, copy the code and paste it in your website's footer, or use a tag manager. It can take up to 24 hours to show as Active. It then counts conversions, builds retargeting audiences and shows what kinds of people visit your site.**

We'll follow Tilda, who does the marketing for a company selling software that keeps employee handbooks up to date. Her site gets about 3,000 visits a month, and she'd like to know which of her LinkedIn ads bring people who book a demo.

## What the Insight Tag does for you

| It lets you... | Which answers | Do you need to run ads? |
|---|---|---|
| Count conversions | "Did that ad bring a demo, or only clicks?" | Yes |
| Retarget visitors | "Can I show an ad to people who read our pricing page?" | Yes |
| See who visits | "Are these HR managers, or students?" | No, this part is free |

What it won't do is tell you **who** visited. You'll see groups, such as job titles, industries and companies, and never "Karen from Dover". LinkedIn says it doesn't share members' personal data with site owners. If somebody sells you a trick around that, walk away.

It also doesn't track everybody. It works by matching visitors to LinkedIn accounts with cookies. People without LinkedIn, or who said no to cookies, aren't in there. Treat the numbers as a good sample.

## Before you start

You need three things, and it's worth finding them first:

1. **Access to Campaign Manager,** with an ad account. You don't need a running ad to install the tag.
2. **A way to edit your website's footer,** or a tag manager such as Google Tag Manager. If your site was built by someone else, this is the moment to write to them.
3. **A list of pages it must stay off.** LinkedIn doesn't allow the tag on pages that collect or show sensitive data, such as personal health or financial details. A company homepage is fine. A patient login page isn't.

```callout
**Ask about cookies before you paste.** Depending on where you and your visitors are, privacy law such as GDPR may mean you need permission before a tag like this runs. If you have a cookie banner, put the Insight Tag behind the "marketing" choice. Check with whoever looks after privacy at your company. This is a good question for a lawyer and a bad one for a blog.
```

## How to install the Insight Tag

![The path from Campaign Manager to an active Insight Tag: open Signals manager, copy the code, paste it in the footer, check the status](/assets/blog/linkedin-pixel/setup.svg)

### Option 1: Paste it yourself

1. Go to your ad account in Campaign Manager.
2. Click **Measure** in the left menu, then **Signals manager**.
3. Click **Insight Tag**. If you haven't made one yet, find it in the **Sources catalog** on the same page and create it.
4. Open **I will install the tag myself**, and click the code to copy it.
5. Paste it into your site's shared footer, right before the closing `</body>` tag. That puts it on every page at once.
6. Save, and publish your site.

LinkedIn warns about one boring thing here: quotation marks. If you paste the code into a document or an email first, straight quotes can turn into curly ones, and the tag stops working. Copy it straight from LinkedIn to your site.

You may see older guides, and even some LinkedIn pages, that say **Analyze** or **Data** in place of **Measure**. The menu has moved around. Look for Signals manager.

### Option 2: Use a tag manager

If your site already has Google Tag Manager, use it. You won't need to touch the code, and your cookie banner is probably connected to it.

1. In the Insight Tag page, choose the tag manager option and copy your **partner ID**.
2. In your tag manager, add the LinkedIn Insight Tag and paste the partner ID.
3. Set it to run on all pages, except the ones on your "stay off" list, and only after consent.
4. Publish.

LinkedIn lists Google, Tealium, Adobe, Ensighten and Floodlight as tag managers it works with.

**Pick one option.** With both, the same tag runs twice on every page, and you'll spend an afternoon wondering why.

### Option 3: Send it to your developer

There's a choice for that as well, right next to the first one. Add one line of your own: "On all pages except the login and the application form, after cookie consent, please. Tell me when it's live and I'll check it."

## Check that it works

Open your own website in a new tab, accept the cookies, and click around a little. Then go back to **Measure**, **Signals manager**, **Insight Tag**, and look at the status:

```graphic
kind: rows
# What the status is telling you
Signal in the past seven days | [+ Active] | You're done. Go and have lunch
Nothing for over seven days | [= No recent activity] | Did someone rebuild the site?
Nothing received, ever | [- Unverified] | Wait a day, then check the code
```

It can take up to 24 hours. If it's still **Unverified** tomorrow, go through these in order:

- Did you publish the site, or only save it?
- Is the whole code there, first line to last?
- Are the quotes straight?
- Did your cookie banner block it, because you clicked "Reject" on your own site? It happens to everyone once.

Look at the status again whenever your website gets a redesign. A tag that vanished in March and was noticed in June is a very common story.

## Count your first conversion

A conversion is the thing you want a visitor to do. Start with **one**. For Tilda, it's booking a demo.

1. In Campaign Manager, click **Measure**, then **Conversion tracking**.
2. Click **Create conversion** and choose **Website conversion**.
3. Give it a name you'll understand in a year. "Demo booked, thank-you page" is good. "Test 2" isn't.
4. Choose a category, such as Lead, and a value.
5. Set how many days after a click or a view should still count.
6. Choose how to track it, pick the ads it belongs to, and click **Create**.

For step 6, you've got two easy choices:

- **Website actions.** LinkedIn has already noticed the buttons and pages on your site. Tick the one you want. There's no code.
- **Page load.** Give it the address people land on **after** they've booked, such as `/demo/thank-you`. This is the one I'd use when you have such a page, because nobody gets there by accident.

**What value should you enter?** LinkedIn advises against leaving it empty. Do a rough sum. One in five of Tilda's demos becomes a customer, and a customer brings in $2,000 in the first year. So a booked demo is worth about $400. It doesn't have to be perfect. It has to be the same every month.

Then turn on **enhanced conversion tracking** if it isn't already on. It's in **Manage Insight Tag**, under **Settings**. It lets the tag use first-party cookies, and LinkedIn says you may lose some conversions without it.

## Build an audience from your visitors

Now the part you installed it early for.

1. Click **Plan**, then **Audiences**.
2. Click **Create audience**, then **Matched Audience**, then **Website**.
3. Name it, and choose the time range, such as the past 30 days.
4. Choose the pages or buttons that count.
5. Click **Agree & create**.

Two numbers matter here. The audience needs at least **300 matched LinkedIn accounts** before you can use it. And it starts **empty on the day you make it**, even if the tag has been on your site for a year. Choose 30 days today, and it takes 30 days to be complete.

So make your audiences now, all of them, and let them fill up while you do something else. Tilda makes three:

| Audience | Pages | What they'd see |
|---|---|---|
| Curious | Any blog page | A checklist for updating a handbook |
| Serious | Pricing or a product page | A two-minute look at the product |
| Already booked | The thank-you page | Nothing. She **leaves them out** of the ads |

That last one saves money from the first day. Nothing says "we don't know you" like an ad asking you to book the demo you had on Tuesday.

If your site is small, don't cut it too fine. With 3,000 visits a month, "everyone, past 90 days" might reach 300. "People who read the page about parental leave twice" never will.

## Read the results like a grown-up

After six weeks, Tilda has this:

| Ad | Clicks | Demos booked | Customers |
|---|---|---|---|
| "The handbook nobody reads" | 310 | 2 | 0 |
| "New leave rules: is yours out of date?" | 140 | 7 | 2 |

By clicks, the first ad wins easily. The Insight Tag filled in the third column, and it changed her mind.

But look at the fourth. The tag can't see it. It knows a demo was booked, and it has no idea what happened on the call. For that, you need to match the demos to your sales records, and the simplest way is a "Where did this come from?" field that somebody fills in every time.

## What to do with the people who raise a hand

A pixel is good at finding interest. It isn't good at answering an email.

When a demo comes in, somebody should reply that day, and the ad that brought it should be written on the deal. Any CRM can do it. Ours is [Omniscient](/). Emails and calls with that person then collect on the deal by themselves, so in three months you can see which ads led to customers.

It also has [its own way to spot visitors](/product/prospecting/): it matches some website visits to **companies**, on our Pro and Enterprise plans, so you can see that a firm came back four times this week. That's different from the Insight Tag. It won't build LinkedIn audiences or count your ad conversions, so if you advertise on LinkedIn, you still want the tag.

![Companies that visited a website, listed in Omniscient with pages viewed and number of visits](/assets/blog/product/website-visitors.webp "Matched to companies, so a salesperson can follow up. No personal names")

## If you only have 20 minutes

Do these four, and leave the rest for later:

1. Install the tag, behind the cookie banner.
2. Check it says Active tomorrow.
3. Create one conversion on your thank-you page.
4. Create one audience: all visitors, 90 days.

In three months you'll be glad you did. It's the closest thing in advertising to planting a tree.

```faq
Q: What is the LinkedIn pixel?
A: It's the common name for the LinkedIn Insight Tag, a small piece of code on your website. It counts conversions from LinkedIn ads, builds retargeting audiences and gives you general information about the kinds of people who visit.
Q: Is the LinkedIn Insight Tag free?
A: Yes. The tag and its information about your visitors are free. You pay for ads if you decide to run them.
Q: How long does the LinkedIn Insight Tag take to work?
A: From a few minutes to 24 hours after someone visits a page with the tag on it. A retargeting audience takes longer, because it starts empty and needs at least 300 matched LinkedIn accounts.
Q: Can I see which people visited my website?
A: No. You see groups, such as job titles, industries and companies. LinkedIn doesn't share the names of individual visitors with you.
Q: Does the Insight Tag slow down my website?
A: LinkedIn says it loads alongside the rest of the page and shouldn't slow it down. If speed matters a lot to you, test your page before and after.
```

```cta
See which ads turn into customers, with every email and call on the deal. Try Omniscient free.
```
