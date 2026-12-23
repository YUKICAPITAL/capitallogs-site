import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月23日','en':'December 23, 2026','zh':'2026年12月23日'}[lang]")
exec(src)
import shutil
HERO={'o1':('department-store-land-value-3d-jfront','TdJjAu0Uyvs','nachoestevo'),'o2':('major-sq-nikkei-deviation','3r8rcSy0Ffg','toti1996')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('o1','o2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='o1':
            chart(f'{P}/chart-{lang}.png',t(lang,['阪急阪神\n（2025）','インベスコ\n（2021・スターウッド）','NTT都市開発\n（2025）','サンケイ\n（2026）'],['Hankyu Hanshin\n(2025)','Invesco Office\n(2021, Starwood)','NTT UD\n(2025)','Sankei\n(2026)'],['阪急阪神\n（2025）','Invesco\n（2021・喜达屋）','NTT都市开发\n（2025）','产经\n（2026）']),[0.3,9.0,57.0,142.8],t(lang,'応募÷下限（%）','Tendered / minimum (%)','应募÷下限（%）'),[N_,N_,N_,P_],fmt='{:.1f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['阪急阪神\n（不成立）','NTT都市開発\n（不成立）','福岡リート\n（期間中）','スターウッド\n（不成立）','インベスコ側\n（成立）'],['Hankyu Hanshin\n(failed)','NTT UD\n(failed)','Fukuoka REIT\n(open)','Starwood\n(failed)','Invesco side\n(succeeded)'],['阪急阪神\n（失败）','NTT都市开发\n（失败）','福冈REIT\n（期间中）','喜达屋\n（失败）','Invesco一方\n（成功）']),[72,82,95.7,127.2,128.6],t(lang,'値段÷NAV（%）','Price / NAV (%)','价格÷NAV（%）'),[N_,N_,G_,N_,P_],fmt='{:.0f}')
            chart(f'{P}/chart3-{lang}.png',t(lang,['福岡リート\n（+9.2%）','東急リアル・エステート\n（+12.0%）','コンフォリア\n（+12.8%）'],['Fukuoka REIT\n(+9.2%)','Tokyu REIT\n(+12.0%)','Comforia\n(+12.8%)'],['福冈REIT\n（+9.2%）','东急房地产\n（+12.0%）','Comforia\n（+12.8%）']),[1.7,2.2,2.3],t(lang,'分配金の年数（年）','Years of distributions','分配金的年数（年）'),[G_,P_,P_],fmt='{:.1f}')
        else:
            chart(f'{P}/chart-{lang}.png',['2000','2005','2010','2019','2020','2023','2024','2025','2026\n12/22'],[10.74,9.77,11.37,13.74,15.21,14.14,14.33,14.77,15.56],t(lang,'NT倍率（倍）','NT ratio','NT倍率（倍）'),[G_]*8+[P_],fmt='{:.2f}')
            nk,tp=t(lang,'日経平均','Nikkei 225','日经平均'),'TOPIX'
            chart(f'{P}/chart2-{lang}.png',[f'2000\n{nk}',f'2000\n{tp}',f'2010\n{nk}',f'2010\n{tp}',f'2020\n{nk}',f'2020\n{tp}',f'2025\n{nk}',f'2025\n{tp}'],[4.43,3.05,5.97,4.36,2.22,2.17,1.21,1.15],t(lang,'伸び（倍）','Growth (times)','增长（倍）'),[P_,G_]*4,fmt='{:.2f}')
            chart(f'{P}/chart3-{lang}.png',t(lang,['18.02倍','14.77倍','13倍','12.26倍','10.74倍'],['18.02','14.77','13','12.26','10.74'],['18.02倍','14.77倍','13倍','12.26倍','10.74倍']),[15.8,-5.1,-16.4,-21.2,-31.0],t(lang,'日経平均の増減（%）','Change in the Nikkei 225 (%)','日经平均的增减（%）'),[P_,N_,N_,N_,N_],fmt='{:+.1f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
import json
d=json.load(open('data/site.json')); keep=[a for a in d['articles'] if a['slug'] not in ('j-reit-tender-offer-history-oasis','nt-ratio-nikkei-topix-2000-2026')]
new=[]
for n in ('o1','o2'):
    J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]
    sp=' '
    new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
ks=set(keep[0]); print('keys diff',ks^set(new[0]))
d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
