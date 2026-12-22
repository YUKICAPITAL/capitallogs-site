import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月22日','en':'December 22, 2026','zh':'2026年12月22日'}[lang]")
exec(src)
import shutil
HERO={'n1':('nissan-us-production-share','VdXnpwrp1qc','winstonchen'),'n2':('ai-selloff-november-2026','N4QlfVGS93o','brechtcorbeel')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('n1','n2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='n1':
            chart(f'{P}/chart-{lang}.png',['Clarity Money\n(2018)','Frank\n(2021)','Cars.com\n(2026)','GreenSky\n(2021)'],[1.0,1.75,9.93,22.4],t(lang,'買収額（億ドル）','Price (100 million US dollars)','收购金额（亿美元）'),[G_,G_,P_,N_],fmt='{:.2f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['利ざや1%','利ざや2%','利ざや3%'],['1% margin','2% margin','3% margin'],['利润率1%','利润率2%','利润率3%']),[99.3,49.7,33.1],t(lang,'要るローンの残高（億ドル）','Extra loan balance needed (100 million US dollars)','所需贷款余额（亿美元）'),[N_,P_,G_],fmt='{:.0f}')
        else:
            q=lambda y,s:t(lang,{'a':f'{y}年\n5〜7月','b':f'{y}年\n8〜10月','c':f'{y}年\n2〜4月'}[s],{'a':f'May-Jul\n{y}','b':f'Aug-Oct\n{y}','c':f'Feb-Apr\n{y}'}[s],{'a':f'{y}年\n5至7月','b':f'{y}年\n8至10月','c':f'{y}年\n2至4月'}[s])
            yl=t(lang,'中国の比率（%）','China share of revenue (%)','中国的占比（%）')
            chart(f'{P}/chart-{lang}.png',[q(2022,'a'),q(2022,'b'),q(2023,'b'),q(2024,'b'),q(2025,'c'),q(2025,'a')],[23.9,19.4,22.2,15.4,12.5,5.9],yl,[G_]*5+[N_],fmt='{:.1f}')
            chart(f'{P}/chart2-{lang}.png',[q(2024,'b'),q(2025,'c'),q(2025,'a'),q(2025,'b'),q(2026,'c'),q(2026,'a'),q(2026,'b')],[23.2,21.9,8.5,5.2,5.6,8.2,9.5],yl,[G_,G_,G_,N_,G_,G_,P_],fmt='{:.1f}')
            chart(f'{P}/chart3-{lang}.png',['0%','5.2%','15%','21.9%'],[-9.5,-4.6,6.4,15.8],t(lang,'会社全体の売上の増減（%）','Change in total revenue (%)','公司整体营收的增减（%）'),[N_,N_,P_,P_],fmt='{:+.1f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
import json
d=json.load(open('data/site.json')); keep=[a for a in d['articles'] if a['slug'] not in ('capital-one-cars-com-bank-buys-entrance','nvidia-china-revenue-export-controls')]
new=[]
for n in ('n1','n2'):
    J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]
    sp=' '
    new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
ks=set(keep[0]); print('keys diff',ks^set(new[0]))
d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
