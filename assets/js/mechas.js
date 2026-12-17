/* Mechas: mesma família do mármore do site do Bernardo (ruído deformado cortado em faixas),
   aqui pintada como cabelo neotradicional: mecha verde ou dourada, fios gravados, brilho e contorno de ouro.
   Desvia dos elementos [data-livre], para fora da tela e respeita movimento reduzido. No celular toca o MP4 gravado daqui. */
(function () {
  "use strict";
  var cvs = document.querySelectorAll("canvas[data-mechas]");
  if (!cvs.length) return;
  var reduz = matchMedia("(prefers-reduced-motion: reduce)"), Z = 3;
  var FRAG = [
    "#extension GL_OES_standard_derivatives : enable",
    "precision highp float;",
    "uniform vec2 r;uniform float t,s,zf,ciclo,gr,px;uniform vec4 z[" + Z + "];",
    "float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}",
    "float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}",
    "float fb(vec2 p){float v=0.,a=.5;mat2 k=mat2(1.6,1.2,-1.2,1.6);for(int i=0;i<2;i++){v+=a*n(p);p=k*p;a*=.30;}return v*1.5;}",
    "void main(){",
    " vec2 fc=gl_FragCoord.xy,mn=vec2(min(r.x,r.y));float T=t*.035;",
    " vec2 o1=vec2(0.,T),o2=vec2(-T*.7),o3=vec2(T*.6),o4=vec2(-T*.4);",
    " if(ciclo>0.){float th=6.2831853*t/ciclo,R=.035*ciclo/6.2831853;o1=R*vec2(cos(th),sin(th));o2=R*vec2(cos(th+2.1),sin(th+2.1));o3=R*.85*vec2(cos(th+4.2),sin(th+4.2));o4=R*.56*vec2(cos(th+1.3),sin(th+1.3));}",
    " vec2 dv=vec2(0.);float liv=0.;float onda=(fb(fc/mn*1.3+vec2(7.,3.)+o1*2.)-.5)*zf*4.;",
    " for(int i=0;i<" + Z + ";i++){vec4 q4=z[i];if(q4.z>0.){float R=min(zf*1.4,min(q4.z,q4.w));vec2 q=clamp(fc,q4.xy-q4.zw+R,q4.xy+q4.zw-R);vec2 m=fc-q;float ln=length(m),sd=ln-R+onda;m=m/max(ln,1e-3)*smoothstep(0.,R,ln);dv+=m*exp(-max(sd,0.)/(zf*2.2))*zf*1.4;liv=max(liv,1.-smoothstep(-zf*.4,zf*2.4,sd));}}",
    " vec2 c=((fc-dv)-.5*r)/mn;if(r.y>r.x*1.05)c=vec2(c.y,-c.x);",
    " vec2 p=c*.92+vec2(s*7.13,s*3.71);",
    " vec2 a=vec2(fb(p+o1),fb(p+vec2(5.2,1.3)+o2));",
    " vec2 b=vec2(fb(p+1.5*a+vec2(1.7,9.2)+o3),fb(p+1.5*a+vec2(8.3,2.8)+o4));",
    " float w=fb(p+1.9*b);",
    " float ph=(p.x*.9+p.y*1.15+w*3.6)*4.2;float v=sin(ph),lv=liv*liv*(3.-2.*liv);",
    " float lim=-.28+lv*1.75,ev=v-lim,fe=max(fwidth(ev),1e-4);",
    " float dentro=smoothstep(-.6,.6,ev/fe);",
    /* q: posicao atravessando a mecha, zero no miolo */
    " float q=atan(cos(ph),v),fq=max(fwidth(ph),1e-4);",
    " float id=floor((ph+1.5707963)/6.2831853);float ouro=step(mod(id,2.),.5);",
    " float meia=acos(clamp(lim,-1.,1.))+1e-3;float u=clamp(1.-abs(q)/meia,0.,1.);",
    " float luz=n(p*1.7+b*2.+3.);",
    " float brilho=exp(-pow((q/meia-.22)*3.4,2.))*smoothstep(.38,.78,luz);",
    " vec3 vd=mix(vec3(.025,.170,.085),vec3(.060,.450,.215),smoothstep(0.,.9,u)*(.45+.55*luz));vd=mix(vd,vec3(.44,.80,.52),brilho*.62);",
    " vec3 au=mix(vec3(.420,.250,.040),vec3(.900,.650,.170),smoothstep(0.,.9,u)*(.5+.5*luz));au=mix(au,vec3(1.,.93,.64),brilho*.85);",
    " vec3 cor=mix(vd,au,ouro);",
    /* fios gravados: finos, afinam e somem onde a luz bate */
    " float K=3.6,fr=fract(q*K+.5),dl=(.5-abs(fr-.5))/(fq*K);",
    " float esp=px*(.35+1.1*smoothstep(.25,.75,n(p*2.6+9.)));",
    " float fio=(1.-smoothstep(esp-.5,esp+.7,dl))*(1.-smoothstep(.10,.30,fq*K))*(1.-brilho*.8)*smoothstep(.02,.2,u);",
    " cor=mix(cor,cor*.16,fio*.85);",
    " vec3 fundo=vec3(.043,.114,.075);",
    " vec3 sai=mix(fundo,cor,dentro);",
    /* contorno: preto por dentro, filete de ouro por fora */
    " float de=ev/fe;float preto=(1.-smoothstep(px*2.2-.6,px*2.2+.6,abs(de-px*1.2)))*(1.-smoothstep(.85,1.,lv));",
    " sai=mix(sai,vec3(.012,.035,.022),preto);",
    " float fil=(1.-smoothstep(px*.75-.5,px*.75+.6,abs(de+px*2.4)))*(1.-smoothstep(.55,.95,lv));",
    " sai=mix(sai,mix(vec3(.62,.44,.12),vec3(1.,.90,.55),smoothstep(.35,.75,luz)),fil*(1.-smoothstep(.10,.35,fe)));",
    " gl_FragColor=vec4(sai+(h(fc+fract(t))-.5)*.035*gr,1.);",
    "}"].join("\n");

  var fontes = new Promise(function (ok) {
    var f = function () { document.documentElement.classList.add("fontes"); ok(); };
    setTimeout(f, 1500);
    if (document.fonts && document.fonts.load) document.fonts.load("1em 'Alvo Titulo'").then(f, f); else f();
  });

  function iniciar(cv) {
    var gravar = cv.hasAttribute("data-gravar");
    var gl = cv.getContext("webgl", { antialias: false, alpha: false, preserveDrawingBuffer: gravar });
    if (!gl || !gl.getExtension("OES_standard_derivatives")) { cv.classList.add("sem-gl"); return; }
    var par = gl.getExtension("KHR_parallel_shader_compile"), pg = gl.createProgram();
    [[gl.VERTEX_SHADER, "attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}"], [gl.FRAGMENT_SHADER, FRAG]].forEach(function (x) {
      var o = gl.createShader(x[0]); gl.shaderSource(o, x[1]); gl.compileShader(o); gl.attachShader(pg, o); x.o = o;
      pg.logs = (pg.logs || []).concat(o);
    });
    gl.linkProgram(pg);
    (function espera() {
      if (par && !gravar && !gl.getProgramParameter(pg, par.COMPLETION_STATUS_KHR)) return requestAnimationFrame(espera);
      if (!gl.getProgramParameter(pg, gl.LINK_STATUS)) { console.error(pg.logs.map(function (o) { return gl.getShaderInfoLog(o); }).join("\n")); cv.classList.add("sem-gl"); return; }
      fontes.then(montar);
    })();
    function montar() {
      gl.useProgram(pg);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      var l = gl.getAttribLocation(pg, "p"); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
      var U = {}; ["r", "t", "s", "z", "zf", "ciclo", "gr", "px"].forEach(function (k) { U[k] = gl.getUniformLocation(pg, k); });
      gl.uniform1f(U.s, +(cv.dataset.semente || 0)); gl.uniform1f(U.ciclo, gravar ? 20 : 0); gl.uniform1f(U.gr, gravar ? 0 : 1);
      var area = cv.parentNode, livres = [].slice.call(area.querySelectorAll("[data-livre]"), 0, Z);
      var zn = new Float32Array(Z * 4), al = new Float32Array(Z * 4), zf = 1, w = 0, hh = 0, prim = true, vis = true, roda = false, ult = 0, tempo = +(cv.dataset.tempo || 12), ini = 0, am = [], aj = 0;
      var esc = matchMedia("(pointer: coarse)").matches ? 1 : 1.5;
      function medir() {
        var d = gravar ? devicePixelRatio : Math.min(devicePixelRatio || 1, esc), b = cv.getBoundingClientRect(), nw = Math.max(1, Math.round(b.width * d)), nh = Math.max(1, Math.round(b.height * d)), k0 = w ? nw / w : 1;
        w = nw; hh = nh;
        if (cv.width !== w || cv.height !== hh) { cv.width = w; cv.height = hh; gl.viewport(0, 0, w, hh); for (var j = 0; j < zn.length; j++) zn[j] *= k0; }
        var k = w / b.width; al.fill(0);
        livres.forEach(function (e, i) {
          var q = e.getBoundingClientRect(), f = +(e.dataset.livre || 0); if (!q.width) return;
          al.set([(q.left - b.left + q.width / 2) * k, (b.bottom - q.bottom + q.height / 2) * k, (q.width / 2 + f) * k, (q.height / 2 + f) * k], i * 4);
        });
        zf = Math.min(w, hh) * .05; gl.uniform1f(U.px, Math.max(1, k));
        if (prim || !roda) { zn.set(al); prim = false; }
        des();
      }
      function des() { gl.uniform2f(U.r, w, hh); gl.uniform1f(U.t, tempo); gl.uniform4fv(U.z, zn); gl.uniform1f(U.zf, zf); gl.drawArrays(gl.TRIANGLES, 0, 3); }
      function quadro(a) {
        if (!vis || reduz.matches || document.hidden) { roda = false; return; }
        var br = ult ? a - ult : 16.7; ult = a; if (!ini) ini = a;
        if (aj < 3 && a - ini > 2500) { am.push(br); if (am.length === 60) { am.sort(function (x, y) { return x - y; }); if (am[30] > 22 && esc > .5) { esc = Math.max(.5, esc * .75); aj++; medir(); } am = []; } }
        tempo += Math.min(.05, br / 1000);
        for (var j = 0; j < zn.length; j++) { var d = al[j] - zn[j]; zn[j] = Math.abs(d) < .5 ? al[j] : zn[j] + d * .12; }
        des(); requestAnimationFrame(quadro);
      }
      function ligar() { if (roda || reduz.matches) return; roda = true; ult = 0; requestAnimationFrame(quadro); }
      if (gravar) { medir(); cv.classList.add("pronto"); window.__quadro = function (s) { tempo = s; des(); gl.finish(); return true; }; return; }
      new IntersectionObserver(function (e) { vis = e[0].isIntersecting; if (vis) ligar(); }).observe(cv);
      document.addEventListener("visibilitychange", function () { if (!document.hidden) ligar(); });
      var to, re = function () { clearTimeout(to); to = setTimeout(medir, 80); };
      addEventListener("resize", re); if (window.ResizeObserver) new ResizeObserver(re).observe(area);
      medir(); requestAnimationFrame(function () { cv.classList.add("pronto"); ligar(); });
    }
  }
  function video(cv) {
    var n = cv.dataset.mechas, v = document.createElement("video");
    v.muted = v.loop = v.playsInline = true; v.setAttribute("muted", ""); v.setAttribute("playsinline", ""); v.setAttribute("aria-hidden", "true");
    v.preload = "auto"; v.poster = "assets/video/" + n + ".webp"; v.src = "assets/video/" + n + ".mp4?v=1"; v.className = "pronto";
    cv.parentNode.replaceChild(v, cv); fontes.then(function () {});
    if (reduz.matches) return;
    new IntersectionObserver(function (e) { if (e[0].isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); }).observe(v);
  }
  var cel = matchMedia("(pointer: coarse)").matches && Math.min(screen.width, screen.height) < 600;
  cvs.forEach(function (c) { if (cel && !c.hasAttribute("data-gravar")) video(c); else iniciar(c); });
})();
