// The compare pages: the button over the feature table, and the price calculator. Pages: tools/site/compare.py
(function () {
  // Comparison table: hide the rows where both tools have the same mark.
  Array.prototype.forEach.call(document.querySelectorAll(".vm"), function (box) {
    var button = box.querySelector(".vm-diff");
    if (!button || !box.querySelector("tr[data-same]")) return;
    button.hidden = false;
    button.addEventListener("click", function () {
      button.setAttribute("aria-pressed", box.classList.toggle("is-diff") ? "true" : "false");
    });
  });
})();

(function () {
  // Price calculator. The same sum as month() in tools/site/compare.py.
  function money(n) { return "$" + Math.round(n).toLocaleString("en-US"); }
  Array.prototype.forEach.call(document.querySelectorAll(".vc"), function (box) {
    var people = box.querySelector("[data-people]"), agents = box.querySelector("[data-agents]");
    var rows = Array.prototype.slice.call(box.querySelectorAll("li"));
    var team = box.querySelector(".vc-for b");
    function num(el, k) { return Number(el.getAttribute("data-" + k)) || 0; }
    function fill(el) { el.style.setProperty("--f", (el.value - el.min) / Math.max(1, el.max - el.min) * 100 + "%"); }
    function update() {
      var p = Number(people.value), everyone = agents.value === agents.max, top = 1;
      // when everyone used the agent before the team changed size, everyone still does
      agents.max = p;
      if (everyone) agents.value = p;
      var a = Number(agents.value);
      fill(people); fill(agents);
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
        li.querySelector(".vc-p b").textContent = on ? money(sums[i]) : li.getAttribute("data-ask") ? "Add a price" : "Up to " + num(li, "max") + (num(li, "max") === 1 ? " person" : " people");
        li.querySelector(".vc-p small").textContent = on ? "a month, " + money(sums[i] * 12 + num(li, "once")) + " in year one" : "";
        li.querySelector(".vc-b i").style.width = on ? Math.max(1, sums[i] / top * 100) + "%" : "0";
      });
    }
    box.querySelector(".vc-in").hidden = false;
    box.addEventListener("input", update);
    update();
  });
})();
