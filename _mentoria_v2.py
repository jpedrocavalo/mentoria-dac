# Gera as duas páginas da mentoria (Turma e Individual) no visual novo.
# Uso: python mentoria_v2.py "<pasta PáginasMentoria>"
import sys, pathlib, html

RAIZ = pathlib.Path(sys.argv[1])
WHATS = 'https://wa.me/5584987619997?text=Oi%20Andreza!%20J%C3%A1%20conhe%C3%A7o%20seu%20trabalho%20e%20quero%20entrar%20na%20mentoria.'

CSS = r"""
  :root{
    --creme:#EBE2D2; --creme-2:#DFD3BE; --bege-escuro:#D3C1A1; --carvao:#211D19; --preto:#161310;
    --tinta:#1C1A17; --suave:#6B6154; --linha:#C4B69E; --acento:#A8865A; --acento-claro:#B89A74;
    --font-sans:'Inter Tight',system-ui,sans-serif;
    --max:1180px; --ease:cubic-bezier(.22,.61,.36,1);
  }
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
  html{scroll-behavior:smooth}
  body{font-family:var(--font-sans);font-size:16px;line-height:1.6;color:var(--tinta);background:var(--creme);-webkit-font-smoothing:antialiased;overflow-x:hidden}
  img{max-width:100%;display:block}
  a{color:inherit;text-decoration:none}
  .container{width:100%;max-width:var(--max);margin:0 auto;padding:0 24px}
  section{padding:112px 0;position:relative}

  /* faixa do topo */
  .faixa{position:sticky;top:0;z-index:999;background:var(--acento);text-align:center}
  a.faixa{display:block;color:var(--tinta);font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;line-height:1.5;padding:11px 16px;transition:background .2s}
  a.faixa strong{font-weight:700}
  a.faixa span{font-weight:500;opacity:.92}
  a.faixa i{font-style:normal;display:inline-block;transition:transform .2s}
  a.faixa:hover{background:var(--carvao);color:var(--creme)}
  a.faixa:hover i{transform:translateX(4px)}
  #aplicar{scroll-margin-top:56px}

  /* tipografia */
  .label{font-size:.7rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--suave)}
  .cabeca{display:flex;justify-content:space-between;gap:24px;margin-bottom:56px}
  h2{font-size:clamp(2rem,4.6vw,3.6rem);line-height:1.02;letter-spacing:-.035em;font-weight:500;text-transform:lowercase;max-width:20ch}
  h2 .apagado{color:var(--suave)}
  h3{font-size:1.2rem;font-weight:500;letter-spacing:-.01em}
  p{max-width:60ch}
  .muted{color:var(--suave)}
  .lead{font-size:1.15rem;line-height:1.5}
  .escuro{background:var(--carvao);color:var(--creme)}
  .preto{background:var(--preto);color:var(--creme)}
  .escuro .label,.preto .label{color:rgba(235,226,210,.5)}
  .escuro .muted,.preto .muted,.escuro h2 .apagado,.preto h2 .apagado{color:rgba(235,226,210,.45)}
  .bege{background:var(--bege-escuro)}
  .bege .label,.bege .muted{color:#5B5245}

  /* botões */
  .selo{display:inline-flex;align-items:center;gap:14px;background:var(--tinta);color:var(--creme);font-size:1rem;font-weight:500;letter-spacing:-.01em;padding:20px 32px;transition:background .2s,gap .2s}
  .selo::after{content:"→";font-size:1.05rem}
  .selo:hover{background:var(--acento);gap:20px}
  .escuro .selo,.preto .selo,.hero .selo{background:var(--creme);color:var(--tinta)}
  .escuro .selo:hover,.preto .selo:hover,.hero .selo:hover{background:var(--acento);color:var(--creme)}
  .cta-wrap{display:flex;align-items:center;gap:28px;margin-top:40px;flex-wrap:wrap}
  .cta-note{font-size:.85rem;color:var(--suave);max-width:30ch;line-height:1.5}
  .escuro .cta-note,.preto .cta-note{color:rgba(235,226,210,.6)}
  .link-pequeno{display:inline-block;margin-top:32px;font-size:.7rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;text-decoration:underline;text-underline-offset:4px;opacity:.75}
  .link-pequeno:hover{opacity:1}

  /* ---------- HERO ---------- */
  .hero{padding:0;background:var(--preto);color:var(--creme);overflow:hidden}
  .hero-foto{position:relative;min-height:calc(100svh - 38px);display:flex;flex-direction:column;justify-content:space-between}
  .hero-foto picture,.hero-foto>img{position:absolute;inset:0}
  .hero-foto img{width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.06) brightness(.9)}
  .hero-foto::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(22,19,16,.55) 0%,rgba(22,19,16,.05) 38%,rgba(22,19,16,.15) 62%,rgba(22,19,16,.85) 100%);pointer-events:none}
  .hero-topo,.hero-base{position:relative;z-index:2}
  .hero-topo{display:flex;justify-content:space-between;gap:24px;padding:32px 32px 0}
  .hero-topo .label{color:rgba(235,226,210,.75)}
  .hero h1{font-weight:500;text-transform:lowercase;letter-spacing:-.035em;line-height:.9}
  .hero .pre{display:block;font-size:clamp(1.25rem,2.4vw,2rem);line-height:1.15;letter-spacing:-.02em;max-width:22ch;margin-bottom:.2em}
  .hero .gigante{display:block;font-size:clamp(5.5rem,31vw,34rem);letter-spacing:-.065em;line-height:.78;margin-left:-.04em}
  .hero-base{padding:0 32px}
  .hero-foto .gigante{transform:translateY(.036em)}
  .hero-sob{background:var(--creme);padding:56px 0 36px}
  .hero-sob + .correr{padding-top:12px}
  .hero-sob .grade{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:48px;align-items:start}

  /* hero dividido (Individual) */
  .hero-split{position:relative;min-height:calc(100svh - 38px);display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr)}
  .hero-split .texto{position:relative;z-index:2;display:flex;flex-direction:column;justify-content:space-between;padding:32px 0 48px 32px}
  .hero-split .foto-lado{position:relative;overflow:hidden}
  .hero-split .foto-lado img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 38%;filter:grayscale(1) contrast(1.06)}
  .hero-split .gigante{white-space:nowrap;position:relative;z-index:3;font-size:clamp(4.5rem,min(19.5vw,33vh),22rem);margin:.04em 0 .24em}
  .hero-split .pre{font-size:clamp(1.1rem,1.6vw,1.5rem);max-width:26ch}
  .hero-split .lead{color:rgba(235,226,210,.72);max-width:40ch;margin-top:28px}
  .hero-split .cta-wrap{margin-top:32px}

  /* ---------- FAIXA DE PALAVRAS ---------- */
  .correr{padding:40px 0;overflow:hidden;border-bottom:1px solid var(--linha);white-space:nowrap}
  .correr .linha{display:flex;width:max-content;animation:correr 48s linear infinite}
  .correr .linha.volta{animation-direction:reverse;animation-duration:56s;margin-top:6px}
  .correr span{font-size:clamp(1.8rem,4vw,3.2rem);letter-spacing:-.035em;font-weight:500;padding-right:.5em;color:rgba(28,26,23,.22)}
  .correr span.forte{color:var(--tinta)}
  .correr span.ponto{color:var(--acento)}
  .correr.escura{background:var(--preto);border:0}
  .correr.escura span{color:rgba(235,226,210,.2)}
  .correr.escura span.forte{color:var(--acento-claro)}
  @keyframes correr{to{transform:translateX(-50%)}}

  /* ---------- COMPARAÇÃO ---------- */
  .compara{text-align:center}
  .compara h2{margin:0 auto 64px;max-width:24ch}
  .cards2{display:grid;grid-template-columns:1fr 1fr;gap:20px;text-align:left;max-width:1080px;margin:0 auto}
  .card{border-radius:18px;padding:40px 36px 28px}
  .card .label{margin-bottom:22px;font-size:.66rem}
  .card h3{font-size:clamp(1.5rem,2.4vw,1.9rem);letter-spacing:-.03em;margin-bottom:26px;line-height:1.1}
  .card ul{list-style:none}
  .card li{display:grid;grid-template-columns:26px 1fr;padding:15px 0;border-top:1px solid;font-size:1rem;line-height:1.45}
  .card-a{background:#0F0D0B;border:1px solid rgba(235,226,210,.1);color:var(--creme)}
  .card-a li{border-color:rgba(235,226,210,.12)}
  .card-a .label{color:rgba(235,226,210,.55)}
  .card-a li::before{content:"–";color:rgba(235,226,210,.45)}
  .card-b{background:var(--acento-claro);color:var(--tinta)}
  .card-b li{border-color:rgba(28,26,23,.25)}
  .card-b .label{color:rgba(28,26,23,.7)}
  .card-b li::before{content:"+";font-weight:600}
  .card-c{background:var(--creme);color:var(--tinta)}
  .card-c li{border-color:rgba(28,26,23,.16)}
  .card-c li::before{content:"·";font-weight:700;color:var(--suave)}
  .compara .cta-wrap{justify-content:center}

  /* ---------- MÓDULOS (cards que abrem) ---------- */
  .modulos{display:flex;gap:10px;height:clamp(460px,62vh,620px)}
  .mod{position:relative;flex:1 1 0;min-width:0;overflow:hidden;border-radius:6px;background:var(--preto);color:var(--creme);cursor:pointer;transition:flex-grow .7s var(--ease);outline:none}
  .mod.ativo{flex-grow:5.2;cursor:default}
  .mod img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1) brightness(.55);transition:filter .7s var(--ease)}
  .mod.ativo img{filter:grayscale(0) brightness(.78)}
  .mod::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(22,19,16,0) 35%,rgba(22,19,16,.9) 100%);pointer-events:none}
  .mod .n{position:absolute;top:16px;left:18px;z-index:2;font-size:.68rem;letter-spacing:.14em;opacity:.8}
  .mod .vertical{position:absolute;left:14px;bottom:22px;z-index:2;writing-mode:vertical-rl;transform:rotate(180deg);font-size:1.5rem;letter-spacing:-.02em;font-weight:500;white-space:nowrap;transition:opacity .25s}
  .mod.ativo .vertical{opacity:0}
  .mod .info{position:absolute;left:0;right:0;bottom:0;z-index:2;padding:32px 36px;opacity:0;transform:translateY(14px);transition:opacity .3s,transform .3s;pointer-events:none}
  .mod.ativo .info{opacity:1;transform:none;transition:opacity .5s .35s,transform .5s .35s var(--ease)}
  .mod .letra{font-size:clamp(4rem,8vw,7rem);line-height:.8;letter-spacing:-.06em;font-weight:500;color:var(--acento-claro)}
  .mod .info .label{color:rgba(235,226,210,.65);margin:18px 0 8px}
  .mod .info h3{font-size:clamp(1.6rem,2.6vw,2.2rem);letter-spacing:-.03em;line-height:1.05;margin-bottom:12px}
  .mod .info p{color:rgba(235,226,210,.78);font-size:.98rem;max-width:46ch}
  .mod .info .rodape{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-top:22px;padding-top:16px;border-top:1px solid rgba(235,226,210,.2);font-size:.82rem;color:rgba(235,226,210,.7)}

  /* ---------- COMO FUNCIONA ---------- */
  .funciona .grade{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:64px;align-items:start}
  .funciona .retrato{position:sticky;top:80px;border-radius:6px;overflow:hidden;aspect-ratio:4/5}
  .funciona .retrato img{width:100%;height:100%;object-fit:cover}
  .lista{list-style:none}
  .lista li{display:grid;grid-template-columns:56px 1fr;gap:16px;padding:26px 0;border-top:1px solid var(--linha)}
  .lista li:last-child{border-bottom:1px solid var(--linha)}
  .lista .num{font-size:.7rem;letter-spacing:.12em;color:var(--suave);padding-top:6px}
  .lista h3{margin-bottom:6px}
  .lista p{color:var(--suave);font-size:.96rem}
  .lista li.destaque h3{color:var(--acento)}
  .preto .lista li,.escuro .lista li{border-color:rgba(235,226,210,.16)}
  .preto .lista p,.preto .lista .num,.escuro .lista p,.escuro .lista .num{color:rgba(235,226,210,.6)}
  .preto .lista li.destaque h3{color:var(--acento-claro)}
  .bege .lista li{border-color:rgba(28,26,23,.22)}
  .bege .lista p,.bege .lista .num{color:#5B5245}

  /* ---------- QUEM CONDUZ ---------- */
  .quem .grade{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:64px;align-items:center}
  .quem .retrato{border-radius:6px;overflow:hidden;aspect-ratio:4/5}
  .quem .retrato img{width:100%;height:100%;object-fit:cover}
  .preto .quem-pb img,.escuro .quem-pb img{filter:grayscale(1) contrast(1.05)}
  .quem .nome{font-size:clamp(3rem,7vw,6rem);line-height:.88;letter-spacing:-.055em;font-weight:500;text-transform:lowercase;margin:18px 0 32px}

  /* ---------- DEPOIMENTOS ---------- */
  .depo{padding:40px 0;border-top:1px solid var(--linha)}
  .depo:last-of-type{border-bottom:1px solid var(--linha)}
  .depo blockquote{font-size:clamp(1.2rem,2vw,1.45rem);line-height:1.35;letter-spacing:-.015em;font-weight:500;max-width:40ch;margin-bottom:28px}
  .depo-autor{display:flex;align-items:center;gap:16px}
  .foto{width:52px;height:52px;border-radius:50%;object-fit:cover;object-position:50% 15%;flex-shrink:0}
  .depo-autor b{display:block;font-weight:500}
  .depo-autor span{font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;color:var(--suave)}
  .depo-resultado{margin-top:20px;font-size:.95rem;color:var(--suave);max-width:56ch}
  .depo-resultado b{color:var(--tinta);font-weight:500}
  .aviso{margin-top:24px;font-size:.62rem;letter-spacing:.12em;text-transform:uppercase;color:var(--suave)}

  /* ---------- OFERTA + SELO ---------- */
  .oferta .grade{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:48px;align-items:center}
  .oferta h2{margin-top:20px}
  .preco{font-size:clamp(2.8rem,6vw,4.6rem);line-height:1;letter-spacing:-.045em;font-weight:500;margin:36px 0 6px}
  .preco small{display:block;font-size:.3em;font-weight:400;letter-spacing:-.01em;margin-top:10px;color:rgba(235,226,210,.65)}
  .preco-avista{font-size:1rem;color:rgba(235,226,210,.65)}
  .oferta-linhas{list-style:none;margin:40px 0 0;max-width:560px}
  .oferta-linhas li{display:grid;grid-template-columns:96px 1fr;gap:20px;padding:14px 0;border-top:1px solid rgba(235,226,210,.18);font-size:.95rem}
  .oferta-linhas li:last-child{border-bottom:1px solid rgba(235,226,210,.18)}
  .oferta-linhas .k{font-size:.66rem;letter-spacing:.12em;text-transform:uppercase;color:rgba(235,226,210,.55);padding-top:3px}
  .selo-gira{position:relative;width:min(100%,340px);aspect-ratio:1;margin:0 auto}
  .selo-gira svg{position:absolute;inset:0;width:100%;height:100%;animation:girar 26s linear infinite}
  .selo-gira text{font-family:var(--font-sans);font-size:15px;font-weight:600;letter-spacing:.2em;fill:var(--creme);text-transform:uppercase}
  .selo-gira .anel{position:absolute;inset:17%;border-radius:50%;border:1px solid rgba(235,226,210,.25);background:repeating-conic-gradient(from 0deg,rgba(235,226,210,.35) 0 .4deg,transparent .4deg 3deg);-webkit-mask:radial-gradient(circle,transparent 62%,#000 63%,#000 70%,transparent 71%);mask:radial-gradient(circle,transparent 62%,#000 63%,#000 70%,transparent 71%)}
  .selo-gira .centro{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;line-height:.95}
  .selo-gira .centro b{font-size:clamp(2.2rem,4vw,3.1rem);font-weight:500;letter-spacing:-.045em;color:var(--acento-claro)}
  .selo-gira .centro span{font-size:.7rem;letter-spacing:.28em;text-transform:uppercase;color:var(--acento-claro);margin-top:10px}
  @keyframes girar{to{transform:rotate(360deg)}}

  /* ---------- FAQ ---------- */
  details{border-top:1px solid var(--linha)}
  details:last-of-type{border-bottom:1px solid var(--linha)}
  summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:56px 1fr auto;gap:16px;padding:24px 0;font-size:1.1rem;font-weight:500;align-items:baseline}
  summary::-webkit-details-marker{display:none}
  summary .num{font-size:.7rem;color:var(--suave)}
  summary .mais{font-size:1rem;transition:transform .2s;display:inline-block}
  details[open] summary .mais{transform:rotate(45deg)}
  details p{padding:0 0 24px 72px;color:var(--suave);font-size:.95rem;max-width:64ch}
  details a{text-decoration:underline;text-underline-offset:3px}
  .bege details{border-color:rgba(28,26,23,.22)}
  .bege details p{color:#5B5245}

  /* ---------- FIM ---------- */
  .fim .grade{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:64px;align-items:center}
  .fim h2{max-width:18ch}
  .fim .retrato{border-radius:6px;overflow:hidden;aspect-ratio:4/5}
  .fim .retrato img{width:100%;height:100%;object-fit:cover}
  .preto .fim .retrato img,.fim.preto .retrato img,.fim.escuro .retrato img{filter:grayscale(1) contrast(1.05)}
  .bege .lista li.destaque h3{color:#7E5E36}
  .fim .whats{display:inline-block;margin-top:36px;font-size:.7rem;font-weight:500;letter-spacing:.14em;text-transform:uppercase;text-decoration:underline;text-underline-offset:4px;color:rgba(235,226,210,.65)}

  footer{padding:0 0 40px;color:rgba(235,226,210,.55)}
  footer.preto{background:var(--preto)}footer.escuro{background:var(--carvao)}
  footer .rod-topo{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;padding:56px 0 40px;border-top:1px solid rgba(235,226,210,.14)}
  footer .marca{font-size:clamp(1.6rem,3vw,2.4rem);letter-spacing:-.04em;line-height:1;color:var(--creme);text-transform:lowercase}
  footer .marca small{display:block;margin-top:10px;font-size:.85rem;letter-spacing:0;color:rgba(235,226,210,.55);text-transform:none}
  footer nav{display:flex;gap:28px;flex-wrap:wrap}
  footer nav a{font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--creme);text-decoration:none;border-bottom:1px solid rgba(235,226,210,.3);padding-bottom:3px;transition:border-color .2s}
  footer nav a:hover{border-color:var(--acento-claro)}
  footer .rod-base{display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;padding-top:20px;border-top:1px solid rgba(235,226,210,.08);font-size:.66rem;letter-spacing:.12em;text-transform:uppercase}
  footer .rod-base a{color:inherit;text-decoration:underline;text-underline-offset:3px}

  .sticky{display:none;position:fixed;bottom:0;left:0;right:0;padding:12px 16px;background:rgba(235,226,210,.96);backdrop-filter:blur(10px);border-top:1px solid var(--linha);z-index:998}
  .btn{display:block;background:var(--tinta);color:var(--creme);font-size:.95rem;font-weight:500;padding:16px 24px;text-align:center}

  /* surgir ao rolar (só com JS) */
  .js [data-revela]{opacity:0;transform:translateY(28px);transition:opacity .9s var(--ease),transform .9s var(--ease)}
  .js [data-revela].visivel{opacity:1;transform:none}
  .js .hero [data-revela]{transform:translateY(40px)}
  .js .hero [data-revela].visivel{transform:none}

  /* desenhos à mão na seção "quem vai olhar" (individual) */
  .rabisco{position:relative}
  .rabisco .texto{position:relative}
  .desenho{position:absolute;pointer-events:none;overflow:visible}
  .desenho path{vector-effect:non-scaling-stroke;fill:none;stroke:var(--tinta);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.3s cubic-bezier(.6,.1,.3,1)}
  .visivel .desenho path{stroke-dashoffset:0}
  .visivel .desenho.d2 path{transition-delay:.5s}.visivel .desenho.d3 path{transition-delay:.8s}.visivel .desenho.d4 path{transition-delay:1.1s}
  .risco-wrap{position:relative;display:inline-block}
  .desenho.sublinha{left:-2%;bottom:-.12em;width:104%;height:.3em}
  .desenho.sublinha path{stroke-width:3.4}
  .desenho.seta{right:-56px;top:-6px;width:120px;height:90px}
  .retrato-wrap{position:relative}
  .retrato-wrap .retrato{position:relative;z-index:1}
  .desenho.asterisco{left:-30px;top:-30px;width:64px;height:64px;z-index:2}
  .desenho.laco{right:-54px;bottom:-50px;width:230px;height:230px;z-index:0}
  .desenho.laco path{stroke:var(--creme);stroke-width:2.6}
  /* desenhos da turma (fundo escuro, espelhado) */
  .preto .desenho path{stroke:var(--acento-claro)}
  .desenho.oval{left:-7%;top:-14%;width:116%;height:128%}
  .desenho.oval path{stroke-width:2.6}
  .desenho.seta-esq{left:-78px;top:-58px;width:110px;height:82px}
  .desenho.brilho{right:-34px;top:-34px;width:70px;height:70px;z-index:2}
  .desenho.onda{left:-40px;bottom:-34px;width:220px;height:50px;z-index:2}
  .desenho.onda path{stroke:var(--creme);stroke-width:2.4}
  .preto .desenho path,.escuro .desenho path{stroke:var(--acento-claro)}
  .risco-wrap:has(> .oval){margin:0 .06em}.nome .risco-wrap{margin:0!important}
  .desenho.sublinha.duplo{bottom:-.2em;height:.36em}
  .desenho.risca{left:-3%;top:50%;width:106%;height:.42em;transform:translateY(-35%)}
  .desenho.risca path{stroke-width:4}
  .estrela-wrap{width:.62em;height:.62em;vertical-align:.35em;margin-left:.12em}
  .desenho.estrela{inset:0;width:100%;height:100%}
  .desenho.estrela path{stroke-width:3.2}
  /* barra de rolagem */
  ::-webkit-scrollbar{width:12px;height:12px}
  ::-webkit-scrollbar-track{background:var(--preto)}
  ::-webkit-scrollbar-thumb{background:var(--acento);border-radius:99px;border:3px solid var(--preto)}
  ::-webkit-scrollbar-thumb:hover{background:var(--acento-claro)}
  ::-webkit-scrollbar-corner{background:var(--preto)}
  @supports not selector(::-webkit-scrollbar){html{scrollbar-color:var(--acento) var(--preto);scrollbar-width:thin}}
  @media (prefers-reduced-motion:reduce){.desenho path{transition:none;stroke-dashoffset:0}}
  @media (prefers-reduced-motion:reduce){
    html{scroll-behavior:auto}
    .correr .linha,.selo-gira svg{animation:none}
    .js [data-revela]{opacity:1;transform:none;transition:none}
    .mod,.mod img,.mod .info{transition:none}
  }

  @media(max-width:860px){
    footer{padding-bottom:110px}
    footer .rod-topo{flex-direction:column;align-items:flex-start;gap:28px;padding:44px 0 32px}
    section{padding:72px 0}
    .cabeca{flex-direction:column;gap:12px;margin-bottom:40px}
    .hero-topo{padding:20px 20px 0;flex-direction:column;gap:6px}
    .hero-base{padding:0 20px}
    .hero-foto .gigante{font-size:31vw}
    .hero-sob{padding:40px 0 28px}
    .hero-sob .grade{grid-template-columns:1fr;gap:20px}
    .hero-split{grid-template-columns:1fr;min-height:0}
    .hero-split .foto-lado{order:-1;height:62svh}
    .hero-split .texto{padding:0 20px 48px;margin-top:-1.05em}
    .hero-split .gigante{margin:.06em 0 .2em;white-space:normal;font-size:23vw}
    .cards2{grid-template-columns:1fr}
    .card{padding:32px 24px 20px}
    .modulos{flex-direction:column;height:auto;gap:8px}
    .mod{flex:none;height:92px;transition:height .6s var(--ease)}
    .mod.ativo{height:520px}
    .mod .vertical{writing-mode:horizontal-tb;transform:none;left:18px;bottom:auto;top:40px;font-size:1.25rem}
    .mod .info{padding:24px 22px}
    .funciona .grade,.quem .grade,.oferta .grade,.fim .grade{grid-template-columns:1fr;gap:40px}
    .funciona .retrato{position:relative;top:0;aspect-ratio:4/3}
    .quem .retrato{aspect-ratio:1/1}
    .desenho.seta,.desenho.seta-esq{display:none}
    .desenho.brilho{right:-8px;top:-24px;width:52px;height:52px}
    .desenho.onda{left:-10px;bottom:-26px;width:160px}
    .desenho.asterisco{left:-12px;top:-22px;width:48px;height:48px}
    .desenho.laco{right:-30px;bottom:-34px;width:160px;height:160px}
    .rabisco{overflow:hidden}
    .fim .retrato{display:none}
    .selo-gira{width:min(78%,300px)}
    summary{grid-template-columns:40px 1fr auto;gap:12px}
    details p{padding-left:52px}
    .selo{width:100%;justify-content:space-between}
    a.faixa{font-size:.66rem;letter-spacing:.04em;padding:9px 12px}
    a.faixa span{display:block}
  }
"""

