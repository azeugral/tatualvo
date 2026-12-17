"""Gera index.html e pedido.html (a marca SVG entra embutida)."""
import os,re,subprocess,sys
# o cliente edita index.html e pedido.html pelo /admin: gerar de novo apagaria o que ele mudou
if '--forcar' not in sys.argv:
    g=lambda *x:subprocess.run(['git',*x],cwd=os.path.dirname(os.path.abspath(__file__)),capture_output=True,text=True,encoding='utf-8').stdout
    g('fetch','-q')
    if 'Editor: atualização feita por' in g('log','--all','--format=%s'):sys.exit('O cliente ja editou pelo painel. Mexa direto no HTML. Para gerar mesmo assim e perder as edicoes dele: --forcar')
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');V='5'
M=open(R+'/assets/img/marca.svg').read().replace('role="img" aria-label="ALVO Tattoo"','aria-hidden="true"')
mi=re.sub(r'^<svg[^>]*>|</svg>$','',M);vb=re.search(r'viewBox="([^"]+)"',M)[1]
# placa da capsula: fundo com a marca vazada; o ouro corre por baixo, sem redesenhar nada
vx,vy,vw,vh=map(int,vb.split());fol=120
PL=f'<span class="folha"><i class="folha__jan"><i class="folha__ouro"></i><i class="folha__brilho"></i></i><svg viewBox="{vx-fol} {vy-fol} {vw+2*fol} {vh+2*fol}" aria-hidden="true"><mask id="vazado" maskUnits="userSpaceOnUse" x="{vx-fol}" y="{vy-fol}" width="{vw+2*fol}" height="{vh+2*fol}"><rect x="{vx-fol}" y="{vy-fol}" width="{vw+2*fol}" height="{vh+2*fol}" fill="#fff"/><g fill="#000">{mi}</g></mask><rect x="{vx-fol}" y="{vy-fol}" width="{vw+2*fol}" height="{vh+2*fol}" fill="#001005" mask="url(#vazado)"/></svg></span>'
URL='https://tatualvo.com.br/'
WA='https://wa.me/5541997971226'
def cab(t,d,corpo='',cam='',indexa=True,extra=''):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="robots" content="{'index,follow,max-image-preview:large' if indexa else 'noindex'}">{f"""
<link rel="canonical" href="{URL}{cam}">""" if indexa else ''}
<meta name="theme-color" content="#001005">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:url" content="{URL}{cam}">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:image" content="{URL}assets/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/img/favicon-192.png" sizes="192x192"><link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/abril-fatface.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/arte/santa.svg?v=3" as="fetch" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={V}">
<script>document.documentElement.classList.add("js");</script>
{extra}</head>
<body{corpo}>
<!--email_off-->
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
'''
def topo(b,rol):
    return f'''<header class="topo" data-topo><div class="wrap">
