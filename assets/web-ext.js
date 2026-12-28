// The Chrome extension page: a browser you can use (five pages, each with its own save) and the LinkedIn to-do list.
// The browser walks through its pages once by itself, until someone uses it or pauses the motion.
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

{
  const win = $("#ext"), tabs = $$("[role=tab]", win), panes = $$("[data-pane]", win), url = $(".x-url", win);
  let mine = false, seen = false; // mine: a visitor has taken over
  const show = (n) => {
    tabs.forEach((t, i) => { t.setAttribute("aria-selected", i === n); t.tabIndex = i === n ? 0 : -1; panes[i].classList.toggle("on", i === n); });
    const l = tabs[n].parentNode; l.scrollLeft = tabs[n].offsetLeft - l.offsetLeft - (l.clientWidth - tabs[n].offsetWidth) / 2;
    $("[data-at]", url).textContent = tabs[n].dataset.url; url.classList.toggle("web", !/^(linkedin|mail)/.test(tabs[n].dataset.url));
    $("img", url).src = `/assets/logos/web/${tabs[n].dataset.url.startsWith("mail") ? "gmail" : "linkedin"}.svg`;
  };
  const save = (pane) => {
    const b = $("[data-save]", pane); if (b.getAttribute("aria-disabled") === "true") return;
    b.classList.add("tap"); setTimeout(() => b.classList.remove("tap"), 180);
    b.dataset.was = b.textContent; b.textContent = b.dataset.save; b.setAttribute("aria-disabled", true); pane.classList.add("saved");
  };
  tabs.forEach((t, i) => {
    t.onclick = () => show(i);
    t.onkeydown = (e) => { const n = { ArrowRight: (i + 1) % tabs.length, ArrowLeft: (i + tabs.length - 1) % tabs.length, Home: 0, End: tabs.length - 1 }[e.key]; if (n !== undefined) { e.preventDefault(); show(n); tabs[n].focus(); } };
  });
  panes.forEach((p) => {
    const b = $("[data-save]", p), picks = $$("[data-pick]", p); b.onclick = () => save(p);
    picks.forEach((k) => (k.onclick = () => {
      k.setAttribute("aria-pressed", k.getAttribute("aria-pressed") !== "true");
      const n = picks.filter((x) => x.getAttribute("aria-pressed") === "true").length, who = n === 1 ? "person" : "people";
      p.classList.remove("saved"); $("[data-count]", p).textContent = n; b.textContent = n ? `Save ${n} ${who}` : "Pick someone to save"; b.dataset.save = `${n} ${who} saved`; b.setAttribute("aria-disabled", !n);
    }));
  });
  for (const x of ["pointerdown", "keydown"]) win.addEventListener(x, (e) => { if (!e.target.closest(".ps")) mine = true; });
  new IntersectionObserver(([e]) => (seen = e.isIntersecting), { threshold: .3 }).observe(win);
  // the tour: save, look, next page, and back to the first
  const S = panes.flatMap((p, i) => [[i ? 1500 : 2000, () => save(p)], [3400, () => show((i + 1) % panes.length)]]);
  let at = 0, t = 0, last = 0;
  const tick = (now) => {
    if (mine || at >= S.length) return $(".ps", win).remove();
    if (seen && !document.body.classList.contains("still")) t += Math.min(100, now - last); last = now;
    if (t >= S[at][0]) { t = 0; S[at++][1](); }
    requestAnimationFrame(tick);
  };
  calm ? $(".ps", win).remove() : requestAnimationFrame(tick);
}

{
  const box = $("#queue"), items = $$("li", box), left = $("[data-left]", box);
  items.forEach((li, i) => {
    $("[data-sent]", li).onclick = () => {
      const tag = $(".t", li); tag.textContent = "Sent"; tag.classList.replace("bl", "g"); li.classList.remove("on");
      const next = items[i + 1], n = items.length - i - 1; left.textContent = n ? `${n} left` : "All done for today";
      if (next) { next.classList.add("on"); $("[data-insert]", next).focus({ preventScroll: true }); }
    };
    // as in the extension: the words go in the open chat, the person presses Send, and the step marks itself sent
    $("[data-insert]", li).onclick = (e) => { const b = e.currentTarget; if (b.dataset.in) return; b.dataset.in = 1; b.textContent = "Now press Send on LinkedIn"; setTimeout(() => li.classList.contains("on") && $("[data-sent]", li).click(), 1800); };
    $("[data-copy]", li).onclick = async (e) => {
      const b = e.currentTarget;
      try { await navigator.clipboard.writeText($(".x-msg p", li).textContent); b.textContent = "Copied"; setTimeout(() => (b.textContent = "Copy"), 1600); } catch { getSelection().selectAllChildren($(".x-msg p", li)); }
    };
  });
}
