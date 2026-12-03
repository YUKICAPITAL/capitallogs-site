import json,sys
l,n=sys.argv[1],sys.argv[2]
if l=='ja': t=[p['text'] for p in json.load(open('/home/claude/work/ja.json')) if str(p['n'])==n][0]
else: t=json.load(open('/home/claude/work/'+('en.json' if l=='en' else 'cn.json')))[n]
print(json.dumps(t))