<a class="marca{' marca--rolada' if rol else ''}" href="./" aria-label="Alvo, início">{M}</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" data-menu>Menu</button>
<nav aria-label="Principal"><ul class="menu" id="menu">
<li><a href="{b}#trabalhos">Trabalhos</a></li><li><a href="{b}#artista">O artista</a></li><li><a href="{b}#consultoria">Consultoria</a></li><li><a href="{b}#prints">Prints</a></li>
<li><a class="menu__cta" href="pedido.html">Pedir consultoria</a></li></ul></nav>
</div></header>
'''
ROD=f'''<footer class="rodape" data-ed-secao="Rodapé"><div class="wrap">
<a class="marca" href="./" aria-label="Alvo, início">{M}</a>
<ul><li data-ed="Cidade ou endereço">Curitiba, PR</li><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp (41) 99797-1226</a></li><li><a href="https://www.instagram.com/tatualvo/" target="_blank" rel="noopener">@tatualvo</a></li><li><a href="mailto:tatualvo@gmail.com">tatualvo@gmail.com</a></li></ul>
<p class="base">Site por <a href="https://lrgz.com.br" target="_blank" rel="noopener">L R G Z</a></p>
</div></footer>
'''
OB=[('iansa','Iansã em blackwork na coxa'),('flor','Dama de elmo e flor vermelha'),('roxa','Dama de cigarro e pele roxa'),('braco','Fechamento de braço em fluido'),('rosas','Dama com coroa de rosas e fumaça'),('rainha','Rainha ruiva de armadura'),('reptil','Criatura de escamas em blackwork'),('lanterna','Coração na lanterna'),('faca','Dama com adaga gravada'),('capuz','Figura encapuzada de armadura'),('texugo','Texugo neotradicional')]
def obra(n,a):
    L=n=='braco'
    return f'<button class="obra moldura{" obra--larga" if L else ""}" type="button" data-obra data-revela><img data-ed="Foto" src="assets/obras/{n}-p.webp" data-full="assets/obras/{n}.webp" alt="{a}" width="{1680 if L else 840}" height="{1120 if L else 1050}" fetchpriority="low" decoding="async"><span class="so-leitor" data-ed="Nome da tatuagem">{a}</span></button>'
def par(n,t,d,a,b):
    return f'''<figure class="par" data-revela><div class="par__f"><div class="moldura"><img data-ed="Foto do desenho" src="assets/obras/p-{n}.webp" alt="{a}" width="900" height="1125" decoding="async"></div><div class="moldura"><img data-ed="Foto da tatuagem" src="assets/obras/s-{n}.webp" alt="{b}" width="900" height="1125" decoding="async"></div></div><figcaption><b data-ed="Nome">{t}</b><span data-ed="Detalhe">{d}</span></figcaption></figure>'''
import json
LD='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"TattooParlor","name":"Alvo Tattoo","alternateName":"Tatualvo","url":URL,"image":URL+"assets/img/og.jpg","logo":URL+"assets/img/favicon-192.png","telephone":"+55 41 99797-1226","email":"tatualvo@gmail.com","address":{"@type":"PostalAddress","addressLocality":"Curitiba","addressRegion":"PR","addressCountry":"BR"},"founder":{"@type":"Person","name":"Alvaro"},"sameAs":["https://www.instagram.com/tatualvo/"]},ensure_ascii=False)+'</script>\n'
idx=cab('Alvo · Tatuador neotradicional em Curitiba','Alvaro, o Alvo: tatuagem neotradicional e blackwork em Curitiba. Projetos exclusivos, com consultoria artística gratuita antes do sinal.',extra='<meta name="google-site-verification" content="64Qj4-bcB7_rZH5G08DCsBFrPqE-J-4_eyNy5Hac4qU">\n'+LD)+topo('',1)+f'''<main id="conteudo">
<section class="abertura" aria-label="Abertura" data-ed-secao="Abertura">
<div class="arte" data-arte="abertura" aria-hidden="true"></div>
<div class="abertura__centro">
<h1 class="capsula" data-capsula><span class="so-leitor">Alvo, tatuador neotradicional em Curitiba</span>{PL}</h1>
</div>
<div class="faixa"><div class="wrap">
<div class="cel"><p class="frase" data-ed="Frase">Trazendo à tona seu maior desejo</p><span data-ed="Linha de baixo">Tatuador neotradicional em Curitiba</span></div>
<a class="cel" href="pedido.html"><b class="sub" style="justify-self:start" data-ed="Chamada da consultoria">Pedir consultoria</b><span data-ed="Texto da consultoria">Gratuita, antes de qualquer sinal</span></a>
<a class="cel" href="#trabalhos"><b class="sub" style="justify-self:start" data-ed="Chamada dos trabalhos">Ver trabalhos</b><span data-ed="Texto dos trabalhos">Neotrad colorido e blackwork</span></a>
</div></div>
</section>

<section class="secao" id="trabalhos" data-ed-secao="Trabalhos"><div class="wrap">
<div class="cabeca" data-revela><h2 data-ed="Título">Trabalhos recentes</h2><p data-ed="Texto">Projetos exclusivos, feitos para encaixar no corpo e no gosto de uma pessoa específica.</p></div>
<div class="obras" data-ed-lista="Tatuagens" data-ed-alt="{{Nome da tatuagem}}">{''.join(obra(*o) for o in OB)}</div>
<div class="acoes"><a class="botao" href="pedido.html" data-ed="Botão">Quero o meu projeto</a><a class="botao botao--linha" href="https://www.instagram.com/tatualvo/" target="_blank" rel="noopener">@tatualvo</a></div>
</div></section>

