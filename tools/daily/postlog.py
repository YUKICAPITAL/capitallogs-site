import sys,os,json
# 12/19 シリーズ単独投稿の再発防止：IFTTT で出した1本ごとに必ずこれで記録する。
# 使い方：python3 tools/postlog.py <ja|en|zh> <番号> <run_id>
W='/home/claude/work/'
l,n,rid=sys.argv[1],sys.argv[2],sys.argv[3]
kind=[p.get('kind','') for p in json.load(open(W+'ja.json')) if str(p['n'])==n]
if kind and kind[0]=='シリーズ':
    sys.exit('STOP: #'+n+' はシリーズ。IFTTT で出してはいけない。今すぐ本人へ報告し（SendUserMessage）、本人の許可を得て削除→mk2/mkq で出し直す')
if not os.path.exists(W+'tickets/'+l+'_'+n):
    sys.exit('STOP: '+l+' #'+n+' は arg.py で本文を取り出していない（切符が無い）。本文は arg.py の出力だけを使う。今すぐ本人へ報告する')
open(W+'runs_all.txt','a').write(l+' '+n+' '+rid+'\n'); print('記録',l,n,rid)
