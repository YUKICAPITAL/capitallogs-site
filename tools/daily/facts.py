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
# 12/29 対策341：数字は資料にあっても、別の意味で使えば誤りになる。同じ文と資料の行に共通の語が1つも無い数字を「疑う行」として出し、
# 1つずつ資料の行と読み比べて work/weak.md に「ID：資料の何の数字か（8字以上）」を書くまで通さない。原稿を直すと ID が変わり、読み直しになる
def grams(t):
    o=set()
    for w in re.findall(r'[一-龥々]{2,}|[ァ-ヴー]{3,}|[A-Za-z]{3,}',t): o|={w[i:i+2] for i in range(len(w)-1)} if re.match('[一-龥]',w) else {w}
    return o
def weak(name,text,src):
    import hashlib
    L=[(l.strip(),pool(l),grams(l)) for l in src.split('\n') if l.strip()]; o=[]
    for s in re.split(r'(?<=[。】|])|\n',re.sub(r'https?://\S+|#\S+','',text)):
        g=grams(s)
        for n in sorted(set(nums(s))):
            if re.search(r'(?<![\d.])'+re.escape(n)+r'(日|月|年)',clean(s)): continue
            c=[(l,h) for l,P,h in L if n in P or n in {x.split('.')[0] for x in P if '.' in x}]
            if c and not any(h&g for _,h in c): o.append((name+'-'+n+'-'+hashlib.sha256(s.strip().encode()).hexdigest()[:4],s.strip(),c[0][0]))
    return o
def weak_ng(rows):
    W_=dict(re.findall(r'^(\S+?)：(.{8,})$',rd(W+'weak.md'),re.M)); miss=[r for r in rows if r[0] not in W_]
    return ['#608 疑う行（資料の行と読み比べ、weak.md に「ID：資料の何の数字か」を書く。意味が違えば原稿を直す）\n'+'\n'.join(f'   {i}\n     原稿：{s[:90]}\n     資料：{l[:140]}' for i,s,l in miss)] if miss else []
# 日英中の％が同じか（日本語の「N割」は N0％ と見る）
def pct(t):
    t=clean(t); return set(re.findall(r'\d+(?:\.\d+)?(?=\s?[%％])',t))|{str(int(x)*10) for x in re.findall(r'(\d)割',t)}|{str(int(x)*10) for x in re.findall(r'(\d)成',t)}
def lang_ng(name,ja,ot,l):
    d=pct(ja)^pct(ot); return [f'#221 {name} の {l} で％が日本語と違う：'+'、'.join(sorted(d))] if d else []
def us_close(t,q): return bool(re.search(r'ダウ|ナスダック|S&P|NY株|米国株',t) and re.search(r'\d(?:\.\d+)?%(?:安|高|下げ|上げ)|ドル(?:安|高)',t)) and not re.search(r'終値確認：[^\n]*https?://',q)
# 12/31 対策342（本人「二度と、訂正をつける必要がないように」）：過去の出来事の日付は、起こした側（役所・会社）の資料で日を確かめた行が無いと出せない
# 実物：「12月2日の日米協調介入」。報道の「7月31日の日米協調介入以来の160円台後半」を読み違え、12/17・12/18 の投稿と note に出した。財務省の公表では 7/30・7/31・8/3
# 書き方（site_src.md・q2.md・q3.md のどれか）：日付確認：協調介入 7月31日【一次】https://… 開いた 15:20（語は原稿と同じに書く。単独の介入の行では「協調介入」は通らない）
EVENT=r'協調介入|為替介入|介入|利上げ|利下げ|可決|施行|破綻|上場廃止|経営破綻|リコール|停戦|辞任'
# 対策344（12/31 本人「二度と訂正を出さなくていいように」）：確かめた日付の台帳 event_dates.txt と違う日付は、確かめた行があっても止める（例外は「台帳外：理由」を同じ行に書く）
# 介入は「昨日・今日・介入からN週間」のように日付の無い書き方でも、確かめた行が要る
def ledger():
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'event_dates.txt')
    return {x[0]:x[1].split('、') for x in (l.split('｜') for l in rd(f).split('\n') if l and not l.startswith('#')) if len(x)>2}
def event_ng(name,text,src):
    o=[]; L=ledger()
    for s in re.split(r'(?<=[。】])|\n',re.sub(r'https?://\S+|#\S+','',text)):
        w=re.findall(EVENT,s); ds=re.findall(r'(?<!\d)(\d{1,2}月\d{1,2}日)',s)
        ds+=[f'{int(m)}月{int(d)}日' for m,d in re.findall(r'(?<![\d/.])(1[0-2]|[1-9])/(3[01]|[12]\d|[1-9])(?![\d/%])',s)] if w else []
        if w and not ds and re.search(r'介入(?:を実施|をした|した|に踏み切|に入った|が入っ|が行われ|があった)',s): ds=re.findall(r'今日|昨日|昨夜|今朝|先週|今週',s)
        if w and not ds: ds=re.findall(r'介入から(?:約)?\d+(?:日|週間|か月)',s)
        if not w or not ds: continue
        for d in dict.fromkeys(ds):
            ok=[l for l in src.split('\n') if l.strip().lstrip('- ').startswith('日付確認：') and re.search(r'(?<!\d)'+re.escape(d),l) and any(x in l for x in w) and '【一次】' in l and 'http' in l and re.search(r'開いた\s*\d{1,2}:\d{2}',l)]
            if not ok:
                o.append(f'#614 {name}「{s.strip()[:40]}」の {d} を確かめた行が無い（起こした側の資料を開き、「日付確認：{w[0]} {d}【一次】URL 開いた HH:MM」を書く。確かめられなければ日付ごと消す）'); continue
            bad=[x for x in dict.fromkeys(w) if x in L and re.fullmatch(r'\d{1,2}月\d{1,2}日',d) and d not in L[x]]
            if bad and not any('台帳外：' in l for l in ok): o.append(f'#614 {name}「{s.strip()[:40]}」の {bad[0]} {d} は、確かめた日付の台帳（{"・".join(L[bad[0]])}）に無い。新しい出来事なら event_dates.txt に足す。出来事の日でないなら確かめた行に「台帳外：理由」を書く')
    return o
