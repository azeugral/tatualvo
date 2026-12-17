/* Arte do cartao do Alvo como fundo vivo. As figuras (assets/arte, vetor original dele) sao desenhadas na
   resolucao da tela, uma por canal de cor, e o shader so acende as linhas: a chama do lampiao, uma luz que
   passeia e o cursor. Medidas em unidades do cartao (2721 x 1531). */
(function () {
  "use strict";
  var cvs = [].slice.call(document.querySelectorAll("canvas[data-arte]"));
  if (!cvs.length) return;
  var reduz = matchMedia("(prefers-reduced-motion: reduce)"), toque = matchMedia("(pointer: coarse)").matches;
  var FIG = { cavaleiro: [-277, -124, 1675, 2390], santa: [1489, -141, 1464, 2302], flor: [-329, -2653, 1539, 4508], passaro: [1032, -109, 778, 2076], lobo: [1716, -1427, 1564, 3113] };
  var CHAMA = [2253, 1545];
  function centro(f, s, x, y) { var b = FIG[f]; return { s: s, x: x - (b[0] + b[2] / 2) * s, y: y - (b[1] + b[3] / 2) * s }; }
  /* cada cena devolve a escala, a posicao e quais figuras entram */
  var CENAS = {
    abertura: function (w, h, p) {
      var t;
      if (w > h * .95) { var s = Math.max(p.w / 1503, w / 3040); t = { s: s, x: p.x - 1361 * s, y: p.y - 771 * s }; t.f = ["cavaleiro", "santa", "passaro"]; t.dy = [0, 0, -1331]; return t; }
      var e = Math.min(w * 1.04 / 1464, h * .97 / 2302);
      t = centro("santa", e, w / 2, 0); t.y = p.y - p.h / 2 - (FIG.santa[1] + 2302 * .385) * e; t.f = [null, "santa"]; return t;
    },
    artista: function (w, h) { var d = w > 860, s = d ? h * .98 / 2390 : w * 1.02 / 1675, t = centro("cavaleiro", s, d ? w * .74 : w / 2, d ? h * .5 : h - 1195 * s - 10); t.f = ["cavaleiro"]; return t; },
    consultoria: function (w, h) { var d = w > 860, s = (d ? Math.max(h * 1.3, w * .95) : h * 1.04) / 4508, t = centro("flor", s, d ? w * .2 : w / 2, h / 2); t.f = ["flor"]; return t; },
    final: function (w, h) {
      var t; if (w > h * .95) { var s = Math.max(w / 2721, h / 1531); t = { s: s, x: (w - 2721 * s) / 2, y: (h - 1531 * s) / 2, f: ["flor", "passaro", "lobo"] }; return t; }
      t = centro("lobo", Math.min(h * .96 / 3113, w * 1.06 / 1564), w / 2, h / 2); t.f = [null, null, "lobo"]; return t;
    },
    pedido: function (w, h) {
      var t, s; if (h > w) { s = Math.min(w * 1.12 / 1464, h * 1.02 / 2302); t = centro("santa", s, w * .52, h * .55); }
      else { s = w * 1.15 / 1539; t = centro("flor", s, w / 2, h / 2); t.f = ["flor"]; return t; }
      t.f = [null, "santa"]; return t;
    }
  };
  var FRAG = [
    "precision highp float;",
    "uniform sampler2D a;uniform vec2 r,o1,o2,o3;uniform float t,re,calma;uniform vec3 ch,pt;uniform vec2 ori;",
    "float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}",
    "float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}",
    "void main(){",
    " vec2 f=vec2(gl_FragCoord.x,r.y-gl_FragCoord.y),u=f/r;float m=min(r.x,r.y);",
    " float l=max(max(texture2D(a,u+o1/r).r,texture2D(a,u+o2/r).g),texture2D(a,u+o3/r).b);",
    " vec2 p=f/m;",
    /* tinta acesa: manchas de luz que passeiam pelas linhas */
    " float w=n(p*1.5+vec2(t*.11,-t*.07)+n(p*2.1-t*.06));float luz=smoothstep(.42,.86,w)*mix(1.,.45,calma);",
    " float q=0.,hl=0.;if(ch.z>0.){float d=length(f-ch.xy)/ch.z,k=.86+.14*n(vec2(t*3.1,2.))+.05*sin(t*9.);q=exp(-d*d*2.2)*k;hl=exp(-d*d*3.2)*k;}",
    " float c=0.;if(pt.z>0.){float d=length(f-pt.xy)/(m*.26);c=exp(-d*d)*pt.z;}",
    " vec3 fundo=vec3(0.,.063,.018),linha=mix(vec3(0.,.255,.102),vec3(0.,.165,.063),calma);",
    " linha=mix(linha,vec3(.045,.50,.215),clamp(luz*.8+c*.75*(1.-calma*.4),0.,1.));",
    " linha=mix(linha,vec3(.953,.843,.408),clamp(q*.95,0.,1.));",
    " fundo+=vec3(.16,.125,.03)*hl+vec3(0.,.030,.012)*c;",
    /* entrada: a luz abre a partir da origem e deixa a linha acesa na borda */
    " float D=length(f-ori)/length(r),x=re*1.35-D,vis=smoothstep(0.,.10,x),borda=vis*(1.-smoothstep(.06,.34,x));",
    " linha=mix(linha,vec3(.30,.78,.40),borda*.8);",
    " vec3 s=mix(fundo,linha,l*vis);",
    " gl_FragColor=vec4(s+(h(f+fract(t))-.5)*.014,1.);",
    "}"].join("\n");

  var cache = {};
  function figura(k) {
    return cache[k] || (cache[k] = new Promise(function (ok, ruim) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = ruim; i.src = "assets/arte/" + k + ".svg"; }));
  }
  function folha(w, h) { var c = document.createElement("canvas"); c.width = w; c.height = h; return c; }

  function iniciar(cv) {
    var area = cv.parentNode, cena = CENAS[cv.dataset.arte], alvo = area.querySelector("[data-capsula]");
    var gl = cv.getContext("webgl", { antialias: false, alpha: false, powerPreference: "low-power" }), U = {}, w = 0, h = 0, k = 1, T = null, vis = true, roda = false, ult = 0, tempo = 4, re = 0, vez = 0, pinta = 0;
    var mx = 0, my = 0, ax = 0, ay = 0, fp = 0, dentro = 0, px = 0, py = 0;
    if (gl) {
      var pg = gl.createProgram();
      [[gl.VERTEX_SHADER, "attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}"], [gl.FRAGMENT_SHADER, FRAG]].forEach(function (x) { var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(s)); gl.attachShader(pg, s); });
      gl.linkProgram(pg); gl.useProgram(pg);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      var l = gl.getAttribLocation(pg, "p"); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
      ["r", "t", "re", "calma", "ch", "pt", "ori", "o1", "o2", "o3"].forEach(function (n) { U[n] = gl.getUniformLocation(pg, n); });
      gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
      [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, x[0], x[1]); });
      gl.uniform1f(U.calma, cv.hasAttribute("data-calma") ? 1 : 0);
    }
    function montar() {
      var b = cv.getBoundingClientRect(); if (!b.width || !b.height) return Promise.resolve();
      k = Math.min(devicePixelRatio || 1, 2); if (Math.max(b.width, b.height) * k > 3000) k = 3000 / Math.max(b.width, b.height);
      var nw = Math.round(b.width * k), nh = Math.round(b.height * k), vz = ++pinta, p = { x: b.width / 2, y: b.height / 2, w: b.width * .6, h: 0 };
      if (alvo) { var q = alvo.getBoundingClientRect(); p = { x: q.left - b.left + q.width / 2, y: q.top - b.top + q.height / 2, w: q.width, h: q.height }; }
      var c = cena(b.width, b.height, p);
      return Promise.all(c.f.map(function (f) { return f ? figura(f) : null; })).then(function (is) {
        if (vz !== pinta) return;
        var tudo = folha(nw, nh), g = tudo.getContext("2d"), cor = gl ? ["#f00", "#0f0", "#00f"] : ["#00371a", "#00371a", "#00371a"];
        g.fillStyle = gl ? "#000" : "#001005"; g.fillRect(0, 0, nw, nh); if (gl) g.globalCompositeOperation = "lighter";
        is.forEach(function (im, i) {
          if (!im) return; var F = FIG[c.f[i]], t = folha(nw, nh), x = t.getContext("2d");
          x.drawImage(im, (c.x + F[0] * c.s) * k, (c.y + (F[1] + (c.dy ? c.dy[i] : 0)) * c.s) * k, F[2] * c.s * k, F[3] * c.s * k);
          x.globalCompositeOperation = "source-in"; x.fillStyle = cor[i]; x.fillRect(0, 0, nw, nh); g.drawImage(t, 0, 0); t.width = 0;
        });
        w = cv.width = nw; h = cv.height = nh; T = c;
        if (!gl) { cv.getContext("2d").drawImage(tudo, 0, 0); cv.classList.add("pronto"); return; }
        gl.viewport(0, 0, w, h); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, tudo); tudo.width = 0;
        var lamp = c.f.indexOf("santa") > -1, X = (c.x + CHAMA[0] * c.s) * k, Y = (c.y + CHAMA[1] * c.s) * k;
        gl.uniform2f(U.r, w, h); gl.uniform3f(U.ch, X, Y, lamp ? 620 * c.s * k : 0);
        gl.uniform2f(U.ori, lamp ? X : p.x * k, lamp ? Y : p.y * k);
        des(); cv.classList.add("pronto");
      });
    }
    function des() {
      var s = T.s * k, a = tempo * .32, A = 9 * s, M = 26 * s;
      gl.uniform2f(U.o1, Math.sin(a) * A + ax * M, Math.cos(a * .8) * A + ay * M * .6);
      gl.uniform2f(U.o2, Math.sin(a + 2.2) * A - ax * M * .8, Math.cos(a * .8 + 1.4) * A + ay * M * .6);
      gl.uniform2f(U.o3, Math.sin(a + 4.1) * A * .7 + ax * M * .35, Math.cos(a * .8 + 3) * A * .7 - ay * M * .3);
      gl.uniform1f(U.t, tempo); gl.uniform1f(U.re, reduz.matches ? 2 : 1 - Math.pow(1 - Math.min(re, 1), 2)); gl.uniform3f(U.pt, px * k, py * k, fp);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    }
    function quadro(a) {
      if (!vis || reduz.matches || document.hidden) { roda = false; return; }
      requestAnimationFrame(quadro);
      if (toque && re >= 1 && (vez = !vez)) return;
      var d = ult ? Math.min(.05, (a - ult) / 1000) : .016; ult = a; tempo += d; re += d / 1.7;
      ax += (mx - ax) * .06; ay += (my - ay) * .06; fp += (dentro - fp) * .07;
      des();
    }
    function ligar() { if (roda || !gl || !T || reduz.matches) return; roda = true; ult = 0; requestAnimationFrame(quadro); }
    if (!toque) {
      area.addEventListener("pointermove", function (e) { var b = cv.getBoundingClientRect(); px = e.clientX - b.left; py = e.clientY - b.top; mx = px / b.width * 2 - 1; my = py / b.height * 2 - 1; dentro = 1; }, { passive: true });
      area.addEventListener("pointerleave", function () { dentro = mx = my = 0; });
    }
    new IntersectionObserver(function (e) { vis = e[0].isIntersecting; if (vis) ligar(); }).observe(cv);
    document.addEventListener("visibilitychange", function () { if (!document.hidden) ligar(); });
    cv.addEventListener("webglcontextlost", function (e) { e.preventDefault(); T = null; roda = false; cv.classList.remove("pronto"); });
    var to, lw = 0, lh = 0;
    new ResizeObserver(function () { var b = area.getBoundingClientRect(); if (Math.abs(b.width - lw) < 1 && Math.abs(b.height - lh) < 1) return; var pri = !lw; lw = b.width; lh = b.height; clearTimeout(to); to = setTimeout(function () { montar().then(ligar); }, pri ? 0 : 160); }).observe(area);
  }
  /* as de baixo so nascem quando estao chegando */
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); iniciar(e.target); } }); }, { rootMargin: "60% 0px" });
  cvs.forEach(function (c) { io.observe(c); });
})();
