import json,sys,os
l,n=sys.argv[1],sys.argv[2]
# 対策276：note告知は公開確認の記録が無ければ出さない（24 #464・#472）
if l=='ja' and n in ('N1','N2'):
    f='/home/claude/work/note_pub_'+n+'.txt'
    if n=='N1' and not os.path.exists(f):
        sys.exit('STOP: N1 は note 1本目の公開を Chrome で確かめ、'+f+' に「HH:MM 題」を書いてから（対策276）')
if l=='ja': t=[p['text'] for p in json.load(open('/home/claude/work/ja.json')) if str(p['n'])==n][0]
else: t=json.load(open('/home/claude/work/'+('en.json' if l=='en' else 'cn.json')))[n]
# 対策259：中国語の「约」の重なりを止める（24 #474）
import re
if l=='zh' and re.search(r'约[为合]?约|超过约|约为约',t): sys.exit('STOP: 约の重なり（#474）')
print(json.dumps(t))
