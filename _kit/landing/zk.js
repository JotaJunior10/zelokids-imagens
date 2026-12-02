(function(){
  var raiz=document.getElementById('zk-landing'); if(!raiz) return;
  // fontes
  if(!document.querySelector('link[href*="Capriola"]')){var l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Capriola&family=Rubik:wght@400;500;600;700&display=swap';document.head.appendChild(l);}
  // estilos que o editor não guarda (injetados aqui)
  var st=document.createElement('style');
  st.textContent='#zk-landing .zk-foto{opacity:0;transform:translateY(18px);transition:opacity .8s ease,transform .8s ease}'+
  '#zk-landing .zk-foto.zk-in{opacity:1;transform:none}'+
  '#zk-landing .zk-foto img{transition:transform .7s ease!important}'+
  '#zk-landing .zk-foto:hover img{transform:scale(1.05)!important}'+
  '@media(hover:hover){#zk-landing .zk-comprar:hover,#zk-barra a:hover{transform:scale(1.04);background:#0e9a57!important}}'+
  '#zk-landing details summary::-webkit-details-marker{display:none}'+
  '#zk-landing details[open] .zk-seta{transform:rotate(90deg)}'+
  '#zk-landing .zk-video{position:relative!important;width:100%!important;height:0!important;padding-bottom:56.25%!important;overflow:hidden}'+
  '#zk-landing .zk-video iframe{position:absolute!important;top:0!important;left:0!important;width:100%!important;height:100%!important;max-width:none!important;border:0!important}'+
  '@media(min-width:768px){#zk-barra{bottom:28px!important}}'+
'@media(max-width:767px){'+
  '#zk-landing .zk-row{flex-direction:column!important;align-items:stretch!important;gap:26px!important}'+
  '#zk-landing .zk-row>.zk-fig{order:-1;flex:0 0 auto!important;width:100%!important;max-width:none!important}'+
  '#zk-landing .zk-txt{flex:0 0 auto!important;min-width:0!important}'+
  '#zk-landing .zk-fig img{aspect-ratio:1/1;height:auto!important;object-fit:cover;object-position:50% 45%}'+
  '#zk-landing .zk-roxo .zk-fig img{aspect-ratio:4/3}'+
  '#zk-landing .zk-roxo .zk-txt{display:flex;flex-direction:column}'+
  '#zk-landing .zk-roxo .zk-nums{order:2;margin:0 0 20px 0!important}'+
  '#zk-landing .zk-roxo .zk-ptxt{order:3}'+
  '#zk-landing .zk-par{flex-wrap:nowrap!important;gap:12px!important}'+
  '#zk-landing .zk-par>div{flex:1 1 0!important;min-width:0!important}'+
  '#zk-landing .zk-par img{aspect-ratio:3/4;object-fit:cover}'+
  '#zk-landing .zk-leg{font-size:11px!important;letter-spacing:1px!important;margin-top:10px!important}'+
  '#zk-landing .zk-oferta{padding:24px 20px!important;gap:0!important}'+
  '#zk-landing .zk-of-img{display:none!important}'+
  '#zk-landing .zk-mini{display:block!important}'+
  '#zk-landing .zk-specs{flex-direction:column;gap:0!important;border:2px solid #e4e1ff;border-radius:22px;overflow:hidden;background:#ffffff}'+
  '#zk-landing .zk-card{border:0!important;border-radius:0!important;max-width:none!important;flex:0 0 auto!important}'+
  '#zk-landing .zk-card+.zk-card{border-top:2px solid #e4e1ff!important}'+
  '}'+
  '@keyframes zkgira{to{transform:rotate(360deg)}}'+
  '.zk-spin{display:inline-block;width:14px;height:14px;border:2px solid currentColor;border-right-color:transparent;border-radius:50%;animation:zkgira .7s linear infinite;vertical-align:-2px;margin-right:8px}';
  document.head.appendChild(st);
  // fade-in das fotos
  var fotos=raiz.querySelectorAll('.zk-foto');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('zk-in');io.unobserve(e.target);}});},{threshold:.12});
    fotos.forEach(function(f){io.observe(f);});
  } else { fotos.forEach(function(f){f.classList.add('zk-in');}); }
  // compra
  function comprar(a){
    if(a.getAttribute('data-ocupado')) return; a.setAttribute('data-ocupado','1');
    var txt=a.innerHTML; a.style.transform='scale(.96)';
    a.innerHTML='<span class="zk-spin"></span>Adicionando ao carrinho';
    setTimeout(function(){
      var f=document.querySelector('form.js-product-form');
      if(f){ try{ HTMLFormElement.prototype.submit.call(f); return; }catch(e){} }
      var b=document.querySelector('.js-addtocart');
      if(b){ b.click(); }
      else { window.scrollTo({top:0,behavior:'smooth'}); }
      setTimeout(function(){a.innerHTML=txt;a.style.transform='';a.removeAttribute('data-ocupado');},2500);
    },350);
  }
  var bar=document.getElementById('zk-barra');
  var links=raiz.querySelectorAll('.zk-comprar'); if(bar) links=[].slice.call(links).concat([bar.querySelector('a')]);
  [].forEach.call(links,function(a){ if(a) a.addEventListener('click',function(ev){ev.preventDefault();comprar(a);}); });
  // botão fixo: visível com a descrição na tela e o botão da loja fora dela
  function visivel(el){ if(!el) return false; var r=el.getBoundingClientRect(); return r.bottom>0 && r.top<window.innerHeight; }
  function atualiza(){
    if(!bar) return;
    var r=raiz.getBoundingClientRect();
    var naDescricao=r.top<window.innerHeight*0.6 && r.bottom>window.innerHeight*0.4;
    var mostra=naDescricao && !visivel(document.querySelector('.js-addtocart'));
    bar.style.opacity=mostra?'1':'0'; bar.style.transform=mostra?'none':'translateY(20px)';
    var a=bar.querySelector('a'); if(a) a.style.pointerEvents=mostra?'auto':'none';
  }
  window.addEventListener('scroll',atualiza,{passive:true}); window.addEventListener('resize',atualiza); atualiza();
})();
