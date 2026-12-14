import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月14日','en':'December 14, 2026','zh':'2026年12月14日'}[lang]")
exec(src)
import shutil
HERO={'h1':('china-merger-review','7tFFO6Mq5L4','zhou_xian'),'h2':('boj-december-hike-2006-compare','sH5flaPFkh0','dmitrijstokyo')}
P_,N_='#3b6ea5','#c0504d'
for n in ('h1','h2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='h1':
            L={'ja':['5月の会談\n（5月15日）','9月の会談\n（9月25日）','11月の会談\n（11月20日）'],'en':['May summit\n(May 15)','Sep summit\n(Sep 25)','Nov summit\n(Nov 20)'],'zh':['5月会谈\n（5月15日）','9月会谈\n（9月25日）','11月会谈\n（11月20日）']}[lang]
            v=[-1.99,1.30,-5.06]
            chart(f'{P}/chart-{lang}.png',L,v,{'ja':'日経平均の騰落率（%）','en':'Nikkei daily change (%)','zh':'日经平均涨跌幅（%）'}[lang],[P_ if x>=0 else N_ for x in v],fmt='{:+.2f}')
            L2={'ja':['5月\n14日→19日','9月\n24日→29日','11月\n19日→26日'],'en':['May\n14→19','Sep\n24→29','Nov\n19→26'],'zh':['5月\n14日→19日','9月\n24日→29日','11月\n19日→26日']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[0.04,0.12,0.05],{'ja':'人民元中間価の元高幅（%）','en':'Yuan parity strengthening (%)','zh':'人民币中间价升值幅度（%）'}[lang],['#a9c1dc','#3b6ea5','#a9c1dc'],fmt='{:.2f}')
        else:
            L={'ja':['2024年\n3月','2024年\n7月','2025年\n1月','2025年\n12月','2026年\n6月','2026年\n9月'],'en':['Mar\n2024','Jul\n2024','Jan\n2025','Dec\n2025','Jun\n2026','Sep\n2026'],'zh':['2024年\n3月','2024年\n7月','2025年\n1月','2025年\n12月','2026年\n6月','2026年\n9月']}[lang]
            v=[0.66,1.49,-0.07,1.03,0.13,1.38]
            chart(f'{P}/chart-{lang}.png',L,v,{'ja':'利上げの日の騰落率（%）','en':'Change on hike day (%)','zh':'加息当天涨跌幅（%）'}[lang],[P_ if x>=0 else N_ for x in v],fmt='{:+.2f}')
            L2={'ja':['7月31日\n利上げ','8月5日','8月6日','8月30日'],'en':['Jul 31\nhike','Aug 5','Aug 6','Aug 30'],'zh':['7月31日\n加息','8月5日','8月6日','8月30日']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[39101.82,31458.42,34675.46,38647.75],{'ja':'日経平均の終値（円）','en':'Nikkei close (points)','zh':'日经平均收盘（点）'}[lang],['#3b6ea5',N_,'#a9c1dc','#a9c1dc'],fmt='{:,.0f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
