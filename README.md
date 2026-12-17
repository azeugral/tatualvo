# Alvo · @tatualvo

Prévia do site do tatuador Alvaro "Alvo" (Curitiba, PR). HTML, CSS e JS puros. Feito por [L R G Z](https://lrgz.com.br).

## Onde mexer

| O quê | Onde |
|---|---|
| Textos, lista de trabalhos, páginas | `tools/montar.py`, depois `python tools/montar.py` (gera `index.html` e `pedido.html`; não editar à mão) |
| Fotos | `tools/prep.py` (originais do Drive em `../_ref/drive-17-12`, o resto do Instagram) → `assets/obras/` |
| Marca e desenhos do fundo | `python tools/cartao.py` extrai tudo em vetor do PDF do cartão (`../_ref/cliente-17-12`) → `assets/img/marca.svg`, `assets/arte/` |
| Fundo vivo (posição das figuras, luz) | `assets/js/arte.js`, uma cena por seção |
| Conferências | `python tools/servir.py` aberto, depois `tools/auditar.py`, `tools/simetria.py` e `tools/fluidez.py` |
| Pedido e mensagem do WhatsApp | `assets/js/pedido.js` |
| Cache | subir `V` em `tools/montar.py` depois de mudar CSS, JS, vídeo ou imagem |

## CONFIRMAR

- Cor da logo: no PDF ela está em azul (parece marcação de acabamento); o site usa dourado.
- Endereço do estúdio (o site só diz Curitiba).
- Valor do sinal.
- Se faz cobertura (o pedido não pergunta).
- Prints: medida em cm, estoque, retirada ou envio.
- Autorização das fotos com clientes.
