import sys,os
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
src=src.replace("dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]","dlabel={'ja':'2026年12月9日','en':'December 9, 2026','zh':'2026年12月9日'}[lang]")
exec(src)
CH={'c1':(['1995','2000','2006','2018','2023'],[35.7,-12.3,18.1,27.9,19.5],{'ja':'1年後の騰落率（%）','en':'1-year return (%)','zh':'一年后涨跌幅（%）'},'{:+.1f}'),
    'c2':({'ja':['25年度3Q','26年度2Q','26年度3Q','26年度4Q（見通し）'],'en':['FY25 Q3','FY26 Q2','FY26 Q3','FY26 Q4 (guide)'],'zh':['25财年Q3','26财年Q2','26财年Q3','26财年Q4（预期）']},[52,108,167,217],{'ja':'AI向け半導体の売上（億ドル）','en':'AI semiconductor revenue ($100M)','zh':'AI半导体营收（亿美元）'},'{:.0f}')}
HERO={'c1':'最後の利上げとS&P500','c2':'Broadcom AI 217億ドル'}
for n in ('c1','c2'):
    J=load(f'{n}_ja.py')
    os.makedirs(f'{SITE}/images/articles/{J["slug"]}',exist_ok=True)
    hero(f'{SITE}/images/articles/{J["slug"]}/hero.jpg',HERO[n])
    labs,vals,yl,fmt=CH[n]
    for lang in ('ja','en','zh'):
        T=load(f'{n}_{lang}.py')
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        L=labs[lang] if isinstance(labs,dict) else labs
        chart(f'{SITE}/images/articles/{J["slug"]}/chart-{lang}.png',L,vals,yl[lang],['#3b6ea5']*len(vals),fmt=fmt)
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
