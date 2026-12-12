import sys,os
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月12日','en':'December 12, 2026','zh':'2026年12月12日'}[lang]")
exec(src)
import shutil
HERO={'f1':('us-tariff-14-economies-deficit','HRsoSaOLXqA','richardjw'),'f2':('tesla-spacex-exchange-ratio','VdXnpwrp1qc','winstonchen')}
for n in ('f1','f2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in ('ja','en','zh'):
        T=load(f'{n}_{lang}.py')
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='f1':
            L={'ja':['2024年度\n実績','2026年度\n予想','2030年\n目標'],'en':['FY2024\nactual','FY2026\nforecast','2030\ntarget'],'zh':['2024财年\n实绩','2026财年\n预期','2030年\n目标']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[347.7,365.0,500.0],{'ja':'売上高（億円）','en':'Sales (¥100 million)','zh':'营收（亿日元）'}[lang],['#a9c1dc','#3b6ea5','#c9d1d9'],fmt='{:,.0f}')
            L2={'ja':['年5%','年8.2%','年10%'],'en':['5% a year','8.2% a year','10% a year'],'zh':['年5%','年8.2%','年10%']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[443.7,500.0,534.4],{'ja':'2030年の売上（億円）','en':'2030 sales (¥100 million)','zh':'2030年营收（亿日元）'}[lang],['#a9c1dc','#3b6ea5','#a9c1dc'],fmt='{:,.0f}')
        else:
            L={'ja':['1980年\nスマーナ','2000年\nキャントン','2022年\nキャントンEV','2026年\n2州'],'en':['1980\nSmyrna','2000\nCanton','2022\nCanton EV','2026\nTwo states'],'zh':['1980年\n士麦那','2000年\n坎顿','2022年\n坎顿电动车','2026年\n两州']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[6.6,9.3,5.0,14.0],{'ja':'投資額（億ドル）','en':'Investment ($100 million)','zh':'投资额（亿美元）'}[lang],['#a9c1dc','#a9c1dc','#9aa5b1','#3b6ea5'],fmt='{:.1f}')
            L2={'ja':['いま','計画'],'en':['Now','Plan'],'zh':['现在','计划']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[45,65],{'ja':'米国でつくる比率（%）','en':'US-built share (%)','zh':'美国生产比例（%）'}[lang],['#a9c1dc','#3b6ea5'],fmt='{:.0f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
