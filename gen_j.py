import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月17日','en':'December 17, 2026','zh':'2026年12月17日'}[lang]")
exec(src)
HERO={'j1':('photo-1518546305927-5a555bb7020d','iGYiBhdNTpE','silverhousehd'),'j2':('photo-1677442135703-1787eea5ce01','_0iV9LmPDn0','steve_j')}
P_,N_='#3b6ea5','#c0504d'
for n in ('j1','j2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    if not os.path.exists(P+'/photo.jpg'): hero(P+'/photo.jpg',HERO[n][0])
    J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='j1':
            L={'ja':['2013〜2017年\n（84.7%安）','2017〜2020年\n（83.6%安）','2021〜2024年\n（76.6%安）','今回\n（12/17まで）'],'en':['2013-2017\n(-84.7%)','2017-2020\n(-83.6%)','2021-2024\n(-76.6%)','Now\n(to Dec 17)'],'zh':['2013至2017年\n（跌84.7%）','2017至2020年\n（跌83.6%）','2021至2024年\n（跌76.6%）','这次\n（至12/17）']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[1131,1097,847,437],{'ja':'最高値から最高値に戻るまでの日数','en':'Days from high back to high','zh':'从最高价回到最高价的天数'}[lang],['#a9c1dc','#a9c1dc','#a9c1dc',N_],fmt='{:,.0f}')
            L2={'ja':['底から469日\n（2028/3/18）','底から600日\n（2028/7/27）','底から732日\n（2028/12/6）'],'en':['469 days from low\n(Mar 18, 2028)','600 days from low\n(Jul 27, 2028)','732 days from low\n(Dec 6, 2028)'],'zh':['距底部469天\n（2028/3/18）','距底部600天\n（2028/7/27）','距底部732天\n（2028/12/6）']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[1259,1390,1522],{'ja':'最高値からの合計日数','en':'Total days from the high','zh':'距最高价的合计天数'}[lang],[P_,P_,N_],fmt='{:,.0f}')
        else:
            L={'ja':['2026年8月\n発足時','2026年12月14日'],'en':['Aug 2026\nlaunch','Dec 14, 2026'],'zh':['2026年8月\n成立时','2026年12月14日']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[17,237],{'ja':'AI社員の数（体）','en':'AI employees','zh':'AI员工数量（个）'}[lang],['#a9c1dc',P_],fmt='{:,.0f}')
            L2={'ja':['上期実績×2','1兆円・20%','1.15兆円・22.5%','1.3兆円・25%'],'en':['H1 x2','¥1.0tn, 20%','¥1.15tn, 22.5%','¥1.3tn, 25%'],'zh':['上半年×2','1万亿·20%','1.15万亿·22.5%','1.3万亿·25%']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[1090,2000,2588,3250],{'ja':'BluStellarの営業利益（億円）','en':'BluStellar operating profit (¥100 million)','zh':'BluStellar营业利润（亿日元）'}[lang],['#a9c1dc',P_,P_,N_],fmt='{:,.0f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
