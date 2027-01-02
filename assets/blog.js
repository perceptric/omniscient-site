// Blog pages (tools/blog.mjs): product shots play once in view, the contents follow the reading position, and the
// index filters by topic. No library. Without JavaScript every post shows and every shot shows its end state.
(function () {
  // Product shots: the same "in" class product.js adds, so home.css plays each shot once.
  var shots = document.querySelectorAll("[data-anim]");
  if (!("IntersectionObserver" in window)) {
    shots.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add("in");
        io.unobserve(e.target);
      });
    }, { threshold: 0.12 });
    shots.forEach(function (el) { io.observe(el); });
  }
})();

(function () {
  // Contents: the section being read is marked in the side list. A list's numbered tools show under its heading
  // while that section is read, and the side list scrolls to keep the marked line in view.
  var toc = document.querySelector(".bl-toc");
  var links = Array.prototype.slice.call(document.querySelectorAll(".bl-toc a[href^='#']"));
  if (!toc || !links.length) return;
  var heads = links.map(function (a) { return document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1))); });
  var groups = Array.prototype.slice.call(toc.querySelectorAll(".bl-toc__has"));
  var current = -1;
  var ticking = false;
  function keepInView(a) {
    if (toc.scrollHeight <= toc.clientHeight) return;
    var box = toc.getBoundingClientRect();
    var r = a.getBoundingClientRect();
    if (r.top < box.top + 8) toc.scrollTop -= box.top + 8 - r.top;
    else if (r.bottom > box.bottom - 8) toc.scrollTop += r.bottom - box.bottom + 8;
  }
  function update() {
    ticking = false;
    // Just below where a contents jump lands a heading (base.css scroll-padding-top: header + 16px).
    var line = (parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 80) + 24;
    var i = -1;
    for (var k = 0; k < heads.length; k++) {
      if (heads[k] && heads[k].getBoundingClientRect().top <= line) i = k;
    }
    if (i === current) return;
    if (current > -1) links[current].removeAttribute("aria-current");
    if (i > -1) links[i].setAttribute("aria-current", "true");
    current = i;
    groups.forEach(function (g) { g.classList.toggle("is-open", i > -1 && g.contains(links[i])); });
    if (i > -1) keepInView(links[i]);
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(update); }
  }, { passive: true });
  update();
})();

(function () {
  // Index: filter the cards by topic. ?topic=crm opens on that topic.
  var filter = document.querySelector(".bl-filter");
  if (!filter) return;
  var buttons = Array.prototype.slice.call(filter.querySelectorAll("[data-topic]"));
  var cards = Array.prototype.slice.call(document.querySelectorAll(".bl-cards .bl-card"));
  var empty = document.querySelector(".bl-empty");
  function show(topic, push) {
    if (!buttons.some(function (b) { return b.getAttribute("data-topic") === topic; })) topic = "all";
    var shown = 0;
    buttons.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-topic") === topic ? "true" : "false"); });
    cards.forEach(function (c) {
      var on = topic === "all" || c.getAttribute("data-topic") === topic;
      c.hidden = !on;
      if (on) shown++;
    });
    if (empty) empty.hidden = shown > 0;
    if (push && window.history && history.replaceState) {
      var url = topic === "all" ? location.pathname : location.pathname + "?topic=" + encodeURIComponent(topic);
      history.replaceState(null, "", url);
    }
  }
  buttons.forEach(function (b) {
    b.addEventListener("click", function () { show(b.getAttribute("data-topic"), true); });
  });
  var match = /[?&]topic=([^&#]+)/.exec(location.search);
  if (match) show(decodeURIComponent(match[1]).toLowerCase(), false);
})();

(function () {
  // Comparison table: hide the rows where both tools have the same mark.
  Array.prototype.forEach.call(document.querySelectorAll(".bl-mx"), function (box) {
    var button = box.querySelector(".bl-mx__diff");
    if (!button || !box.querySelector("tr[data-same]")) return;
    button.hidden = false;
    button.addEventListener("click", function () {
      button.setAttribute("aria-pressed", box.classList.toggle("is-diff") ? "true" : "false");
    });
  });
})();

(function () {
  // Price calculator. The same sum as monthly() in tools/blog/compare.mjs.
  function money(n) { return "$" + Math.round(n).toLocaleString("en-US"); }
  Array.prototype.forEach.call(document.querySelectorAll(".bl-cost"), function (box) {
    var people = box.querySelector("[data-people]"), agents = box.querySelector("[data-agents]");
    var rows = Array.prototype.slice.call(box.querySelectorAll("li"));
    var team = box.querySelector(".bl-cost__for b");
    function num(el, k) { return Number(el.getAttribute("data-" + k)) || 0; }
    function update() {
      var p = Number(people.value), everyone = agents.value === agents.max, top = 1;
      // when everyone used the agent before the team changed size, everyone still does
      agents.max = p;
      if (everyone) agents.value = p;
      var a = Number(agents.value);
      people.parentNode.querySelector("output").textContent = p;
      agents.parentNode.querySelector("output").textContent = a;
      team.textContent = p;
      var sums = rows.map(function (li) {
        var ask = li.getAttribute("data-ask"), max = num(li, "max"), sum;
        if (ask) {
          var typed = Number(li.querySelector("input").value);
          sum = typed > 0 ? typed * (ask === "each" ? p : 1) : -1;
        } else sum = max && p > max ? -1 : num(li, "base") + num(li, "each") * Math.max(0, p - num(li, "incl")) + num(li, "agent") * a;
        top = Math.max(top, sum);
        return sum;
      });
      rows.forEach(function (li, i) {
        var on = sums[i] >= 0;
        li.classList.toggle("is-off", !on);
        li.querySelector(".bl-cost__p b").textContent = on ? money(sums[i]) : li.getAttribute("data-ask") ? "Add a price" : "Up to " + num(li, "max") + (num(li, "max") === 1 ? " person" : " people");
        li.querySelector(".bl-cost__p small").textContent = on ? "a month, " + money(sums[i] * 12 + num(li, "once")) + " in year one" : "";
        li.querySelector(".bl-cost__b i").style.width = on ? Math.max(1, sums[i] / top * 100) + "%" : "0";
      });
    }
    box.querySelector(".bl-cost__in").hidden = false;
    box.addEventListener("input", update);
    update();
  });
})();