JS = r"""
<script>
  // botão fixo no celular
  (function(){
    var sticky=document.getElementById('sticky');
    function onScroll(){
      var y=window.scrollY||0, docH=document.documentElement.scrollHeight;
      sticky.style.display=(y>700 && y<docH-1100 && window.innerWidth<760)?'block':'none';
    }
    window.addEventListener('scroll',onScroll,{passive:true});
    window.addEventListener('resize',onScroll);
    onScroll();
  })();
  // surgir ao rolar
  (function(){
    var els=document.querySelectorAll('[data-revela],.risco-wrap');
    if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('visivel')});return}
    var io=new IntersectionObserver(function(ents){ents.forEach(function(en){if(en.isIntersecting){en.target.classList.add('visivel');io.unobserve(en.target)}})},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(e){io.observe(e)});
  })();
  // módulos que abrem: passar o mouse (computador) ou tocar (celular); o último fica aberto
  (function(){
    var mods=document.querySelectorAll('.mod');
    function abrir(m){mods.forEach(function(x){var on=x===m;x.classList.toggle('ativo',on);x.setAttribute('aria-expanded',on)})}
    mods.forEach(function(m){
      m.addEventListener('mouseenter',function(){if(window.matchMedia('(hover:hover)').matches)abrir(m)});
      m.addEventListener('click',function(){abrir(m)});
      m.addEventListener('focus',function(){abrir(m)});
      m.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();abrir(m)}});
    });
  })();
  // evento de início de checkout (só o botão da oferta vai ao checkout)
  document.querySelectorAll('[data-evento="checkout_mentoria"]').forEach(function(a){
    a.addEventListener('click',function(){
      if(typeof dataLayer!=='undefined')dataLayer.push({event:'begin_checkout',item_name:'__ITEM__'});
      if(typeof fbq!=='undefined')fbq('track','InitiateCheckout',{content_name:'__ITEM__'});
    });
  });
</script>
"""

