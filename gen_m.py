import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月21日','en':'December 21, 2026','zh':'2026年12月21日'}[lang]")
exec(src)
import shutil
HERO={'m1':('nsa-post-quantum-migration','2JJ3wBHu4_0','kevinache'),'m2':('spacex-float-nasdaq100-buying','-p-KCm6xB9I','spacex')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('m1','m2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='m1':
            ja=lang=='ja'
            chart(f'{P}/chart-{lang}.png',t(lang,['個人','法人'],['Individuals','Companies'],['个人','法人']),[124.8,2491.5] if ja else [7.7,154.1],t(lang,'1件あたりの金額（万円）','Loss per case (thousand US dollars)','每起金额（千美元）'),[G_,N_],fmt='{:,.0f}' if ja else '{:,.1f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['2022年度','2023年度','2024年度','2025年度'],['FY2022','FY2023','FY2024','FY2025'],['2022年度','2023年度','2024年度','2025年度']),[76.3,76.9,78.9,32.4],t(lang,'補償された割合（%）','Share compensated (%)','得到补偿的比例（%）'),[G_,G_,G_,N_],fmt='{:.1f}')
            chart(f'{P}/chart3-{lang}.png',t(lang,['2024年度\n（補償78.9%）','2025年度\n（補償32.4%）','2025年度の仮定\n（補償50%）'],['FY2024\n(78.9% compensated)','FY2025\n(32.4% compensated)','FY2025, assumed\n(50% compensated)'],['2024年度\n（补偿78.9%）','2025年度\n（补偿32.4%）','2025年度假设\n（补偿50%）']),[30.8,243.4,180] if ja else [1.9,15.1,11.1],t(lang,'戻らない分の目安（万円）','Estimated loss not recovered (thousand US dollars)','拿不回来的部分（千美元）'),[G_,N_,P_],fmt='{:,.0f}' if ja else '{:,.1f}')
        else:
            chart(f'{P}/chart-{lang}.png',t(lang,['シャトル','1970〜2000年\nの平均','サターンV','ファルコン9','ファルコン\nヘビー'],['Shuttle','1970-2000\naverage','Saturn V','Falcon 9','Falcon\nHeavy'],['航天飞机','1970至2000年\n平均','土星5号','猎鹰9号','猎鹰重型']),[79100,23900,6670,3140,1670],t(lang,'1kgあたりの費用（2025年ドル）','Cost per kg (2025 US dollars)','每公斤费用（2025年美元）'),[N_,G_,G_,P_,P_],fmt='{:,.0f}')
            chart(f'{P}/chart2-{lang}.png',['2013','2015','2024','2026'],[56.5,61.2,69.75,74],t(lang,'ファルコン9の定価（百万ドル）','Falcon 9 list price (million US dollars)','猎鹰9号标价（百万美元）'),[G_,G_,G_,P_],fmt='{:.1f}')
            chart(f'{P}/chart3-{lang}.png',t(lang,['1回','2回','5回','10回','20回','36回','40回'],['1','2','5','10','20','36','40'],['1次','2次','5次','10次','20次','36次','40次']),[45,30,21,18,16.5,15.83,15.75],t(lang,'1回あたりの費用（百万ドル・仮定）','Cost per flight (million US dollars, assumed)','每次费用（百万美元·假设）'),[N_,G_,G_,P_,G_,G_,G_],fmt='{:.1f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
