/* Feature demo (styles in feature-demo.css, markup from tools/pages/demo.py).
   Each demo has one bar per scene.
   On wide screens the section pins while the page scrolls: scroll moves through the scenes and each bar fills with
   the scroll. A click on a bar scrolls to that scene's point.
   On phones (900px and under) it does not pin: once the demo is in view the first scene plays and its bar fills;
   when the bar is full the next scene starts, and after the last one it goes back to the first. Click a bar to jump
   to its scene. Hover or keyboard focus pauses the bar, scrolling away pauses it all.
   Reduced motion shows the last scene finished, never pins and never moves on its own. */
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var wide = window.matchMedia("(min-width: 901px)");
  var demos = document.querySelectorAll("[data-fd]");
  Array.prototype.forEach.call(demos, function (root) {
    var bars = Array.prototype.slice.call(root.querySelectorAll(".fd-bars button"));
    var scenes = Array.prototype.slice.call(root.querySelectorAll(".fd-sc"));
    var crumbs = Array.prototype.slice.call(root.querySelectorAll(".fd-crumb"));
    var n = scenes.length, cur = -1, seen = false, hover = false, focus = false, away = true;
    var pin = false, lock = -1, lockT = 0, raf = 0;
    if (!n) return;
    root.style.setProperty("--fd-n", n);

    function show(i) {
      if (i === cur) return;
      cur = i;
      for (var k = 0; k < n; k++) {
        var on = k === i;
        scenes[k].classList.toggle("is-on", on);
        if (crumbs[k]) crumbs[k].classList.toggle("is-on", on);
        bars[k].setAttribute("aria-selected", on ? "true" : "false");
        bars[k].setAttribute("tabindex", on ? "0" : "-1");
        bars[k].classList.toggle("is-past", k < i);
      }
    }
    function held() { root.classList.toggle("is-held", hover || focus || away); root.classList.toggle("is-away", away); }
    function still() { root.classList.toggle("is-still", reduce.matches); }

    /* ---------- pinned: scroll drives the scenes ---------- */
    function navH() {
      var nav = document.querySelector(".nav");
      return nav ? nav.getBoundingClientRect().height : 0;
    }
    function range() { return Math.max(1, root.offsetHeight - (window.innerHeight - navH())); }
    function progress() {
      var top = root.getBoundingClientRect().top;
      return Math.min(1, Math.max(0, (navH() - top) / range()));
    }
    function sync() {
      raf = 0;
      if (!pin) return;
      var p = progress() * n, i = Math.min(n - 1, Math.floor(p));
      if (lock >= 0) i = lock;
      for (var k = 0; k < n; k++) bars[k].style.setProperty("--fp", k < i ? 1 : k > i ? 0 : Math.min(1, Math.max(0, p - k)).toFixed(4));
      if (seen) show(i);
    }
    function onScroll() { if (pin && !raf) raf = requestAnimationFrame(sync); }
    function jump(k) {
      // scroll to the start of scene k; hold that scene while the page moves there
      var y = window.scrollY + root.getBoundingClientRect().top - navH() + (k / n) * range() + 2;
      lock = k; seen = true; show(k);
      clearTimeout(lockT);
      lockT = setTimeout(function () { lock = -1; sync(); }, 1100);
      window.scrollTo({ top: y, behavior: "smooth" });
    }
    function mode() {
      var want = wide.matches && !reduce.matches;
      if (want === pin) return;
      pin = want;
      root.style.setProperty("--fd-top", navH() + "px");
      root.classList.toggle("fd-pin", pin);
      if (!pin) bars.forEach(function (b) { b.style.removeProperty("--fp"); });
      // the bar that was filling starts again
      var c = cur; cur = -1; if (c >= 0) show(c);
      sync();
    }

    bars.forEach(function (b, k) {
      b.addEventListener("click", function () { if (pin) jump(k); else { seen = true; show(k); } });
      b.addEventListener("keydown", function (e) {
        var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (!d) return;
        e.preventDefault();
        var j = (cur + d + n) % n;
        if (pin) jump(j); else show(j);
        bars[j].focus({ preventScroll: true });
      });
      // the bar's fill ends: the next scene (not pinned)
      b.addEventListener("animationend", function (e) {
        if (e.animationName !== "fd-fill" || k !== cur || reduce.matches || pin) return;
        cur = -1; show((k + 1) % n);
      });
    });

    var fine = window.matchMedia("(hover: hover) and (pointer: fine)");
    root.addEventListener("pointerenter", function () { if (fine.matches) { hover = true; held(); } });
    root.addEventListener("pointerleave", function () { hover = false; held(); });
    // keyboard focus pauses it; a click does not
    root.addEventListener("focusin", function (e) { focus = !!(e.target.matches && e.target.matches(":focus-visible")); held(); });
    root.addEventListener("focusout", function () { focus = false; held(); });

    function start() {
      if (seen) return;
      seen = true;
      if (pin) sync(); else show(reduce.matches ? n - 1 : 0);
    }
    still();
    function change() { still(); mode(); if (reduce.matches && seen) show(n - 1); }
    if (reduce.addEventListener) { reduce.addEventListener("change", change); wide.addEventListener("change", change); }
    mode();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    held();
    if (!("IntersectionObserver" in window)) { away = false; held(); start(); return; }
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        away = !e.isIntersecting;
        held();
        if (e.isIntersecting) start();
      });
    }, { threshold: 0.2 }).observe(root.querySelector(".fd-win") || root);
  });
})();