# 対策344：日本語と英語・中国語で「月日」が違えば止める（訳のときの写し間違い）
MON={m:i+1 for i,m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
def md(t,l):
    t=re.sub(r'https?://\S+|#\S+','',t)
    if l=='en': return {(MON[m[:3].lower()],int(d)) for m,d in re.findall(r'\b((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*)\.? (\d{1,2})(?!\d|,?\d)',t)}
    return {(int(m),int(d)) for m,d in re.findall(r'(?<!\d)(\d{1,2})月(\d{1,2})[日号]',t)}
def date_ng(name,ja,ot,l):
    ot=re.sub(r'(?m)^(?:Rate|汇率)[：:].*$','',ot); a,b=md(ja,'ja'),md(ot,l)
    a|={(int(m),int(d)) for m,d in re.findall(r'(?<![\d/])(\d{1,2})/(\d{1,2})(?![\d/])',ja)}; day={int(x) for x in re.findall(r'(?<![\d月])(\d{1,2})日',ja)}
    a|={(int(m),int(d)) for m,d in re.findall(r'(\d{1,2})月(\d{1,2})[〜～・、-]\d{1,2}日',ja)}; import datetime as D_
    if re.search(r'昨日|昨夜|今日|今朝|今夜|明日|前日|おととい',ja): a|={(x.month,x.day) for x in (datetime.date.fromisoformat(TODAY)+D_.timedelta(days=i) for i in (-2,-1,0,1))}
    d=[x for x in b if x not in a and x[1] not in day]
    return [f'#614 {name} の {l} に、日本語に無い月日がある：'+'、'.join(f'{m}月{x}日' for m,x in sorted(d))] if d else []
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
        ng+=weak_ng(weak(n,body(A),src))
        ng+=event_ng(n,re.sub(r'", "','\n',body(A)),s)
        for l in ('en','zh'):
            if not os.path.exists(S+f'{n}_{l}.py'): ng.append(f'{n}_{l}.py が無い'); continue
            ns={}; exec(rd(S+f'{n}_{l}.py'),ns); ng+=lang_ng(n,body(A),body(ns['A']),l)+date_ng(n,body(A),body(ns['A']),l)
    if os.path.exists(W+'s.json'):
        T='\n'.join(body(A) for _,A in a)
        for k,v in json.load(open(W+'s.json',encoding='utf-8')).items():
            m=missing(v['ja'],T)
            if m: ng.append(f'#606 告知 {k} の数字が記事に無い：'+'、'.join(m))
    return ng
def post_ng(only=None):
    src='\n'.join(rd(W+f) for f in ('src.md','site_src.md','q.md','q2.md','q3.md','rate.txt','trend_x.txt','fixed.json'))+'\n'+calc(); ng=[]
    for f in ('note1.md','note2.md'):
        if only and f!=only: continue
        m=missing(rd(W+f),src)
        if m: ng.append(f'#573 {f} の数字が資料にも計算にも無い：'+'、'.join(m))
        if not only or f==only: ng+=weak_ng(weak(f[:5],rd(W+f),src))
        if not only or f==only: ng+=event_ng(f,rd(W+f),src)
    if only: return ng
    # 12/29 #608 対策340：米国株の値動きは終値の記事で確かめる（取引中の約4%安を、終値の話の中に書いた。終値は2.3%安）
    q=''.join(rd(W+f) for f in ('q.md','q2.md','q3.md','site_src.md','calc.md'))
    if os.path.exists(W+'ja.json') and any(us_close(p['text'],q) for p in json.load(open(W+'ja.json',encoding='utf-8')) if re.match('ニュース|トレンド',p.get('kind',''))): ng.append('#608 米国株の投稿があるのに「終値確認：銘柄と値 URL」の行が q2.md に無い（取引中の記事の値を終値として書かない）')
    if os.path.exists(W+'ja.json'):
        for p in json.load(open(W+'ja.json',encoding='utf-8')):
            ng+=event_ng('X #'+str(p['n']),p['text'],src)
            if re.match(r'ニュース|トレンド',p.get('kind','')):
                m=missing(p['text'],src)
                if m: ng.append(f'#593 X #{p["n"]} の数字が資料にも計算にも無い：'+'、'.join(m))
                ng+=weak_ng(weak('X'+str(p['n']),p['text'],src))
            for fl,l in (('en.json','en'),('cn.json','zh')):
                d=json.load(open(W+fl,encoding='utf-8')) if os.path.exists(W+fl) else {}
                if str(p['n']) in d: ng+=lang_ng('X #'+str(p['n']),p['text'],d[str(p['n'])],l)+date_ng('X #'+str(p['n']),p['text'],d[str(p['n'])],l)
    return ng
if __name__=='__main__':
    c=sys.argv[1]; ng={'src':lambda:src_ng(rd(W+'site_src.md')),'site':site_ng,'post':post_ng,'note':lambda:post_ng(os.path.basename(sys.argv[2])),'push':lambda:site_ng() if os.path.exists(W+'site_src.md') and articles() else []}[c]()
    if ng: print('\n'.join('NG '+x for x in ng)); sys.exit(f'facts {c} NG {len(ng)}')
    print(f'facts {c} OK')
