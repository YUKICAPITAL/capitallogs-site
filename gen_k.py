import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月18日','en':'December 18, 2026','zh':'2026年12月18日'}[lang]")
exec(src)
import shutil
HERO={'k1':('kabuand-transfer-fee','QwAL909kTiY','tranmautritam'),'k2':('fed-boj-same-month-hikes','QBELhJJHcIw','snowjam')}
P_,N_='#3b6ea5','#c0504d'
for n in ('k1','k2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='k1':
            L={'ja':['直近4年\n（下限）','直近4年\n（上限）','2026年\n上半期','2026年\n下半期（計算）','2026年\n年間'],'en':['Past 4 yrs\n(low)','Past 4 yrs\n(high)','2026\nH1','2026 H2\n(calculated)','2026\nfull year'],'zh':['近4年\n（下限）','近4年\n（上限）','2026年\n上半年','2026年\n下半年（计算）','2026年\n全年']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[70,80,52.9,54.3,53.8],{'ja':'初値が公開価格を上回った割合（%）','en':'Share opening above offer price (%)','zh':'首日开盘价高于发行价的比例（%）'}[lang],['#a9c1dc','#a9c1dc',P_,P_,N_],fmt='{:.1f}')
            L2={'ja':['実際\n（2026年）','7割なら','8割なら'],'en':['Actual\n(2026)','At 70%','At 80%'],'zh':['实际\n（2026年）','七成时','八成时']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[28,37,42],{'ja':'52社のうち上回る社数（社）','en':'Of 52 listings, number above offer','zh':'52家中高于发行价的家数（家）'}[lang],[N_,'#a9c1dc','#a9c1dc'],fmt='{:,.0f}')
        else:
            L={'ja':['12月10日','12月16日','12月17日\n（報道）','12月17日\n（前日比の計算）'],'en':['Dec 10','Dec 16','Dec 17\n(reported)','Dec 17\n(calculated)'],'zh':['12月10日','12月16日','12月17日\n（报道）','12月17日\n（按前一天计算）']}[lang]
            chart(f'{P}/chart-{lang}.png',L,[-2.15,-1.67,2.3,1.29],{'ja':'金の先物の1日の値動き（%）','en':'Daily change in gold futures (%)','zh':'黄金期货单日涨跌（%）'}[lang],[N_,N_,P_,'#a9c1dc'],fmt='{:+.2f}')
            L2={'ja':['2010〜2021年\nの平均','2024年\n（修正後）','2025年'],'en':['2010-2021\naverage','2024\n(revised)','2025'],'zh':['2010至2021年\n平均','2024年\n（修正后）','2025年']}[lang]
            chart(f'{P}/chart2-{lang}.png',L2,[473,1086,863],{'ja':'中央銀行の金の買い（トン）','en':'Central bank gold buying (tonnes)','zh':'央行购金（吨）'}[lang],['#a9c1dc',P_,N_],fmt='{:,.0f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
