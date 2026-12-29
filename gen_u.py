import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月29日','en':'December 29, 2026','zh':'2026年12月29日'}[lang]")
src=src.replace('-0.06*max','-0.085*max')
exec(src)
plt.rcParams['axes.ymargin']=0.12
HERO={'u1':('photo-1639322537228-f710d846310a','T9rKvI3N0NM','theshubhamdhage'),'u2':('photo-1568347877321-f8935c7dc5a3','sfjS-FglvU4','chris_pagan')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('u1','u2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    if not os.path.exists(P+'/photo.jpg'): hero(P+'/hero.jpg',HERO[n][0])
    J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T
        if n=='u1':
            import numpy as np
            lb=['Coincheck','DMM Bitcoin'] if lang!='ja' else ['コインチェック','DMM Bitcoin']
            B=[580,482]; D=[466,482]; f='{:,.0f}'
            if lang=='en': B=[58.0,48.2]; D=[46.6,48.2]; f='{:.1f}'
            fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(2); wd=0.36
            for off,v,c,l2 in ((-wd/2,B,G_,t(lang,'流出時の価値','Value when lost','流出时的价值')),(wd/2,D,P_,t(lang,'返した額','Repaid','归还的金额'))):
                r=ax.bar(x+off,v,wd,color=c,label=l2)
                for q,z in zip(r,v): ax.text(q.get_x()+wd/2,z+max(B)*0.015,f.format(z),ha='center',fontsize=13)
            ax.set_xticks(x); ax.set_xticklabels(lb,fontsize=13); ax.set_ylabel(t(lang,'億円','Billion yen','亿日元'),fontsize=12); ax.set_ylim(0,max(B)*1.25)
            ax.spines[['top','right']].set_visible(False); ax.legend(frameon=False,fontsize=12,loc='upper right'); fig.tight_layout(); fig.savefig(f'{P}/chart-{lang}.png'); plt.close(fig)
            v=[41,0,-121,-323]; f='{:+,.0f}'
            if lang=='en': v=[4.1,0,-12.1,-32.3]; f='{:+.1f}'
            chart(f'{P}/chart2-{lang}.png',['10%','20%','50%','100%'],v,t(lang,'自己資本との差（億円）','Against own capital (billion yen)','与自有资本的差（亿日元）'),[P_,P_,N_,N_],fmt=f)
        else:
            lb=t(lang,['タンカーの運賃','日本郵船の\n利益の予想','商船三井の\n利益の予想','商船三井の\n株価'],['Tanker freight','NYK profit\nforecast','Mitsui O.S.K.\nprofit forecast','Mitsui O.S.K.\nshare price'],['油轮运费','日本邮船\n利润预期','商船三井\n利润预期','商船三井\n股价'])
            v=[17,1.7,1.8,1.2]
            fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); r=ax.bar(range(4),v,0.55,color=[N_,P_,P_,G_]); ax.set_yscale('log'); ax.set_ylim(0.9,100); ax.set_yticks([1,10,100]); ax.set_yticklabels(['1','10','100'])
            for q,z in zip(r,v): ax.text(q.get_x()+q.get_width()/2,z*1.07,f'{z:g}',ha='center',fontsize=14)
            ax.set_xticks(range(4)); ax.set_xticklabels(lb,fontsize=12); ax.set_ylabel(t(lang,'倍（始まり＝1）','Times (start = 1)','倍（开始＝1）'),fontsize=12)
            ax.spines[['top','right']].set_visible(False); fig.tight_layout(); fig.savefig(f'{P}/chart-{lang}.png'); plt.close(fig)
            chart(f'{P}/chart2-{lang}.png',t(lang,['船の値段の5%','船の値段の7%','船の値段の10%'],['5% of ship value','7% of ship value','10% of ship value'],['船价的5%','船价的7%','船价的10%']),[4.3,6.0,8.6],t(lang,'運賃の日数（日）','Days of freight','运费的天数（天）'),[G_,P_,N_],fmt='{:.1f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
if set(LANGS)>={'ja','en','zh'}:
    d=json.load(open('data/site.json')); sl=[load(f'{n}_ja.py')['slug'] for n in ('u1','u2')]; keep=[a for a in d['articles'] if a['slug'] not in sl]; new=[]
    for n in ('u1','u2'):
        J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]; sp=' '
        new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
    print('keys diff',set(keep[0])^set(new[0])); d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
