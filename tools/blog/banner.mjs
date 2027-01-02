// The Omniscient banner: a title, one line, the button, and a line figure that moves. It's what ```cta, ```banner and
// Omniscient's own ```try block render to. The figures are in assets/web-figures.js and play from assets/blog-banner.js.

// Each figure shows one thing Omniscient does, with the words that go with it when a post brings none.
export const FIGURES = {
  leads: ["Find your next customers in minutes", "Describe who you sell to in one sentence, and Otto builds the list with verified work emails."],
  outbox: ["Write it once, and every follow-up goes out on time", "Your emails go from your own mailbox and stop as soon as someone replies."],
  bubbles: ["Ask your CRM anything", "Otto reads your emails, calls and deals, then answers with the customer's own words."],
  capture: ["Save anyone from LinkedIn in one click", "The Chrome extension opens their record beside the page and looks up their work email for you."],
};

// The figure that fits a post, from the words in its address. First match wins.
const FITS = [
  ["capture", /linkedin|chrome|extension|sales-navigator|dripify|expandi|heyreach|folk/],
  ["outbox", /email|outreach|sequence|follow-up|gmail|outlook|mailbox|deliverab|smartlead|instantly|lemlist/],
  ["bubbles", /(^|-)ai(-|$)|agent|notes|meeting|call|forecast|deal|chatgpt|claude/],
];

// A post's second banner takes the next figure, so the same one is never drawn twice.
export function figureFor(slug, used) {
  const names = Object.keys(FIGURES), first = FITS.find(([, re]) => re.test(slug))?.[0] || "leads";
  return [first, ...names].find((n) => !used.includes(n)) || first;
}

export function banner({ figure, title, line = "", label = "Start free", href }, esc) {
  return `<aside class="bl-ban" aria-label="Try Omniscient"><div class="bl-ban__text"><p class="bl-ban__title">${title}</p>${line ? `<p class="bl-ban__line">${line}</p>` : ""}<div class="bl-ban__row"><a class="btn btn--white btn--lg" href="${esc(href)}">${esc(label)} <span class="nudge" aria-hidden="true">→</span></a><span class="bl-ban__note">Free to start. No credit card required.</span></div></div><div class="bl-ban__fig" data-figure="${figure}" aria-hidden="true"></div></aside>`;
}
