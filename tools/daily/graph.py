# 対策279：#1 資本移動の推移グラフ画像を作る（24 #479・継続事項309）
# usage: python3 tools/graph.py [site_dir]  → site/images/capital/<date>.png と work/img_1.txt
# サイトの commit（②）の前に走らせ、画像を同じ commit に入れる。X の #1 は post_new_tweet_with_image（photo_url＝img_1.txt）
import json,sys,os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
site=sys.argv[1] if len(sys.argv)>1 else '/home/claude/work/site'
c=json.load(open(site+'/data/site.json'))['capital']; s=c['series']; d=c['date']
if s[-1]['date']!=d: sys.exit('STOP: series の最終日 '+s[-1]['date']+' が capital.date '+d+' と違う。site.json を先に当日へ')
cjk=[f for f in fm.findSystemFonts() if 'NotoSansCJK' in f or 'NotoSerifCJK' in f]
if cjk: plt.rcParams['font.family']=fm.FontProperties(fname=cjk[0]).get_name()
else: print('★日本語フォントが無いので題を英語にした（apt の fonts-noto-cjk）')
x=[p['date'][5:] for p in s]; y=[p['total']/1e8 for p in s]
fig,ax=plt.subplots(figsize=(12,6.75),dpi=100)
ax.plot(range(len(y)),y,color='#1f4e79',lw=2.5); ax.fill_between(range(len(y)),y,min(y)*0.995,color='#1f4e79',alpha=.08)
ax.set_xticks(range(0,len(x),max(1,len(x)//8))); ax.set_xticklabels(x[::max(1,len(x)//8)])
ax.set_ylabel('億円' if cjk else '100M JPY'); ax.grid(alpha=.3); ax.spines[['top','right']].set_visible(False)
ax.set_title((f'総金融資産の推移（{s[0]["date"]}〜{d}）  {s[-1]["total"]:,}円' if cjk else f'Total financial assets {s[0]["date"]} - {d}  JPY {s[-1]["total"]:,}'),fontsize=16,loc='left')
os.makedirs(site+'/images/capital',exist_ok=True); out=site+f'/images/capital/{d}.png'
fig.tight_layout(); fig.savefig(out); 
u=f'https://yuki-capital.com/images/capital/{d}.png'
open('/home/claude/work/img_1.txt','w').write(u+'\n'); print('graph OK',out,u)
