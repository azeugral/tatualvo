# Alvo · @tatualvo

Site (https://tatualvo.com.br) do tatuador Alvaro "Alvo" (Curitiba, PR). HTML, CSS e JS puros. Feito por [L R G Z](https://lrgz.com.br).

## Onde mexer

| O quê | Onde |
|---|---|
| Textos, lista de trabalhos, páginas | `tools/montar.py`, depois `python tools/montar.py` (gera `index.html` e `pedido.html`). **Depois da primeira edição do cliente pelo painel, mexer direto no HTML**: o script para sozinho para não apagar o que ele mudou |
| Fotos | `tools/prep.py` (originais do Drive em `../_ref/drive-17-12`, o resto do Instagram) → `assets/obras/` |
| Marca e desenhos do fundo | `python tools/cartao.py` extrai tudo em vetor do PDF do cartão (`../_ref/cliente-17-12`) → `assets/img/marca.svg`, `assets/arte/` |
| Fundo vivo (posição das figuras, luz) | `assets/js/arte.js`, uma cena por seção |
| Conferências | `python tools/servir.py` aberto, depois `tools/auditar.py`, `tools/simetria.py` e `tools/fluidez.py` |
| Pedido e mensagem do WhatsApp | `assets/js/pedido.js` |
| Cache | subir `V` em `tools/montar.py` depois de mudar CSS, JS, vídeo ou imagem |

## Painel do cliente

`/admin` abre o editor do LRGZ Hub (login por código no e-mail, publicar vira commit na `main`). Antes de mexer aqui, sempre `git pull`.

- O que dá para editar está marcado no HTML: `data-ed-secao`, `data-ed`, `data-ed-lista`.
- A configuração (e-mails liberados, páginas) fica no KV do Hub, em `ed:site:tatualvo`.
- Fotos novas vão para `assets/img/ed/`. A foto ampliada é o `data-full` da miniatura.

## No ar

Cloudflare Pages, projeto `tatualvo`: cada push na `main` publica sozinho. O `www` redireciona para a raiz por regra na Cloudflare. A tag `google-site-verification` da home não pode sair (Search Console, daniel.largueza). O endereço antigo no github.io só redireciona (branch `gh-pages`).

## CONFIRMAR

- Cor da logo: no PDF ela está em azul (parece marcação de acabamento); o site usa dourado.
- Endereço do estúdio (o site só diz Curitiba).
- Valor do sinal.
- Se faz cobertura (o pedido não pergunta).
- Prints: medida em cm, estoque, retirada ou envio.
- Autorização das fotos com clientes.
