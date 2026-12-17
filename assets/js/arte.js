/* Arte do cartao do Alvo como fundo vivo. As linhas (assets/arte, vetor original dele) sao vazadas uma unica vez
   numa chapa opaca, na densidade exata da tela; as luzes do CSS correm por baixo. Medidas em unidades do cartao (2721 x 1531). */
(function () {
  "use strict";
  var alvos = [].slice.call(document.querySelectorAll("[data-arte]"));
  if (!alvos.length) return;
  var toque = matchMedia("(pointer: coarse)").matches, reduz = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var FIG = { cavaleiro: [-277, -124, 1675, 2390], santa: [1489, -141, 1464, 2302], flor: [-329, -2653, 1539, 4508], passaro: [1032, -109, 778, 2076], lobo: [1716, -1427, 1564, 3113] };
  var CHAMA = [2253, 1545];
  function centro(f, s, x, y) { var b = FIG[f]; return { s: s, x: x - (b[0] + b[2] / 2) * s, y: y - (b[1] + b[3] / 2) * s, f: [f] }; }
  var CENAS = {
    abertura: function (w, h, p) {
      if (w > h * .95) { var s = Math.max(p.w / 1503, w / 3040); return { s: s, x: p.x - 1361 * s, y: p.y - 771 * s, f: ["cavaleiro", "santa", "passaro"], dy: [0, 0, -1331] }; }
      var e = Math.min(w * 1.04 / 1464, h * .97 / 2302), t = centro("santa", e, w / 2, 0);
      t.y = p.y - p.h / 2 - (FIG.santa[1] + 2302 * .385) * e; return t;
    },
    artista: function (w, h) { var d = w > 860, s = d ? h * .98 / 2390 : w * 1.02 / 1675; return centro("cavaleiro", s, d ? w * .74 : w / 2, d ? h * .5 : h - 1195 * s - 10); },
    consultoria: function (w, h) { var d = w > 860; return centro("flor", (d ? Math.max(h * 1.3, w * .95) : h * 1.04) / 4508, d ? w * .2 : w / 2, h / 2); },
    final: function (w, h) {
      if (w > h * .95) { var s = Math.max(w / 2721, h / 1531); return { s: s, x: (w - 2721 * s) / 2, y: (h - 1531 * s) / 2, f: ["flor", "passaro", "lobo"] }; }
      var t = centro("lobo", Math.min(h * .94 / 3113, w * 1.02 / 1564), w / 2, h / 2); t.vira = true; return t; /* sozinho, o lobo fica de pe */
    },
    pedido: function (w, h) { return h > w ? centro("santa", Math.min(w * 1.12 / 1464, h * 1.02 / 2302), w * .52, h * .55) : centro("flor", w * 1.15 / 1539, w / 2, h / 2); }
  };
  var cache = {};
  function figura(k, n) {
    return cache[k] || (cache[k] = fetch("/assets/arte/" + k + ".svg?v=3").then(function (r) { if (!r.ok) throw r.status; return r.text(); }).then(function (t) {
      return (t.match(/ d="[^"]+"/g) || []).map(function (d) { return new Path2D(d.slice(4, -1)); });
    }).catch(function (e) { delete cache[k]; if ((n || 0) > 2) throw e; return new Promise(function (ok) { setTimeout(ok, 400); }).then(function () { return figura(k, (n || 0) + 1); }); }));
  }
  function luz(a, c) { var i = document.createElement("i"); i.className = c; a.appendChild(i); return i; }
  function por(e, x, y, d) { e.style.setProperty("--x", x + "px"); e.style.setProperty("--y", y + "px"); e.style.setProperty("--d", d + "px"); }

  function iniciar(a) {
    var area = a.parentNode, calma = a.hasAttribute("data-calma"), cap = area.querySelector("[data-capsula]"), vz = 0;
    if (calma) a.classList.add("calma");
    var base = luz(a, "arte__base"), l1 = luz(a, "arte__luz"), l2 = calma || toque ? null : luz(a, "arte__luz"), ch = luz(a, "arte__chama"), mao = toque || reduz ? null : luz(a, "arte__mao");
    var cv = document.createElement("canvas"); a.appendChild(cv); var halo = luz(a, "arte__halo");
    function montar() {
      var b = area.getBoundingClientRect(), w = a.clientWidth, h = a.clientHeight, v = ++vz; if (!w || !h) return;
      var p = { x: w / 2, y: h / 2, w: w * .6, h: 0 };
      if (cap) { var q = cap.getBoundingClientRect(); p = { x: q.left - b.left + q.width / 2, y: q.top - b.top + q.height / 2, w: q.width, h: q.height }; }
      var c = CENAS[a.dataset.arte](w, h, p);
      Promise.all(c.f.map(function (f) { return figura(f); })).then(function (fs) {
        if (v !== vz) return;
        var k = devicePixelRatio || 1; if (calma) k = Math.min(k, 2); k = Math.min(k, 3, 4096 / Math.max(w, h), Math.sqrt(9e6 / (w * h)));
        cv.width = Math.round(w * k); cv.height = Math.round(h * k);
        var g = cv.getContext("2d"); g.fillStyle = "#001005"; g.fillRect(0, 0, cv.width, cv.height); g.globalCompositeOperation = "destination-out";
        fs.forEach(function (ps, i) {
          var F = FIG[c.f[i]], s = c.s * k, dy = c.dy ? c.dy[i] : 0;
          if (c.vira) g.setTransform(-s, 0, 0, -s, c.x * k + (2 * F[0] + F[2]) * s, c.y * k + (2 * F[1] + F[3]) * s);
          else g.setTransform(s, 0, 0, s, c.x * k, (c.y + dy * c.s) * k);
          ps.forEach(function (d) { g.fill(d); });
        });
        var lamp = c.f.indexOf("santa") > -1, X = lamp ? c.x + CHAMA[0] * c.s : p.x, Y = lamp ? c.y + CHAMA[1] * c.s : p.y;
        var far = Math.hypot(Math.max(X, w - X), Math.max(Y, h - Y)), m = Math.max(w, h);
        base.style.setProperty("--x", X + "px"); base.style.setProperty("--y", Y + "px"); base.style.setProperty("--k", far / 144 * 1.03);
        por(l1, w / 2, h / 2, m * .62); if (l2) por(l2, w / 2, h / 2, m * .5); if (mao) mao.style.setProperty("--d", Math.min(w, h) * .62 + "px");
        [ch, halo].forEach(function (e) { e.style.display = lamp ? "" : "none"; }); if (lamp) { por(ch, X, Y, 1500 * c.s); por(halo, X, Y, 1700 * c.s); }
        requestAnimationFrame(function () { a.classList.add("viva"); });
      }, function () {});
    }
    if (mao) {
      var tx = 0, ty = 0, x = 0, y = 0, on = false;
      var anda = function () { x += (tx - x) * .14; y += (ty - y) * .14; mao.style.transform = "translate3d(" + x + "px," + y + "px,0)"; if (on || Math.abs(tx - x) + Math.abs(ty - y) > .5) requestAnimationFrame(anda); else roda = false; }, roda = false;
      area.addEventListener("pointermove", function (e) { var b = a.getBoundingClientRect(); tx = e.clientX - b.left; ty = e.clientY - b.top; if (!on) { on = true; x = tx; y = ty; mao.style.opacity = calma ? .55 : .9; } if (!roda) { roda = true; requestAnimationFrame(anda); } }, { passive: true });
      area.addEventListener("pointerleave", function () { on = false; mao.style.opacity = 0; });
    }
    new IntersectionObserver(function (e) { a.classList.toggle("parada", !e[0].isIntersecting); }).observe(a);
    var to, lw = 0, lh = 0;
    new ResizeObserver(function () { var w = a.clientWidth, h = a.clientHeight; if (w === lw && h === lh) return; var pri = !lw; lw = w; lh = h; clearTimeout(to); if (pri) montar(); else to = setTimeout(montar, 140); }).observe(a);
  }
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); iniciar(e.target); } }); }, { rootMargin: "80% 0px" });
  alvos.forEach(function (c) { io.observe(c); });
})();
