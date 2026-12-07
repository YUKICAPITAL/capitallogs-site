# 12/7 #516：サイト記事の自作の図を1本2枚に（感度分析の図）
exec(open('gen.py').read().split('for n in')[0])
import matplotlib.pyplot as plt, numpy as np
S='/home/claude/capitallogs-site/images/articles/'
a1='boj-rate-hike-deposit-mortgage-lag'; a2='inpex-oil-price-sensitivity-opec'
def grouped(path,groups,series,labels,ylabel,title):
    fig,ax=plt.subplots(figsize=(10,5.6),dpi=150); x=np.arange(len(groups)); n=len(series); w=0.8/n
    cs=['#9aa5b1','#5b8fc7','#2E6499']
    for i,(s,l) in enumerate(zip(series,labels)):
        bs=ax.bar(x-0.4+w/2+i*w,s,w,color=cs[i],label=l)
        for b in bs: ax.text(b.get_x()+b.get_width()/2,b.get_height()+60,f'{int(b.get_height()):,}',ha='center',fontsize=11)
    ax.set_xticks(x); ax.set_xticklabels(groups,fontsize=12); ax.set_ylabel(ylabel,fontsize=12); ax.legend(fontsize=11,frameon=False)
    ax.spines[['top','right']].set_visible(False); ax.set_title(title,fontsize=14); fig.tight_layout(); fig.savefig(path); plt.close(fig)
v=[[2300,4600,6901],[2360,4720,7080],[2420,4839,7259]]
grouped(S+a1+'/chart2-ja.png',['2,000万円','4,000万円','6,000万円'],v,['元の金利0.75%→1.0%','1.0%→1.25%','1.25%→1.5%'],'毎月の返済の増加（円）','金利が0.25ポイント上がると、毎月の返済はいくら増えるか（35年・元利均等）')
grouped(S+a1+'/chart2-en.png',['20 mn yen','40 mn yen','60 mn yen'],v,['Starting 0.75%→1.0%','1.0%→1.25%','1.25%→1.5%'],'Increase in monthly payment (yen)','Monthly payment increase from a 0.25-point rise (35 years, equal payments)')
grouped(S+a1+'/chart2-zh.png',['2,000万日元','4,000万日元','6,000万日元'],v,['起始利率0.75%→1.0%','1.0%→1.25%','1.25%→1.5%'],'每月还款增加额（日元）','利率上升0.25个百分点后每月还款增加多少（35年・等额本息）')
cols=['#b5533c','#d98b73','#9aa5b1','#8fb3dd','#2E6499']
chart(S+a2+'/chart2-ja.png',['63ドル','73ドル','83ドル','93ドル','103ドル'],[-1100,-550,0,550,1100],'当期利益の変化（億円）',cols,'2027年のブレント年平均ごとの当期利益の変化（83ドル基準・55億円/ドル）','{:+,.0f}')
chart(S+a2+'/chart2-en.png',['$63','$73','$83','$93','$103'],[-683,-342,0,342,683],'Change in net profit ($ million)',cols,'Change in 2027 net profit by average Brent (vs $83, 5.5 bn yen per $1)','{:+,.0f}')
chart(S+a2+'/chart2-zh.png',['63美元','73美元','83美元','93美元','103美元'],[-683,-342,0,342,683],'净利润变化（百万美元）',cols,'2027年布伦特年均价对应的净利润变化（以83美元为基准）','{:+,.0f}')
print('charts2 ok')