<section class="secao artista com-arte" id="artista" data-ed-secao="O artista"><div class="arte" data-arte="artista" data-calma aria-hidden="true"></div><div class="wrap artista__in">
<div class="moldura" data-revela><img data-ed="Sua foto" src="assets/img/alvaro.webp" alt="Alvaro, o Alvo, de óculos redondos sob luz verde" width="1080" height="1080" decoding="async"></div>
<div class="artista__t" data-revela><h2 data-ed="Título">O cara por trás das armaduras</h2>
<p data-ed="Texto">Salve, Alvaro aqui! Comecei a estudar tatuagem ainda adolescente, pratiquei ilustração e me formei em design gráfico.</p>
<p data-ed="Texto">Hoje, crio artes com profundidade, onde cada cor é pensada pra atender a uma função, cada elemento tem seu papel na composição e na história por trás da peça.</p>
<p data-ed="Texto">Trabalho com o estilo neotradicional colorido e sigo aprimorando técnica, projeto e atendimento para aqueles que procuram pelo meu trabalho.</p></div>
</div></section>

<section class="secao papel" id="processo" data-ed-secao="Do papel à pele"><div class="wrap">
<div class="cabeca" data-revela><h2 data-ed="Título">Do papel à pele</h2><p data-ed="Texto">Prefiro começar o projeto no papel, para ter uma noção melhor dos detalhes.</p></div>
<div class="pares" data-ed-lista="Desenho e tatuagem">{par('iansa','Iansã','Do decalque ao blackwork','Decalque da Iansã em linha azul','Tatuagem da Iansã em blackwork')}{par('braco','Fluido','Riscado à mão no próprio braço','Traços roxos riscados no braço','Braço fechado com formas fluidas em preto')}{par('cachimbo','Preto-velho','Do sketch à perna','Desenho a lápis de cachimbo com terço','Tatuagem de cachimbo com terço na perna')}</div>
</div></section>

<section class="secao com-arte" id="consultoria" data-ed-secao="Consultoria"><div class="arte" data-arte="consultoria" data-calma aria-hidden="true"></div><div class="wrap consulta">
<div class="consulta__t" data-revela><h2 data-ed="Título">Consultoria artística <b>gratuita</b></h2><p data-ed="Texto">Sabe aquela ideia que você não consegue tirar do papel? Eu te ajudo a trazer ela pra realidade, antes de você transferir qualquer centavo.</p></div>
<ol class="linhas" data-ed-lista="Etapas">
<li data-revela><h3 data-ed="Etapa">Conversa</h3><p data-ed="Texto da etapa">A gente conversa pessoalmente ou por chamada, alinha os pontos da arte e eu explico o que pode deixar a sua tatuagem ainda melhor.</p></li>
<li data-revela><h3 data-ed="Etapa">Orçamento</h3><p data-ed="Texto da etapa">Com a primeira versão do projeto confirmada, eu faço o orçamento.</p></li>
<li data-revela><h3 data-ed="Etapa">Sinal</h3><p data-ed="Texto da etapa">Com o sinal, o seu espaço no estúdio já fica reservado.</p></li>
<li data-revela><h3 data-ed="Etapa">Atualizações</h3><p data-ed="Texto da etapa">Até o dia da sessão eu continuo trabalhando na arte e te mando atualizações, pra gente alterar o que precisar.</p></li>
<li data-revela><h3 data-ed="Etapa">Sessão</h3><p data-ed="Texto da etapa">Materiais de qualidade e um lanchinho pra gente comer no dia.</p></li>
</ol></div></section>