def head(titulo, descricao, og_desc):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<link rel="icon" type="image/png" sizes="192x192" href="https://www.andrezabarros.com.br/marca/icone-192.png">
<link rel="apple-touch-icon" href="https://www.andrezabarros.com.br/marca/icone-180.png">
<meta property="og:image" content="https://www.andrezabarros.com.br/marca/compartilhar-clinica.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="description" content="{descricao}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{og_desc}">
<meta property="og:type" content="website">

<script>document.documentElement.classList.add('js');</script>
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','GTM-KX4MKC2H');</script>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600&display=swap" rel="stylesheet">
__PRELOAD__
<style>{CSS}</style>
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-KX4MKC2H" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
"""

def correr(palavras, classe=''):
    # cada palavra: (texto, forte?) ; repete duas vezes para o laço ficar contínuo
    def linha(ps):
        itens = []
        for t, forte in ps:
            itens.append(f'<span class="{"forte" if forte else ""}">{t}</span><span class="ponto">·</span>')
        return ''.join(itens) * 2
    meio = len(palavras) // 2
    a, b = palavras[:meio + 1], palavras[meio:] + palavras[:2]
    return f"""
<div class="correr {classe}" aria-hidden="true">
  <div class="linha">{linha(a)}</div>
  <div class="linha volta">{linha(b)}</div>
