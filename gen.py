import json,html,re,os,sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
SITE='/home/claude/capitallogs-site'
TPL=open(f'{SITE}/articles/major-sq-nikkei-deviation/index.html',encoding='utf-8').read()
TPL_EN=open(f'{SITE}/en/articles/major-sq-nikkei-deviation/index.html',encoding='utf-8').read()
TPL_ZH=open(f'{SITE}/zh/articles/major-sq-nikkei-deviation/index.html',encoding='utf-8').read()
TAGS=json.load(open(f'{SITE}/data/site.json'))['tags']
fp=font_manager.FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
plt.rcParams['font.family']=fp.get_name()
font_manager.fontManager.addfont('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
def load(p): g={}; exec(open(p,encoding='utf-8').read(),g); return g['A']
def chart(path,labels,vals,ylabel,colors,title=None,fmt='{:+.1f}'):
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150)
    b=ax.bar(labels,vals,color=colors)
    ax.axhline(0,color='#333',lw=1)
    for r,v in zip(b,vals): ax.text(r.get_x()+r.get_width()/2,v+(0.02*max(map(abs,vals)) if v>=0 else -0.06*max(map(abs,vals))),fmt.format(v),ha='center',fontsize=13)
    ax.set_ylabel(ylabel,fontsize=12); ax.spines[['top','right']].set_visible(False)
    ax.tick_params(labelsize=11)
    if title: ax.set_title(title,fontsize=14)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)
def hero(path,src):
    """見出しの写真（実写）。src は Unsplash の photo-XXXX。文字だけの画像は作らない（2026-12-11 本人：記事に合う実写の写真）"""
    import subprocess,os
    if not str(src).startswith('photo-'): raise SystemExit('hero: Unsplash の photo-ID を渡す（文字の画像は使わない）')
    path=path.replace('hero.jpg','photo.jpg'); os.makedirs(os.path.dirname(path),exist_ok=True)
    r=subprocess.run(['curl','-s','-m','40','-o',path,'-w','%{http_code}',f'https://images.unsplash.com/{src}?w=1600&h=900&fit=crop&crop=entropy&q=80&fm=jpg'],capture_output=True,text=True)
    if r.stdout!='200': raise SystemExit('hero: 写真を取れない '+r.stdout)
def table(h,rows):
    return '<div class="tbl"><table><tr>'+''.join(f'<th>{html.escape(x)}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{html.escape(x)}</td>' for x in r)+'</tr>' for r in rows)+'</table></div>'
