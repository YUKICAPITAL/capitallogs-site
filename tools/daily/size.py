# 使い方: python3 tools/size.py [フォルダ]（既定 proj/）。保存の前に実行。上限超過・整理線（90%）超えが1本でもあれば終了コード1。戻すのは80%まで（構造ルールB・対策234）
import os,re,sys
D=(sys.argv[1] if len(sys.argv)>1 else '/home/claude/work/proj').rstrip('/')+'/'
CAP={'00 SYSTEM':30,'00 起動パック':30,'01 COMMANDER':35,'01 WORKFLOW':80,'02 PORTFOLIO':100,'03 DIARY':55,'04 NEWS':85,'05 WRITER AGENT':75,'05 POST':135,'06 AUDIT':50,'10 MEMORY':110,'12 FEEDBACK LOG':125,'13 STRATEGY':85,'19 LOCALIZATION AGENT':80,'20 PERSONA LOG':200,'22 資本確定値ロク':115,'23 FORECAST LOG':125,'24 失敗台帳':115,'25 ファイル管理台帳':45,'26 PRODUCT':55,'28 TOOLS':32,'30 契約台帳':20,'31 SITE':25,'52 起動パック 詳細':31}
RULE={'00 SYSTEM','00 起動パック','01 COMMANDER','01 WORKFLOW','02 PORTFOLIO','04 NEWS','05 WRITER AGENT','06 AUDIT','19 LOCALIZATION AGENT','25 ファイル管理台帳','26 PRODUCT','28 TOOLS','30 契約台帳','31 SITE','52 起動パック 詳細'}
bad=0; tot=0
for f in sorted(os.listdir(D)):
    if not f.endswith('.md'): continue
    k=f[:-3]; b=os.path.getsize(D+f); tot+=b; kb=b/1024; c=CAP.get(k)
    if c is None: print(f'{k:22s} {kb:6.1f}KB  上限なし'); continue
    r=kb/c*100; st='上限超過' if kb>c else ('整理線超え' if r>90 else '')
    if st: st+=f'（80%まで {kb-c*0.8:.1f}KB 減らす）'
    note=''
    if k in RULE:
        s=open(D+f,encoding='utf-8').read()
        note=f'  経緯の注記{len(re.findall(r"20\d\d-\d\d-\d\d|失敗#\d+|本人(指示|発言)「",s))}'
    print(f'{k:22s} {kb:6.1f}KB／{c:3d}  {r:5.1f}%  {st}{note}')
    bad+=bool(st)
print(f'合計 {tot/1024:.0f}KB／{len([f for f in os.listdir(D) if f.endswith(".md")])}本　上限超過・整理線超え {bad}本')
sys.exit(1 if bad else 0)
