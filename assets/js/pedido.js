(function () {
  "use strict";
  var ZAP = "5541997971226";
  var f = document.getElementById("form"), et = [].slice.call(f.querySelectorAll(".etapa")), pa = [].slice.call(document.querySelectorAll(".passos li"));
  var volta = f.querySelector("[data-volta]"), vai = f.querySelector("[type=submit]"), bar = f.querySelector(".prog i"), rev = f.querySelector(".rev"), at = 0;
  var q = new URLSearchParams(location.search), ref = (q.get("ref") || "").trim().slice(0, 120), foto = q.get("foto") || "", cx = f.querySelector("[data-refe]");
  // a referencia vem do site: so vale com uma foto da propria pasta de imagens
  if (!ref || !/^assets\/(obras|img\/ed)\/[\w-]+\.(webp|jpg)$/.test(foto)) ref = null;
  if (ref) { cx.hidden = false; cx.querySelector("img").src = "/" + foto; cx.querySelector("span").textContent = "Na pegada de: " + ref; }
  // textos editaveis: o valor da opcao e o nome do passo acompanham o que esta escrito
  f.querySelectorAll(".ficha").forEach(function (l) { l.querySelector("input").value = l.querySelector("span").textContent.trim(); });
  et.forEach(function (e, i) { pa[i].querySelector("button").textContent = e.querySelector("h2").textContent; });
  cx.querySelector("button").onclick = function () { ref = null; cx.hidden = true; };

  function dados() {
    var d = new FormData(f), o = [];
    if (ref) o.push(["Referência", ref]);
    ["Estilo", "Tema", "Ideia", "Local", "Tamanho", "Tatuagem por perto", "Nome", "Disponibilidade"].forEach(function (k) { var v = (d.get(k) || "").trim(); if (v) o.push([k, v]); });
    return o;
  }
  function texto() {
    var o = dados(), nome = (f.elements.Nome.value || "").trim();
    return "Olá, Alvo! Sou *" + nome + "* e quero uma consultoria artística.\n\n" + o.filter(function (x) { return x[0] !== "Nome"; }).map(function (x) { return "*" + x[0] + ":* " + x[1]; }).join("\n") + "\n\n(pedido enviado pelo site)";
  }
  function erro(c, ruim) { var e = c.parentNode.querySelector(".erro"); e.hidden = !ruim; c.setAttribute("aria-invalid", ruim); if (ruim) c.focus(); return !ruim; }
  function valida(i) {
    if (i === 0) return ref && !f.elements.Ideia.value.trim() ? erro(f.elements.Ideia, false) : erro(f.elements.Ideia, f.elements.Ideia.value.trim().length < 6);
    if (i === 2) return erro(f.elements.Nome, f.elements.Nome.value.trim().length < 2);
    return true;
  }
  function ir(n, rola) {
    at = n;
    et.forEach(function (e, i) { e.hidden = i !== n; e.classList.toggle("entra", i === n); });
    pa.forEach(function (p, i) { p.classList.toggle("feito", i < n); p.querySelector("button").disabled = i > n; if (i === n) p.setAttribute("aria-current", "step"); else p.removeAttribute("aria-current"); });
    bar.style.transform = "scaleX(" + (n + 1) / et.length + ")";
    volta.hidden = n === 0; vai.textContent = n === et.length - 1 ? "Enviar pedido" : "Continuar";
    if (n === et.length - 1) {
      rev.textContent = "";
      dados().forEach(function (x) { var d = document.createElement("div"), a = document.createElement("dt"), b = document.createElement("dd"); a.textContent = x[0]; b.textContent = x[1]; d.append(a, b); rev.append(d); });
    }
    if (rola) scrollTo({ top: Math.max(0, f.getBoundingClientRect().top + scrollY - 64), behavior: "instant" });
  }
  f.addEventListener("input", function (e) { if (e.target.getAttribute("aria-invalid") === "true") erro(e.target, false); });
  f.addEventListener("submit", function (e) {
    e.preventDefault(); if (!valida(at)) return;
    if (at < et.length - 1) return ir(at + 1, true);
    window.open("https://wa.me/" + ZAP + "?text=" + encodeURIComponent(texto()), "_blank", "noopener");
  });
  volta.onclick = function () { ir(at - 1, true); };
  pa.forEach(function (p, i) { p.querySelector("button").onclick = function () { if (i < at) ir(i, true); }; });
  ir(0);
})();