</div>"""

def modulos(fotos, extra):
    dados = [
        ('D', 'Desconstrução de crenças', 'a raiz',
         'O ponto de partida que quase todo mundo pula. Dinheiro, valor profissional, medo de cobrar e a certeza de que "ninguém paga caro por psicologia". Sem tratar a raiz, nenhuma técnica dura.'),
        ('A', 'Aceleração da clínica', 'o movimento',
         'Captação por mais de um canal, posicionamento, comunicação ética dentro das normas do CFP, parcerias e reorganização da agenda e da rotina da clínica.'),
        ('C', 'Consolidação financeira', 'a estrutura',
         'Precificação, gestão, contabilidade para psicólogos(as) e previsibilidade. A base para sustentar e fazer crescer o faturamento, mês após mês.'),
    ]
    blocos = []
    for i, ((letra, nome, tag, texto), (foto, pos), rod) in enumerate(zip(dados, fotos, extra)):
        ativo = ' ativo' if i == 0 else ''
        blocos.append(f"""
    <div class="mod{ativo}" tabindex="0" role="button" aria-expanded="{'true' if i == 0 else 'false'}" aria-label="Etapa {letra}: {nome}">
      <img src="img/andreza/andreza-{foto}.jpg" alt="" loading="lazy" style="object-position:{pos}">
      <span class="n">0{i+1}</span>
      <span class="vertical">{nome}</span>
      <div class="info">
        <div class="letra">{letra}</div>
        <p class="label">Etapa 0{i+1} · {tag}</p>
        <h3>{nome}</h3>
        <p>{texto}</p>
        <div class="rodape"><span>{rod}</span></div>
      </div>
    </div>""")
    return '<div class="modulos" data-revela>' + ''.join(blocos) + '\n  </div>'

def lista(itens):
    out = []
    for i, (t, d, dest) in enumerate(itens):
        cls = ' class="destaque"' if dest else ''
        out.append(f'      <li{cls}><span class="num">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>')
    return '\n'.join(out)

def faq(itens):
    out = []
    for i, (q, a) in enumerate(itens):
        out.append(f'      <details><summary><span class="num">{i+1:02d}</span><span>{q}</span><span class="mais">+</span></summary><p>{a}</p></details>')
    return '\n'.join(out)

DEPOIMENTOS = """
    <div data-revela>
      <div class="depo">
        <blockquote>"Saí de empregos que eu considerava inferiores à minha capacidade técnica e hoje alcancei a meta que colocamos lá no início, teve meses que até dobrei. Seu trabalho foi essencial e fez total diferença para essa virada de chave na minha vida profissional."</blockquote>
        <div class="depo-autor">
          <img class="foto" src="__IMG__susy.jpg" alt="Foto de Susy Morais" width="52" height="52" loading="lazy">
          <div><b>Susy Morais</b><span>Psicóloga · Avaliação psicológica</span></div>
        </div>
        <p class="depo-resultado">Susy faturava pouco quando entrou. Em 5 meses, estruturou a clínica de avaliações e hoje fatura <b>10x mais</b> do que faturava.</p>
      </div>
      <div class="depo">
        <blockquote>"Não foi apenas um número do Instagram que mudou. Meu faturamento dobrou, mais pacientes chegaram, mais turnos eu fui abrindo. E isso foi exatamente o que você me ensinou: a descomplicar a clínica. Indico de olhos fechados a mentoria, mas para quem está disposto a mudar."</blockquote>
        <div class="depo-autor">
          <img class="foto" src="__IMG__jessica.jpg" alt="Foto de Jéssica Nobre" width="52" height="52" loading="lazy">
          <div><b>Jéssica Nobre</b><span>Psicóloga · Relacionamentos</span></div>
        </div>
        <p class="depo-resultado">Jéssica travava por medo de ser julgada. Depois da mentoria, dobrou o faturamento e abriu novos turnos para dar conta da procura.</p>
      </div>
    </div>
    <p class="aviso">Resultados individuais variam conforme especialidade, dedicação e implementação. Nenhum resultado financeiro é garantido.</p>"""

def _svg(cls, vb, d, d_extra=''):
    return f'<svg class="desenho {cls}" viewBox="{vb}" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="{d}"/>{d_extra}</svg>'
def sub(t):    return f'<span class="risco-wrap">{t}{_svg("sublinha","0 0 300 30","M4 19 C 58 9, 132 6, 196 11 C 236 14, 270 20, 296 9")}</span>'
def duplo(t):  return f'<span class="risco-wrap">{t}{_svg("sublinha duplo","0 0 300 40","M4 14 C 70 6, 180 8, 296 10 M14 30 C 90 22, 200 24, 286 27")}</span>'
def oval(t):   return f'<span class="risco-wrap">{t}{_svg("oval","0 0 300 120","M60 18 C 120 4, 230 6, 278 34 C 304 52, 290 92, 230 106 C 160 120, 60 116, 24 92 C -4 72, 14 34, 70 20 C 110 10, 160 8, 196 12")}</span>'
def risca(t):  return f'<span class="risco-wrap">{t}{_svg("risca","0 0 300 40","M4 24 C 80 12, 180 20, 296 10 M12 30 C 100 20, 200 26, 290 18")}</span>'
def estrela(cls=''): return f'<span class="risco-wrap estrela-wrap {cls}">{_svg("estrela","0 0 60 60","M31 5 C 30 20, 31 38, 29 55 M7 19 C 20 26, 38 34, 53 41 M9 43 C 22 34, 38 26, 52 17")}</span>'

def selo(texto_anel, centro_b, centro_s):
    anel = (texto_anel + ' · ') * 2
    return f"""
      <div class="selo-gira" aria-hidden="true" data-revela>
        <svg viewBox="0 0 300 300"><defs><path id="circ" d="M150,150 m-128,0 a128,128 0 1,1 256,0 a128,128 0 1,1 -256,0"/></defs>
          <text><textPath href="#circ" textLength="800">{anel}</textPath></text></svg>
        <div class="anel"></div>
        <div class="centro"><b>{centro_b}</b><span>{centro_s}</span></div>
      </div>"""

def rodape_e_fim(sticky_txt, item, cor):
    return f"""
