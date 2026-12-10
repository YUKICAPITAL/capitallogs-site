import sys,os
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月10日','en':'December 10, 2026','zh':'2026年12月10日'}[lang]")
exec(src)
import numpy as np
def bars2(path,L,v1,v2,n1,n2,yl):
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(len(L)); w=.36
    b1=ax.bar(x-w/2,v1,w,color='#3b6ea5',label=n1); b2=ax.bar(x+w/2,v2,w,color='#a9c1dc',label=n2)
    for b in list(b1)+list(b2): ax.text(b.get_x()+b.get_width()/2,b.get_height()+.03,f'{b.get_height():.2f}',ha='center',fontsize=13)
    ax.set_xticks(x); ax.set_xticklabels(L,fontsize=13); ax.set_ylabel(yl,fontsize=12); ax.set_ylim(0,2.8); ax.legend(fontsize=12,frameon=False,loc='upper left'); ax.spines[['top','right']].set_visible(False)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)
HERO={'d1':'SpaceX 解禁と指数の買い','d2':'百貨店の土地と株価'}
F=['13.8%','20%','25%','30%','32%','33.3%+']
for n in ('d1','d2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    hero(P+'/hero.jpg',HERO[n])
    for lang in ('ja','en','zh'):
        T=load(f'{n}_{lang}.py')
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='d1':
            chart(f'{P}/chart-{lang}.png',F,[2.51,3.60,4.45,5.30,5.63,5.86],{'ja':'指数の中の比率（%）','en':'Index weight (%)','zh':'指数中的占比（%）'}[lang],['#a9c1dc']*4+['#3b6ea5','#9aa5b1'],fmt='{:.1f}')
            k=10 if lang=='en' else 1
            chart(f'{P}/chart2-{lang}.png',F[1:],[v/k for v in (87,156,223,250,267)],{'ja':'連動するお金の買い（億ドル）','en':'Index-fund buying ($ billion)','zh':'跟踪资金的买入（亿美元）'}[lang],['#a9c1dc']*3+['#3b6ea5','#9aa5b1'],fmt='{:.1f}' if k==10 else '{:.0f}')
        else:
            L={'ja':['J.フロント','高島屋','三越伊勢丹'],'en':['J. Front','Takashimaya','Isetan Mitsukoshi'],'zh':['J. Front','高岛屋','三越伊势丹']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[16.0,23.7,8.6],{'ja':'含み益÷時価総額（%）','en':'Unrealized gain ÷ market value (%)','zh':'未实现收益÷市值（%）'}[lang],['#3b6ea5','#a9c1dc','#a9c1dc'],fmt='{:.1f}')
            a,b,y={'ja':('PBR','含み益を足した場合','倍'),'en':('Price-to-book','With gains added','Times'),'zh':('PBR','加上未实现收益','倍')}[lang]
            bars2(f'{P}/chart2-{lang}.png',L,[2.01,1.44,2.21],[1.52,1.07,1.86],a,b,y)
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
