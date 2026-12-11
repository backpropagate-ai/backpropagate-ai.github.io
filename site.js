// Page behaviour. Loaded with defer; the page works without it.
//
// - nav: a rule under the bar once the page scrolls; the menu below 1100px;
//   the current section underlined.
// - slots: each placeholder shows its size in pixels, so an image can be made
//   to fit exactly.
// - grid: press G (or add ?grid to the URL) to show the columns.
// - pending links (aria-disabled) do nothing until they get a real address.
(function () {
  var root = document.documentElement;

  // nav
  var nav = document.querySelector(".m-nav");
  function onScroll() {
    if (nav) nav.classList.toggle("is-scrolled", window.scrollY > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var menu = document.querySelector(".nav-menu");
  var panel = document.getElementById("nav-panel");
  if (menu && panel) {
    var setMenu = function (open) {
      menu.setAttribute("aria-expanded", String(open));
      panel.hidden = !open;
    };
    menu.addEventListener("click", function () {
      setMenu(menu.getAttribute("aria-expanded") !== "true");
    });
    panel.addEventListener("click", function (e) {
      if (e.target.closest("a")) setMenu(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") setMenu(false);
    });
  }

  var links = Array.prototype.slice.call(document.querySelectorAll('.nav-links a[href^="#"]'));
  if (links.length && "IntersectionObserver" in window) {
    var byId = {};
    links.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        links.forEach(function (a) { a.removeAttribute("aria-current"); });
        var a = byId[entry.target.id];
        if (a) a.setAttribute("aria-current", "true");
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    Object.keys(byId).forEach(function (id) {
      var el = document.getElementById(id);
      if (el) spy.observe(el);
    });
  }

  // slots
  if ("ResizeObserver" in window) {
    var sizes = new ResizeObserver(function (entries) {
      entries.forEach(function (entry) {
        var out = entry.target.querySelector(".ph-size");
        if (!out) return;
        var box = entry.target.getBoundingClientRect();
        out.textContent = out.dataset.ratio + " · " + Math.round(box.width) + " × " + Math.round(box.height);
      });
    });
    document.querySelectorAll(".ph").forEach(function (ph) {
      var out = ph.querySelector(".ph-size");
      if (out) out.dataset.ratio = out.textContent.trim();
      sizes.observe(ph);
    });
  }

  // grid
  var overlay = null;
  function buildOverlay() {
    overlay = document.createElement("div");
    overlay.className = "grid-overlay";
    overlay.setAttribute("aria-hidden", "true");
    var cols = '<div class="container grid">' + new Array(13).join("<span></span>") + "</div>";
    overlay.innerHTML = cols + '<p class="grid-badge"></p>';
    document.body.appendChild(overlay);
  }
  function describe() {
    if (!overlay) return;
    var css = getComputedStyle(root);
    var n = css.getPropertyValue("--cols").trim();
    overlay.querySelectorAll(".grid > span").forEach(function (s, i) {
      s.style.display = i < Number(n) ? "" : "none";
    });
    overlay.querySelector(".grid-badge").textContent =
      n + " columns · gutter " + css.getPropertyValue("--gutter").trim() +
      " · margin " + css.getPropertyValue("--margin").trim() + " · G to hide";
  }
  function setGrid(on) {
    if (on && !overlay) buildOverlay();
    root.classList.toggle("show-grid", on);
    describe();
  }
  if (/[?&]grid\b/.test(window.location.search)) setGrid(true);
  window.addEventListener("resize", describe);
  document.addEventListener("keydown", function (e) {
    if ((e.key !== "g" && e.key !== "G") || e.metaKey || e.ctrlKey || e.altKey) return;
    var t = e.target;
    if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    setGrid(!root.classList.contains("show-grid"));
  });
  document.querySelectorAll("[data-toggle-grid]").forEach(function (b) {
    b.addEventListener("click", function () { setGrid(!root.classList.contains("show-grid")); });
  });

  // pending links
  document.querySelectorAll('[aria-disabled="true"]').forEach(function (a) {
    a.addEventListener("click", function (e) { e.preventDefault(); });
  });
})();
