import sys,os
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月11日','en':'December 11, 2026','zh':'2026年12月11日'}[lang]")
exec(src)
HERO={'e1':'VTuber 1人あたりの売上','e2':'すきま時間の働き手の市場'}
for n in ('e1','e2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    hero(P+'/hero.jpg',HERO[n])
    for lang in ('ja','en','zh'):
        T=load(f'{n}_{lang}.py')
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='e1':
            L={'ja':['ANYCOLOR\n26年4月期','ANYCOLOR\n今期上期','ANYCOLOR\n今期予想','カバー\n26年3月期'],'en':['ANYCOLOR\nFY Apr 2026','ANYCOLOR\n1H FY Apr 2027','ANYCOLOR\nFY Apr 2027 est.','Cover\nFY Mar 2026'],'zh':['ANYCOLOR\n2026年4月财年','ANYCOLOR\n本财年上半年','ANYCOLOR\n本财年预期','Cover\n2026年3月财年']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[36.2,38.8,36.8,14.3],{'ja':'営業利益率（%）','en':'Operating margin (%)','zh':'营业利润率（%）'}[lang],['#a9c1dc','#3b6ea5','#a9c1dc','#9aa5b1'],fmt='{:.1f}')
            L2={'ja':['ANYCOLOR\n26年4月期','ANYCOLOR\n今期予想','カバー\n26年3月期','カバー\n27年3月期予想'],'en':['ANYCOLOR\nFY Apr 2026','ANYCOLOR\nFY Apr 2027 est.','Cover\nFY Mar 2026','Cover\nFY Mar 2027 est.'],'zh':['ANYCOLOR\n2026年4月财年','ANYCOLOR\n本财年预期','Cover\n2026年3月财年','Cover\n2027年3月财年预期']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[556.8,625.0,493.3,513.5],{'ja':'売上高（億円）','en':'Sales (¥100 million)','zh':'营收（亿日元）'}[lang],['#a9c1dc','#3b6ea5','#9aa5b1','#c9d1d9'],fmt='{:.0f}')
        else:
            Y=['2022','2023','2024','2025']
            chart(f'{P}/chart-{lang}.png',Y,[373,730,1186,1503],{'ja':'総賃金（億円）','en':'Total wages (¥100 million)','zh':'总工资（亿日元）'}[lang],['#a9c1dc']*3+['#3b6ea5'],fmt='{:,.0f}')
            chart(f'{P}/chart2-{lang}.png',Y,[1108,1101,1122,1160],{'ja':'1時間あたりの賃金（円）','en':'Wage per hour (¥)','zh':'每小时工资（日元）'}[lang],['#a9c1dc']*3+['#3b6ea5'],fmt='{:,.0f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
