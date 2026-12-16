// The menu on small screens, the current section in the bar, and the picture cards. The page works without it.
(function () {
  var open = document.querySelector("[data-menu]"), menu = document.getElementById("menu");
  if (open && menu) {
    var show = function (on) { menu.hidden = !on; open.setAttribute("aria-expanded", String(on)); };
    open.addEventListener("click", function () { show(menu.hidden); });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) show(false); });
    document.addEventListener("click", function (e) { if (!menu.hidden && !e.target.closest(".bar")) show(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !menu.hidden) { show(false); open.focus(); } });
    matchMedia("(min-width: 1101px)").addEventListener("change", function () { show(false); });
  }

  var links = [].slice.call(document.querySelectorAll('.bar .links a[href^="#"]'));
  if (links.length && "IntersectionObserver" in window) {
    var now = new Set(), spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { e.isIntersecting ? now.add(e.target.id) : now.delete(e.target.id); });
      links.forEach(function (a) { now.has(a.hash.slice(1)) ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current"); });
    }, { rootMargin: "-40% 0px -59% 0px" });
    links.forEach(function (a) { var s = document.getElementById(a.hash.slice(1)); if (s) spy.observe(s); });
  }

  document.querySelectorAll("[data-flip]").forEach(function (card) {
    var button = card.querySelector(".flip-btn"), back = card.querySelector(".back");
    var turn = function (on) { card.classList.toggle("is-back", on); button.setAttribute("aria-expanded", String(on)); back.inert = !on; };
    button.addEventListener("click", function () { turn(!card.classList.contains("is-back")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") turn(false); });   // Safari does not focus a clicked button
  });
})();