<footer class="{cor}">
  <div class="container">
    <div class="rod-topo">
      <div class="marca">descomplicando a clínica<small>Mentoria com Andreza Barros, psicóloga</small></div>
      <nav>
        <a href="{WHATS}" target="_blank" rel="noopener">WhatsApp</a>
        <a href="https://www.instagram.com/psiandrezabarros_/" target="_blank" rel="noopener">Instagram</a>
        <a href="https://andrezabarros.com.br/" target="_blank" rel="noopener">Site</a>
      </nav>
    </div>
    <div class="rod-base">
      <span>© 2026 Descomplicando a Clínica</span>
      <span><a href="https://legal.andrezabarros.com.br/">Política de privacidade</a> · <a href="https://legal.andrezabarros.com.br/termos/">Termos</a></span>
    </div>
  </div>
</footer>

<div class="sticky" id="sticky">
  <a class="btn" href="#aplicar">{sticky_txt}</a>
</div>
{JS.replace('__ITEM__', item)}
</body>
</html>
"""

# =====================================================================
# TURMA
# =====================================================================
turma = head('Mentoria DAC em Grupo, Andreza Barros',
             'Mentoria em grupo, com encontros ao vivo, para psicólogos(as) que querem estruturar a clínica e construir o caminho para R$10 a R$15 mil por mês, sem convênios.',
             'Sua clínica tem um teto de vidro. Em 6 meses, a gente rompe ele junto.')
turma = turma.replace('__PRELOAD__', '<link rel="preload" as="image" href="img/andreza/andreza-21.jpg" media="(min-width:861px)">\n<link rel="preload" as="image" href="img/andreza/andreza-19.jpg" media="(max-width:860px)">')
turma += f"""
<a class="faixa" href="#aplicar"><strong>Sua clínica tem um teto de vidro.</strong> <span>Mentoria em grupo de 6 meses para romper ele <i aria-hidden="true">→</i></span></a>

<!-- HERO -->
<section class="hero">
  <div class="hero-foto">
    <picture>
      <source media="(max-width:860px)" srcset="img/andreza/andreza-19.jpg">
      <img src="img/andreza/andreza-21.jpg" alt="Andreza Barros, psicóloga, sentada em um sofá escuro" style="object-position:72% 40%" fetchpriority="high">
    </picture>
    <div class="hero-topo">
      <p class="label">Mentoria Descomplicando a Clínica</p>
      <p class="label">Em grupo · 6 meses · ao vivo</p>
    </div>
    <div class="hero-base" data-revela>
      <h1><span class="pre">A mentoria em grupo para psicólogos(as) que querem viver da</span><span class="gigante">clínica</span></h1>
    </div>
  </div>
</section>
<div class="hero-sob">
  <div class="container grade">
    <p class="label">Para quem</p>
    <div data-revela>
      <p class="lead">Para psicólogos(as) com 2+ anos de formação que querem estruturar a clínica, ter pacientes chegando com consistência e construir o caminho para <strong style="font-weight:500">R$10 a R$15 mil por mês, sem convênios</strong>. Com encontros ao vivo com a Andreza, a cada 2 semanas.</p>
      <div class="cta-wrap">
        <a class="selo" href="#aplicar">Quero começar a mentoria</a>
        <p class="cta-note">Turma com início na 2ª semana de janeiro de 2027</p>
      </div>
    </div>
  </div>
</div>
{correr([('Precificar', True), ('Captar', False), ('Posicionar', True), ('Reajustar', False), ('Organizar', True), ('Planejar', False), ('Sustentar', True), ('Crescer', False), ('Cobrar sem culpa', True), ('Prever', False)])}

