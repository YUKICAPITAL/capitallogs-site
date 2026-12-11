/* 読みやすさの仕掛け（2026-12-11）：読了時間・進み具合の線・目次・見出しの番号・共有・筆者・関連記事の写真カード・ヘッダーの影 */
(function(){
  var lang=(document.documentElement.lang||'ja').slice(0,2);
  var T={
    ja:{min:'分で読めます',toc:'目次',share:'この記事を共有',copy:'リンクをコピー',copied:'コピーしました',post:'X で共有',rel:'あわせて読みたい',who:'飲食店・不動産・シェアオフィスを経営。総金融資産と、買う・買わないの判断を毎日そのまま公開している。',follow:'X をフォロー',more:'記事の一覧へ'},
    en:{min:'min read',toc:'Contents',share:'Share this article',copy:'Copy link',copied:'Copied',post:'Share on X',rel:'Read next',who:'Owner of restaurants, real estate and a shared office in Tokyo. Publishes total financial assets and every buy/no-buy decision, daily.',follow:'Follow on X',more:'All articles'},
    zh:{min:'分钟读完',toc:'目录',share:'分享本文',copy:'复制链接',copied:'已复制',post:'分享到 X',rel:'延伸阅读',who:'在东京经营餐饮、不动产与共享办公。每天如实公开总金融资产与买或不买的判断。',follow:'关注 X',more:'全部文章'}
  }[lang]||{};
  var X={ja:'capitallogs',en:'YUKICAPITALen',zh:'YUKICAPITALchin'}[lang]||'capitallogs';
  function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e}
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}

  /* ヘッダー：少し下へ進んだら影を付ける */
  var hd=document.querySelector('.site-header');
  if(hd){var f=function(){hd.classList.toggle('scrolled',window.scrollY>8)};f();window.addEventListener('scroll',f,{passive:true})}

  var art=document.querySelector('article.art');
  if(art&&art.querySelector('h1')){
    document.documentElement.classList.add('is-article');
    var setBand=function(){var hf=art.querySelector('figure.hero');var y;if(hf){var r=hf.getBoundingClientRect();y=r.top+window.scrollY+r.height*0.5}else{var h1=art.querySelector('h1').getBoundingClientRect();y=h1.bottom+window.scrollY+40}document.documentElement.style.setProperty('--band',Math.round(y)+'px')};
    setBand();window.addEventListener('resize',setBand);window.addEventListener('load',setBand);
    var card=art.querySelector('.card')||art;
    /* 読了時間（日本語・中文は1分500字、英語は1分230語） */
    var txt=card.innerText||'';
    var mins=lang==='en'?Math.max(1,Math.round(txt.split(/\s+/).length/230)):Math.max(1,Math.round(txt.replace(/\s/g,'').length/500));
    var meta=art.querySelector('.meta');
    if(meta){var rt=el('span','rt',(lang==='en'?mins+' '+T.min:mins+T.min));var ls=meta.querySelector('.langsw');meta.insertBefore(rt,ls||null)}
    /* 進み具合の線 */
    var bar=el('div','readbar');document.body.appendChild(bar);
    var upd=function(){var r=card.getBoundingClientRect();var h=r.height-window.innerHeight*0.6;var p=Math.min(1,Math.max(0,-r.top/(h>0?h:1)));bar.style.transform='scaleX('+p+')'};
    window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',upd);upd();
    /* 見出しの番号と目次（参考文献・関連は除く） */
    var hs=[].slice.call(card.querySelectorAll('h2')).filter(function(h){return !h.closest('.related')&&!/参考文献|References|参考文献|参考资料/.test(h.textContent)});
    hs.forEach(function(h,i){h.id=h.id||('s'+(i+1));h.setAttribute('data-n',('0'+(i+1)).slice(-2))});
    if(hs.length>=3){
      var list=hs.map(function(h){return '<li><a href="#'+h.id+'"><span>'+h.getAttribute('data-n')+'</span>'+esc(h.textContent)+'</a></li>'}).join('');
      var side=el('nav','toc-side','<b>'+T.toc+'</b><ol>'+list+'</ol>');side.setAttribute('aria-label',T.toc);document.body.appendChild(side);
      var inl=el('details','toc-inline','<summary>'+T.toc+'<span>'+hs.length+'</span></summary><ol>'+list+'</ol>');
      var after=art.querySelector('.xnote')||art.querySelector('.tldr');if(after&&after.parentNode)after.parentNode.insertBefore(inl,after.nextSibling);
      var links=[].slice.call(side.querySelectorAll('a'));
      if('IntersectionObserver' in window){
        var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-20% 0px -70% 0px'});
        hs.forEach(function(h){io.observe(h)});
      }
      var showSide=function(){var r=card.getBoundingClientRect();side.classList.toggle('show',r.top<120&&r.bottom>300)};
      window.addEventListener('scroll',showSide,{passive:true});showSide();
    }
    /* 共有と筆者 */
    var url=location.href.split('?')[0].split('#')[0];
    var title=(art.querySelector('h1').childNodes[0]||{}).textContent||document.title;
    var share=el('section','share-box',
      '<div class="sb-h">'+T.share+'</div><div class="sb-b">'+
      '<a class="sb-x" target="_blank" rel="noopener" href="https://x.com/intent/post?text='+encodeURIComponent(title)+'&url='+encodeURIComponent(url)+'&via='+X+'">'+T.post+'</a>'+
      '<button type="button" class="sb-c">'+T.copy+'</button></div>');
    var root=(document.querySelector('.brand')||{}).getAttribute?document.querySelector('.brand').getAttribute('href'):'../../';
    var who=el('section','author',
      '<img src="'+root+'images/icon'+(lang==='ja'?'':'-'+lang)+'.png" onerror="this.src=\''+root+'images/icon.png\'" alt="" width="56" height="56">'+
      '<div><b>YUKI CAPITAL</b><p>'+T.who+'</p><a href="https://x.com/'+X+'" class="au-f" rel="noopener">'+T.follow+' @'+X+'</a></div>');
    var rel=art.querySelector('.related');
    var anchor=rel||null;
    art.insertBefore(share,anchor);art.insertBefore(who,anchor);
    share.querySelector('.sb-c').addEventListener('click',function(){var b=this;try{navigator.clipboard.writeText(url).then(function(){b.textContent=T.copied;setTimeout(function(){b.textContent=T.copy},1600)})}catch(e){}});
    /* 関連記事を写真カードに */
    if(rel){
      var pre=lang==='ja'?'':lang+'/';
      fetch(root+'data/site.json',{cache:'no-cache'}).then(function(r){return r.json()}).then(function(d){
        var by={};(d.articles||[]).forEach(function(a){by[a.slug]=a});
        var items=[].slice.call(rel.querySelectorAll('li a')).map(function(a){var m=a.getAttribute('href').match(/([^\/]+)\/?$/);return m&&by[m[1]]?{a:by[m[1]],href:a.getAttribute('href')}:null}).filter(Boolean);
        if(!items.length)return;
        var L=function(a,k){return a[k+(lang==='ja'?'':'_'+lang)]||a[k]};
        var g=el('div','rel-grid',items.map(function(x){var t=L(x.a,'title').split(/――|—— |——/)[0];return '<a class="rel-card" href="'+x.href+'"><img src="'+root+x.a.image+'" alt="" loading="lazy" width="640" height="360"><span class="rc-k">'+esc(L(x.a,'category')||'')+'</span><span class="rc-t">'+esc(t)+'</span><span class="rc-d num">'+esc(x.a.date)+'</span></a>'}).join(''));
        rel.querySelector('h2').textContent=T.rel;var ul=rel.querySelector('ul');ul.parentNode.replaceChild(g,ul);
        rel.appendChild(el('a','rel-more','<span>'+T.more+'</span><span>→</span>')).setAttribute('href',root+pre+'articles/');
      }).catch(function(){});
    }
  }
  /* 写真カードを静かに浮かび上がらせる */
  if('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches){
    var rv=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');rv.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
    var watch=function(){[].slice.call(document.querySelectorAll('#list .notecard:not(.rv),.art-row:not(.rv),.rel-card:not(.rv)')).forEach(function(c){c.classList.add('rv');rv.observe(c)})};
    watch();new MutationObserver(watch).observe(document.body,{childList:true,subtree:true});
  }
})();
