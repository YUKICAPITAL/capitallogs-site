exec(open('gen.py').read().split('for n in')[0])
import os
S='/home/claude/capitallogs-site/images/articles/'
a1='boj-rate-hike-deposit-mortgage-lag'; a2='inpex-oil-price-sensitivity-opec'
for a in (a1,a2): os.makedirs(S+a,exist_ok=True)
import matplotlib.pyplot as plt, numpy as np
def gchart(path,groups,s1,s2,l1,l2,ylabel,title):
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(len(groups)); w=0.36
    b1=ax.bar(x-w/2,s1,w,color='#9aa5b1',label=l1); b2=ax.bar(x+w/2,s2,w,color='#2E6499',label=l2)
    for b in list(b1)+list(b2): ax.text(b.get_x()+b.get_width()/2,b.get_height()+1,f'{int(b.get_height())}',ha='center',fontsize=13)
    ax.set_xticks(x); ax.set_xticklabels(groups,fontsize=12); ax.set_ylabel(ylabel,fontsize=12); ax.legend(fontsize=11,frameon=False)
    ax.spines[['top','right']].set_visible(False); ax.set_title(title,fontsize=14); fig.tight_layout(); fig.savefig(path); plt.close(fig)
gchart(S+a1+'/chart-ja.png',['2025年12月（0.75%）','2026年6月（1.0%）','2026年9月（1.25%）'],[45,48,45],[72,77,74],'普通預金金利の改定','変動型住宅ローン基準金利の見直し','日銀の決定からの日数','日銀の利上げから、三菱UFJ銀行の金利が動くまでの日数')
gchart(S+a1+'/chart-en.png',['Dec 2025 (0.75%)','Jun 2026 (1.0%)','Sep 2026 (1.25%)'],[45,48,45],[72,77,74],'Savings rate change','Variable mortgage base-rate review','Days after BOJ decision','Days from a BOJ hike to MUFG Bank rate changes')
gchart(S+a1+'/chart-zh.png',['2025年12月（0.75%）','2026年6月（1.0%）','2026年9月（1.25%）'],[45,48,45],[72,77,74],'活期存款利率生效','浮动房贷基准利率调整','距央行决定的天数','日本央行加息后三菱日联银行利率变动所需天数')
cols=['#2E6499','#5b8fc7','#8fb3dd','#9aa5b1']
chart(S+a2+'/chart-ja.png',['期初','第2四半期の期初','第3四半期の期初','第4四半期の期初'],[55,36,19,8],'億円（原油1ドルあたり）',cols,'INPEX：試算の時点ごとの、その年の残りへの油価感応度','{:,.0f}')
chart(S+a2+'/chart-en.png',['Start of year','Start of Q2','Start of Q3','Start of Q4'],[34,22,12,5],'$ million per $1 of oil',cols,'INPEX: remaining-year oil sensitivity by estimate date','{:,.0f}')
chart(S+a2+'/chart-zh.png',['期初','第二季度期初','第三季度期初','第四季度期初'],[34,22,12,5],'百万美元（每1美元原油）',cols,'INPEX：各测算时点对当年剩余时间的油价敏感度','{:,.0f}')
hero(S+a1+'/hero.jpg','BOJ hike  →  45 / 75 days')
hero(S+a2+'/hero.jpg','INPEX  $1 oil  =  ¥5.5bn')
print('charts ok')
