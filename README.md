# Alvo · @tatualvo

Prévia do site do tatuador Alvaro "Alvo" (Curitiba, PR). HTML, CSS e JS puros. Feito por [L R G Z](https://lrgz.com.br).

## Onde mexer

| O quê | Onde |
|---|---|
| Textos, lista de trabalhos, páginas | `tools/montar.py`, depois `python tools/montar.py` (gera `index.html` e `pedido.html`; não editar à mão) |
| Fotos | `tools/prep.py` (recortes a partir de `../_ref/ig`) → `assets/obras/` |
| Marca ALVO em vetor | `tools/marca.py` → `assets/img/marca.svg` |
| Fundo de mechas | `assets/js/mechas.js` (WebGL no computador) |
| Vídeos do celular | `python tools/gravar.py` com `python tools/servir.py` aberto (porta 8798). Regravar depois de mexer no fundo |
| Pedido e mensagem do WhatsApp | `assets/js/pedido.js` |
| Cache | subir `V` em `tools/montar.py` depois de mudar CSS, JS, vídeo ou imagem |

## CONFIRMAR

- Uso da marca ALVO desenhada por ele como logo oficial.
- Endereço do estúdio (o site só diz Curitiba).
- Valor do sinal.
- Se faz cobertura (o pedido não pergunta).
- Prints: medida em cm, estoque, retirada ou envio.
- Autorização das fotos com clientes.
