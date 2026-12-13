// Theme + palette bootstrap. Load in <head> without defer so the first paint
// already has the right colours.
//
// - Theme: light / dark, saved in localStorage ("bp-theme"); otherwise follows the system.
// - Palette: Ember by default (from styles.css). On design-system.html, other
//   options in palettes.css can be previewed via window.bp.setPalette().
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
      return root.dataset.palette || "ember";
    },
  };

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
  });
})();
