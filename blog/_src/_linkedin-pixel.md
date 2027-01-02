---
title: "LinkedIn Pixel: How to Set Up the Insight Tag (2027)"
slug: linkedin-pixel
target_keyword: "linkedin pixel"
meta_description: "Set up the LinkedIn pixel, now called the Insight Tag, in about 20 minutes. Install it, check it works, track a conversion and build an audience of visitors."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Install LinkedIn's Insight Tag, confirm it's working, count one conversion and start building a retargeting audience."
---

# LinkedIn Pixel: How to Set Up the Insight Tag (2027)

The LinkedIn pixel shows you which of your LinkedIn ads bring real leads, and it lets you show ads to people who've already visited your website. In LinkedIn's ad manager it's called the **Insight Tag**, so that's the name to look for.

This guide takes you through the setup: installing the tag, checking that it works, tracking your first conversion and building an audience. It's a good idea to do this early, even if your first ad is two months away, because LinkedIn only starts collecting visitors from the day you set it up.

**The LinkedIn pixel is a small piece of code called the LinkedIn Insight Tag. To set it up, open Campaign Manager, go to Measure, then Signals manager, click Insight Tag, copy the code and paste it in your website's footer, or use a tag manager. It can take up to 24 hours to show as Active. It then counts conversions, builds retargeting audiences and shows what kinds of people visit your site.**

The examples follow a company that sells software for keeping employee handbooks up to date. Its website gets about 3,000 visits a month, and it wants to know which LinkedIn ads bring people who book a demo.

## What the Insight Tag does for you

| What it does | The question it answers | Do you need to run ads? |
|---|---|---|
| Counts conversions | "Did that ad bring a demo, or only clicks?" | Yes |
| Retargets visitors | "Can we show an ad to people who read our pricing page?" | Yes |
| Shows who visits | "Are these HR managers, or students?" | No, this part is free |

A conversion is an action you want visitors to take, such as booking a demo. Retargeting means showing ads to people who've already been to your site.

There are two limits to keep in mind:

- **It doesn't show you individual people.** You'll see groups, such as job titles, industries and companies. LinkedIn says it doesn't share members' personal data with site owners.
- **It doesn't count every visitor.** The tag matches visitors to LinkedIn accounts with cookies. People without a LinkedIn account, or who declined cookies, aren't included, so treat the numbers as a sample.

## Before you start

It helps to have these three things ready:

1. **Access to Campaign Manager,** with an ad account. You don't need a running ad to install the tag.
2. **A way to edit your website's footer,** or a tag manager such as Google Tag Manager. If someone else built your site, get in touch with them now so you aren't waiting later.
3. **A list of pages to leave out.** LinkedIn doesn't allow the tag on pages that collect or show sensitive data, such as personal health or financial details. For example, a company homepage is fine, but a patient login page isn't.

```callout
**Check your cookie rules before you add the tag.** Depending on where you and your visitors are, privacy law such as GDPR may mean you need permission before a tag like this runs. If you have a cookie banner, put the Insight Tag behind the "marketing" choice. Check with whoever looks after privacy at your company, or with a lawyer, since the rules differ by country.
```

## How to install the Insight Tag

![The path from Campaign Manager to an active Insight Tag: open Signals manager, copy the code, paste it in the footer, check the status](/assets/blog/linkedin-pixel/setup.svg)

### Option 1: Paste it yourself

1. Go to your ad account in Campaign Manager.
2. Click **Measure** in the left menu, then **Signals manager**.
3. Click **Insight Tag**. If you haven't made one yet, find it in the **Sources catalog** on the same page and create it.
4. Open the option to install the tag yourself, and click the code to copy it.
5. Paste it into your site's shared footer, right before the closing `</body>` tag. That puts it on every page at once.
6. Save, and publish your site.

Copy the code straight from LinkedIn to your site. If you paste it into a document or an email first, straight quotation marks can turn into curly ones, and LinkedIn warns that this stops the tag from working.

Some guides, and even some LinkedIn pages, say **Analyze** or **Data** in place of **Measure**. The menu name has changed over time, so look for Signals manager.

### Option 2: Use a tag manager

If your site already has Google Tag Manager, this is usually the easier route. You won't need to edit your site's code, and your cookie banner may already be connected to it.

