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

  var luz = document.querySelector("[data-luz]"); if (!luz) return;
  var obras = [].slice.call(document.querySelectorAll("[data-obra]")), img = luz.querySelector("img"), q = luz.querySelector("[data-quero]"), at = 0;
  function ver(i) {
    at = (i + obras.length) % obras.length; var o = obras[at];
    img.src = "assets/obras/" + o.dataset.obra + ".webp"; img.alt = o.querySelector("img").alt;
    q.href = "pedido.html?ref=" + o.dataset.obra;
  }
  obras.forEach(function (o, i) { o.addEventListener("click", function () { ver(i); luz.showModal(); }); });
  luz.querySelector("[data-ant]").onclick = function () { ver(at - 1); };
  luz.querySelector("[data-prox]").onclick = function () { ver(at + 1); };
  luz.querySelector("[data-x]").onclick = function () { luz.close(); };
  luz.addEventListener("click", function (e) { if (e.target === luz) luz.close(); });
  luz.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft") ver(at - 1); if (e.key === "ArrowRight") ver(at + 1); });
})();
