// Theme + palette bootstrap. Load in <head> without defer so the first paint
// already has the right colours.
//
// - Theme: light / dark, saved in localStorage ("bp-theme"); otherwise follows the system.
// - Palette: one of the options in palettes.css. Set with ?palette=<name> (saved in
//   localStorage as "bp-palette-v2") or from design-system.html. Without one, the
//   defaults in styles.css apply.
// - On localhost only, a small switcher is shown so palettes can be compared on
//   the real page. It never appears on the live site.
(function () {
  var root = document.documentElement;
  var PALETTES = ["carbon", "ember", "notebook", "chalk", "tomato"];

  function read(key) {
    try { return localStorage.getItem(key); } catch (e) { return null; }
  }
  function write(key, value) {
    try { localStorage.setItem(key, value); } catch (e) { /* private mode */ }
  }

  var theme = read("bp-theme");
  if (theme === "light" || theme === "dark") root.dataset.theme = theme;

  var fromUrl = new URLSearchParams(window.location.search).get("palette");
  if (fromUrl && PALETTES.indexOf(fromUrl) !== -1) write("bp-palette-v2", fromUrl);
  var palette = read("bp-palette-v2");
  if (palette && PALETTES.indexOf(palette) !== -1) root.dataset.palette = palette;

  window.bp = {
    palettes: PALETTES,
    setPalette: function (name) {
      if (PALETTES.indexOf(name) === -1) return;
      root.dataset.palette = name;
      write("bp-palette-v2", name);
      document.dispatchEvent(new CustomEvent("bp:palette", { detail: name }));
    },
    currentPalette: function () {
      return root.dataset.palette || "tomato";
    },
  };

  function buildSwitcher() {
    var bar = document.createElement("div");
    bar.className = "palette-switcher";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Palette preview (local only)");
    var label = document.createElement("span");
    label.className = "ps-label";
    label.textContent = "Palette";
    bar.appendChild(label);
    PALETTES.forEach(function (name) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "ps-option";
      b.dataset.option = name;
      b.innerHTML = '<span class="ps-dot" data-palette="' + name + '"></span>' + name;
      b.addEventListener("click", function () { window.bp.setPalette(name); });
      bar.appendChild(b);
    });
    function sync() {
      var cur = window.bp.currentPalette();
      bar.querySelectorAll(".ps-option").forEach(function (b) {
        b.setAttribute("aria-pressed", String(b.dataset.option === cur));
      });
    }
    document.addEventListener("bp:palette", sync);
    sync();
    document.body.appendChild(bar);
  }

  document.addEventListener("DOMContentLoaded", function () {
    var btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.addEventListener("click", function () {
        var systemDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
        var current = root.dataset.theme || (systemDark ? "dark" : "light");
        var next = current === "dark" ? "light" : "dark";
        root.dataset.theme = next;
        write("bp-theme", next);
      });
    }
    var isLocal = /^(localhost|127\.0\.0\.1|\[::1\]|)$/.test(window.location.hostname);
    if (isLocal && !document.body.hasAttribute("data-no-switcher")) buildSwitcher();
  });
})();