<!-- COMPARAÇÃO -->
<section class="preto compara">
  <div class="container">
    <h2 data-revela>para quem cansou de depender da {risca("sorte")} <span class="apagado">e decidiu conduzir a própria clínica.</span></h2>
    <div class="cards2">
      <div class="card card-a" data-revela>
        <p class="label">Clínica no improviso</p>
        <h3>Tudo depende de você.</h3>
        <ul>
          <li>Paciente chega só por indicação</li>
          <li>Começa o mês sem saber quanto vai entrar</li>
          <li>Cobra no achismo e não reajusta há anos</li>
          <li>Falta sem aviso vira prejuízo seu</li>
          <li>Agenda cheia, conta apertada</li>
          <li>Trava na hora de dizer o próprio preço</li>
        </ul>
      </div>
      <div class="card card-b" data-revela>
        <p class="label">Clínica com estrutura</p>
        <h3>Você conduz a sua clínica.</h3>
        <ul>
          <li>Pacientes chegando por mais de um canal</li>
          <li>Sabe quanto precisa faturar e quanto sobra</li>
          <li>Preço definido com método, reajuste com segurança</li>
          <li>Regras claras de falta e cancelamento</li>
          <li>Uma agenda que cabe na sua vida</li>
          <li>Fala do seu valor sem culpa</li>
        </ul>
      </div>
    </div>
    <div class="cta-wrap" data-revela><a class="selo" href="#aplicar">Quero conduzir minha clínica</a></div>
  </div>
</section>

<!-- MÓDULOS -->
<section>
  <div class="container">
    <div class="cabeca" data-revela>
      <h2>o método {sub("dac")} <span class="apagado">segue a ordem que funciona.</span></h2>
      <p class="muted" style="max-width:34ch">Estratégia aplicada em cima de crença errada não sustenta. Por isso a turma percorre as três etapas, nessa ordem.</p>
    </div>
    {modulos([('17', '50% 22%'), ('13', '45% 25%'), ('23', '50% 20%')],
             ['Nos encontros: o que trava o seu preço', 'Nos encontros: de onde vêm os pacientes', 'Nos encontros: os números da sua clínica'])}
  </div>
</section>

<!-- COMO FUNCIONA -->
<section class="bege funciona">
  <div class="container grade">
    <div class="retrato" data-revela><img src="img/andreza/andreza-27.jpg" alt="Andreza Barros trabalhando no notebook" loading="lazy" style="object-position:40% 30%"></div>
    <div>
      <p class="label" data-revela>Como funciona</p>
      <h2 style="margin:20px 0 40px" data-revela>encontros {oval("ao vivo")}, com a andreza. <span class="apagado">e tudo gravado para você rever.</span></h2>
      <ul class="lista" data-revela>
{lista([
    ('Encontros ao vivo a cada 2 semanas', 'Cerca de 13 encontros de até 2 horas ao longo de 6 meses, com a Andreza e a turma, para trabalhar cada etapa do Método DAC e tirar as dúvidas do seu caso.', True),
    ('Todos os encontros gravados', 'Perdeu um encontro ou quer rever? Tudo fica gravado e disponível na sua área de membros.', False),
    ('Grupo de WhatsApp da turma', 'Canal para dúvidas de implementação entre um encontro e outro, para você não travar.', False),
    ('18 meses de acesso, com tudo o que for lançado', 'Seu acesso vale 18 meses a partir da entrada. Inclui as aulas gravadas do Método DAC, previstas para abril de 2027, e os infoprodutos da Andreza, como o Precificação Sem Culpa e o Kit Clínica Organizada.', False),
    ('Plano de implementação com metas', 'Você define a meta no início, como foi com a Susy, e acompanha os números até lá.', False),
])}
      </ul>
    </div>
  </div>
</section>

<!-- QUEM CONDUZ -->
<section class="preto quem rabisco">
  <div class="container grade">
    <div class="retrato-wrap" data-revela>
      <svg class="desenho brilho d3" viewBox="0 0 70 70" aria-hidden="true"><path pathLength="1" d="M14 30 C 10 22, 8 14, 6 6 M30 20 C 34 14, 38 9, 44 4 M38 40 C 48 38, 56 36, 64 34"/></svg>
      <svg class="desenho onda d4" viewBox="0 0 220 50" aria-hidden="true"><path pathLength="1" d="M4 30 C 22 12, 36 12, 50 28 C 64 44, 80 44, 94 28 C 108 12, 124 12, 138 28 C 152 44, 168 44, 182 28 C 192 18, 202 14, 214 18"/></svg>
      <div class="retrato quem-pb"><img src="img/andreza/andreza-28.jpg" alt="Retrato de Andreza Barros" loading="lazy" style="object-position:50% 20%"></div>
    </div>
    <div class="texto" data-revela>
      <svg class="desenho seta-esq d2" viewBox="0 0 120 90" aria-hidden="true"><path pathLength="1" d="M112 64 C 94 30, 62 14, 16 30 M32 16 C 24 22, 18 26, 14 31 C 20 36, 26 40, 32 46"/></svg>
      <p class="label">Quem conduz</p>
      <p class="nome">andreza<br><span class="risco-wrap">barros<svg class="desenho oval" viewBox="0 0 300 120" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M60 18 C 120 4, 230 6, 278 34 C 304 52, 290 92, 230 106 C 160 120, 60 116, 24 92 C -4 72, 14 34, 70 20 C 110 10, 160 8, 196 12"/></svg></span></p>
      <p class="lead muted">Psicóloga clínica há mais de 10 anos, especialista em construção de clínicas lucrativas para psicólogos(as). Depois de estruturar a própria clínica sem depender de convênios, criou o Método DAC para encurtar o caminho de colegas que têm a competência, mas nunca receberam a estrutura.</p>
    </div>
  </div>
</section>

<!-- DEPOIMENTOS -->
<section>
  <div class="container">
    <div class="cabeca" data-revela>
      <h2>"teve meses que até {sub("dobrei")} a meta." <span class="apagado">quem já passou por aqui.</span></h2>
    </div>
    {DEPOIMENTOS.replace('__IMG__', 'img/')}
  </div>
</section>

<!-- OFERTA -->
<section class="escuro oferta" id="aplicar">
  <div class="container grade">
    <div data-revela>
      <p class="label">Investimento</p>
      <h2>mentoria dac em grupo, 6 meses</h2>
      <p class="preco">{oval("R$2.997")}<small>à vista no Pix ou no cartão</small></p>
      <p class="preco-avista">ou em até 12x no cartão</p>
      <ul class="oferta-linhas">
        <li><span class="k">Inclui</span><span>Encontros ao vivo a cada 2 semanas · gravações · grupo de WhatsApp · 18 meses de acesso · aulas gravadas e infoprodutos inclusos</span></li>
        <li><span class="k">Início</span><span>2ª semana de janeiro de 2027</span></li>
        <li><span class="k">Garantia</span><span>Se depois do primeiro encontro você sentir que não é o momento certo, é só me avisar, devolvo 100% do valor, sem burocracia.</span></li>
        <li><span class="k">Acesso</span><span>Liberado assim que a matrícula for confirmada</span></li>
      </ul>
      <div class="cta-wrap">
        <a class="selo" href="https://pay.hotmart.com/J108890217M" data-evento="checkout_mentoria">Quero começar a mentoria</a>
        <p class="cta-note">Pagamento processado com segurança</p>
      </div>
      <a class="link-pequeno" href="/individual/">Quer também sessões individuais comigo? Conheça a mentoria individual, vagas limitadas</a>
    </div>
    {selo('Garantia · primeiro encontro', 'sem risco', 'garantia')}
  </div>
</section>

