import sys,os
LANGS=sys.argv[1:] or ['ja','en','zh']
sys.argv=['x']; src=open('gen.py',encoding='utf-8').read().split("for n in ('b1','b2'):")[0]
a="dlabel={'ja':'2026年12月8日','en':'December 8, 2026','zh':'2026年12月8日'}[lang]"
assert a in src
src=src.replace(a,"dlabel={'ja':'2026年12月19日','en':'December 19, 2026','zh':'2026年12月19日'}[lang]")
exec(src)
import shutil
HERO={'l1':('boj-hike-megabank-nii','eAlxjGt3tl0','robimoller'),'l2':('fed-final-hike-sp500-one-year','74Fa_EIeLsY','austin_lin')}
P_,N_,G_='#3b6ea5','#c0504d','#a9c1dc'
def t(lang,ja,en,zh): return {'ja':ja,'en':en,'zh':zh}[lang]
for n in ('l1','l2'):
    J=load(f'{n}_ja.py'); P=f'{SITE}/images/articles/{J["slug"]}'; os.makedirs(P,exist_ok=True)
    shutil.copy(f'{SITE}/images/articles/{HERO[n][0]}/photo.jpg',P+'/photo.jpg'); J['photo']={'id':HERO[n][1],'user':HERO[n][2]}
    for lang in LANGS:
        T=load(f'{n}_{lang}.py') if lang!='ja' else J
        for k in ('slug','date','cats','sources'): T.setdefault(k,J.get(k))
        J['_t']=T if lang!='ja' else J
        if n=='l1':
            chart(f'{P}/chart-{lang}.png',t(lang,['1974年\n（1973年の翌年）','1980年\n（1979年の翌年）','1990年\n（1989年の翌年）'],['1974\n(after 1973)','1980\n(after 1979)','1990\n(after 1989)'],['1974年\n（1973年的第二年）','1980年\n（1979年的第二年）','1990年\n（1989年的第二年）']),
                  [-11.4,8.3,-38.72],t(lang,'翌年の日経平均の騰落率（%）','Nikkei change in the next year (%)','第二年日经平均涨跌幅（%）'),[N_,P_,N_],fmt='{:+.1f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['1973\n利上げ','1974\n翌年','1979\n利上げ','1980\n翌年','1989\n利上げ','1990\n翌年','2026\n利上げ','2027\n見通し'],['1973\nhikes','1974\nnext','1979\nhikes','1980\nnext','1989\nhikes','1990\nnext','2026\nhikes','2027\noutlook'],['1973\n加息','1974\n第二年','1979\n加息','1980\n第二年','1989\n加息','1990\n第二年','2026\n加息','2027\n预测']),
                  [4.75,0,2.75,1.00,1.75,1.75,0.75,0.5],t(lang,'公定歩合・政策金利の年間の変化幅（%ポイント）','Annual change in policy rate (percentage points)','政策利率全年变动幅度（百分点）'),[G_,P_,G_,P_,G_,N_,G_,P_],fmt='{:+.2f}')
            chart(f'{P}/chart3-{lang}.png',['1989','1990','1991','1992'],[1289.1,1057.1,1002.9,697.3],t(lang,'東証・銀行業の指数（年末）','TSE banking index (year-end)','东证银行业指数（年末）'),[G_,P_,P_,N_],fmt='{:,.1f}')
            chart(f'{P}/chart4-{lang}.png',['1990','1991','1992'],[50,38,20],t(lang,'全国銀行の有価証券の含み益（兆円）','Unrealized gains at Japanese banks (trillion yen)','全国银行有价证券账面浮盈（万亿日元）'),[P_,G_,N_],fmt='{:.0f}')
        else:
            chart(f'{P}/chart-{lang}.png',t(lang,['1950〜2025年\nサンタの7日間','ほかの\n7営業日','直近20年\nサンタの7日間','1928年以降\nサンタの7日間'],['1950-2025\nSanta window','Other\n7-day periods','Past 20 yrs\nSanta window','Since 1928\nSanta window'],['1950至2025年\n圣诞7天','其他\n7个交易日','最近20年\n圣诞7天','1928年以来\n圣诞7天']),
                  [1.3,0.24,0.7,1.6],t(lang,'S&P500の平均の騰落率（%）','S&P 500 average return (%)','标普500平均涨跌幅（%）'),[P_,G_,P_,P_],fmt='{:+.2f}')
            chart(f'{P}/chart2-{lang}.png',t(lang,['1950〜2025年\nサンタの7日間','ほかの\n7営業日','直近20年\nサンタの7日間'],['1950-2025\nSanta window','Other\n7-day periods','Past 20 yrs\nSanta window'],['1950至2025年\n圣诞7天','其他\n7个交易日','最近20年\n圣诞7天']),
                  [78,58,75],t(lang,'プラスになった割合（%）','Share positive (%)','上涨比例（%）'),[P_,G_,P_],fmt='{:.0f}')
            chart(f'{P}/chart3-{lang}.png',t(lang,['起きた年\n1月','起きた年\n年間','起きなかった年\n1月','起きなかった年\n年間'],['Rally years\nJanuary','Rally years\nFull year','No-rally years\nJanuary','No-rally years\nFull year'],['出现的年份\n1月','出现的年份\n全年','未出现的年份\n1月','未出现的年份\n全年']),
                  [1.4,10.4,-0.2,6.1],t(lang,'S&P500の平均の騰落率（%）','S&P 500 average return (%)','标普500平均涨跌幅（%）'),[G_,P_,N_,P_],fmt='{:+.1f}')
        print(n,lang,build(J,lang,{'ja':TPL,'en':TPL_EN,'zh':TPL_ZH}[lang],''))
