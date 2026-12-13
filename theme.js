// Theme bootstrap. Load in <head> without defer, so the first paint already has
// the right colours. Light or dark is saved in localStorage ("bp-theme");
// without a saved choice the page follows the system.
(function () {
  var root = document.documentElement;
  try {
    var saved = localStorage.getItem("bp-theme");
    if (saved === "light" || saved === "dark") root.dataset.theme = saved;
  } catch (e) { /* private mode */ }

  document.addEventListener("DOMContentLoaded", function () {
    var btn = document.getElementById("theme-toggle");
    if (!btn) return;
    btn.addEventListener("click", function () {
      var systemDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
      var current = root.dataset.theme || (systemDark ? "dark" : "light");
      var next = current === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try { localStorage.setItem("bp-theme", next); } catch (e) { /* private mode */ }
    });
  });
})();
