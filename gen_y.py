import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2027年1月2日','en':'January 2, 2027','zh':'2027年1月2日'}[lang]")
exec(src)
HERO={'y1':('photo-','q6n8nIrDQHE','fresonneveld'),'y2':('photo-','ai_BjZxR_fE','oceanicvillage')}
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
import numpy as np
def grouped(path,xl,a,b,la,lb,yl,fmt,ymin=None,ymax=None):
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(len(xl)); w=0.38
    for off,v,c,l in ((-w/2,a,P_,la),(w/2,b,G_,lb)):
        r=ax.bar(x+off,v,w,color=c,label=l)
        for q,z in zip(r,v): ax.text(q.get_x()+w/2,z+(0.8 if z>=0 else -0.8),fmt.format(z),ha='center',va='bottom' if z>=0 else 'top',fontsize=11)
    ax.axhline(0,color='#333',lw=1); ax.set_xticks(x); ax.set_xticklabels(xl,fontsize=12); ax.set_ylabel(yl,fontsize=12); ax.set_ylim(ymin,ymax)
    ax.spines[['top','right']].set_visible(False); ax.legend(frameon=False,fontsize=12,loc='upper left'); fig.tight_layout(); fig.savefig(path); plt.close(fig)
for n in ('y1','y2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; assert os.path.exists(P+'/photo.jpg')
    J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T
        if n=='y1':
            m=[('2023',2),('2023',6),('2023',9),('2023',12),('2024',2),('2024',5),('2024',9),('2024',11)]; E='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
            grouped(f'{P}/chart-{lang}.png',[t(lang,f'{y}年\n{q}月',f'{E[q-1]}\n{y}',f'{y}年\n{q}月') for y,q in m],[-5.5,-12.4,-24.6,-20.5,-2.5,14.7,15.2,9.9],[16.6,8.6,-4.6,-11.0,9.1,27.4,30.3,18.5],t(lang,'公表した値','Published','公布值'),t(lang,'対策が無い場合の試算','Estimate without the measures','没有对策时的试算'),'%','{:+.1f}',-32,44)
            bars(f'{P}/chart2-{lang}.png',t(lang,['1.0円','1.5円','2.5円','3.5円','4.5円','7円'],['1.0 yen','1.5 yen','2.5 yen','3.5 yen','4.5 yen','7 yen'],['1.0日元','1.5日元','2.5日元','3.5日元','4.5日元','7日元']),[0.14,0.21,0.36,0.50,0.64,1.0],[G_,G_,G_,G_,P_,G_],t(lang,'押し下げ（ポイント）','Push on overall prices (points)','压低幅度（百分点）'),'{:.2f}')
        else:
            u='' if lang=='en' else '年'
            grouped(f'{P}/chart-{lang}.png',[f'{y}{u}' for y in range(2019,2027)],[64.36,42,71,100.94,82.41,80.56,69,96.44],[61,64.83,53,75,83.10,82.49,74.31,56],t(lang,'実際の平均','Actual average','实际的平均'),t(lang,'1月の予想','January forecast','1月的预测'),t(lang,'ドル／バレル','dollars per barrel','美元／桶'),'{:.0f}',0,122)
            fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); R=[(76.5,93.5),(64.6,105.4),(55.25,146.2)]
            for i_,(a_,b_) in enumerate(R):
                ax.barh(2-i_,b_-a_,0.5,left=a_,color=[G_,P_,G_][i_]); ax.text(a_-1.5,2-i_,['76.5','65','55'][i_],ha='right',va='center',fontsize=14); ax.text(b_+1.5,2-i_,['93.5','105','146'][i_],ha='left',va='center',fontsize=14)
            ax.axvline(85,color='#333',lw=1.5,ls='--'); ax.text(87,2.45,t(lang,'予想 85ドル','Forecast $85','预测85美元'),ha='left',fontsize=13)
            ax.set_yticks([2,1,0]); ax.set_yticklabels(t(lang,['静かな年\n（10%）','8年の平均\n（24%）','過去の最大\n（−35%・+72%）'],['Quiet year\n(10%)','8-year average\n(24%)','Past extremes\n(−35%, +72%)'],['平静的年份\n（10%）','8年平均\n（24%）','过去的最大\n（−35%、+72%）']),fontsize=13)
            ax.set_xlim(35,160); ax.set_ylim(-0.5,2.8); ax.set_xlabel(t(lang,'ドル／バレル','dollars per barrel','美元／桶'),fontsize=12); ax.spines[['top','right']].set_visible(False); fig.tight_layout(); fig.savefig(f'{P}/chart2-{lang}.png'); plt.close(fig)
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
if LANGS==['ja','en','zh']:
    d=json.load(open('data/site.json')); sl=[load(f'{n}_ja.py')['slug'] for n in ('y1','y2')]; keep=[a for a in d['articles'] if a['slug'] not in sl]; new=[]
    for n in ('y1','y2'):
        J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]; sp=' '
        new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
    print('keys diff',set(keep[0])^set(new[0])); d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
