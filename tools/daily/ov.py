import json,re,sys,glob
P={p['n']:p['text'] for p in json.load(open('/home/claude/work/ja.json')) if not str(p['n']).startswith('N')}
WL=sorted(sys.argv[1:],key=len,reverse=True)
def _s(x):
    for w in WL: x=x.replace(w,'〓')
    return re.sub(r'[0-9][0-9,.%]*','#',x)
note=_s(''.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob('/home/claude/work/note*.md')))); tot=0
for n,t in P.items():
    for s in re.findall(r'[^。\n]+。?',_s(re.sub(r'https?://\S+|#\S+','',t))):
        h=[s[i:i+8] for i in range(len(s)-7) if s[i:i+8] in note]
        if h: tot+=1; print(n,s,'|',h[0])
print('一致文',tot)
