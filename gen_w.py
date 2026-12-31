import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月31日','en':'December 31, 2026','zh':'2026年12月31日'}[lang]")
src=src.replace('-0.06*max','-0.085*max')
exec(src)
plt.rcParams['axes.ymargin']=0.12
HERO={'w1':('photo-1558494949-ef010cbdcc31','M5tzZtFCOfs','tvick'),'w2':('photo-1780396140802-52309c205050','bbqAh039s6U','jmespiga')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
def pair(path,labels,a,b,la,lb,yl):
    import numpy as np
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(len(labels)); wd=0.36; m=max(map(abs,a+b))
    for off,v,c,l2 in ((-wd/2,a,G_,la),(wd/2,b,P_,lb)):
        r=ax.bar(x+off,v,wd,color=c,label=l2)
        for q,z in zip(r,v): ax.text(q.get_x()+wd/2,z+(0.02*m if z>=0 else -0.075*m),f'{z:.1f}',ha='center',fontsize=12)
    ax.axhline(0,color='#333',lw=1); ax.set_xticks(x); ax.set_xticklabels(labels,fontsize=12); ax.set_ylabel(yl,fontsize=12)
    ax.spines[['top','right']].set_visible(False); ax.legend(frameon=False,fontsize=12,loc='upper right' if max(a+b)<=0 else 'upper left',bbox_to_anchor=(1,1.14) if max(a+b)<=0 else (0,1.05),ncol=2)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)
for n in ('w1','w2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    if not os.path.exists(P+'/photo.jpg'): hero(P+'/hero.jpg',HERO[n][0])
    J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T
        if n=='w1':
            q=t(lang,['25年\n1〜3月','4〜6月','7〜9月','10〜12月','26年\n1〜3月','4〜6月','7〜9月'],['Jan-Mar\n2025','Apr-Jun\n2025','Jul-Sep\n2025','Oct-Dec\n2025','Jan-Mar\n2026','Apr-Jun\n2026','Jul-Sep\n2026'],['25年\n1到3月','4到6月','7到9月','10到12月','26年\n1到3月','4到6月','7到9月'])
            v=[251.1,176.6,148.1,144.4,71.6,48.1,58.2]
            fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); b=ax.bar(range(7),v,color=[N_ if z>100 else P_ for z in v])
            for r,z in zip(b,v): ax.text(r.get_x()+r.get_width()/2,z+4,f'{z:.1f}',ha='center',fontsize=13)
            ax.axhline(100,color='#333',lw=1,ls='--'); ax.set_xticks(range(7)); ax.set_xticklabels(q,fontsize=11); ax.set_ylim(0,285)
            ax.set_ylabel(t(lang,'計算の費用÷売上（%）','Computing costs / revenue (%)','算力费用÷销售额（%）'),fontsize=12); ax.spines[['top','right']].set_visible(False); fig.tight_layout(); fig.savefig(f'{P}/chart-{lang}.png'); plt.close(fig)
            pair(f'{P}/chart2-{lang}.png',['Anthropic','Meta',t(lang,'Microsoft','Microsoft','微软'),'Alphabet'],[148.1,37.8,25.0,23.4],[58.2,54.0,42.7,40.3],t(lang,'1年前','A year earlier','1年前'),t(lang,'2026年7〜9月','Jul to Sep 2026','2026年7到9月'),t(lang,'売上に対する割合（%）','Share of revenue (%)','占销售额的比例（%）'))
        else:
            Y=t(lang,['2009年3月期','2011年3月期','2026年3月期','2027年3月期\n（見通し）'],['Mar 2009','Mar 2011','Mar 2026','Mar 2027\n(forecast)'],['2009年3月期','2011年3月期','2026年3月期','2027年3月期\n（预测）'])
            chart(f'{P}/chart-{lang}.png',Y,[-7873,2388,8023,9200],t(lang,'最終損益（億円）','Net profit or loss (100 million yen)','最终损益（亿日元）'),[N_,P_,P_,G_],fmt='{:+,.0f}')
            pair(f'{P}/chart2-{lang}.png',Y[:3],[1.3,4.8,12.4],[11.2,15.7,43.7],t(lang,'利益率','Margin','利润率'),t(lang,'株主の持分の比率','Equity ratio','股东权益比率'),t(lang,'%','%','%'))
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
if set(LANGS)>={'ja','en','zh'}:
    d=json.load(open('data/site.json')); sl=[load(f'{n}_ja.py')['slug'] for n in ('w1','w2')]; keep=[a for a in d['articles'] if a['slug'] not in sl]; new=[]
    for n in ('w1','w2'):
        J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]; sp=' '
        new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
    print('keys diff',set(keep[0])^set(new[0])); d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
