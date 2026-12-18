/* Feature demo (styles in feature-demo.css, markup from tools/pages/demo.py).
   Each demo has one bar per scene. Once the demo is in view the first scene plays and its bar fills; when the bar is
   full the next scene starts, and after the last one it goes back to the first. Click a bar to jump to its scene.
   Hover, keyboard focus or scrolling away pauses it. Reduced motion shows the last scene finished and never moves on its own. */
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var demos = document.querySelectorAll("[data-fd]");
  Array.prototype.forEach.call(demos, function (root) {
    var bars = Array.prototype.slice.call(root.querySelectorAll(".fd-bars button"));
    var scenes = Array.prototype.slice.call(root.querySelectorAll(".fd-sc"));
    var crumbs = Array.prototype.slice.call(root.querySelectorAll(".fd-crumb"));
    var n = scenes.length, cur = -1, seen = false, hover = false, focus = false, away = true;
    if (!n) return;

    function show(i) {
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
    function held() { root.classList.toggle("is-held", hover || focus || away); }
    function still() { root.classList.toggle("is-still", reduce.matches); }

    bars.forEach(function (b, k) {
      b.addEventListener("click", function () { seen = true; show(k); });
      b.addEventListener("keydown", function (e) {
        var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (!d) return;
        e.preventDefault();
        var j = (cur + d + n) % n;
        show(j);
        bars[j].focus();
      });
      // the bar's fill ends: the next scene
      b.addEventListener("animationend", function (e) {
        if (e.animationName !== "fd-fill" || k !== cur || reduce.matches) return;
        show((cur + 1) % n);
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
      show(reduce.matches ? n - 1 : 0);
    }
    still();
    if (reduce.addEventListener) reduce.addEventListener("change", function () { still(); if (reduce.matches && seen) show(n - 1); });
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
