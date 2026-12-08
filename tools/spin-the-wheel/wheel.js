// Spin the wheel: plain JS, no storage, no network, no cookies. Options live only in the textarea.
(function () {
  var MAX = 30;
  var canvas = document.getElementById("wheel");
  var ctx = canvas.getContext("2d");
  var area = document.getElementById("options");
  var spinBtn = document.getElementById("spin");
  var result = document.getElementById("result");
  var hint = document.getElementById("hint");
  var COLORS = ["#df7739", "#f2b84b", "#6aa56f", "#4e8fb5", "#9272b8", "#d2688a", "#8a8a7a", "#c9553f"];
  var angle = 0; // radians the wheel is rotated; pointer is at the top
  var spinning = false;
  var size = 352;

  function items() {
    var seen = [];
    area.value.split("\n").forEach(function (line) {
      var t = line.trim();
      if (t) seen.push(t);
    });
    return seen.slice(0, MAX);
  }

  function setup() {
    var dpr = window.devicePixelRatio || 1;
    size = canvas.getBoundingClientRect().width || 352;
    canvas.width = Math.round(size * dpr);
    canvas.height = Math.round(size * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function fit(text, maxWidth) {
    if (ctx.measureText(text).width <= maxWidth) return text;
    while (text.length > 1 && ctx.measureText(text + "…").width > maxWidth) text = text.slice(0, -1);
    return text + "…";
  }

  // The list the running spin was started with: edits (or a resize) mid-spin must not change what is drawn.
  var spinList = null;

  function draw() {
    var list = spinList || items();
    var r = size / 2, n = list.length;
    ctx.clearRect(0, 0, size, size);
    ctx.save();
    ctx.translate(r, r);
    if (n === 0) {
      ctx.beginPath(); ctx.arc(0, 0, r - 2, 0, Math.PI * 2);
      ctx.fillStyle = "#8a8a7a33"; ctx.fill();
      ctx.restore();
      return;
    }
    ctx.rotate(angle);
    var step = (Math.PI * 2) / n;
    ctx.font = "600 " + Math.max(11, Math.min(16, Math.round(size / 22))) + "px ui-sans-serif, system-ui, sans-serif";
    ctx.textBaseline = "middle";
    for (var i = 0; i < n; i++) {
      // slice i is centred at -90deg + i*step (top), so with angle 0 the pointer sits on slice 0's centre
      var a0 = -Math.PI / 2 + i * step - step / 2, a1 = a0 + step;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r - 2, a0, a1); ctx.closePath();
      ctx.fillStyle = COLORS[i % COLORS.length]; ctx.fill();
      if (n > 1) { ctx.strokeStyle = "#ffffff80"; ctx.lineWidth = 1; ctx.stroke(); }
      ctx.save();
      ctx.rotate(a0 + step / 2);
      ctx.textAlign = "right";
      ctx.fillStyle = "#16150f";
      ctx.fillText(fit(list[i], r * 0.58), r - 26, 0);
      ctx.restore();
    }
    ctx.restore();
  }

  function randomInt(n) {
    var buf = new Uint32Array(1), limit = Math.floor(4294967296 / n) * n;
    do { crypto.getRandomValues(buf); } while (buf[0] >= limit);
    return buf[0] % n;
  }

  function finish(list, winner) {
    spinning = false;
    spinList = null;
    area.readOnly = false;
    spinBtn.disabled = false;
    draw();
    result.textContent = list[winner];
  }

  function spin() {
    if (spinning) return;
    var list = items();
    if (list.length < 2) { result.textContent = "Add at least two options."; return; }
    var n = list.length, step = (Math.PI * 2) / n;
    var winner = randomInt(n);
    // wheel rotation that puts the winner's slice centre under the pointer (top), plus whole turns
    var base = ((-winner * step) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2);
    var cur = ((angle % (Math.PI * 2)) + Math.PI * 2) % (Math.PI * 2);
    var delta = ((base - cur) + Math.PI * 2) % (Math.PI * 2) + Math.PI * 2 * (5 + randomInt(3));
    // land anywhere inside the winning slice, not always on its centre
    delta += (Math.random() - 0.5) * step * 0.7;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    spinning = true; spinList = list; area.readOnly = true; spinBtn.disabled = true; result.textContent = "";
    var start = angle, t0 = null, dur = 4200;
    if (reduce) { angle = start + delta; draw(); finish(list, winner); return; }
    function frame(ts) {
      if (t0 === null) t0 = ts;
      var p = Math.min(1, (ts - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      angle = start + delta * e;
      draw();
      if (p < 1) requestAnimationFrame(frame); else finish(list, winner);
    }
    requestAnimationFrame(frame);
  }

  area.addEventListener("input", function () {
    if (spinning) return;
    var all = area.value.split("\n").filter(function (l) { return l.trim(); }).length;
    hint.textContent = all > MAX ? "Only the first " + MAX + " options are used." : "Up to " + MAX + " options. Nothing you type leaves this page.";
    result.textContent = "";
    draw();
  });
  spinBtn.addEventListener("click", spin);
  canvas.addEventListener("click", spin);
  window.addEventListener("resize", function () { setup(); draw(); });
  setup(); draw();
})();
