import re,json
U=C=None
def setrate(u,c):
    global U,C; U,C=u,c
def usd(y): return f"${round(y/U):,}"
def usdb(y):
    v=y/U
    return f"${v/1e9:,.2f} billion" if v>=1e9 else (f"${v/1e6:,.2f} million" if v>=1e6 else usd(y))
def _zh(v,unit='元'):
    if v>=1e8: return f"{v/1e8:,.2f}".rstrip('0').rstrip('.')+'亿'
    if v>=1e6: return f"{v/1e4:,.0f}万"
    return f"{round(v):,}"
def cnyp(y): return f"{round(y/U*C):,}元人民币（{round(y/U):,}美元）"
def cnyb(y): return f"约{_zh(y/U*C)}元人民币（约{_zh(y/U)}美元）"
JA_YEN=r'(?<![＝=])(?<!ドル)[0-9][0-9,.]*(?:万|億|兆)?[0-9,]*(?:万)?円(?![0-9]*銭)'
def ja_yen(path='/home/claude/work/ja.json'):
    out={}
    for p in json.load(open(path)):
        body='\n'.join(l for l in p['text'].split('\n') if not l.startswith(('#','http')))
        out[str(p['n'])]=bool(re.search(JA_YEN,body))
    return out
def dump(E,lang,rateline,path=None):
    jy=ja_yen(); out={}
    for k,v in E.items():
        k=str(k); v=v.rstrip()
        if (jy.get(k) or ('元人民币' in v)) and rateline not in v: v=v+'\n\n'+rateline
        out[k]=v
    path=path or f"/home/claude/work/{'en' if lang=='en' else 'cn'}.json"
    json.dump(out,open(path,'w'),ensure_ascii=False,indent=1); print(len(out),'本 →',path,'レート行',sum(rateline in v for v in out.values()))
