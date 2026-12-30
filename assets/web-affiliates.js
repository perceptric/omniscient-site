// The earnings calculator on /affiliates/: 30% of a year of seats at the yearly price.
const $ = (id) => document.getElementById(id), box = $("aff"), plans = [...box.querySelectorAll("[data-p]")];
const usd = (n) => "$" + n.toLocaleString("en-US", { minimumFractionDigits: Number.isInteger(n) ? 0 : 2 });
function draw() {
  for (const el of [$("af-c"), $("af-s")]) {
    $(el.id + "-n").value = el.value;
    el.style.setProperty("--p", ((el.value - el.min) / (el.max - el.min)) * 100 + "%");
  }
  const price = +plans.find((b) => b.ariaPressed === "true").dataset.p;
  const each = Math.round(price * $("af-s").value * 12 * 30) / 100;
  $("af-e").textContent = usd(each) + " for each customer";
  $("af-t").textContent = "$" + Math.round(each * $("af-c").value).toLocaleString("en-US");
}
plans.forEach((b) => b.addEventListener("click", () => { plans.forEach((x) => x.setAttribute("aria-pressed", x === b)); draw(); }));
box.addEventListener("input", draw);
draw();