<section class="secao" id="prints" data-ed-secao="Prints"><div class="wrap">
<div class="cabeca" data-revela><h2 data-ed="Título">Prints disponíveis</h2><p data-ed="Texto">As artes do Alvo para a parede, em 25 × 20 cm.</p></div>
<div class="prints">
<div class="prints__lista" data-ed-lista="Prints" data-ed-alt="Print {{Nome}}: {{Detalhe}}">
<figure class="moldura" data-revela><img data-ed="Foto" src="assets/obras/print-descanso.webp" alt="Print Merecido Descanso: cavaleira de armadura entre corujas e moldura dourada" width="1200" height="1500" decoding="async"><figcaption><b data-ed="Nome">Merecido Descanso</b><span data-ed="Detalhe">Finalista do concurso de Halloween Gralharia</span></figcaption></figure>
<figure class="moldura" data-revela><img data-ed="Foto" src="assets/obras/print-fool.webp" alt="Print The Fool: guerreira de cabelo prateado, armadura preta e rosas" width="1200" height="1500" decoding="async"><figcaption><b data-ed="Nome">The Fool</b><span data-ed="Detalhe">Carta zero do tarô, de armadura preta</span></figcaption></figure>
</div>
<div class="preco" data-revela><div class="preco__n" data-ed="Preço">R$ 60</div><p data-ed="Texto do preço">cada print, ou os dois por R$ 100</p><a class="botao" data-ed="Botão" target="_blank" rel="noopener" href="{WA}?text=Ol%C3%A1%2C%20Alvo!%20Vi%20os%20prints%20no%20site%20e%20quero%20comprar.">Quero um print</a></div>
</div></div></section>