<!-- FAQ -->
<section class="bege">
  <div class="container">
    <div class="cabeca" data-revela><h2>antes de decidir <span class="apagado">o que você pode estar se perguntando.</span></h2></div>
    <div data-revela>
{faq([
    ('Sou recém-formado(a). A mentoria serve para mim?', 'A mentoria foi desenhada para psicólogos(as) com 2+ anos de formação e alguma prática clínica em andamento, é nesse perfil que o método gera os melhores resultados. Se você está começando agora, me chama no WhatsApp e conversamos com honestidade se este é o momento certo pra você.'),
    ('Atendo online. Funciona?', 'Sim. Captação, posicionamento, precificação e gestão se aplicam a clínica online, presencial ou híbrida, inclusive a transição entre modelos é um dos temas trabalhados.'),
    ('Em quanto tempo vejo resultado?', 'Depende do seu ponto de partida, especialidade e implementação. A estrutura da mentoria são 6 meses com metas definidas no início e acompanhadas nos encontros. Resultados como o da Susy (5 meses) existem, mas não são promessa, são consequência de implementação consistente.'),
    ('O marketing que vou aprender é compatível com o código de ética?', 'Totalmente. Toda a comunicação ensinada respeita as normas do CFP: sem promessa de resultado terapêutico, sem exposição de pacientes, sem sensacionalismo. Posicionamento ético não é limitação, é o que constrói autoridade duradoura nesse mercado.'),
    ('E se eu não puder pagar à vista?', 'É possível parcelar em até 12x no cartão, direto no checkout.'),
    ('Qual a diferença entre a turma e a mentoria individual?', 'A turma tem os encontros ao vivo em grupo, a cada 2 semanas. A mentoria individual inclui tudo da turma e mais 6 sessões 1:1 de 1 hora comigo, uma por mês, nas semanas sem encontro, para olhar o seu caso de perto. As vagas são limitadas. <a href="/individual/">Ver a mentoria individual</a>'),
    ('As aulas gravadas já estão prontas?', 'Ainda não. Elas estão sendo produzidas, com lançamento previsto para abril de 2027, e entram na sua área de membros sem custo a mais, dentro dos seus 18 meses de acesso. Enquanto isso, todos os encontros ao vivo ficam gravados para você rever.'),
])}
    </div>
  </div>
</section>

<!-- FIM -->
<section class="preto fim">
  <div class="container grade">
    <div data-revela>
      <h2>o teto de vidro não se rompe com mais esforço. <span class="apagado">se rompe com {sub("estrutura")}.</span></h2>
      <p class="lead muted" style="margin-top:24px">Você já tem a competência. Os próximos 6 meses podem ser a construção da clínica que sustenta ela.</p>
      <div class="cta-wrap">
        <a class="selo" href="#aplicar">Quero começar a mentoria</a>
        <p class="cta-note">Garantia de alinhamento no primeiro encontro</p>
      </div>
      <a class="whats" href="{WHATS}">Já conhece meu trabalho? Fale comigo direto pelo WhatsApp</a>
    </div>
    <div class="retrato" data-revela><img src="img/andreza/andreza-08.jpg" alt="Andreza Barros de braços cruzados" loading="lazy" style="object-position:50% 20%"></div>
  </div>
</section>
{rodape_e_fim('Quero começar a mentoria', 'Mentoria DAC em Grupo', 'preto')}"""

# =====================================================================
# INDIVIDUAL
# =====================================================================
ind = head('Mentoria DAC Individual, Andreza Barros',
           'Encontros ao vivo em grupo e 6 sessões individuais com a Andreza, para psicólogos(as) que querem estruturar a clínica e construir o caminho para R$10 a R$15 mil por mês, sem convênios. Vagas limitadas.',
           'Turma ao vivo e sessões individuais com a Andreza. Vagas limitadas.')
ind = ind.replace('__PRELOAD__', '<link rel="preload" as="image" href="../img/andreza/andreza-14.jpg">')
ind += f"""
<a class="faixa" href="#aplicar"><strong>Sua clínica, olhada de perto.</strong> <span>Turma ao vivo + 6 sessões individuais · vagas limitadas <i aria-hidden="true">→</i></span></a>

<!-- HERO -->
<section class="hero">
  <div class="hero-split">
    <div class="texto">
      <div>
        <p class="label" style="color:rgba(235,226,210,.75)">Mentoria Descomplicando a Clínica · Individual</p>
        <p class="label" style="color:var(--acento-claro);margin-top:8px">Vagas limitadas</p>
      </div>
      <div data-revela>
        <h1><span class="pre">Turma ao vivo e sessões individuais para olhar a sua clínica</span><span class="gigante">de perto</span></h1>
        <p class="lead">Para psicólogos(as) com 2+ anos de formação que querem estruturar a clínica e construir o caminho para <strong style="font-weight:500;color:var(--creme)">R$10 a R$15 mil por mês, sem convênios</strong>, com uma estratégia feita para o próprio caso.</p>
        <div class="cta-wrap">
          <a class="selo" href="#aplicar">Quero a mentoria individual</a>
          <p class="cta-note">Início na 2ª semana de janeiro de 2027</p>
        </div>
      </div>
    </div>
    <div class="foto-lado"><img src="../img/andreza/andreza-14.jpg" alt="Andreza Barros, psicóloga, de braços cruzados" fetchpriority="high"></div>
  </div>
</section>

<!-- COMPARAÇÃO -->
<section class="compara">
  <div class="container">
    <h2 data-revela>o método é o mesmo. <span class="apagado">a diferença é quem olha para o {oval("seu caso.")}</span></h2>
    <div class="cards2">
      <div class="card card-c" data-revela style="border:1px solid var(--linha)">
        <p class="label">Na turma</p>
        <h3>Você aprende o método.</h3>
        <ul>
          <li>Encontros ao vivo a cada 2 semanas</li>
          <li>As três etapas do Método DAC, em ordem</li>
          <li>Troca com colegas que vivem o mesmo</li>
          <li>Tudo gravado para rever</li>
          <li>Grupo de WhatsApp para dúvidas</li>
        </ul>
      </div>
      <div class="card card-b" data-revela>
        <p class="label">Nas sessões individuais</p>
        <h3>Ele vira o seu plano.</h3>
        <ul>
          <li>1 hora a sós com a Andreza, todo mês</li>
          <li>Seus números na mesa, não a média da turma</li>
          <li>Preço, agenda e captação decididos para o seu caso</li>
          <li>Ajuste do plano a cada mês</li>
          <li>Gravação disponível só para você</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- SESSÕES -->
<section class="preto funciona">
  <div class="container grade">
    <div class="retrato" data-revela><img src="../img/andreza/andreza-12.jpg" alt="Andreza Barros consultando o tablet" loading="lazy" style="object-position:50% 25%;filter:grayscale(1) contrast(1.05)"></div>
    <div>
      <p class="label" data-revela>Como funciona</p>
      <h2 style="margin:20px 0 40px" data-revela>a turma inteira, <span class="apagado">e a andreza {duplo("só para você")}.</span></h2>
      <ul class="lista lista-escura" data-revela>
{lista([
    ('6 sessões individuais 1:1 com a Andreza', 'Uma por mês, de 1 hora, nas semanas sem encontro em grupo. Estratégia construída para o SEU caso, sua especialidade e sua cidade. Cada sessão fica gravada e disponível só para você.', True),
    ('Encontros ao vivo a cada 2 semanas', 'Cerca de 13 encontros de até 2 horas ao longo de 6 meses, com a Andreza e a turma, para trabalhar cada etapa do Método DAC.', False),
    ('Todos os encontros gravados', 'Tudo fica gravado e disponível na sua área de membros.', False),
    ('Grupo de WhatsApp da turma', 'Canal para dúvidas de implementação entre um encontro e outro.', False),
    ('18 meses de acesso, com tudo o que for lançado', 'Inclui as aulas gravadas do Método DAC, previstas para abril de 2027, e os infoprodutos da Andreza, como o Precificação Sem Culpa e o Kit Clínica Organizada.', False),
    ('Plano de implementação com metas', 'Definido na primeira sessão e revisto a cada mês, com os seus números.', False),
])}
      </ul>
    </div>
  </div>
</section>

<!-- MÓDULOS -->
<section>
  <div class="container">
    <div class="cabeca" data-revela>
      <h2>as três etapas do dac,{estrela()} <span class="apagado">aplicadas à sua clínica.</span></h2>
      <p class="muted" style="max-width:34ch">Na turma você percorre cada etapa. Na sessão individual, a gente decide o que ela muda no seu caso.</p>
    </div>
    {modulos([('15', '45% 22%'), ('20', '55% 25%'), ('16', '45% 22%')],
             ['Na sua sessão: a crença que trava o seu preço', 'Na sua sessão: os canais certos para a sua cidade', 'Na sua sessão: o seu preço e a sua meta'])}
  </div>
