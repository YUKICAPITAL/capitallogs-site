# 使い方: python3 tools/fix.py <預り資産CSV>（22 は proj/ から自動で読む）
# 出力: 確定値・前日比・内訳・要因分解・検算 → fixed.json
# キャッシュ＝MRF/お預り金＋お預り金（米ドル）の円評価額
import csv,re,sys,json
P22='/home/claude/work/proj/22 資本確定値ロク.md'
rows=list(csv.reader(open(sys.argv[1],encoding='utf-8-sig')))
mrf=None; usdc=0; usdc_usd=0.0; usdc_rate=None
for r in rows[:12]:
    if r and r[0].startswith('MRF'): mrf=int(r[3] or r[1]); unset=r[2] or '0'
    if r and r[0].startswith('お預り金（米ドル）'): usdc=int(r[3] or 0); usdc_usd=float(r[1] or 0); usdc_rate=float(r[4]) if r[4] else None
hi=[i for i,r in enumerate(rows) if r and r[0]=='商品'][0]; H={h:i for i,h in enumerate(rows[hi])}
K=('株式','投信','外株','外投'); tot=dict.fromkeys(K,0); cost=dict.fromkeys(K,0); usd=0.0; rate=None; kj=set(); dom=0.0
for r in rows[hi+1:]:
    if not r or r[0] not in K: continue
    ev=int(r[H['評価額（円）']]); tot[r[0]]+=ev; c0=r[H['取得金額（円）']]
    if not c0: print('★取得金額が空欄（取得は「買付単価×株数×取得為替」で概算して足す）:',r[3][:20])
    cost[r[0]]+=int(c0 or 0)
    if r[0]=='株式' and r[H['前日比']]: dom+=int(r[H['保有数量']])*float(r[H['前日比']])
    if r[0]=='外株': usd+=float(r[H['外貨評価額']]); rate=float(r[H['評価レート']]); kj.add(r[H['基準日']])
    print(r[0],r[3][:12],r[H['保有数量']],r[H['現在値']] or r[H['参考時価']],r[H['前日比']],ev,r[H['評価損益（円）']],r[H['基準日']])
t22=open(P22,encoding='utf-8').read()
ts=re.findall(r'^(2026-\d\d-\d\d)｜([\d,]+)｜',t22,re.M); pd,pv=max(ts); prev=int(pv.replace(',',''))
blk=re.search(r'^# (2026-\d\d-\d\d)（.）｜確定値(.*?)(?=^# 20)',t22,re.M|re.S); b=blk.group(2)
def g(lab):
    m=re.search(lab+r'\s+([\d,]+)円',b); return int(m.group(1).replace(',','')) if m else 0
pc={'株式':g('国内株'),'投信':g('投資信託'),'外株':g('外国株'),'外投':g('外貨MMF')}
pusdc=g(r'お預り金（米ドル）')
m=re.search(r'ドル建て [\d,.]+ → ([\d,.]+)ドル',b); pu=float(m.group(1).replace(',','')) if m else None
m=re.search(r'評価レート [\d.]+→([\d.]+)',b); pr=float(m.group(1)) if m else None
cash=mrf+usdc; T=sum(tot.values())+cash; C=sum(cost.values()); U=T-cash-C; d=T-prev
dd={k:tot[k]-pc[k] for k in K}; dd['米ドル預り']=usdc-pusdc
out=dict(date_prev=pd,prev=prev,total=T,diff=d,diff_pct=round(d/prev*100,2),cost=C,unreal=U,unreal_pct=round(U/C*100,2),
 mrf=mrf,usd_cash=[usdc,usdc_usd,usdc_rate],cash=cash,unsettled=unset,cash_pct=round(cash/T*100,2),cls={k:[tot[k],round(tot[k]/T*100,2),dd[k]] for k in K},
 usd=usd,rate=rate,kijun=sorted(kj),dom_disp=round(dom),dom_rec=dd['株式'],
 price=round((usd-pu)*pr) if pu else None,fx=round(usd*(rate-pr)) if pu else None,prev_usd=pu,prev_rate=pr)
chk={'配分合計＝総資産':sum(tot.values())+cash==T,'内訳合計＝前日比':sum(dd.values())==d,'取得＋含み益＋現金＝総資産':C+U+cash==T,
 '比率合計100':abs(sum(v[1] for v in out['cls'].values())+out['cash_pct']-100)<0.05}
out['check']=chk
print(json.dumps(out,ensure_ascii=False,indent=1))
json.dump(out,open('/home/claude/work/fixed.json','w'),ensure_ascii=False,indent=1)