1. In the Insight Tag page, choose the tag manager option and copy your **partner ID**.
2. In your tag manager, add the LinkedIn Insight Tag and paste the partner ID.
3. Set it to run on all pages, except the ones on your list of pages to leave out, and only after consent.
4. Publish.

LinkedIn lists Google, Tealium, Adobe, Ensighten and Floodlight as tag managers it works with.

**Choose only one of these options.** If you use both, the same tag runs twice on every page, which makes your numbers harder to trust.

### Option 3: Send it to your developer

Next to the first option, there's also a choice to send the code to a developer. It's helpful to add a short note of your own: "Please add this to all pages except the login and the application form, and run it after cookie consent. Let me know when it's live so we can check it."

## Check that it works

Open your own website in a new tab, accept the cookies and visit a few pages. Then go back to **Measure**, **Signals manager**, **Insight Tag**, and look at the status:

```graphic
kind: rows
# What each status means
Signal in the past seven days | [+ Active] | The tag is working
Nothing for over seven days | [= No recent activity] | Check whether the site has changed
Nothing received, ever | [- Unverified] | Wait a day, then check the code
```

It can take up to 24 hours. If the tag is still **Unverified** after that, go through these questions in order:

- Did you publish the site after saving it?
- Is the whole code there, from the first line to the last?
- Are the quotation marks straight?
- Did your cookie banner block it, because you declined cookies on your own site?

Check the status again whenever your website is redesigned. It's easy to lose the tag during a rebuild, and any visits in the meantime aren't recorded.

## Count your first conversion

Start with **one** conversion, so the setup is simple and the results are easy to read. For the handbook software company, that's booking a demo.

1. In Campaign Manager, click **Measure**, then **Conversion tracking**.
2. Click **Create conversion** and choose **Website conversion**.
3. Give it a name you'll still understand in a year, such as "Demo booked, thank-you page".
4. Choose a category, such as Lead, and a value.
5. Set how many days after a click or a view should still count.
6. Choose how to track it, pick the ads it belongs to, and click **Create**.

For step 6, there are two simple choices:

- **Website actions.** LinkedIn lists the buttons and pages it has already found on your site, and you tick the one you want. There's no code.
- **Page load.** You enter the address people reach **after** they've booked, such as `/demo/thank-you`. If you have a page like this, it's the better choice, because people normally only see it once they've finished.

**What value should you enter?** LinkedIn advises against leaving it empty, and a rough estimate is fine. In the example, one in five demos becomes a customer, and a customer brings in $2,000 in the first year. So a booked demo is worth about $400. Use the same value every month, because that lets you compare results over time.

Next, turn on **enhanced conversion tracking** if it isn't already on. It's in **Manage Insight Tag**, under **Settings**. It lets the tag use first-party cookies, which are set by your own site, and LinkedIn says you may lose some conversions without it.

## Build an audience from your visitors

1. Click **Plan**, then **Audiences**.
2. Click **Create audience**, then **Matched Audience**, then **Website**.
3. Name it, and choose the time range, such as the past 30 days.
4. Choose the pages or buttons that count.
5. Click **Agree & create**.

Two rules affect your timing. The audience needs at least **300 matched LinkedIn accounts** before you can use it. It also starts **empty on the day you make it**, even if the tag has been on your site for a year. If you choose 30 days today, it takes 30 days to be complete.

For that reason, it's worth creating your audiences now so they can fill up before you need them. Here are three to start with:

| Audience | Pages | What they'd see |
|---|---|---|
| Early interest | Any blog page | A checklist for updating a handbook |
| Close to buying | Pricing or a product page | A two-minute look at the product |
| Already booked | The thank-you page | No ads. You **leave them out** of the campaign |

The third audience helps from the first day, because you stop paying to show a demo ad to people who've already booked one.

If your site is small, keep your audiences broad. With 3,000 visits a month, "everyone, past 90 days" might reach 300 matched accounts. A narrow group, such as people who read one page twice, is unlikely to.

## Read the results

Here's what the handbook company's results could look like after six weeks:

| Ad | Clicks | Demos booked | Customers |
|---|---|---|---|
| "A simpler way to update your handbook" | 310 | 2 | 0 |
| "New leave rules: is yours out of date?" | 140 | 7 | 2 |

