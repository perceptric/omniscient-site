/* Plays the Prospecting page's own pictures (assets/prospect-art.css): a picture starts once a third of it is in
   view and starts again when you come back after it has left the screen. Reduced motion shows the last frame. */
(function () {
  var els = document.querySelectorAll("[data-pa]");
  if (!els.length || !("IntersectionObserver" in window)) {
    Array.prototype.forEach.call(els, function (e) { e.classList.add("is-on"); });
    return;
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.isIntersecting && e.intersectionRatio >= 0.3) e.target.classList.add("is-on");
      else if (!e.isIntersecting) e.target.classList.remove("is-on");
    });
  }, { threshold: [0, 0.3] });
  Array.prototype.forEach.call(els, function (e) { io.observe(e); });
})();
