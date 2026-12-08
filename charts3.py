exec(open('gen.py').read().split('for n in')[0])
import os, matplotlib.pyplot as plt, numpy as np
S='/home/claude/capitallogs-site/images/articles/'
a1='lilly-retatrutide-zepbound-discontinuation'; a2='fsa-fund-lending-rate-breakeven'
for a in (a1,a2): os.makedirs(S+a,exist_ok=True)
def g2(path,groups,s1,s2,l1,l2,yl,tt):
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(len(groups)); w=0.36
    b1=ax.bar(x-w/2,s1,w,color='#9aa5b1',label=l1); b2=ax.bar(x+w/2,s2,w,color='#2E6499',label=l2)
    for b in list(b1)+list(b2): ax.text(b.get_x()+b.get_width()/2,b.get_height()+0.3,f'{b.get_height():.1f}',ha='center',fontsize=13)
    ax.set_xticks(x); ax.set_xticklabels(groups,fontsize=12); ax.set_ylabel(yl,fontsize=12); ax.legend(fontsize=11,frameon=False)
    ax.spines[['top','right']].set_visible(False); ax.set_title(tt,fontsize=14); fig.tight_layout(); fig.savefig(path); plt.close(fig)
L={'ja':(['発表の減少率','全員の平均（やめた人0%）'],'レタトルチド','ゼップバウンド','体重の減少率（%）','80週の体重の減少率：発表と、やめた人を含めた計算'),
   'en':(['Reported','Overall (stoppers 0%)'],'Retatrutide','Zepbound','Weight loss (%)','Weight loss at 80 weeks: reported vs. including those who stopped'),
   'zh':(['公布的减重率','全体平均（停药者0%）'],'瑞他鲁肽','Zepbound','减重率（%）','80周减重率：公布值与计入停药者的计算')}
for l,(g,a,b,y,t) in L.items(): g2(S+a1+f'/chart-{l}.png',g,[25.7,23.7],[20.3,19.5],a,b,y,t)
M={'ja':(['やめた人0%','やめた人5%','やめた人10%','発表どおり'],'2つの薬の差（ポイント）','やめた人の減少率の仮定ごとの差'),
   'en':(['Stoppers 0%','Stoppers 5%','Stoppers 10%','As reported'],'Gap (points)','Gap between the drugs by assumption for stoppers'),
   'zh':(['停药者0%','停药者5%','停药者10%','按公布值'],'两药差距（个百分点）','按停药者假设的差距')}
cols=['#2E6499','#5b8fc7','#8fb3dd','#9aa5b1']
for l,(g,y,t) in M.items(): chart(S+a1+f'/chart2-{l}.png',g,[4.2,4.4,4.6,5.4],y,cols,t,'{:.1f}')
def stack(path,parts,vals,cap,yl,tt,capl):
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); bot=0; c=['#2E6499','#5b8fc7','#8fb3dd','#c4d4e8']
    for p,v,cc in zip(parts,vals,c): ax.bar([0],[v],bottom=bot,color=cc,label=f'{p} {v}%',width=0.5); bot+=v
    ax.axhline(cap,color='#c0392b',lw=2,ls='--'); ax.text(0.3,cap+0.3,capl,color='#c0392b',fontsize=12)
    ax.text(0,bot+0.3,f'{bot:.0f}%',ha='center',fontsize=14); ax.set_xlim(-1,1); ax.set_xticks([]); ax.set_ylim(0,18)
    ax.set_ylabel(yl,fontsize=12); ax.legend(fontsize=11,frameon=False,loc='upper left'); ax.spines[['top','right']].set_visible(False); ax.set_title(tt,fontsize=14); fig.tight_layout(); fig.savefig(path); plt.close(fig)
N={'ja':(['調達の費用','貸倒れ','経費','目標の利益'],'年利（%）','成り立つ金利の内訳（基本の前提）','利息制限法の上限15%'),
   'en':(['Funding','Losses','Expenses','Profit'],'Annual rate (%)','Break-even rate breakdown (base case)','15% legal cap'),
   'zh':(['融资成本','坏账','费用','目标利润'],'年利率（%）','可维持利率的构成（基本前提）','利息限制法上限15%')}
for l,(p,y,t,c) in N.items(): stack(S+a2+f'/chart-{l}.png',p,[4,2,2,3],15,y,t,c)
def line(path,g,v,yl,tt,capl):
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); b=ax.bar(g,v,color=['#8fb3dd','#2E6499','#5b8fc7','#5b8fc7','#c0392b'])
    for r,x in zip(b,v): ax.text(r.get_x()+r.get_width()/2,x+0.3,f'{x:.1f}%',ha='center',fontsize=13)
    ax.axhline(15,color='#c0392b',lw=2,ls='--'); ax.text(-0.4,15.3,capl,color='#c0392b',fontsize=12)
    ax.set_ylabel(yl,fontsize=12); ax.tick_params(labelsize=11); ax.spines[['top','right']].set_visible(False); ax.set_title(tt,fontsize=14); fig.tight_layout(); fig.savefig(path); plt.close(fig)
O={'ja':(['すべて低い','基本','貸倒れだけ高い','調達と貸倒れが高い','すべて高い'],'年利（%）','前提の組み合わせごとの成り立つ金利','上限15%'),
   'en':(['All low','Base','Losses high','Funding+losses high','All high'],'Annual rate (%)','Break-even rate by combination of assumptions','15% cap'),
   'zh':(['全部取低','基本','仅坏账取高','融资与坏账取高','全部取高'],'年利率（%）','各前提组合下的可维持利率','上限15%')}
for l,(g,y,t,c) in O.items(): line(S+a2+f'/chart2-{l}.png',g,[7.5,11,13,14,16],y,t,c)
hero(S+a1+'/hero.jpg','Retatrutide  25.7% → ~23.7%')
hero(S+a2+'/hero.jpg','Non-bank lending  ≈ 11%')
print('charts ok')
