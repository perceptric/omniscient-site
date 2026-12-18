/* Motion for the shared page parts (assets/arrow.css, markup from tools/pages/arrow.py).
   The tab section pins on wide screens and the scroll picks the tab; on phones, with reduced motion, or with ?flat
   in the address, every tab stacks and its scene plays when it scrolls in. Also the pricing switch, seat steppers
   and add-ons, the bento reveal, and the closing panel's terminal. */
(function () {
  var doc = document.documentElement;
  doc.classList.add("js");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var wide = window.matchMedia("(min-width: 901px)");
  var flat = /[?&#]flat\b/.test(location.search + location.hash);
  if (flat) doc.classList.add("ax-flat");
  function all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function seen(el, fn, margin) {
    if (!("IntersectionObserver" in window)) { fn(el); return; }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); fn(e.target); } });
    }, { rootMargin: margin || "0px 0px -12% 0px" });
    io.observe(el);
  }

  /* ---------------------------------------------------------------- the tab section */
  all("[data-axt]").forEach(function (sec) {
    var copies = all(".axt-copy", sec), arts = all(".axt-art", sec), bars = all(".axt-prog button", sec);
    var scenes = arts.map(function (a) { return a.querySelector(".fd-sc"); });
    var n = copies.length, cur = -1, pinned = false, ticking = false;
    var header = document.querySelector(".nav, header");

    function show(i) {
      if (i === cur) return;
      cur = i;
      for (var k = 0; k < n; k++) {
        var on = k === i;
        copies[k].classList.toggle("is-on", on); arts[k].classList.toggle("is-on", on);
        copies[k].classList.toggle("is-past", k < i); arts[k].classList.toggle("is-past", k < i);
        if (scenes[k]) scenes[k].classList.toggle("is-on", on);
        if (bars[k]) bars[k].setAttribute("aria-current", on ? "true" : "false");
      }
    }
    function measure() {
      var top = header ? Math.round(header.getBoundingClientRect().height) : 64;
      sec.style.setProperty("--axt-top", Math.max(56, Math.min(top, 96)) + "px");
      return top;
    }
    function progress() {
      var r = sec.getBoundingClientRect(), stick = sec.querySelector(".axt-stick");
      var range = sec.offsetHeight - stick.offsetHeight;
      var top = parseFloat(getComputedStyle(sec).getPropertyValue("--axt-top")) || 64;
      return range > 0 ? Math.min(1, Math.max(0, (top - r.top) / range)) : 0;
    }
    function frame() {
      ticking = false;
      if (!pinned) return;
      var p = progress(), at = p * n;
      show(Math.min(n - 1, Math.floor(at)));
      bars.forEach(function (b, k) { b.querySelector("i").style.setProperty("--p", Math.min(1, Math.max(0, at - k)).toFixed(3)); });
    }
    function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
    function mode() {
      var pin = wide.matches && !reduce.matches && !flat && n > 1;
      if (pin === pinned && cur !== -1) return;
      pinned = pin;
      sec.classList.toggle("is-pin", pin);
      cur = -1;
      if (pin) { measure(); frame(); return; }
      /* stacked: every copy and window shows; each scene plays once it scrolls in */
      for (var k = 0; k < n; k++) {
        copies[k].classList.add("is-on"); arts[k].classList.add("is-on");
        copies[k].classList.remove("is-past"); arts[k].classList.remove("is-past");
        if (scenes[k]) seen(arts[k], function (a) { var s = a.querySelector(".fd-sc"); if (s) s.classList.add("is-on"); }, "0px 0px -20% 0px");
      }
    }
    bars.forEach(function (b, k) {
      b.addEventListener("click", function () {
        if (!pinned) { var row = sec.querySelector("#tab-" + (k + 1)); if (row) row.scrollIntoView({ behavior: "smooth" }); return; }
        var stick = sec.querySelector(".axt-stick");
        var range = sec.offsetHeight - stick.offsetHeight;
        var top = parseFloat(getComputedStyle(sec).getPropertyValue("--axt-top")) || 64;
        var y = window.scrollY + sec.getBoundingClientRect().top - top + range * (k + 0.15) / n;
        window.scrollTo({ top: y, behavior: reduce.matches ? "auto" : "smooth" });
      });
    });
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", function () { measure(); mode(); onScroll(); });
    if (wide.addEventListener) { wide.addEventListener("change", mode); reduce.addEventListener("change", mode); }
    mode();
  });

  /* ---------------------------------------------------------------- the teams section: tabs on click and arrow keys */
  all("[data-axi]").forEach(function (sec) {
    var tabs = all('[role="tab"]', sec), panes = all('[role="tabpanel"]', sec), cur = 0, live = false;
    function play(p) {
      var sc = p.querySelector(".fd-sc");
      if (!sc) return;
      sc.classList.remove("is-on"); void sc.offsetWidth; sc.classList.add("is-on");
    }
    function pick(i, focus) {
      if (i === cur) { if (focus) tabs[i].focus(); return; }
      cur = i;
      tabs.forEach(function (t, k) {
        var on = k === i;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
        panes[k].classList.toggle("is-on", on);
        panes[k].classList.remove("is-in");
        /* a playing scene sets visibility: visible, so stop it in every pane that is not picked */
        var sc = panes[k].querySelector(".fd-sc");
        if (sc && !on) sc.classList.remove("is-on");
      });
      var p = panes[i];
      void p.offsetWidth;
      if (!reduce.matches) p.classList.add("is-in");
      play(p);
      if (focus) tabs[i].focus();
    }
    tabs.forEach(function (t, k) {
      t.addEventListener("click", function () { pick(k, false); });
      t.addEventListener("keydown", function (e) {
        var n = tabs.length, to = null;
        if (e.key === "ArrowRight" || e.key === "ArrowDown") to = (k + 1) % n;
        else if (e.key === "ArrowLeft" || e.key === "ArrowUp") to = (k - 1 + n) % n;
        else if (e.key === "Home") to = 0;
        else if (e.key === "End") to = n - 1;
        if (to === null) return;
        e.preventDefault();
        pick(to, true);
      });
    });
    /* the first team's scene plays once the section scrolls in */
    seen(sec.querySelector(".axi-box"), function () { if (!live) { live = true; play(panes[cur]); } }, "0px 0px -20% 0px");
  });

  /* ---------------------------------------------------------------- reveal: bento cards, meters */
  all(".axb-card").forEach(function (c) { seen(c, function (el) { el.classList.add("in"); }); });

  /* ---------------------------------------------------------------- pricing */
  all(".axp").forEach(function (sec) {
    var cycle = "y";
    var cards = all(".axp-card", sec);
    function money(v) { return "$" + Math.round(v).toLocaleString("en-US"); }
    function total(card) {
      var seats = +card.dataset.seats, per = +card.dataset[cycle];
      var rec = card.querySelector(".axp-add input").checked ? 25 : 0;
      var sum = (per + rec) * seats, off = seats > 50 ? 0.2 : seats > 20 ? 0.1 : 0;
      card.querySelector(".axp-price b").textContent = "$" + per;
      card.querySelector(".axp-bill").textContent = cycle === "y" ? "Billed yearly" : "Billed monthly";
      card.querySelector(".axp-step output").textContent = seats;
      card.querySelector(".axp-total b").textContent = money(sum * (1 - off));
      card.querySelector(".axp-off").textContent = off ? Math.round(off * 100) + "% off for " + seats + " seats, " + money(sum * off) + " saved a month" : "";
    }
    all(".axp-cycle button", sec).forEach(function (b) {
      b.addEventListener("click", function () {
        cycle = b.dataset.cycle;
        all(".axp-cycle button", sec).forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
        cards.forEach(total);
      });
    });
    cards.forEach(function (card) {
      all(".axp-step button", card).forEach(function (b) {
        b.addEventListener("click", function () {
          card.dataset.seats = Math.max(1, Math.min(100, +card.dataset.seats + +b.dataset.d));
          total(card);
        });
      });
      card.querySelector(".axp-add input").addEventListener("change", function () { total(card); });
      total(card);
    });
  });

  /* ---------------------------------------------------------------- the closing panel's terminal */
  all("[data-axe]").forEach(function (box) {
    var lines = all(".axe-l", box);
    if (reduce.matches) { box.classList.add("done"); return; }
    seen(box, function () {
      var i = 0;
      (function next() {
        if (i >= lines.length) { box.classList.add("done"); return; }
        var l = lines[i++], text = l.querySelector("span:not(.axe-caret)");
        l.classList.add("on");
        var typed = text && (l.classList.contains("axe-l--cmd") || l.classList.contains("axe-l--you"));
        if (!typed) { setTimeout(next, 260); return; }
        var full = text.textContent, k = 0;
        text.textContent = "";
        (function type() {
          k += full.length > 60 ? 3 : 1;
          text.textContent = full.slice(0, k);
          if (k < full.length) setTimeout(type, 22); else setTimeout(next, 420);
        })();
      })();
    }, "0px 0px -25% 0px");
  });
})();
