import re,json,sys
sys.path.insert(0,'/home/claude/work/tools'); from conv import ja_yen
lang=sys.argv[1]; path='/home/claude/work/'+('en.json' if lang=='en' else 'cn.json')
import os
_P19='/home/claude/work/proj/19 LOCALIZATION AGENT.md'
if os.path.exists(_P19):
    src=open(_P19,encoding='utf-8').read(); code=re.search(r"```python\n(import re, json.*?)```",src,re.S).group(1)
else:
    code=open('/home/claude/work/tools/scan_rules.py',encoding='utf-8').read(); print('★proj/19 が無いので tools/scan_rules.py（写し）で走査（対策288）')
g={}; exec(code,g)
ja=json.load(open('/home/claude/work/ja.json'))
REVJ=[r'ではなく',r'ではない。[^。]*だ。',r'じゃなくて']
ja_inv={str(p['n']):sum(len(re.findall(r,p['text'])) for r in REVJ) for p in ja}
ja_lim={str(p['n']):len(re.findall(g['LIM_JA'],p['text'])) for p in ja}
bad=g['scan_foreign'](path,lang,ja_inv,ja_lim)
posts=json.load(open(path)); jy=ja_yen(); extra=0; pos=0
YW=r'(?i)(hundreds|tens|millions|billions|trillions) of (millions of )?yen|yen-denominated|(?<![\d,.])\s(million|billion|trillion) yen|(?<![\d,.])(亿|万)日元|[数几上]亿日元'
def xl(s): s=re.sub(r'https?://\S+','U'*23,s); return sum(1 if ord(c)<128 else 2 for c in s)
for n,s in posts.items():
    tl=[l for l in s.split('\n') if l.startswith('#')]; ntag=len(re.findall(r'#\S+',tl[-1])) if tl else 0
    has_rate=any(l.startswith(('Rate:','汇率：')) for l in s.split('\n'))
    ng=[]
    if jy.get(n) and not has_rate: ng.append('レート行なし（日本語版に円建て金額あり）')
    if xl(s)>3600: ng.append(f'X換算{xl(s)}')
    if ntag<6: ng.append(f'タグ{ntag}')
    ng+=['料理名:'+w for w in ('shumai','spring roll','sweet and sour','rice noodle','zha cai','century egg','dim sum','烧卖','春卷','咕咾肉','米粉','榨菜','皮蛋','点心','char siu','叉烧') if w in s.lower()]
    ng+=['円の言い換え:'+m.group(0) for m in re.finditer(YW,s)]
    if not n.startswith('N') and re.search(r'note\.com|ift\.tt',s): ng.append('告知N以外に note のリンク（対策277）')
    if ng: extra+=1; print('#'+n,ng)
    head=''.join(re.split(r'(?<=[.?!。？！])\s*',s.split('\n\n',1)[1])[:2])
    if n!='1' and re.search(r'(I live in|here in|from inside|from|watching from|in) (Japan|Tokyo)|我住在日本|我在日本|在日本|从日本|身在东京|在东京',head,re.I): pos+=1
print(f'追加判定の違反 {extra}本／立ち位置 {pos}/{len(posts)-1}（資本移動を除く）／合計の違反 {bad+extra}本')
