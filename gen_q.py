import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月25日','en':'December 25, 2026','zh':'2026年12月25日'}[lang]")
src=src.replace('-0.06*max','-0.085*max')
exec(src)
import shutil; plt.rcParams['axes.ymargin']=0.12
HERO={'q1': ('japan-gdp-second-estimate-revision', 'IocJwyqRv3M', 'thetalkinglens'), 'q2': ('fed-boj-same-month-hikes', 'QBELhJJHcIw', 'snowjam')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('q1','q2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        C7=t(lang,['2000年\n8月','2006年\n7月','2007年\n2月','2024年\n3月','2024年\n7月','2025年\n1月','2025年\n12月'],['Aug\n2000','Jul\n2006','Feb\n2007','Mar\n2024','Jul\n2024','Jan\n2025','Dec\n2025'],['2000年\n8月','2006年\n7月','2007年\n2月','2024年\n3月','2024年\n7月','2025年\n1月','2025年\n12月'])
        sg=lambda v:[P_ if x>=0 else N_ for x in v]
        if n=='q1':
            chart(f'{P}/chart-{lang}.png',t(lang,['その他','国債費','地方へ\n配るお金','防衛','社会保障'],['Other','Debt\nservice','Local\ngovernments','Defense','Social\nsecurity'],['其他','国债费','分给\n地方的钱','防卫','社会保障']),[13.7,11.2,9.8,8.1,7.4],t(lang,'増えた額（兆円）','Increase (trillion yen)','增加的金额（兆日元）'),[G_,G_,G_,G_,P_],fmt='{:.1f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['防衛','地方へ\n配るお金','その他','全体','国債費','社会保障'],['Defense','Local\ngovernments','Other','Total','Debt\nservice','Social\nsecurity'],['防卫','分给\n地方的钱','其他','全体','国债费','社会保障']),[154.7,61.3,60.5,49.5,47.5,21.8],t(lang,'2019年度からの伸び（%）','Growth since fiscal 2019 (%)','2019年度以来的增幅（%）'),[N_,G_,G_,'#7f7f7f',G_,P_],fmt='{:.1f}')
            chart(f'{P}/chart3-{lang}.png',t(lang,['2026年度\n当初','当初＋26年度\n2次補正','当初＋25年度\n補正','2027年度\n案'],['FY2026\ninitial','Initial + FY2026\n2nd extra','Initial + FY2025\nextra','FY2027\ndraft'],['2026年度\n当初','当初＋26年度\n第2次补充','当初＋25年度\n补充','2027年度\n案']),[122.3,136.4,140.6,151.7],t(lang,'総額（兆円）','Total (trillion yen)','总额（兆日元）'),[G_,G_,G_,P_],fmt='{:.1f}')
        else:
            y1=t(lang,'1年後の変化（%）','Change after one year (%)','1年后的变化（%）')
            v=[-27.2,22.9,-23.6,-5.6,5.0,34.8,22.2]; chart(f'{P}/chart-{lang}.png',C7,v,y1,sg(v))
            v=[12.4,5.0,-11.2,0.2,-2.3,1.5,3.8]; chart(f'{P}/chart2-{lang}.png',C7,v,t(lang,'1年後のドル円の変化（%）｜＋は円安','Change in dollar-yen after one year (%); + = weaker yen','1年后美元兑日元的变化（%）｜＋为日元变弱'),sg(v))
            v=[-17.5,-5.6,-36.9,37.7,6.0,47.8,15.5]; chart(f'{P}/chart3-{lang}.png',C7,v,y1,sg(v))
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
import json
d=json.load(open('data/site.json')); keep=[a for a in d['articles'] if a['slug'] not in ('budget-2027-151-trillion-where-money-goes','boj-hike-one-year-later-nikkei-yen-banks')]
new=[]
for n in ('q1','q2'):
    J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]
    sp=' '
    new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
ks=set(keep[0]); print('keys diff',ks^set(new[0]))
d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
