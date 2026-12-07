(function(){
  var LANG=document.documentElement.getAttribute('data-lang')||'ja';
  var T=window.I18N[LANG]||window.I18N.ja;
  var ROOT=document.documentElement.getAttribute('data-root')||'';
  var $=function(id){return document.getElementById(id)};
  var AP=ROOT+(LANG==='ja'?'':LANG+'/')+'articles/';
  var esc=function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  var L=function(o,k){return (LANG!=='ja'&&o[k+'_'+LANG]!=null)?o[k+'_'+LANG]:o[k]};
  var fmt=function(n){return n==null?'—':n.toLocaleString(LANG==='ja'?'ja-JP':'en-US')};
  var man=function(n){ if(n==null) return '—'; var oku=Math.floor(n/1e8), m=Math.round((n%1e8)/1e4); return (oku?oku+'億':'')+m.toLocaleString('ja-JP')+'万';};
  var pct=function(p){ if(p==null) return '—'; return (p>0?'+':p<0?'−':'')+Math.abs(p).toFixed(2)+'%';};
  var cls=function(p){return p<0?'neg':p>0?'pos':''};
  var mono=function(t,c){return '<span class="num '+(c||'')+'">'+esc(t)+'</span>'};
  var nullv=function(v){return v==null?'<span class="num ph">[n]</span>':mono(fmt(v))};
  var narrow=window.innerWidth<720;
  var yenShort=function(n){return LANG==='ja'&&narrow?man(n):fmt(n)};

  // language auto-redirect on the root page (first visit only)
  try{
    if(document.documentElement.getAttribute('data-root-page')==='1'){
      var saved=localStorage.getItem('lang');
      if(!saved){
        var nl=(navigator.language||'').toLowerCase();
        if(nl.indexOf('en')===0){location.replace('en/');return;}
        if(nl.indexOf('zh')===0){location.replace('zh/');return;}
      } else if(saved!=='ja'){ location.replace(saved+'/'); return; }
    }
  }catch(e){}
  document.querySelectorAll('[data-setlang]').forEach(function(a){a.addEventListener('click',function(){try{localStorage.setItem('lang',a.getAttribute('data-setlang'))}catch(e){}})});

  // static strings
  document.querySelectorAll('[data-i18n]').forEach(function(el){var k=el.getAttribute('data-i18n'); if(T[k]!=null) el.textContent=T[k];});

  var ready=function(){document.documentElement.classList.add('ready')};
  // サイトの記録係（api.yuki-capital.com）から直接読む。36時間より古い値は出さない（53 サイト計測 計画）
  var API='https://api.yuki-capital.com', LIVE=null, LAST=null, FRESH=36*3600*1000;
  var loadLive=function(){ if(!$('site-visits')) return; fetch(API+'/s',{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(j){ if(j&&j.generated_at){LIVE=j; if(LAST) render(LAST);} }).catch(function(){}) };
  var siteNow=function(M){
    if(LIVE&&Date.now()-Date.parse(LIVE.generated_at)<FRESH) return {v24:LIVE.h24.visitors,pv24:LIVE.h24.pv,pv7:LIVE.d7.pv,pv28:LIVE.d28.pv,src:LIVE.sources_7d||[]};
    // 記録係が読めないときも空欄にしない：最後に取れた値を「M/D 時点」付きで出す（2026-12-07 本人指摘）
    var S=M.site||{}, at=S.at?Date.parse(String(S.at).replace(' ','T')+(String(S.at).length>10?'':'T00:00')+'+09:00'):NaN;
    if(S.visits_24h!=null){ var r=(M.impressions.rows||[]).filter(function(x){return x.name==='サイト'})[0]||{}; var old=!(Date.now()-at<FRESH), dt=isNaN(at)?null:new Date(at+9*3600e3);
      return {v24:S.visits_24h,pv24:S.pv_24h,pv7:r.d7,pv28:r.d28,src:[],asof:old&&dt?(dt.getUTCMonth()+1)+'/'+dt.getUTCDate():null}; }
    return null;
  };
  fetch(ROOT+'data/site.json',{cache:'no-store'}).then(function(r){return r.json()}).then(render).then(ready).catch(function(e){console.error(e);ready()});
  loadLive(); setInterval(loadLive,300000);
  setInterval(function(){fetch(ROOT+'data/site.json?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.json()}).then(render).catch(function(){})},300000);

  function render(d){
    LAST=d;
    var xkey=LANG==='en'?'x_en':LANG==='zh'?'x_zh':'x_ja';
    document.querySelectorAll('[data-link]').forEach(function(a){var k=a.getAttribute('data-link'); if(k==='x_main') k=xkey; if(d.links[k]) a.href=d.links[k];});
    var icon=ROOT+(L(d.profile,'icon')||d.profile.icon);
    document.querySelectorAll('img.avatar').forEach(function(i){i.src=icon});
    $('p-name').textContent=d.profile.name; $('p-tag').textContent=L(d.profile,'tagline');
    var fi=LANG==='en'?1:LANG==='zh'?2:0; var fx=d.media.followers[fi], fn=d.media.followers[3];
    if(fx&&fx.count!=null) $('f-x').textContent=fmt(fx.count);
    if(fn&&fn.count!=null) $('f-note').textContent=fmt(fn.count);

    var c=d.capital;
    $('c-label').textContent=L(c,'label');
    $('c-diff').textContent=T.cap_diff+pct(c.diff_pct);
    $('c-total').innerHTML=esc(yenShort(c.total))+'<small>'+esc(T.yen)+'</small>';
    $('c-unreal').textContent=pct(c.unreal_pct);
    $('c-cash').textContent=yenShort(c.cash);
    $('c-trade').textContent=L(c,'trade');
    var s=c.series, vals=s.map(function(p){return p.total}), mn=Math.min.apply(null,vals), mx=Math.max.apply(null,vals), rg=(mx-mn)||1;
    var pts=s.map(function(p,i){var x=s.length>1?i/(s.length-1)*100:50; var y=2+(1-(p.total-mn)/rg)*36; return x.toFixed(1)+','+y.toFixed(1)});
    var last=pts[pts.length-1].split(',');
    $('c-chart').innerHTML='<polyline points="'+pts.join(' ')+'" fill="none" stroke="#7FA6C9" stroke-width="2" vector-effect="non-scaling-stroke"/><circle cx="'+last[0]+'" cy="'+last[1]+'" r="1.2" fill="#fff"/>';
    var f=s[0], l=s[s.length-1], dd=l.total-f.total;
    $('c-axis').innerHTML='<span>'+esc(f.date.slice(5).replace('-','.'))+' ｜ '+esc(yenShort(f.total))+'</span><span>'+(dd<0?'−':'+')+esc(yenShort(Math.abs(dd)))+esc(T.yen)+'</span><span>'+esc(l.date.slice(5).replace('-','.'))+'</span>';
    var cols=['#7FA6C9','#4F7CA3','#A8C0D6','#E6E8EB'];
    $('c-bar').innerHTML=c.alloc.map(function(a,i){return '<div style="width:'+a.pct+'%;background:'+cols[i%cols.length]+'"></div>'}).join('');
    $('c-legend').innerHTML=c.alloc.map(function(a){return '<span>'+esc(L(a,'name'))+' '+a.pct.toFixed(1)+'%</span>'}).join('');
    if(d.articles&&d.articles.length){ var a0=d.articles[0]; $('c-newest').hidden=false; $('c-newest-title').textContent=L(a0,'title'); $('c-newest').href=AP+a0.slug+'/'; }

    $('cond-list').innerHTML=d.conditions.map(function(x){return '<div class="row"><div class="t"><b>'+esc(L(x,'title'))+'</b><span>'+esc(L(x,'rule'))+'</span></div><div class="r">'+(x.now?'<span class="num v">'+esc(L(x,'now'))+'</span>':'')+'<span class="chip">'+esc(L(x,'status'))+'</span></div></div>'}).join('');
    $('hold-n').textContent=d.holdings.length+T.hold_n;
    $('hold-list').innerHTML=d.holdings.map(function(h){return '<div class="row"><span>'+esc(L(h,'name'))+'</span>'+mono(L(h,'qty'))+'</div>'}).join('');

    var A=d.articles||[]; var TG=d.tags||{}; var chips=function(a,n){return '<span class="chips">'+(a.tags||[]).slice(0,n||3).map(function(k){return '<span class="chip">'+esc(TG[k]?L(TG[k],'name'):k)+'</span>'}).join('')+'</span>'};
    if(!A.length){
      $('art-grid').innerHTML='<a class="card feature" href="'+ROOT+'articles/"><div class="img"><span class="chip dark">'+esc(T.art_soon)+'</span></div><div class="body"><span class="chip" style="align-self:flex-start">'+esc(T.art_h)+'</span><span class="title">'+esc(T.art_soon_title)+'</span><p>'+esc(T.art_soon_text)+'</p></div></a>';
    } else {
      var a0=A[0];
      var feat='<a class="card feature" href="'+AP+esc(a0.slug)+'/"><div class="img" style="'+(a0.image?'background-image:url('+esc(ROOT+a0.image)+')':'')+'"><span class="chip dark">'+esc(T.art_latest)+'</span></div><div class="body">'+chips(a0,4)+'<span class="title">'+esc(L(a0,'title'))+'</span><p>'+esc(L(a0,'lead')||'')+'</p><span class="muted num" style="font-size:11px">'+esc(a0.date)+'</span><span class="btn-dark" style="margin-top:4px">'+esc(T.art_read)+'</span></div></a>';
      var rest=A.slice(1,4).map(function(a){return '<a class="card mini" href="'+AP+esc(a.slug)+'/"><div class="img" style="'+(a.image?'background-image:url('+esc(ROOT+a.image)+')':'')+'"></div><div class="body">'+chips(a,2)+'<span class="title">'+esc(L(a,'title'))+'</span><span class="muted num" style="font-size:11px">'+esc(a.date)+'</span></div></a>'}).join('');
      $('art-grid').innerHTML=feat+'<div class="minis">'+rest+'</div>';
    }
    var used={}; A.forEach(function(a){(a.tags||[]).forEach(function(k){used[k]=(used[k]||0)+1})}); $('cats').innerHTML='<a class="chip dark" href="'+AP+'">'+esc(T.cats[0])+'</a>'+Object.keys(TG).filter(function(k){return used[k]}).map(function(k){return '<a class="chip ghost" href="'+AP+'?tag='+k+'">'+esc(L(TG[k],'name'))+' '+used[k]+'</a>'}).join('');

    var P=d.posts;
    $('posts-sub').textContent=P.count+T.posts_sub+P.date.slice(5).replace('-','.');
    $('posts-cta').textContent=T.posts_cta.replace('{n}',P.count);
    $('stories').innerHTML=P.items.map(function(p,i){
      var url=L(p,'url'); var imp=p.impressions==null?T.posts_imp:fmt(p.impressions);
      if(p.image) return '<a class="story img" href="'+esc(url)+'"><img class="pic" src="'+esc(p.image)+'" alt=""><div class="body"><span class="chip" style="align-self:flex-start">'+esc(L(p,'kind'))+'</span><span class="title" style="font-size:14px">'+esc(L(p,'title'))+'</span></div></a>';
      return '<a class="story'+(i===0?' blue':'')+'" href="'+esc(url)+'"><span class="chip" style="align-self:flex-start">'+esc(L(p,'kind'))+'</span><span class="title">'+esc(L(p,'title'))+'</span><span class="meta num">'+esc(imp)+' ・ '+esc(T.posts_read)+'</span></a>';
    }).join('');
    $('posts-list').innerHTML=P.items.map(function(p){
      var imp=p.impressions==null?'<span class="num ph" style="font-size:13px">'+esc(T.posts_imp)+'</span>':mono(fmt(p.impressions));
      return '<a class="row" href="'+esc(L(p,'url'))+'"><div class="t">'+(p.image?'<img class="thumb" src="'+esc(p.image)+'" alt="">':'')+'<div><div class="meta num">'+esc(p.time)+' ｜ '+esc(L(p,'kind'))+'</div><div class="title">'+esc(L(p,'title'))+'</div></div></div><div class="r">'+imp+'<span class="chip dark">'+esc(T.posts_read)+'</span></div></a>';
    }).join('');

    $('note-list').innerHTML=d.note.slice(0,7).map(function(n){return '<a class="card notecard" href="'+esc(n.url)+'">'+(n.image?'<img class="thumb" src="'+esc(n.image)+'" alt="">':'<div class="thumb"></div>')+'<div class="t"><span class="muted num" style="font-size:11px">'+esc(n.date.replace(/-/g,'.'))+(T.note_lang?' ｜ '+esc(T.note_lang):'')+'</span><span class="title">'+esc(n.title)+'</span><span class="read">'+esc(T.note_read)+'</span></div></a>'}).join('');

    var D=d.diary; var dc=$('diary-card'); dc.href=L(D,'url')||d.links[xkey];
    dc.innerHTML=(D.image?'<img class="pic" src="'+esc(D.image)+'" alt="">':'')+'<div class="body"><div class="head"><span class="muted num" style="font-size:11px">'+esc(L(D,'date'))+'</span>'+(D.place?'<span class="chip">'+esc(L(D,'place'))+'</span>':'')+'</div><span class="title">'+esc(L(D,'title'))+'</span><p>'+esc(L(D,'text'))+'</p></div>';

    $('arch-list').innerHTML=d.archive.slice(0,6).map(function(r){
      return '<a class="row" href="'+ROOT+'archive/#'+esc(r.date)+'"><span class="num d">'+esc(L(r,'label'))+'</span><span class="num v">'+(r.total==null?'<span class="muted">'+esc(T.arch_closed)+'</span>':esc(fmt(r.total)))+'</span><span class="num p '+cls(r.diff_pct)+'">'+(r.diff_pct==null?'':esc(pct(r.diff_pct)))+'</span><span class="m">'+esc(L(r,'memo')||'')+'</span></a>';
    }).join('');

    var M=d.media;
    $('media-upd').textContent=M.updated?T.media_upd+M.updated:T.media_upd_na;
    var SN=siteNow(M);
    $('site-visits').textContent=SN?fmt(SN.v24)+(SN.asof?T.media_asof.replace('%s',SN.asof):''):T.media_counting;
    $('site-pv').innerHTML=SN?esc(T.media_pv+fmt(SN.pv24))+(SN.src.length?'<br>'+esc(T.media_src7+SN.src.slice(0,4).map(function(x){return (T['src_'+x.src]||x.src)+' '+fmt(x.visitors)}).join('／')):''):'';
    var I0=M.impressions||{rows:[]}, I={rows:I0.rows.map(function(r){ if(r.name!=='サイト') return r; var c={}; for(var k in r) c[k]=r[k]; c.d7=SN?SN.pv7:null; c.d28=SN?SN.pv28:null; c.na=!SN; return c; })};
    I.total_d7=I.rows.reduce(function(a,r){return a+(r.d7||0)},0); I.total_d28=I.rows.reduce(function(a,r){return a+(r.d28||0)},0);
    var mx=Math.max.apply(null,I.rows.map(function(r){return r.d28||0}).concat([1]));
    $('imp-list').innerHTML=I.rows.map(function(r){return '<div class="row" style="flex-wrap:wrap;gap:4px 12px"><span style="font-size:14px;font-weight:500">'+esc(L(r,'name'))+'</span><span class="num" style="font-size:14px">'+(r.na?'<span class="muted">'+esc(T.media_counting)+'</span>':nullv(r.d7)+' <span class="muted">／</span> <b>'+nullv(r.d28)+'</b>')+'</span><div style="flex-basis:100%;height:4px;background:var(--line);border-radius:2px"><div style="height:4px;border-radius:2px;background:var(--accent,#1f4e79);width:'+((r.d28||0)/mx*100)+'%"></div></div></div>'}).join('')+'<div class="row"><span style="font-size:14px;font-weight:700">'+esc(T.media_total)+'</span><span class="num" style="font-size:16px;font-weight:700">'+nullv(I.total_d7)+' <span class="muted">／</span> '+nullv(I.total_d28)+'</span></div>';
    $('imp-note').textContent=T.media_imp_note;

    // daily trend + today
    (function(){
      var D=M.daily; if(!D||!D.dates){ $('trend-card').hidden=true; return; }
      var C=[['x_ja','X 日本語','X Japanese','X 日文','#1f4e79'],['x_en','X English','X English','X 英文','#4f7fae'],['x_zh','X 中文','X Chinese','X 中文','#8fb3d6'],['note','note','note','note','#2f6f5e']];
      var nm=function(c){return LANG==='en'?c[2]:LANG==='zh'?c[3]:c[1]};
      var n=D.dates.length, tot=[], mx=1;
      for(var i=0;i<n;i++){var t=0;C.forEach(function(c){t+=(D[c[0]]&&D[c[0]][i])||0});tot.push(t);if(t>mx)mx=t;}
      var W=640,H=180,pb=22,bw=W/n, sum=tot.reduce(function(a,b){return a+b},0);
      var svg='<svg viewBox="0 0 '+W+' '+(H+pb)+'" width="100%" role="img" aria-label="'+esc(T.media_trend)+'">';
      [0.5,1].forEach(function(f){var y=H-H*f; svg+='<line x1="0" x2="'+W+'" y1="'+y+'" y2="'+y+'" stroke="currentColor" stroke-opacity=".08"/><text x="2" y="'+(y+11)+'" font-size="10" fill="currentColor" fill-opacity=".45">'+fmt(Math.round(mx*f))+'</text>'});
      for(var i=0;i<n;i++){var y=H; var last=i===n-1;
        C.forEach(function(c){var v=(D[c[0]]&&D[c[0]][i])||0; var h=v/mx*H; y-=h; svg+='<rect x="'+(i*bw+1.5)+'" y="'+y+'" width="'+(bw-3)+'" height="'+h+'" fill="'+c[4]+'"'+(last?' fill-opacity=".55"':'')+'><title>'+esc(D.dates[i]+' '+nm(c)+' '+fmt(v))+'</title></rect>'});
        if(i%7===n%7||last) svg+='<text x="'+(i*bw+bw/2)+'" y="'+(H+15)+'" font-size="10" text-anchor="middle" fill="currentColor" fill-opacity=".55">'+D.dates[i].slice(5).replace('-','/')+'</text>';
      }
      svg+='</svg>'; $('trend-chart').innerHTML=svg;
      $('trend-legend').innerHTML=C.map(function(c){return '<span><i style="background:'+c[4]+'"></i>'+esc(nm(c))+'</span>'}).join('');
      $('trend-sum').textContent=T.media_sum28+fmt(sum);
      var td=M.today; if(td){ var cells=[[T.media_today+' X',(td.x_ja||0)+(td.x_en||0)+(td.x_zh||0)],['X 日本語',td.x_ja],['note',td.note],[LANG==='ja'?'サイト訪問（24時間）':LANG==='zh'?'网站访问（24小时）':'Site visits (24h)',(SN?SN.v24:null)]];
        $('today-row').innerHTML=cells.map(function(c){return '<div class="t"><span>'+esc(c[0])+'</span><b class="num">'+fmt(c[1])+'</b></div>'}).join(''); }
    })();
    $('fol-list').innerHTML=M.followers.map(function(f){return '<a class="row" href="'+esc(f.url)+'"><span style="font-size:14px;font-weight:500">'+esc(L(f,'name'))+' <span class="muted" style="font-size:12px">'+esc(f.handle)+'</span></span><span class="r">'+nullv(f.count)+'<span class="chip">'+esc(T.media_follow)+'</span></span></a>'}).join('');
  }
})();
