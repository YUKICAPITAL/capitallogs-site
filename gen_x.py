import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2027年1月1日','en':'January 1, 2027','zh':'2027年1月1日'}[lang]")
exec(src)
HERO={'x1':('photo-1565876464729-e5184585870a','r1sVib5QYU4','unleashedagency'),'x2':('photo-1741156386380-0236c72eb6f9','bqUZEAeWuok','jakubzerdzicki')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
def bars(path,labels,vals,cols,yl,fmt,pad=0.02,ymax=None):
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); m=max(map(abs,vals)); b=ax.bar(range(len(vals)),vals,0.6,color=cols)
    for r,z in zip(b,vals): ax.text(r.get_x()+r.get_width()/2,z+(pad*m if z>=0 else -0.07*m),fmt.format(z),ha='center',fontsize=14)
    ax.axhline(0,color='#333',lw=1); ax.set_xticks(range(len(vals))); ax.set_xticklabels(labels,fontsize=12); ax.set_ylabel(yl,fontsize=12)
    ax.spines[['top','right']].set_visible(False)
    if min(vals)<0: ax.set_ylim(min(vals)*1.18,max(vals)*1.35)
    else: ax.set_ylim(0,max(vals)*1.14)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)
for n in ('x1','x2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    if not os.path.exists(P+'/photo.jpg'): hero(P+'/hero.jpg',HERO[n][0])
    J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T; k=0.1 if lang=='en' else 1
        if n=='x1':
            bars(f'{P}/chart-{lang}.png',t(lang,['前期（実績）','当初の計画','修正後の見通し'],['Previous year','Original plan','Revised forecast'],['上一年度（实绩）','最初的计划','修正后的预期']),[4723*k,6420*k,7180*k],[G_,G_,P_],t(lang,'億円','billion yen','亿日元'),'{:,.1f}' if lang=='en' else '{:,.0f}')
            bars(f'{P}/chart2-{lang}.png',t(lang,['燃油10ドル高','燃油20ドル高\n5円の円安','燃油30ドル高\n10円の円安','燃油10ドル安\n5円の円高'],['Fuel +$10','Fuel +$20\nyen weaker by 5','Fuel +$30\nyen weaker by 10','Fuel -$10\nyen stronger by 5'],['燃油涨10美元','燃油涨20美元\n日元贬5日元','燃油涨30美元\n日元贬10日元','燃油跌10美元\n日元升5日元']),[-10*k,-40*k,-70*k,30*k],[N_,N_,N_,P_],t(lang,'億円','billion yen','亿日元'),'{:+,.0f}')
        else:
            import numpy as np
            fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(3); w=0.36
            for off,v,c,l in ((-w/2,[0.98,0.30,0.68],G_,t(lang,'2024年3月','March 2024','2024年3月')),(w/2,[3.43,1.35,2.08],P_,t(lang,'2027年1月','January 2027','2027年1月'))):
                r=ax.bar(x+off,v,w,color=c,label=l)
                for q,z in zip(r,v): ax.text(q.get_x()+w/2,z+0.06,f'{z:.2f}',ha='center',fontsize=14)
            ax.set_xticks(x); ax.set_xticklabels(t(lang,['住宅ローン 10年固定','定期預金 10年','差'],['Mortgage\n10-year fixed','Time deposit\n10 years','Gap'],['房贷 10年固定','定期存款 10年','差距']),fontsize=13); ax.set_ylabel('%',fontsize=12); ax.set_ylim(0,4)
            ax.spines[['top','right']].set_visible(False); ax.legend(frameon=False,fontsize=13,loc='upper right'); fig.tight_layout(); fig.savefig(f'{P}/chart-{lang}.png'); plt.close(fig)
            m=10 if lang=='en' else 1
            bars(f'{P}/chart2-{lang}.png',['0.98%','1.445%','2.97%','3.43%','4.43%'],[v*m for v in (14.1,15.2,19.2,20.5,23.4)],[G_,G_,G_,P_,N_],t(lang,'万円／月','thousand yen per month','万日元／月'),'{:.0f}' if lang=='en' else '{:.1f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
if LANGS==['ja','en','zh']:
    d=json.load(open('data/site.json')); sl=[load(f'{n}_ja.py')['slug'] for n in ('x1','x2')]; keep=[a for a in d['articles'] if a['slug'] not in sl]; new=[]
    for n in ('x1','x2'):
        J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]; sp=' '
        new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
    print('keys diff',set(keep[0])^set(new[0])); d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