def build(J,lang,tpl,img_rel):
    slug=J['slug']; T=J['_t']
    pre='' if lang=='ja' else lang+'/'
    up='../../' if lang=='ja' else '../../../'
    head=tpl[:tpl.index('<main class="wrap">')]
    tail=tpl[tpl.index('<footer class="site-footer"'):]
    old='major-sq-nikkei-deviation'
    head=head.replace(old,slug)
    head=re.sub(r'<title>.*?</title>',f'<title>{html.escape(T["title"])}</title>',head,count=1,flags=re.S)
    desc=html.escape(' '.join(T['tldr'])[:180]+'…')
    head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',head,count=1)
    head=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{html.escape(T["title"])}">',head,count=1)
    head=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{html.escape(" ".join(T["tldr"][:2]))}">',head,count=1)
    head=head.replace('2026-12-05',J['date'])
    head=re.sub(r'<script type="application/ld\+json">.*?</script>','',head,flags=re.S)
    cats=J['cats']; nm={'ja':'name','en':'name_en','zh':'name_zh'}[lang]
    chips=''.join(f'<span class="chip">{TAGS[c][nm]}</span>' for c in cats)
    dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]
    sw=f'<span class="langsw" style="margin-left:auto"><a href="{up}articles/{slug}/" data-setlang="ja"{" class=\"on\"" if lang=="ja" else ""}>日本語</a><a href="{up}en/articles/{slug}/" data-setlang="en"{" class=\"on\"" if lang=="en" else ""}>EN</a><a href="{up}zh/articles/{slug}/" data-setlang="zh"{" class=\"on\"" if lang=="zh" else ""}>中文</a></span>'
    L={'ja':('結論','最新の判断は X で毎日 → ','参考文献','日々の数字と判断は X で、経営者としての実感は note で書いている。','Xで毎日の数字を見る','写真・図：YUKI CAPITAL'),
       'en':('Key points','Daily decisions on X → ','References','Daily numbers and decisions are on X; my sense as a business owner is on note.','See the daily numbers on X','Image: YUKI CAPITAL'),
       'zh':('结论','每天的最新判断在 X → ','参考文献','每天的数字和判断写在 X，作为经营者的感受写在 note。','在X上看每天的数字','图片：YUKI CAPITAL')}[lang]
    xh={'ja':'capitallogs','en':'YUKICAPITALen','zh':'YUKICAPITALchin'}[lang]
    b=[f'<main class="wrap"><article class="art">',f'<div class="meta">{chips}<span class="num">{dlabel}</span>{sw}</div>',f'<h1>{html.escape(T["title"])}</h1>',
       '<div class="lead">'+''.join(f'<p>{html.escape(p)}</p>' for p in T['lead'])+'</div>',
       f'<div class="tldr"><b>{L[0]}</b><ol>'+''.join(f'<li>{html.escape(x)}</li>' for x in T['tldr'])+'</ol></div>',
       f'<div class="xnote" style="border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:0 0 20px;font-size:13.5px">{L[1]}<a href="https://x.com/{xh}">@{xh}</a></div>',
       f'<figure class="hero"><img width="1600" height="900" src="{up}images/articles/{slug}/photo.jpg" alt="" fetchpriority="high"><figcaption>{ {"ja":"写真：","en":"Photo: ","zh":"图片："}[lang]}<a href="https://unsplash.com/photos/{J["photo"]["id"]}?utm_source=yuki_capital&amp;utm_medium=referral" rel="noopener">@{J["photo"]["user"]}</a>{ {"ja":"／Unsplash","en":" / Unsplash","zh":"／Unsplash"}[lang]}</figcaption></figure>','<div class="card">']
    for h,ps in T['secs']:
        b.append(f'<h2>{html.escape(h)}</h2>')
        for p in ps:
            if p in T['tables']: b.append(table(*T['tables'][p]))
            elif p in T['figcap']: b.append(f'<figure><img width="1500" height="840" src="{up}images/articles/{slug}/chart{"" if p=="FIG1" else p[3:]}-{lang}.png" alt="chart"><figcaption>{html.escape(T["figcap"][p])}</figcaption></figure>')
            else: b.append(f'<p>{html.escape(p)}</p>')
    b.append(f'<h2>{L[2]}</h2><ol class="src">'+''.join(f'<li>{html.escape(t)} <a href="{u}" rel="noopener">{u}</a></li>' for t,u in J['sources'])+'</ol>')
    b.append(f'<p class="muted" style="font-size:12px">{html.escape(T["credit"])}</p>')
    b.append(f'<p>{L[3]}</p><div class="cta"><a class="btn-dark" href="https://x.com/{xh}">{L[4]}</a><a class="btn-light" href="https://note.com/capitallogs" style="border:1px solid var(--line)">note</a></div></div>')
    b.append('</article>')
    out=head+'\n'.join(b)+'\n'+tail
    _f=re.search(r'<figure class="hero">.*?</figure>',out,re.S)
    if _f: out=re.sub(r'</h1>',lambda x:'</h1>\n'+_f.group(0),out.replace(_f.group(0),'',1),count=1)  # 写真はタイトルの直後（2026-12-11）
    d=f'{SITE}/{pre}articles/{slug}'; os.makedirs(d,exist_ok=True)
    open(f'{d}/index.html','w',encoding='utf-8').write(out)
    return len(re.sub(r'\s','',re.sub(r'<[^>]+>','',out[out.index('<h1>'):out.index(L[2]) ])))
for n in ('b1','b2'):
    J=load(f'{n}_ja.py'); 
    for lang in ('ja','en','zh'):
        T=load(f'{n}_{lang}.py'); 
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        os.makedirs(f'{SITE}/images/articles/{J["slug"]}',exist_ok=True)
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
