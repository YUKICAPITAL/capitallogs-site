import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月30日','en':'December 30, 2026','zh':'2026年12月30日'}[lang]")
src=src.replace('-0.06*max','-0.085*max')
exec(src)
plt.rcParams['axes.ymargin']=0.12
HERO={'v1':('photo-1744868562210-fffb7fa882d9','yhJVLxcquEY','albertstoynov'),'v2':('photo-1793857253320-1e771ed11cbe','2Xndqkf2BMI','karolinabobek')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
def pair(path,labels,a,b,la,lb,yl):
    import numpy as np
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(len(labels)); wd=0.36; m=max(map(abs,a+b))
    for off,v,c,l2 in ((-wd/2,a,G_,la),(wd/2,b,P_,lb)):
        r=ax.bar(x+off,v,wd,color=c,label=l2)
        for q,z in zip(r,v): ax.text(q.get_x()+wd/2,z+(0.02*m if z>=0 else -0.075*m),f'{z:+.1f}',ha='center',fontsize=12)
    ax.axhline(0,color='#333',lw=1); ax.set_xticks(x); ax.set_xticklabels(labels,fontsize=12); ax.set_ylabel(yl,fontsize=12)
    ax.spines[['top','right']].set_visible(False); ax.legend(frameon=False,fontsize=12,loc='upper right' if max(a+b)<=0 else 'upper left',bbox_to_anchor=(1,1.14) if max(a+b)<=0 else (0,1.05),ncol=2)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)
for n in ('v1','v2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    if not os.path.exists(P+'/photo.jpg'): hero(P+'/hero.jpg',HERO[n][0])
    J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T
        if n=='v1':
            chart(f'{P}/chart-{lang}.png',t(lang,['2営業日後\n（中央値）','1か月後\n（中央値）','F5\n（2営業日）'],['2 trading days\n(median)','1 month\n(median)','F5\n(2 trading days)'],['2个交易日后\n（中位数）','1个月后\n（中位数）','F5\n（2个交易日）']),[-1.8,-5.4,-13.7],t(lang,'S&P500との差（%）','Gap with the S&P 500 (%)','与S&P500的差距（%）'),[G_,P_,N_])
            pair(f'{P}/chart2-{lang}.png',['Coinbase','Krispy Kreme'],[-7.2,-0.8],[-8.5,-8.4],t(lang,'当日','On the day','当天'),t(lang,'1か月後','1 month later','1个月后'),t(lang,'株価の動き（%）','Share price move (%)','股价涨跌（%）'))
        else:
            Y=t(lang,['2006年','2007年','2023年','2026年'],['2006','2007','2023','2026'],['2006年','2007年','2023年','2026年'])
            chart(f'{P}/chart-{lang}.png',Y,[-12.2,-10.7,14.4,-8.3],t(lang,'日経平均の変化（%）','Change in the Nikkei (%)','日经平均的变化（%）'),[N_,N_,P_,N_])
            pair(f'{P}/chart2-{lang}.png',Y,[-12.2,-10.7,14.4,-4.3],[-10.0,-4.6,15.7,-8.3],t(lang,'円で見た','In yen','用日元看'),t(lang,'ドルで見た','In dollars','用美元看'),t(lang,'変化（%）','Change (%)','变化（%）'))
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
if set(LANGS)>={'ja','en','zh'}:
    d=json.load(open('data/site.json')); sl=[load(f'{n}_ja.py')['slug'] for n in ('v1','v2')]; keep=[a for a in d['articles'] if a['slug'] not in sl]; new=[]
    for n in ('v1','v2'):
        J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]; sp=' '
        new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
    print('keys diff',set(keep[0])^set(new[0])); d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
