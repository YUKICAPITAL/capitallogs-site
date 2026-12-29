# 対策338（12/29 本人「全部今後一度で一回でやれるように…後からやり直させたり修正する必要がないように」）
# 原稿の数字は、出す前に全部、資料へ戻れること。戻れない数字が1つでもあれば出せない（後から直さない）
# usage: facts.py src  … site_src.md の点検（設計表の前｜design_check.py が呼ぶ）
#        facts.py site … 当日のサイト記事2本（*_ja.py）の数字の照合（push の前｜ro.py site・arg.py S1/S2 が呼ぶ）
#        facts.py post … note 2本と X のニュース・トレンド（gate.py post が呼ぶ）
# 自分で計算した数字は work/calc.md に「式＝答え」で1行ずつ書く（例：1,491,934÷85,980＝17.35 → 約17倍）。「＝」の無い行は数えない
import re,os,sys,json,glob,datetime
W='/home/claude/work/'; S=W+'site/'
TODAY=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y-%m-%d')
def rd(f): return open(f,encoding='utf-8').read() if os.path.exists(f) else ''
def clean(t): return re.sub(r'(?<=\d)[,，](?=\d{3})','',re.sub(r'https?://[^\s）)」]+','',t))
def pool(t): return set(re.findall(r'\d+(?:\.\d+)?',clean(t)))
def nums(t):
    t=re.sub(r'\^\d+|225社|日経225|S&P\s?500|TOPIX\s?\d+','',clean(t)); o=[]
    for m in re.finditer(r'(?<![A-Za-z\d.])\d+(?:\.\d+)?',t):
        v=m.group(0); a=t[m.end():m.end()+1]
        if '.' not in v and int(v)<=12 and a not in ('%','％','倍','億','兆','万','円','ド','元'): continue   # 月・日・本数などの小さい数は数えない
        o.append(v)
    return o
def missing(text,src):
    P=pool(src); I={x.split('.')[0] for x in P if '.' in x}
    return sorted({n for n in nums(text) if n not in P and n not in I and n.rstrip('0').rstrip('.') not in P},key=float)
def calc():
    f=W+'calc.md'
    if not os.path.exists(f): return ''
    m=datetime.datetime.fromtimestamp(os.path.getmtime(f),datetime.timezone.utc)+datetime.timedelta(hours=9)
    return '\n'.join(l for l in rd(f).split('\n') if '＝' in l or '=' in l) if m.strftime('%Y-%m-%d')==TODAY else ''
def us_close(t,q): return bool(re.search(r'ダウ|ナスダック|S&P|NY株|米国株',t) and re.search(r'\d(?:\.\d+)?%(?:安|高|下げ|上げ)|ドル(?:安|高)',t)) and not re.search(r'終値確認：[^\n]*https?://',q)
def sections(s): return re.findall(r'^## サイト.*?(?=^## |\Z)',s,re.M|re.S)
def src_ng(s):
    ng=[]
    for i,x in enumerate(sections(s),1):
        for l in x.split('\n'):
            if re.search(r'未確認|未達|要確認|確かめられず|か不明|かは不明',l): ng.append(f'#607 サイト{i} に確かめていない行がある：{l.strip()[:50]}（調べ切るか、その話を使わない）')
        if re.search(r'法案|改正案|法律|改正法|規制案|関税',x) and not re.search(r'(法律|制度)の状態：[^\n]*20\d\d[^\n]*【一次】[^\n]*https?://|(法律|制度)の状態：[^\n]*【一次】[^\n]*https?://[^\n]*20\d\d',x):
            ng.append(f'#607 サイト{i} に法律・制度の話があるのに「法律の状態：成立・公布・施行の日【一次】URL」の行が無い（提出のままか、成立したかを役所の資料で当日に確かめる）')
        p=[l for l in x.split('\n') if '【一次】' in l and 'http' in l]
        n=[l for l in p if not re.search(r'開いた\s*\d{1,2}:\d{2}',l)]
        if n: ng.append(f'#606 サイト{i} の【一次】の {len(n)} 行に「開いた HH:MM」が無い（検索結果の要約だけで書かない。資料を開いて数字を見てから時刻を書く）')
    return ng
def articles(day=TODAY):
    o=[]
    for f in sorted(glob.glob(S+'*_ja.py')):
        t=rd(f)
        if f"date='{day}'" not in t: continue
        ns={}; exec(t,ns); o.append((os.path.basename(f)[:-6],ns['A']))
    return o
def body(A): return json.dumps({k:v for k,v in A.items() if k not in ('sources','slug','date','cats')},ensure_ascii=False)
def site_ng():
    s=rd(W+'site_src.md'); src='\n'.join(sections(s))+'\n'+calc(); ng=[]; a=articles()
    if len(a)<2: return [f'当日のサイト記事が {len(a)} 本（2本）']
    for n,A in a:
        m=missing(body(A),src)
        if m: ng.append(f'#606 {n}_ja.py の数字が資料にも計算にも無い：'+'、'.join(m)+'（site_src.md にある数字だけで書く。計算した数字は calc.md に式を書く。どちらにも無ければ原稿から消す）')
        for l in ('en','zh'):
            if not os.path.exists(S+f'{n}_{l}.py'): ng.append(f'{n}_{l}.py が無い')
    if os.path.exists(W+'s.json'):
        T='\n'.join(body(A) for _,A in a)
        for k,v in json.load(open(W+'s.json',encoding='utf-8')).items():
            m=missing(v['ja'],T)
            if m: ng.append(f'#606 告知 {k} の数字が記事に無い：'+'、'.join(m))
    return ng
def post_ng():
    src='\n'.join(rd(W+f) for f in ('src.md','site_src.md','q.md','q2.md','q3.md','rate.txt','trend_x.txt','fixed.json'))+'\n'+calc(); ng=[]
    for f in ('note1.md','note2.md'):
        m=missing(rd(W+f),src)
        if m: ng.append(f'#573 {f} の数字が資料にも計算にも無い：'+'、'.join(m))
    # 12/29 #608 対策340：米国株の値動きは終値の記事で確かめる（取引中の約4%安を、終値の話の中に書いた。終値は2.3%安）
    q=''.join(rd(W+f) for f in ('q.md','q2.md','q3.md','site_src.md','calc.md'))
    if os.path.exists(W+'ja.json') and any(us_close(p['text'],q) for p in json.load(open(W+'ja.json',encoding='utf-8')) if re.match('ニュース|トレンド',p.get('kind',''))): ng.append('#608 米国株の投稿があるのに「終値確認：銘柄と値 URL」の行が q2.md に無い（取引中の記事の値を終値として書かない）')
    if os.path.exists(W+'ja.json'):
        for p in json.load(open(W+'ja.json',encoding='utf-8')):
            if re.match(r'ニュース|トレンド',p.get('kind','')):
                m=missing(p['text'],src)
                if m: ng.append(f'#593 X #{p["n"]} の数字が資料にも計算にも無い：'+'、'.join(m))
    return ng
if __name__=='__main__':
    c=sys.argv[1]; ng={'src':lambda:src_ng(rd(W+'site_src.md')),'site':site_ng,'post':post_ng}[c]()
    if ng: print('\n'.join('NG '+x for x in ng)); sys.exit(f'facts {c} NG {len(ng)}')
    print(f'facts {c} OK')
