import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月28日','en':'December 28, 2026','zh':'2026年12月28日'}[lang]")
src=src.replace('-0.06*max','-0.085*max')
exec(src)
plt.rcParams['axes.ymargin']=0.12
HERO={'t1':('photo-1598597285544-73cde918c78d','coEeAHagUEo','arnosenoner'),'t2':('photo-1700553559487-e75dc4de307a','0QEFBHMOcrA','mik_9339')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('t1','t2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    if not os.path.exists(P+'/photo.jpg'): hero(P+'/hero.jpg',HERO[n][0])
    J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T
        if n=='t1':
            import numpy as np
            lb=t(lang,['マルハニチロ\n海外の比率','マルハニチロ\nROE','ニッスイ\n海外の比率','ニッスイ\nROE'],['Maruha Nichiro\noverseas share','Maruha Nichiro\nROE','Nissui\noverseas share','Nissui\nROE'],['玛鲁哈日鲁\n海外比例','玛鲁哈日鲁\nROE','日水\n海外比例','日水\nROE'])
            B=[15.2,15.0,39.5,9.6]; D=[23.2,10.8,41.2,9.5]
            fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(4); wd=0.38
            for off,v,c,l2 in ((-wd/2,B,G_,t(lang,'始まり','Start','开始')),(wd/2,D,P_,t(lang,'終わり','End','结束'))):
                r=ax.bar(x+off,v,wd,color=c,label=l2)
                for q,z in zip(r,v): ax.text(q.get_x()+wd/2,z+0.6,f'{z:.1f}',ha='center',fontsize=12)
            ax.set_xticks(x); ax.set_xticklabels(lb,fontsize=12); ax.set_ylabel('%',fontsize=12); ax.set_ylim(0,47)
            ax.spines[['top','right']].set_visible(False); ax.legend(frameon=False,fontsize=12,loc='upper left'); fig.tight_layout(); fig.savefig(f'{P}/chart-{lang}.png'); plt.close(fig)
            chart(f'{P}/chart2-{lang}.png',t(lang,['利益が半分','いまのまま','減る前へ戻る'],['Profit halves','Stays as it is','Returns to earlier level'],['利润减半','保持现状','回到减少前']),[0.36,1.33,2.56],t(lang,'ROEの押し上げ（ポイント）','Lift to ROE (points)','ROE的推高（百分点）'),[N_,P_,G_],fmt='{:+.2f}')
        else:
            chart(f'{P}/chart-{lang}.png',[str(y) for y in range(2020,2027)],[0.080,0.120,0.208,0.475,0.500,0.525,2.000],t(lang,'利率（%）','Rate (%)','利率（%）'),[G_]*6+[P_],fmt='{:.3f}')
            v=[954,-190,-1439,-2802]; f='{:+,.0f}'
            if lang=='en': v=[9.54,-1.90,-14.39,-28.02]; f='{:+.2f}'
            chart(f'{P}/chart2-{lang}.png',t(lang,['年1%','年2%','年3%','年4%'],['1% a year','2% a year','3% a year','4% a year'],['每年1%','每年2%','每年3%','每年4%']),v,t(lang,'余る額・足りない額（万円）','Surplus / shortfall (million yen)','余额与缺口（万日元）'),[P_,N_,N_,N_],fmt=f)
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
if set(LANGS)>={'ja','en','zh'}:
    d=json.load(open('data/site.json')); sl=[load(f'{n}_ja.py')['slug'] for n in ('t1','t2')]; keep=[a for a in d['articles'] if a['slug'] not in sl]; new=[]
    for n in ('t1','t2'):
        J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]; sp=' '
        new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
    print('keys diff',set(keep[0])^set(new[0])); d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
