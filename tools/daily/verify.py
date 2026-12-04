# 使い方: python3 tools/verify.py ja|en|zh
# 会話記録（全 jsonl）の run_action の tweet と run_id を、ファイルの本文と == で照合し、runs_<言語>.txt に足す（既にある行は消さない＝会話の圧縮の後も残る）
import json,glob,os,sys
L=sys.argv[1]; ACC={'ja':460188830,'en':460188341,'zh':460188527}[L]
src={'ja':'ja.json','en':'en.json','zh':'cn.json'}[L]; P=json.load(open('/home/claude/work/'+src))
want={str(p['n']):p['text'] for p in P} if isinstance(P,list) else {str(k):v for k,v in P.items()}
calls={}; rid={}
for line in (l for f in sorted(glob.glob('/root/.claude/projects/-home-claude/**/*.jsonl',recursive=True),key=os.path.getmtime) for l in open(f)):
    try: d=json.loads(line)
    except: continue
    c=d.get('message',{}).get('content')
    if not isinstance(c,list): continue
    for x in c:
        if x.get('type')=='tool_use' and x.get('name','').endswith('run_action') and x['input'].get('account_id')==ACC:
            calls[x['id']]=x['input']['fields'].get('tweet')
        if x.get('type')=='tool_result' and x.get('tool_use_id') in calls:
            cc=x.get('content'); t=cc if isinstance(cc,str) else ''.join(y.get('text','') for y in cc if isinstance(y,dict))
            try: rid[x['tool_use_id']]=json.loads(t).get('run_id')
            except: rid[x['tool_use_id']]=None
inv={v:k for k,v in want.items()}; got={}; stray=0
for i,t in calls.items():
    n=inv.get(t)
    if n: got[n]=rid.get(i)
    else: stray+=1
RP=f'/home/claude/work/runs_{L}.txt'; old=dict(x.split(' ',1) for x in open(RP).read().split('\n') if ' ' in x) if os.path.exists(RP) else {}
for n,v in old.items(): got.setdefault(n,v)
lines=[f"{n} {got[n]}" for n in sorted(got,key=lambda x:(not x.isdigit(),int(x) if x.isdigit() else 0,x))]  # S・N など数字でない番号も並べる（11/07）
open(RP,'w').write('\n'.join(lines)+'\n')
miss=[n for n in want if n not in got]
print(f'{L}: 送信{len(calls)} 一致{len(got)}/{len(want)} 不一致の送信{stray} 未送信{miss} → runs_{L}.txt')