</section>

{correr([('Seu preço', True), ('Sua agenda', False), ('Sua cidade', True), ('Sua especialidade', False), ('Seus números', True), ('Seus pacientes', False), ('Seu posicionamento', True), ('Seu ritmo', False)], 'escura')}

<!-- QUEM CONDUZ -->
<section class="bege quem rabisco">
  <div class="container grade">
    <div class="texto" data-revela>
      <svg class="desenho seta d2" viewBox="0 0 120 90" aria-hidden="true"><path pathLength="1" d="M8 64 C 26 30, 58 14, 104 30 M88 16 C 96 22, 102 26, 106 31 C 100 36, 94 40, 88 46"/></svg>
      <p class="label">Quem vai olhar o seu caso</p>
      <p class="nome">andreza<br><span class="risco-wrap">barros<svg class="desenho sublinha" viewBox="0 0 300 30" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M4 19 C 58 9, 132 6, 196 11 C 236 14, 270 20, 296 9"/></svg></span></p>
      <p class="lead muted">Psicóloga clínica há mais de 10 anos, especialista em construção de clínicas lucrativas para psicólogos(as). Depois de estruturar a própria clínica sem depender de convênios, criou o Método DAC. Nas sessões individuais, ela aplica o método ao seu caso, um mês de cada vez.</p>
    </div>
    <div class="retrato-wrap" data-revela>
      <svg class="desenho asterisco d3" viewBox="0 0 60 60" aria-hidden="true"><path pathLength="1" d="M31 5 C 30 20, 31 38, 29 55 M7 19 C 20 26, 38 34, 53 41 M9 43 C 22 34, 38 26, 52 17"/></svg>
      <svg class="desenho laco d4" viewBox="0 0 200 200" aria-hidden="true"><path pathLength="1" d="M104 14 C 160 12, 192 60, 186 110 C 180 166, 118 194, 68 180 C 22 168, 6 108, 24 66 C 40 30, 86 12, 136 24"/></svg>
      <div class="retrato"><img src="../img/andreza/andreza-03.jpg" alt="Retrato de Andreza Barros" loading="lazy" style="object-position:50% 20%"></div>
    </div>
  </div>
</section>

<!-- DEPOIMENTOS -->
<section>
  <div class="container">
    <div class="cabeca" data-revela>
      <h2>"teve meses que até dobrei a meta." <span class="apagado">quem já passou por aqui.</span></h2>
    </div>
    {DEPOIMENTOS.replace('__IMG__', '../img/')}
  </div>
</section>

<!-- OFERTA -->
<section class="preto oferta" id="aplicar">
  <div class="container grade">
    <div data-revela>
      <p class="label">Investimento</p>
      <h2>mentoria dac individual, 6 meses</h2>
      <p class="preco">{duplo("R$4.997")}<small>à vista no Pix ou no cartão</small></p>
      <p class="preco-avista">ou em até 12x no cartão</p>
      <ul class="oferta-linhas">
        <li><span class="k">Inclui</span><span>6 sessões 1:1 de 1 hora · encontros ao vivo a cada 2 semanas · gravações · grupo de WhatsApp · 18 meses de acesso · aulas gravadas e infoprodutos inclusos</span></li>
        <li><span class="k">Vagas</span><span>Limitadas por turma, para cada caso ter a atenção que precisa.</span></li>
        <li><span class="k">Início</span><span>2ª semana de janeiro de 2027</span></li>
        <li><span class="k">Garantia</span><span>Se depois da primeira sessão você sentir que não é o momento certo, é só me avisar, devolvo 100% do valor, sem burocracia.</span></li>
        <li><span class="k">Acesso</span><span>Liberado assim que a matrícula for confirmada</span></li>
      </ul>
      <div class="cta-wrap">
        <a class="selo" href="https://pay.hotmart.com/J108890258X" data-evento="checkout_mentoria">Quero a mentoria individual</a>
        <p class="cta-note">Pagamento processado com segurança</p>
      </div>
      <a class="link-pequeno" href="/">Prefere só os encontros em grupo? Conheça a mentoria em grupo</a>
    </div>
    {selo('Vagas limitadas · sessão individual', 'vagas', 'limitadas')}
  </div>
</section>

<!-- FAQ -->
<section class="bege">
  <div class="container">
    <div class="cabeca" data-revela><h2>antes de decidir <span class="apagado">o que você pode estar se perguntando.</span></h2></div>
    <div data-revela>
{faq([
    ('Qual a diferença para a mentoria em grupo?', 'A mentoria em grupo tem os encontros ao vivo, a cada 2 semanas. Aqui você tem tudo isso e mais 6 sessões 1:1 de 1 hora comigo, uma por mês, nas semanas sem encontro. Na turma, trabalhamos o método. Nas sessões individuais, aplicamos ele ao seu caso. <a href="/">Ver a mentoria em grupo</a>'),
    ('Por que as vagas são limitadas?', 'Porque cada sessão individual é uma hora da minha agenda dedicada só ao seu caso. Com poucas vagas, consigo acompanhar cada pessoa de perto, sem pressa.'),
    ('Como as sessões individuais são agendadas?', 'Direto comigo, uma por mês, nas semanas em que não há encontro em grupo. Todas são online e ficam gravadas só para você.'),
    ('Sou recém-formado(a). A mentoria serve para mim?', 'A mentoria foi desenhada para psicólogos(as) com 2+ anos de formação e alguma prática clínica em andamento. Se você está começando agora, me chama no WhatsApp e conversamos com honestidade se este é o momento certo pra você.'),
    ('Em quanto tempo vejo resultado?', 'Depende do seu ponto de partida, especialidade e implementação. Definimos a meta na primeira sessão e acompanhamos os números todo mês. Resultados como o da Susy (5 meses) existem, mas não são promessa, são consequência de implementação consistente.'),
    ('E se eu não puder pagar à vista?', 'É possível parcelar em até 12x no cartão, direto no checkout.'),
    ('As aulas gravadas já estão prontas?', 'Ainda não. Elas estão sendo produzidas, com lançamento previsto para abril de 2027, e entram na sua área de membros sem custo a mais, dentro dos seus 18 meses de acesso.'),
])}
    </div>
  </div>
</section>

<!-- FIM -->
<section class="escuro fim">
  <div class="container grade">
    <div data-revela>
      <h2>{oval("poucas vagas.")} <span class="apagado">uma delas pode ser a sua clínica.</span></h2>
      <p class="lead muted" style="margin-top:24px">Seis meses de turma ao vivo e uma hora por mês só sobre o seu caso.</p>
      <div class="cta-wrap">
        <a class="selo" href="#aplicar">Quero a mentoria individual</a>
        <p class="cta-note">Garantia de alinhamento na primeira sessão</p>
      </div>
      <a class="whats" href="{WHATS}">Quer conversar antes? Fale comigo pelo WhatsApp</a>
    </div>
    <div class="retrato" data-revela><img src="../img/andreza/andreza-02.jpg" alt="Andreza Barros em pé, apoiada em uma cadeira" loading="lazy" style="object-position:50% 20%"></div>
  </div>
</section>
{rodape_e_fim('Quero a mentoria individual', 'Mentoria DAC Individual', 'escuro')}"""

# na Individual, os módulos e as listas usam caminhos relativos a /individual/
ind = ind.replace('src="img/andreza/', 'src="../img/andreza/')

(RAIZ / 'index.html').write_text(turma, encoding='utf8')
(RAIZ / 'individual' / 'index.html').write_text(ind, encoding='utf8')
print('ok', len(turma), len(ind))
