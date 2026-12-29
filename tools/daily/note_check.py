# 対策257：note の下書き保存の前の自己判定（26 PRODUCT 0章・52 ■3）
# usage: python3 tools/note_check.py work/note1.md → 全部 OK でなければ終了コード1
import re,sys
t=open(sys.argv[1],encoding='utf-8').read(); body=re.sub(r'^TITLE:.*\n','',t)
lines=t.strip().split('\n'); mag=t.split('同じマガジンの記事')[-1] if '同じマガジンの記事' in t else ''
C=[('字数 2,500〜3,000',2500<=len(body)<=3000,len(body)),('見出し 5〜7',5<=len(re.findall(r'^## ',t,re.M))<=7,len(re.findall(r'^## ',t,re.M))),
   ('この記事で分かること 3行','この記事で分かること' in t and len(re.findall(r'^・',t.split('この記事で分かること')[1].split('##')[0],re.M))==3,''),
   ('表',bool(re.search(r'^\|.*\|',t,re.M)),''),('太字の一文',len(re.findall(r'\*\*[^*]+\*\*',t))>=1,''),
   ('タグ6（最終行）',len(re.findall(r'#\S+',lines[-1]))>=6,len(re.findall(r'#\S+',lines[-1]))),
   ('X への導線','x.com/capitallogs' in t or 'twitter.com/capitallogs' in t or '@capitallogs' in t,''),
   ('同じマガジンの記事 2本',len(re.findall(r'note\.com/\S+/n/n\w+',mag))>=2,len(re.findall(r'note\.com/\S+/n/n\w+',mag))),
   ('時系列の書き出し 0',not re.search(r'^(\d+時|朝|その後|それから)',body,re.M),''),
   # 12/7 継続事項311：株価チャートの埋め込み（$TICKER か ^コード の単独行）1〜2個
   ('株価チャート 1〜2',1<=len(re.findall(r'^(\$[A-Z.]{1,6}|\^[0-9A-Z]{3,5})\s*$',t,re.M))<=2,len(re.findall(r'^(\$[A-Z.]{1,6}|\^[0-9A-Z]{3,5})\s*$',t,re.M))),
   # 対策303：note も「だ・である」。敬体（です・ます）0件。免責の定型文だけは除く（24 #521・12/6 の note 2本が敬体だった）
   ('敬体 0（だ・である）',not re.findall(r'(です|ます|でした|ました|ません|でしょう)[。」）]',body.replace('本記事は筆者自身の記録であり、投資助言ではありません。投資判断はご自身の責任で行ってください。','')),len(re.findall(r'(です|ます|でした|ました|ません|でしょう)[。」）]',body.replace('本記事は筆者自身の記録であり、投資助言ではありません。投資判断はご自身の責任で行ってください。',''))))]
# 12/29 対策341：note の数字も、保存と予約の前に資料と照らす（gate.py post は note の予約の後なので、ここで止める）
import os,subprocess
if os.path.basename(sys.argv[1]) in ('note1.md','note2.md') and os.path.exists('/home/claude/work/src.md'):
    _r=subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'facts.py'),'note',sys.argv[1]],capture_output=True,text=True)
    C.append(('数字の照合（facts.py）',_r.returncode==0,'' if _r.returncode==0 else '\n'+_r.stdout))
for k,ok,v in C: print(('OK ' if ok else 'NG ')+k,v)
ng=sum(not ok for _,ok,_ in C); print('note_check NG',ng); sys.exit(1 if ng else 0)
