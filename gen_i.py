import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月15日','en':'December 15, 2026','zh':'2026年12月15日'}[lang]")
exec(src)
import shutil
HERO={'i1':('tesla-spacex-exchange-ratio','VdXnpwrp1qc','winstonchen'),'i2':('major-sq-nikkei-deviation','3r8rcSy0Ffg','toti1996')}
P_,N_='#3b6ea5','#c0504d'
for n in ('i1','i2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='i1':
            L={'ja':['10月\n協議の開示','12月4日','12月14日\n（単純計算）'],'en':['Oct\ntalks disclosed','Dec 4','Dec 14\n(simple calc.)'],'zh':['10月\n谈判披露','12月4日','12月14日\n（简单计算）']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[1.5,1.62,1.35],{'ja':'テスラの時価総額（兆ドル）','en':'Tesla market value ($ trillion)','zh':'特斯拉市值（万亿美元）'}[lang],['#a9c1dc',P_,N_],fmt='{:.2f}')
            L2={'ja':['テスラ\n12/7 寄り付き','テスラ\n打ち切り後の合計','クアルコム\n阻止の翌日','クアルコム\n2018年3月'],'en':['Tesla\nDec 7 open','Tesla\ntotal since','Qualcomm\nnext day','Qualcomm\nMarch 2018'],'zh':['特斯拉\n12/7开盘','特斯拉\n终止后累计','高通\n阻止次日','高通\n2018年3月']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[-12,-15,-5,-14.8],{'ja':'株価の騰落率（%）','en':'Share price change (%)','zh':'股价涨跌幅（%）'}[lang],[N_]*4,fmt='{:+.1f}')
        else:
            L={'ja':['2024年\n野村','2024年\nSMBC日興','2024年\n大和','2025年\n野村','2026年\n野村・窪田氏','2026年\n広木氏'],'en':['2024\nNomura','2024\nSMBC Nikko','2024\nDaiwa','2025\nNomura','2026\nNomura/Kubota','2026\nHiroki'],'zh':['2024年\n野村','2024年\nSMBC日兴','2024年\n大和','2025年\n野村','2026年\n野村·洼田','2026年\n广木']}[lang]
            v=[-4.75,-3.50,-2.24,-16.57,-6.28,2.24]
            chart(f'{P}/chart-{lang}.png',L,v,{'ja':'予想と実際のずれ（%）','en':'Forecast vs actual (%)','zh':'预测与实际的偏差（%）'}[lang],[P_ if x>=0 else N_ for x in v],fmt='{:+.2f}')
            L2={'ja':['2024年末','2025年末','2026年\n12月14日'],'en':['End-2024','End-2025','2026\nDec 14'],'zh':['2024年末','2025年末','2026年\n12月14日']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[39894.54,50339.48,58683.56],{'ja':'日経平均（円）','en':'Nikkei (points)','zh':'日经平均（点）'}[lang],['#a9c1dc','#a9c1dc',P_],fmt='{:,.0f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
