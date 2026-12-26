import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月26日','en':'December 26, 2026','zh':'2026年12月26日'}[lang]")
src=src.replace('-0.06*max','-0.085*max')
exec(src)
plt.rcParams['axes.ymargin']=0.12
HERO={'r1': ('photo-1627035983655-0ceec61bb733','IU50vDwlhEc','deuxsong'), 'r2': ('photo-1506399558188-acca6f8cbf41','klWUhr-wPJ8','imgix')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('r1','r2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    if not os.path.exists(P+'/photo.jpg'): hero(P+'/hero.jpg',HERO[n][0])
    J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T
        if n=='r1':
            chart(f'{P}/chart-{lang}.png',t(lang,['東京ディズニー\nランド','USJ\n（最終黒字）','ハウステンボス\n（営業黒字）'],['Tokyo\nDisneyland','USJ\n(net profit)','Huis Ten Bosch\n(operating profit)'],['东京迪士尼\n乐园','日本环球影城\n（最终盈利）','豪斯登堡\n（营业盈利）']),[3,6,19],t(lang,'黒字までの年数','Years to profit','到盈利的年数'),[G_,P_,N_],fmt='{:.0f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['ジャングリア\n2026年6月期','USJ\n2005年3月期','USJ\n2006年3月期'],['Junglia\nFY to Jun 2026','USJ\nFY to Mar 2005','USJ\nFY to Mar 2006'],['Junglia\n2026年6月期','环球影城\n2005年3月期','环球影城\n2006年3月期']),[86.2,7.4,6.8],t(lang,'売上に対する最終赤字（%）','Net loss as % of sales','最终亏损占销售额（%）'),[N_,G_,G_],fmt='{:.1f}')
            chart(f'{P}/chart3-{lang}.png',t(lang,['初年度の\n実績','もともとの\n目標','日々の\n運営','償却まで','最終赤字が\n消える'],['First-year\nactual','Original\ntarget','Daily\noperation','Incl.\ndepreciation','No net\nloss'],['第一年\n实际','原定\n目标','日常\n运营','含折旧','最终亏损\n消失']),[96,150,131,179,213],t(lang,'年間の来場者（万人）','Visitors a year (10,000s)','年客流（万人）'),[G_,G_,P_,P_,N_],fmt='{:.0f}')
        else:
            chart(f'{P}/chart-{lang}.png',t(lang,['Klarna','StubHub','WeWork','キオクシア'],['Klarna','StubHub','WeWork','Kioxia'],['Klarna','StubHub','WeWork','铠侠']),[5,5,25,51],t(lang,'延期から上場まで（月）','Months from delay to listing','从推迟到上市（月）'),[P_,P_,G_,N_],fmt='{:.0f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['キオクシア','StubHub','WeWork'],['Kioxia','StubHub','WeWork'],['铠侠','StubHub','WeWork']),[-47.7,-47.9,-80.9],t(lang,'評価の変化（%）','Change in valuation (%)','估值变化（%）'),[N_]*3)
            chart(f'{P}/chart3-{lang}.png',t(lang,['5か月','15か月','25か月','51か月'],['5 months','15 months','25 months','51 months'],['5个月','15个月','25个月','51个月']),t(lang,[11,32,53,108],[1.1,3.2,5.3,10.8],[11,32,53,108]),t(lang,'積み上がる赤字（億ドル）','Accumulated loss ($ billion)','累计亏损（亿美元）'),[G_,P_,P_,N_],fmt=t(lang,'{:.0f}','{:.1f}','{:.0f}'))
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
if set(LANGS)>={'ja','en','zh'}:
    d=json.load(open('data/site.json')); sl=[load(f'{n}_ja.py')['slug'] for n in ('r1','r2')]; keep=[a for a in d['articles'] if a['slug'] not in sl]; new=[]
    for n in ('r1','r2'):
        J=load(f'{n}_ja.py'); e=load(f'{n}_en.py'); z=load(f'{n}_zh.py'); c=J['cats'][0]; sp=' '
        new.append(dict(slug=J['slug'],date=J['date'],image=f"images/articles/{J['slug']}/photo.jpg",category=TAGS[c]['name'],category_en=TAGS[c]['name_en'],category_zh=TAGS[c]['name_zh'],tags=J['cats'],title=J['title'],lead=sp.join(J['lead']),title_en=e['title'],lead_en=sp.join(e['lead']),title_zh=z['title'],lead_zh=sp.join(z['lead']),photo_credit={'user':HERO[n][2],'id':HERO[n][1],'url':f'https://unsplash.com/photos/{HERO[n][1]}'}))
    print('keys diff',set(keep[0])^set(new[0])); d['articles']=new+keep; json.dump(d,open('data/site.json','w'),ensure_ascii=False,indent=2)
