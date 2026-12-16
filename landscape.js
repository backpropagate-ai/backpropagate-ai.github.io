// The header: a loss landscape that keeps moving.
// assets/art/landscape.png holds 48 slices of a real loss surface, 64 x 32 values each (design/art.py).
// A value is 12 bits: the upper 8 in red, the lower 4 in green.
// This joins the slices smoothly and cuts the result into flat bands. If it cannot run, the still picture stays.
(function () {
  var box = document.querySelector("[data-landscape]"), button = document.querySelector("[data-pause]");
  if (!box) return;
  var SLICES = 48, W = 64, H = 32, START = 24, SECONDS = 130;                        // one full round
  var LEVELS = [.2358, .3734, .3812, .4125, .4398, .4453, .4777, .526, .5357, .5861, .6589, .6734, .7458, .8967];
  var COLOURS = ["powder", "pistachio", "butter", "celadon", "butter", "celadon", "ivory", "powder", "butter", "pistachio", "celadon", "powder", "butter", "ivory", "powder"];
  var still = matchMedia("(prefers-reduced-motion: reduce)"), night = matchMedia("(prefers-color-scheme: dark)");
  var canvas = document.createElement("canvas"), gl = canvas.getContext("webgl2", { antialias: false, alpha: false });
  if (!gl) return;
  var data, size, colours, frame = 0, last = 0, at = START, playing = !still.matches, seen = true, slice = new Float32Array(W * H);

  var vertex = "#version 300 es\nin vec2 p; void main() { gl_Position = vec4(p, 0, 1); }";
  var fragment = `#version 300 es
  precision highp float;
  uniform highp sampler2D z; uniform vec2 size; uniform float level[${LEVELS.length}]; uniform vec3 colour[${COLOURS.length}]; out vec4 result;
  vec4 weights(float f) { float g = 1. - f; return vec4(g * g * g, 4. - 6. * f * f + 3. * f * f * f, 4. - 6. * g * g + 3. * g * g * g, f * f * f) / 6.; }
  float height(vec2 uv) {                                  // cubic B-spline over the 16 nearest values
    vec2 s = uv * vec2(${W}., ${H}.) - .5, i = floor(s); vec4 x = weights(s.x - i.x), y = weights(s.y - i.y); float h = 0.;
    for (int b = 0; b < 4; b++) for (int a = 0; a < 4; a++)
      h += x[a] * y[b] * texelFetch(z, clamp(ivec2(i) + ivec2(a - 1, b - 1), ivec2(0), ivec2(${W - 1}, ${H - 1})), 0).r;
    return h;
  }
  void main() {
    vec2 x = vec2(gl_FragCoord.x, size.y - gl_FragCoord.y) - size * .5;
    float h = height(x / max(size.x / 1240., size.y / 602.) / vec2(1240., 602.) + .5), w = max(fwidth(h), 1e-5);
    vec3 c = colour[0];
    for (int i = 0; i < ${LEVELS.length}; i++) c = mix(c, colour[i + 1], smoothstep(-.7, .7, (h - level[i]) / w));
    result = vec4(c, 1.);
  }`;

  function shader(type, source) { var s = gl.createShader(type); gl.shaderSource(s, source); gl.compileShader(s); return s; }
  function setup() {
    var program = gl.createProgram();
    gl.attachShader(program, shader(gl.VERTEX_SHADER, vertex)); gl.attachShader(program, shader(gl.FRAGMENT_SHADER, fragment)); gl.linkProgram(program);
    if (!gl.getProgramParameter(program, gl.LINK_STATUS)) return false;
    gl.useProgram(program);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    [[gl.TEXTURE_MIN_FILTER, gl.NEAREST], [gl.TEXTURE_MAG_FILTER, gl.NEAREST], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(function (p) { gl.texParameteri(gl.TEXTURE_2D, p[0], p[1]); });
    gl.uniform1fv(gl.getUniformLocation(program, "level"), LEVELS);
    size = gl.getUniformLocation(program, "size"); colours = gl.getUniformLocation(program, "colour");
    return true;
  }
  function paintColours() {                                  // the colours are the page's own, so they follow the theme
    var css = getComputedStyle(document.documentElement), list = [];
    COLOURS.forEach(function (name) { var v = parseInt(css.getPropertyValue("--" + name).trim().slice(1), 16); list.push((v >> 16) / 255, (v >> 8 & 255) / 255, (v & 255) / 255); });
    gl.uniform3fv(colours, list);
  }
  function draw() {
    var i = Math.floor(at), f = at - i, w = [(1 - f) * (1 - f) * (1 - f) / 6, (4 - 6 * f * f + 3 * f * f * f) / 6, (1 + 3 * f + 3 * f * f - 3 * f * f * f) / 6, f * f * f / 6];
    var o = [0, 1, 2, 3].map(function (j) { return ((i + j - 1 + SLICES) % SLICES) * W * H; });
    for (var n = 0; n < W * H; n++) slice[n] = (w[0] * data[o[0] + n] + w[1] * data[o[1] + n] + w[2] * data[o[2] + n] + w[3] * data[o[3] + n]);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.R32F, W, H, 0, gl.RED, gl.FLOAT, slice); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  function resize() {
    var d = Math.min(2, devicePixelRatio || 1), w = Math.round(box.clientWidth * d), h = Math.round(box.clientHeight * d);
    if (!w || !h || (w === canvas.width && h === canvas.height)) return;
    canvas.width = w; canvas.height = h; gl.viewport(0, 0, w, h); gl.uniform2f(size, w, h); draw();
  }
  function tick(now) {                                       // about 30 pictures a second; nothing while off screen
    frame = 0; if (!playing || !seen || document.hidden) return;
    var passed = now - last;
    if (passed > 30) { last = now; at = (at + Math.min(passed, 100) / 1000 * SLICES / SECONDS) % SLICES; draw(); }
    frame = requestAnimationFrame(tick);
  }
  function run() { if (!frame && data && playing && seen && !document.hidden) { last = performance.now(); frame = requestAnimationFrame(tick); } }
  function play(on) { playing = on; button.setAttribute("aria-pressed", String(!on)); button.setAttribute("aria-label", on ? "Pause the moving background" : "Play the moving background"); run(); }
  function recolour() { paintColours(); draw(); }

  var image = new Image();
  image.onload = function () {
    var copy = document.createElement("canvas"), c = copy.getContext("2d", { willReadFrequently: true });
    copy.width = W; copy.height = SLICES * H; c.drawImage(image, 0, 0);
    var pixels = c.getImageData(0, 0, W, SLICES * H).data; data = new Float32Array(W * H * SLICES);
    for (var i = 0; i < data.length; i++) data[i] = (pixels[i * 4] * 16 + pixels[i * 4 + 1]) / 4095;
    if (!setup()) return;
    box.appendChild(canvas); button.hidden = false; paintColours(); resize();
    new ResizeObserver(resize).observe(box);
    new IntersectionObserver(function (e) { seen = e[0].isIntersecting; run(); }).observe(box);
    new MutationObserver(recolour).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
    night.addEventListener("change", recolour);
    canvas.addEventListener("webglcontextlost", function () { play(false); canvas.remove(); button.hidden = true; });
    play(playing);
  };
  image.src = box.getAttribute("data-landscape");
  button.addEventListener("click", function () { play(!playing); });
  document.addEventListener("visibilitychange", run);
  still.addEventListener("change", function () { play(!still.matches); });
})();
