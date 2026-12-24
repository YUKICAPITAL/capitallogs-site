import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月24日','en':'December 24, 2026','zh':'2026年12月24日'}[lang]")
exec(src)
import shutil; plt.rcParams['axes.ymargin']=0.09
HERO={'p1':('housing-starts-construction-cost','Dbn68nqrA14','tisfortroy'),'p2':('japan-trade-deficit-oct-2026','yx20mpDyr2I','timelabpro')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('p1','p2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='p1':
            chart(f'{P}/chart-{lang}.png',t(lang,['CPI\n（全体）','PCE\n（全体）','コアCPI','コアPCE'],['CPI\n(overall)','PCE\n(overall)','Core CPI','Core PCE'],['CPI\n（整体）','PCE\n（整体）','核心CPI','核心PCE']),[3.7,3.8,2.9,3.4],t(lang,'前年同月比（%）','Change from a year earlier (%)','同比（%）'),[G_,P_,G_,P_],fmt='{:.1f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['航空運賃','ソフト\nウエア','病院','交通\nサービス','住居','コア\n全体','物（食品・\n燃料を除く）','中古車'],['Airline\nfares','Software','Hospital','Transport\nservices','Shelter','Core','Core\ngoods','Used cars'],['机票','软件','医院','交通\n服务','住房','核心\n整体','商品（除食品\n和能源）','二手车']),[29.7,25.4,5.7,4.3,3.7,2.9,0.7,-4.9],t(lang,'前年同月比（%）','Change from a year earlier (%)','同比（%）'),[G_]*4+[P_,'#7f7f7f',G_,N_],fmt='{:+.1f}')
            chart(f'{P}/chart3-{lang}.png',t(lang,['住居 約45%\n（コアCPI）','住居 30%\n（仮定）','住居 17%\n（仮定）','実際の\nコアPCE'],['Shelter ~45%\n(core CPI)','Shelter 30%\n(assumed)','Shelter 17%\n(assumed)','Actual\ncore PCE'],['住房 约45%\n（核心CPI）','住房 30%\n（假设）','住房 17%\n（假设）','实际的\n核心PCE']),[2.9,2.69,2.50,3.4],t(lang,'コアの上昇率（%）','Core rate (%)','核心的涨幅（%）'),[G_,G_,G_,P_],fmt='{:.1f}')
        else:
            chart(f'{P}/chart-{lang}.png',['2010','2018','2024'],[89.8,58,62.9],t(lang,'輸入に占める中国の割合（%）',"China's share of imports (%)",'中国在进口中的比例（%）'),[N_,G_,P_],fmt='{:.1f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['埋蔵','採掘','精製・加工'],['Reserves','Mining','Refining and\nprocessing'],['储量','开采','精炼・加工']),[52,69,91],t(lang,'世界に占める中国の割合（%）',"China's share of the world (%)",'中国占世界的比例（%）'),[G_,G_,N_],fmt='{:.0f}')
            chart(f'{P}/chart3-{lang}.png',t(lang,['ベトナム・タイも\n止まる 99.9%','2010年\n89.8%','2024年\n62.9%','使用量2割減\n42.9%','使用量4割減\n22.9%'],['Vietnam, Thailand\nalso stop 99.9%','2010\n89.8%','2024\n62.9%','Use cut 20%\n42.9%','Use cut 40%\n22.9%'],['越南・泰国\n也停 99.9%','2010年\n89.8%','2024年\n62.9%','用量减2成\n42.9%','用量减4成\n22.9%']),[60.1,66.8,95.4,139.9,262.0],t(lang,'在庫がもつ日数（日）','Days the stock lasts','库存能撑的天数（天）'),[N_,G_,P_,G_,G_],fmt='{:.0f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
import json
d=json.load(open('data/site.json')); keep=[a for a in d['articles'] if a['slug'] not in ('pce-vs-cpi-difference-core-november-2026','japan-rare-earth-china-dependence-2010-2024')]
new=[]
for n in ('p1','p2'):
    J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]
    sp=' '
    new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
ks=set(keep[0]); print('keys diff',ks^set(new[0]))
d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