<section class="final" aria-label="Pedir consultoria" data-ed-secao="Final">
<div class="arte" data-arte="final" data-calma aria-hidden="true"></div>
<div class="final__b"><h2 data-ed="Título">Nenhuma arte fica igual</h2><p data-ed="Texto">Sempre vai ter o seu toque, a sua energia e o meu molho, é claro.</p>
<div class="acoes"><a class="botao" href="pedido.html" data-ed="Botão">Pedir consultoria gratuita</a></div></div>
</section>
</main>
{ROD}<dialog class="luz" data-luz aria-label="Trabalho ampliado"><div class="moldura"><img alt=""></div><div class="luz__b"><button class="botao botao--linha" type="button" data-ant aria-label="Anterior">←</button><a class="botao" href="pedido.html" data-quero>Quero nessa pegada</a><button class="botao botao--linha" type="button" data-prox aria-label="Próxima">→</button></div><button class="botao botao--linha luz__x" type="button" data-x>Fechar</button></dialog>
<script src="assets/js/arte.js?v={V}"></script><script src="assets/js/site.js?v={V}"></script>
<!--/email_off-->
</body></html>
'''
def abs_(h):
    h=re.sub(r'(href|src|data-full)="assets/',r'\1="/assets/',h);h=h.replace('href="pedido.html','href="/pedido').replace('href="./#','href="/#').replace('href="./"','href="/"')
    return h
open(R+'/index.html','w',encoding='utf-8').write(abs_(idx))
def fich(nome,ops): return '<div class="fichas" data-ed-lista="Opções: '+nome+'">'+''.join(f'<label class="ficha"><input type="radio" name="{nome}" value="{o}"><span data-ed="Opção">{o}</span></label>' for o in ops)+'</div>'
ped=cab('Pedir consultoria · Alvo','Conte a sua ideia e receba uma consultoria artística gratuita com o Alvo, tatuador neotradicional em Curitiba.',' class="interna"','pedido')+topo('./',0)+f'''<main class="pedido" id="conteudo">
<aside class="lado" data-ed-secao="Título da página"><div class="lado__in">
<div class="arte" data-arte="pedido" data-calma aria-hidden="true"></div>
<h1 data-ed="Título">Conte a sua ideia</h1>
<ol class="passos"><li><button type="button">A ideia</button></li><li><button type="button">O corpo</button></li><li><button type="button">Você</button></li><li><button type="button">Revisar e enviar</button></li></ol>
</div></aside>
<form class="form" id="form" novalidate>
<div class="prog"><i></i></div>
<section class="etapa" data-ed-secao="Passo 1"><h2 data-ed="Título">A ideia</h2><p data-ed="Texto">Não precisa estar pronta. A consultoria existe pra isso.</p>
<div class="refe" data-refe hidden><div class="moldura"><img alt=""></div><p><span></span><br><button type="button">Remover referência</button></p></div>
<fieldset class="campo"><legend data-ed="Pergunta">Qual estilo combina com você?</legend>{fich('Estilo',['Neotrad colorido','Blackwork','Fluido','Ainda não sei'])}</fieldset>
<fieldset class="campo"><legend data-ed="Pergunta">E o tema?</legend>{fich('Tema',['Damas e armaduras','Flores','Animais','Religioso','Outra ideia'])}</fieldset>
<div class="campo"><label for="ideia" data-ed="Pergunta">Conte a sua ideia</label><textarea id="ideia" name="Ideia" placeholder="Elementos, cores, significado, o que não pode faltar"></textarea><p class="erro" hidden>Escreva pelo menos uma frase sobre a ideia.</p></div>
</section>
<section class="etapa" hidden data-ed-secao="Passo 2"><h2 data-ed="Título">O corpo</h2><p data-ed="Texto">O projeto é desenhado para encaixar no lugar escolhido.</p>
<fieldset class="campo"><legend data-ed="Pergunta">Onde vai ser?</legend>{fich('Local',['Braço','Antebraço','Mão','Perna','Coxa','Costas','Peito','Costela','Outro lugar'])}</fieldset>
<fieldset class="campo"><legend data-ed="Pergunta">Que tamanho você imagina?</legend>{fich('Tamanho',['Até 10 cm','10 a 20 cm','Maior que 20 cm','Fechamento','Não sei'])}</fieldset>
<fieldset class="campo"><legend data-ed="Pergunta">Já tem tatuagem por perto?</legend>{fich('Tatuagem por perto',['Não','Sim'])}</fieldset>
</section>
<section class="etapa" hidden data-ed-secao="Passo 3"><h2 data-ed="Título">Você</h2><p data-ed="Texto">Para o Alvo saber com quem está falando.</p>
<div class="campo"><label for="nome" data-ed="Pergunta">Seu nome</label><input type="text" id="nome" name="Nome" autocomplete="name"><p class="erro" hidden>Preencha o seu nome.</p></div>
<fieldset class="campo"><legend data-ed="Pergunta">Quando você pode?</legend>{fich('Disponibilidade',['Dias de semana','Fim de semana','Qualquer dia'])}</fieldset>
</section>
<section class="etapa" hidden data-ed-secao="Passo 4"><h2 data-ed="Título">Revisar e enviar</h2><p data-ed="Texto">O pedido abre pronto no WhatsApp do Alvo. Mande as suas referências em foto logo depois.</p><dl class="rev"></dl></section>
<div class="nav-form"><button class="botao botao--linha" type="button" data-volta hidden>Voltar</button><button class="botao" type="submit">Continuar</button></div>
</form></main>
<script src="assets/js/arte.js?v={V}"></script><script src="assets/js/site.js?v={V}"></script><script src="assets/js/pedido.js?v={V}"></script>
<!--/email_off-->
</body></html>
'''
open(R+'/pedido.html','w',encoding='utf-8').write(abs_(ped))
p404=cab('Página não encontrada · Alvo','Esta página não existe.',' class="interna"',indexa=False)+topo('./',0)+f'''<main id="conteudo"><section class="final" aria-label="Página não encontrada">
<div class="arte" data-arte="final" data-calma aria-hidden="true"></div>
<div class="final__b"><h1 style="font-size:clamp(2.6rem,6vw,5rem)">Errou o alvo</h1><p>Esta página não existe ou mudou de lugar.</p><div class="acoes"><a class="botao" href="./">Voltar ao início</a></div></div>
</section></main>
{ROD}<script src="assets/js/arte.js?v={V}"></script><script src="assets/js/site.js?v={V}"></script>
<!--/email_off-->
</body></html>
'''
open(R+'/404.html','w',encoding='utf-8').write(abs_(p404))
open(R+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nDisallow: /admin\n\nSitemap: {URL}sitemap.xml\n')
open(R+'/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}</loc></url><url><loc>{URL}pedido</loc></url></urlset>\n')
open(R+'/_headers','w').write('/assets/*\n  Cache-Control: public, max-age=604800\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
open(R+'/.nojekyll','w').close()
