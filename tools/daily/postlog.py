import sys,os,json
# 12/19 シリーズ単独投稿の再発防止：IFTTT で出した1本ごとに必ずこれで記録する。
# 使い方：python3 tools/postlog.py <ja|en|zh> <番号> <run_id>
W='/home/claude/work/'
l,n,rid=sys.argv[1],sys.argv[2],sys.argv[3]
kind=[p.get('kind','') for p in json.load(open(W+'ja.json')) if str(p['n'])==n]
if kind and kind[0]=='シリーズ':
    sys.exit('STOP: #'+n+' はシリーズ。IFTTT で出してはいけない。今すぐ本人へ報告し（SendUserMessage）、本人の許可を得て削除→mk2/mkq で出し直す')
if n in ('N1','N2') and not os.path.exists(W+'note_pub_'+n+'.txt'):
    sys.exit('STOP: '+n+' を note の公開確認の前に出した。今すぐ本人へ報告する（対策276）')
if kind and kind[0]=='資本移動' and n=='1' and not os.path.exists(W+'img_1.txt'):
    sys.exit('STOP: 平日の #1 資本移動は推移グラフ画像つき（post_new_tweet_with_image）。画像なしで出したなら今すぐ本人へ報告する（対策279）')
if not os.path.exists(W+'tickets/'+l+'_'+n):
    sys.exit('STOP: '+l+' #'+n+' は arg.py で本文を取り出していない（切符が無い）。本文は arg.py の出力だけを使う。今すぐ本人へ報告する')
open(W+'runs_all.txt','a').write(l+' '+n+' '+rid+'\n'); print('記録',l,n,rid)
