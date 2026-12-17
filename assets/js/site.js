(function () {
  "use strict";
  var topo = document.querySelector("[data-topo]"), mb = document.querySelector("[data-menu]");
  function menu(a) { topo.classList.toggle("aberto", a); mb.setAttribute("aria-expanded", a); mb.textContent = a ? "Fechar" : "Menu"; }
  mb.addEventListener("click", function () { menu(!topo.classList.contains("aberto")); });
  document.getElementById("menu").addEventListener("click", function (e) { if (e.target.closest("a")) menu(false); });
  addEventListener("keydown", function (e) { if (e.key === "Escape") menu(false); });
  var ab = document.querySelector(".abertura");
  if (ab) new IntersectionObserver(function (e) { topo.classList.toggle("cheio", e[0].intersectionRatio < .35); }, { threshold: [0, .35, .7] }).observe(ab);
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("visto"); io.unobserve(e.target); } }); }, { rootMargin: "0px 0px -6% 0px" });
  document.querySelectorAll("[data-revela]").forEach(function (e) { io.observe(e); });

  /* grades editaveis: quando a ultima linha nao fecha, ela fica centralizada */
  function centra(grade, itens, cols, colsCel, mq) {
    if (!grade || !itens.length) return;
    var largo = function (e) { return e.classList.contains("obra--larga") ? 2 : 1; };
    function ajusta() {
      var c = mq.matches ? colsCel : cols, figs = itens.filter(function (e) { return !(mq.matches && e.classList.contains("preco")); });
      itens.forEach(function (e) { e.style.gridColumnStart = ""; });
      var r = figs.reduce(function (s, e) { return s + largo(e); }, 0) % c, fim = figs.slice(-r);
      var usa = c > 1 && r > 0 && !fim.some(function (e) { return largo(e) > 1; });
      grade.classList.toggle("impar", usa); grade.style.setProperty("--n", c * 2);
      if (usa) fim.forEach(function (e, i) { e.style.gridColumnStart = c - r + 1 + i * 2; });
    }
    ajusta(); mq.addEventListener("change", ajusta);
  }
  var todos = function (s) { return [].slice.call(document.querySelectorAll(s)); };
  centra(document.querySelector(".obras"), todos(".obra"), 3, 2, matchMedia("(max-width:700px)"));
  centra(document.querySelector(".pares"), todos(".par"), 3, 1, matchMedia("(max-width:900px)"));
  var pr = todos(".prints__lista>figure");
  centra(document.querySelector(".prints"), pr.slice(0, 1).concat(todos(".prints .preco"), pr.slice(1)), 3, 2, matchMedia("(max-width:860px)"));

  var luz = document.querySelector("[data-luz]"); if (!luz) return;
  var obras = [].slice.call(document.querySelectorAll("[data-obra]")), img = luz.querySelector("img"), q = luz.querySelector("[data-quero]"), at = 0;
  function ver(i) {
    at = (i + obras.length) % obras.length; var f = obras[at].querySelector("img"), p = f.getAttribute("src");
    img.src = f.dataset.full || p; img.alt = f.alt;
    q.href = "/pedido?ref=" + encodeURIComponent(f.alt) + "&foto=" + encodeURIComponent(p.replace(/^\//, ""));
  }
  obras.forEach(function (o, i) { o.setAttribute("aria-label", "Ampliar: " + o.querySelector("img").alt); o.addEventListener("click", function () { ver(i); luz.showModal(); }); });
  luz.querySelector("[data-ant]").onclick = function () { ver(at - 1); };
  luz.querySelector("[data-prox]").onclick = function () { ver(at + 1); };
  luz.querySelector("[data-x]").onclick = function () { luz.close(); };
  luz.addEventListener("click", function (e) { if (e.target === luz) luz.close(); });
  luz.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft") ver(at - 1); if (e.key === "ArrowRight") ver(at + 1); });
})();
