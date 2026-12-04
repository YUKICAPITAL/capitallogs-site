# 英中の目視（③の固定の前だけ｜対策225）。④の投稿中は使わない。投稿の引数は nx.sh（arg.py）の出力だけ（24 #484）
# usage: python3 tools/view.py en|zh [N]
import json,sys
l=sys.argv[1]; P=json.load(open('/home/claude/work/'+('en.json' if l=='en' else 'cn.json')))
if __import__('os').path.exists('/home/claude/work/posting.lock'): sys.exit('STOP: 投稿中（posting.lock）は view.py を使わない。nx.sh の出力だけ（#484）')
for n,s in P.items():
    if len(sys.argv)<3 or sys.argv[2]==str(n): print('=== #'+str(n)); print(s)
