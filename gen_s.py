import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月27日','en':'December 27, 2026','zh':'2026年12月27日'}[lang]")
src=src.replace('-0.06*max','-0.085*max')
exec(src)
plt.rcParams['axes.ymargin']=0.12
HERO={'s1':('photo-1652877940350-c354da013273','aX0GEJZG4GI','ayumikubo'),'s2':('photo-1594915440248-1e419eba6611','eVWWr6nmDf8','kirill2020')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('s1','s2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    if not os.path.exists(P+'/photo.jpg'): hero(P+'/hero.jpg',HERO[n][0])
    J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T
        if n=='s1':
            import numpy as np
            yr=[str(y) for y in range(2019,2026)]; B=[1.77,-9.02,-5.16,8.92,1.37,2.11,8.57]; D=[-5.0,-13.7,8.8,4.0,5.4,2.8,-1.1]
            fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(7); wd=0.38
            for off,v,c,lb in ((-wd/2,B,G_,t(lang,'冬のボーナス','Winter bonus','冬季奖金')),(wd/2,D,P_,t(lang,'百貨店の12月','Department stores, December','百货店12月'))):
                r=ax.bar(x+off,v,wd,color=c,label=lb)
                for q,z in zip(r,v): ax.text(q.get_x()+wd/2,z+(0.3 if z>=0 else -1.1),f'{z:+.1f}',ha='center',fontsize=10)
            ax.axhline(0,color='#333',lw=1); ax.set_xticks(x); ax.set_xticklabels(yr,fontsize=12); ax.set_ylabel(t(lang,'前年比（%）','Year-on-year change (%)','同比（%）'),fontsize=12)
            ax.set_ylim(-16.5,12); ax.spines[['top','right']].set_visible(False); ax.legend(frameon=False,fontsize=12,loc='lower right'); fig.tight_layout(); fig.savefig(f'{P}/chart-{lang}.png'); plt.close(fig)
            chart(f'{P}/chart2-{lang}.png',t(lang,['5%が回る','10%が回る','20%が回る'],['5% goes there','10% goes there','20% goes there'],['5%流向','10%流向','20%流向']),[0.33,0.65,1.31],t(lang,'12月の売上の押し上げ（%）','Lift to December sales (%)','对12月销售额的推动（%）'),[G_,P_,N_],fmt='{:+.2f}')
        else:
            lb=t(lang,['1 自治体\nクラウド','2 情報共有\nツール','3 コンビニ\n交付','4 交付の\n再停止','5 委員会の\n指導','6 全銀\nシステム'],['1 Local gov.\ncloud','2 Sharing\ntool','3 Certificates','4 Second\nhalt','5 Watchdog\nguidance','6 Interbank\nnetwork'],['1 地方政府\n云服务','2 信息共享\n工具','3 便利店\n证明书','4 再次\n停止','5 委员会\n指导','6 全银\n系统'])
            yl=t(lang,'日経平均との差（ポイント）','Gap to the Nikkei (points)','与日经指数的差（百分点）')
            a1=[-1.63,1.03,-0.04,1.34,0.96,-3.91]; a2=[-5.36,8.97,-4.77,-0.75,-1.76,-8.54]; col=lambda v:[P_ if z>=0 else N_ for z in v]
            chart(f'{P}/chart-{lang}.png',lb,a1,yl,col(a1),fmt='{:+.2f}')
            chart(f'{P}/chart2-{lang}.png',lb,a2,yl,col(a2),fmt='{:+.2f}')
            a3=[-2.0,-0.7,-4.2,-3.2]
            chart(f'{P}/chart3-{lang}.png',t(lang,['6つすべて','6番を外す','2番を外す','両方を外す'],['All six','Without No. 6','Without No. 2','Without both'],['6个全部','去掉6号','去掉2号','都去掉']),a3,yl,[P_,G_,N_,G_],fmt='{:+.1f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
if set(LANGS)>={'ja','en','zh'}:
    d=json.load(open('data/site.json')); sl=[load(f'{n}_ja.py')['slug'] for n in ('s1','s2')]; keep=[a for a in d['articles'] if a['slug'] not in sl]; new=[]
    for n in ('s1','s2'):
        J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]; sp=' '
        new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
    print('keys diff',set(keep[0])^set(new[0])); d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