The first ad gets more than twice as many clicks, but the second one brings more demos. You can only see that because the Insight Tag fills in the third column. In this case, it makes sense to move more of the budget to the second ad.

The tag can't fill in the last column. It knows that a demo was booked, but it can't see what happened after the call. For that, match the demos to your sales records. The simplest way is a "Where did this come from?" field that your team fills in for every new deal.

## Follow up on the leads you get

The tag finds interest, and your team does the rest. When a demo request comes in, try to reply the same day and note the ad that brought it on the deal. Any CRM can store that.

### How to do this in Omniscient

[Omniscient](/) is an agentic CRM: it stores your people, companies and deals, and it has an AI agent called Otto for jobs such as writing call notes. These features pick up where the Insight Tag stops.

**Keep the ad on the lead.** In the capture settings, press the plus sign beside Forms and make a "Book a demo" form with Work email, Name, Company and "How can we help?". Embed it on your demo page, and end your ad's link with tags such as `utm_source=linkedin` and `utm_campaign=handbook-audit`. When an HR manager fills it in, Omniscient creates the person and the company, and the source and campaign stay on the person. In three months, you can filter your people by source and open the deals of everyone who came from that campaign.

![The New form window in Omniscient with a title, a source, tick boxes for work email, name, company and a question, and a thank-you message](/assets/blog/product/new-form.webp "The form for a demo page, with a Source that's saved on every person who fills it in")

**Give each request an owner.** On the same page, set Owners to "Take turns" and pick the salespeople who handle demos. The next request goes to the next person, who gets an email naming the lead and the form. That makes a same-day reply much easier.

![Omniscient's capture settings with owners set to Take turns, three people selected, and a website demo request form with 128 submissions](/assets/blog/product/lead-capture.webp "Demo requests shared out between three people, with a count for each form")

**See which companies visited.** You add a second small script to your site, either directly or through Google Tag Manager. The Visitors screen then lists the companies it could identify, with the pages viewed and the number of visits. A company is marked Hot when it came in the last 30 days and matches your ideal customer, and visits to pricing and demo pages rank first. Press "Find buyers" on a company, and it finds up to 3 people there, such as the head of HR.

![The Visitors screen in Omniscient with five companies, including Brightline Freight with 14 pages viewed in 4 visits](/assets/blog/product/website-visitors.webp "Companies that visited the site, which you can compare with the accounts your LinkedIn ads target")

It names companies and never the individual visitors. It also doesn't build LinkedIn audiences or send conversions to Campaign Manager, so you'd still need the Insight Tag for your ads. Forms come with [Starter, at $19 a month](/pricing/) for the whole team, and [website visitors](/product/prospecting/) need Growth, at $69.

## If you only have 20 minutes

These four steps give you the most value first, and you can leave the rest for later:

1. Install the tag, behind the cookie banner.
2. Check that it says Active tomorrow.
3. Create one conversion on your thank-you page.
4. Create one audience: all visitors, 90 days.

By the time you're ready to run your next ad, you'll have an audience to show it to and a way to measure the result. We hope the setup goes smoothly.

```faq
Q: What is the LinkedIn pixel?
A: It's the common name for the LinkedIn Insight Tag, a small piece of code on your website. It counts conversions from LinkedIn ads, builds retargeting audiences and gives you general information about the kinds of people who visit.
Q: Is the LinkedIn Insight Tag free?
A: Yes. The tag and its information about your visitors are free. You pay for ads if you decide to run them.
Q: How long does the LinkedIn Insight Tag take to work?
A: From a few minutes to 24 hours after someone visits a page with the tag on it. A retargeting audience takes longer, because it starts empty and needs at least 300 matched LinkedIn accounts.
Q: Can you see which people visited your website?
A: No. You see groups, such as job titles, industries and companies. LinkedIn doesn't share the names of individual visitors with you.
Q: Does the Insight Tag slow down your website?
A: LinkedIn says it loads alongside the rest of the page and shouldn't slow it down. If speed matters a lot to you, test your page before and after.
```

```cta
See which ads turn into customers, with the source on each person and their emails on the deal. Try Omniscient free.
```
