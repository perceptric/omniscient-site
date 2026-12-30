/* Affiliate links: tryomniscient.com/<any page>?ref=sam&src=newsletter. consent.js loads this file when a page opens with ?ref=.
   After "Accept" the app sets a 90-day cookie that names the affiliate, which only its server reads. Until then nothing is
   stored: ref and src travel along in the links on the page, so the affiliate still gets credit in the same visit. */
(function () {
  var APP = window.omniApp || "https://app.tryomniscient.com";
  var q = new URLSearchParams(location.search), ref = (q.get("ref") || "").trim(), saved = false;
  if (!ref) return;

  // Where the visitor came from: ?src= when the affiliate set one, else the website they were on.
  function came() {
    try {
      var h = new URL(document.referrer).hostname.replace(/^www\./, "");
      return h === location.hostname.replace(/^www\./, "") ? "" : h;
    } catch (e) { return ""; }
  }
  var src = (q.get("src") || came()).slice(0, 60);

  function send(keep, count, left) {
    fetch(APP + "/api/affiliates/click", {
      method: "POST", credentials: "include", keepalive: true,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ref: ref, src: src, keep: keep, count: count })
    }).then(function (r) {
      if (r.status >= 500) throw 0;
      return r.json();
    }).then(function (d) { if (d.ok && keep === "days") saved = true; })
      .catch(function () { if (left) setTimeout(function () { send(keep, count, left - 1); }, 1500); });
  }

  // Forms that send people to sign up add this to the address (web.js, omni.js).
  window.omniRef = function () { return saved ? "" : "&ref=" + encodeURIComponent(ref) + (src ? "&src=" + encodeURIComponent(src) : ""); };

  function carry(e) {
    var a = !saved && e.target.closest && e.target.closest("a[href]");
    if (!a) return;
    var u;
    try { u = new URL(a.href, location.href); } catch (x) { return; }
    if (u.origin !== location.origin && u.origin !== APP) return;
    if (u.origin === location.origin && u.pathname === location.pathname && u.hash) return;
    if (u.searchParams.has("ref")) return;
    u.searchParams.set("ref", ref);
    if (src) u.searchParams.set("src", src);
    a.href = u.href;
  }
  // Before the click lands, so a new tab gets the address too.
  ["pointerdown", "click", "keydown"].forEach(function (t) { document.addEventListener(t, carry, true); });

  var consent = window.omniConsent;
  if (consent.get() === "accepted") send("days", true, 2);
  else {
    send("no", true, 2);
    consent.on(function (c) { if (c === "accepted") send("days", false, 2); });
  }
})();
