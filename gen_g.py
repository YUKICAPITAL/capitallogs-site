import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月13日','en':'December 13, 2026','zh':'2026年12月13日'}[lang]")
exec(src)
import shutil
HERO={'g1':('boj-rate-hike-deposit-mortgage-lag','Sw2XNTgA-wc','pinamessina'),'g2':('overseas-data-center-tax','fImCPTZ026U','tonymarinescu')}
for n in ('g1','g2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='g1':
            L={'ja':['2025年\n12月','2026年\n3月','2026年\n6月','2026年\n9月','2026年12月\n予想'],'en':['Dec\n2025','Mar\n2026','Jun\n2026','Sep\n2026','Dec 2026\nforecast'],'zh':['2025年\n12月','2026年\n3月','2026年\n6月','2026年\n9月','2026年12月\n预期']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[19,19,15,11,9],{'ja':'DIの差（ポイント）','en':'DI gap (points)','zh':'DI差距（点）'}[lang],['#a9c1dc','#a9c1dc','#a9c1dc','#3b6ea5','#c9d1d9'],fmt='{:.0f}')
            L2={'ja':['製造業23','製造業25','製造業27'],'en':['Mfg 23','Mfg 25','Mfg 27'],'zh':['制造业23','制造业25','制造业27']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[11,9,7],{'ja':'12月の差（ポイント）','en':'December gap (points)','zh':'12月差距（点）'}[lang],['#a9c1dc','#3b6ea5','#a9c1dc'],fmt='{:.0f}')
        else:
            L={'ja':['5月\n300億ドル','12月\n250億ドル','12月\n200億ドル'],'en':['May\n$30B','Dec\n$25B','Dec\n$20B'],'zh':['5月\n300亿美元','12月\n250亿美元','12月\n200亿美元']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[2674,2228,1783],{'ja':'1MWあたり（万ドル）','en':'Per MW ($10,000)','zh':'每MW（万美元）'}[lang],['#a9c1dc','#3b6ea5','#3b6ea5'],fmt='{:,.0f}')
            L2={'ja':['12月\n200億ドル','12月\n225億ドル','12月\n250億ドル'],'en':['Dec\n$20B','Dec\n$22.5B','Dec\n$25B'],'zh':['12月\n200亿美元','12月\n225亿美元','12月\n250亿美元']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[33.3,25.0,16.7],{'ja':'5月からの下げ（%）','en':'Decline from May (%)','zh':'较5月降幅（%）'}[lang],['#3b6ea5','#a9c1dc','#a9c1dc'],fmt='{:.1f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
