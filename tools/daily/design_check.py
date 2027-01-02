# 対策295：設計表は 05 POST「■ 設計表」の形（14列・表A／表B・8点申告）。通れば work/design.ok。gate.py post は design.ok が無い・design.md と指紋が違うと止まる（24 #502）
# usage: python3 tools/design_check.py <本数>   （work/design.md に表A・表B を書いてから。送るのはこの出力の8点申告を1行目に置いた design.md）
import sys,re,hashlib
W='/home/claude/work/'; N=int(sys.argv[1])
A=['#','種別','仮タイトル','主張（1行）','フック','狙う読後感','発見']
B=['#','賢い読者の持ち帰り','学び','出典','本日ここだけで使うキーフレーズ','属性','消費素材','積むブランド資産']
t=open(W+'design.md',encoding='utf-8').read(); ng=[]
if '```' in t: ng.append('コードブロックに入れている（マークダウンの表で出す）')
tables=[];cur=[]
for l in t.split('\n'):
    if l.strip().startswith('|'): cur.append([c.strip() for c in l.strip().strip('|').split('|')])
    elif cur: tables.append(cur); cur=[]
if cur: tables.append(cur)
if len(tables)!=2: ng.append(f'表の枚数 {len(tables)}（2枚）')
def hd(h,want,nm):
    hh=[re.sub(r'（.*?）|\(.*?\)','',x).strip() for x in h]; ww=[re.sub(r'（.*?）|\(.*?\)','',x).strip() for x in want]
    AL={'狙う読後感':'読後感','本日ここだけで使うキーフレーズ':'キーフレーズ','積むブランド資産':'ブランド','賢い読者の持ち帰り':'持ち帰り'}
    ok=len(hh)==len(ww) and all(a==b or AL.get(b)==a for a,b in zip(hh,ww))
    if not ok: ng.append(f'{nm} の列 {hh} ≠ {ww}')
rows={}
for i,(tb,want,nm) in enumerate(zip(tables,(A,B),('表A','表B'))):
    hd(tb[0],want,nm); body=[r for r in tb[2:] if any(r)]
    if len(body)!=N: ng.append(f'{nm} の行数 {len(body)}（本数 {N}）')
    rows[nm]=body
    for r in body:
        for c in r:
            if len(c)>40: ng.append(f'{nm} #{r[0]} 40字超のセル（{len(c)}字）')
        if any(not c or c in('—','-') and want[j] not in('属性',) for j,c in enumerate(r) if j<len(want) and want[j] in('発見','学び','賢い読者の持ち帰り','積むブランド資産')): ng.append(f'{nm} #{r[0]} 発見・学び・持ち帰り・ブランド資産の空欄')
if 'rows' and '表B' in rows:
    for r in rows['表B']:
        if len(r)>2 and r[1]==r[2]: ng.append(f'表B #{r[0]} 学び＝持ち帰り（同文）')
if '表A' in rows:
    ty=[re.match(r'[ABC]',r[6]).group(0) if len(r)>6 and re.match(r'[ABC]',r[6]) else '?' for r in rows['表A']]
    cap=-(-N//3)
    for k in 'ABC':
        if ty.count(k)>cap: ng.append(f'発見の型{k} {ty.count(k)}本（上限 {cap}）')
    if '?' in ty: ng.append('発見の型（A／B／C）が書いていない行がある')
if not re.search(r'U1',t): ng.append('URL の一覧（U1〜）が表の外に無い')
import datetime,os
# 12/25 #585 対策329：サイト2本の資料（出典 URL 10件以上・当日の版）がそろうまで設計表を通さない（承認①の後に集めない）
def site_src_ng(path,today):
    if not os.path.exists(path): return 'site_src.md が無い（サイト2本の資料を承認①の前に集める）'
    s=open(path,encoding='utf-8').read(); n=len(set(re.findall(r'https?://[^\s）)」]+',s)))
    if n<10: return f'site_src.md の出典 URL が {n} 件（2本で10件以上）'
    # 12/27 #594 対策334：note 2本の出典も承認①の前に。「## note」の節に URL 2件以上
    _n=re.search(r'^##[^\n]*note.*?(?=^## |\Z)',s,re.M|re.S|re.I)
    if not _n or len(set(re.findall(r'https?://[^\s）)」]+',_n.group(0))))<2: return '#594 site_src.md に「## note」の節（note 2本で使う事実と出典 URL 2件以上）が無い'
    # 12/29 #603・#606 対策336・337：サイト記事ごとに、一次資料の URL を5件以上（【一次】を付けた行だけを数える・報道／ブログ／集計サイトは数えない）。足りないまま進む抜け道は無い＝題材を替えるか集め直す（本人 12/29「最初からそうならないように」）
    _s=[x for x in re.findall(r'^## サイト.*?(?=^## |\Z)',s,re.M|re.S)]
    if len(_s)<2: return '#603 site_src.md に「## サイト1」「## サイト2」の節が無い'
    _ng=re.compile(r'news|blog|note\.com|moomoo|minkabu|kabutan|yahoo|biggo|nikkei|toyokeizai|reuters|bloomberg|coinpost|crypto-times|prtimes|wikipedia|substack|medium\.com|gulfnews|investing|cnbc|jiji|zaikei',re.I)
    for _i,x in enumerate(_s,1):
        u={k for l in x.split('\n') if '【一次】' in l for k in re.findall(r'https?://[^\s）)」]+',l) if not _ng.search(k.split('/')[2])}
        if len(u)<5: return f'#603 サイト{_i} の【一次】の URL が {len(u)} 件（5件以上。会社・役所・取引所・公的機関の発表だけ）。集め直すか題材を替える'
        if not [l for l in x.split('\n') if '題の数字' in l and '【一次】' in l and re.search(r'https?://',l)]: return f'#606 サイト{_i} に「題の数字：…【一次】URL」の行が無い（題と結論に使う数字は一次資料で確かめる）'
    m=datetime.datetime.fromtimestamp(os.path.getmtime(path),datetime.timezone.utc)+datetime.timedelta(hours=9)
    if m.strftime('%Y-%m-%d')!=today: return 'site_src.md が当日の版ではない'
    return ''
_x=site_src_ng(W+'site_src.md',(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y-%m-%d'))
if _x: ng.append('#585 '+_x)
# 2027-01-02 #618 対策345：承認①の後に許可の確認で止まらないよう、後で使う画面を全部、本人がいる間に一度ずつ開いて動かしておく
def preflight_ng(path,today):
    if not os.path.exists(path): return 'preflight.txt が無い（承認①の後に使う画面を、設計表の前に一度ずつ開いておく）'
    L=open(path,encoding='utf-8').read().strip().split('\n')
    if today not in L[0]: return 'preflight.txt の1行目が当日の日付ではない'
    miss=[h for h in ('x.com','note.com','yuki-capital.com','search.google.com','git push') if not any(l.startswith(h+' OK') and re.search(r'[0-9]{1,2}:[0-9]{2}',l) for l in L[1:])]
    return '先に動かしていないもの：'+'・'.join(miss) if miss else ''
_p=preflight_ng(W+'preflight.txt',(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y-%m-%d'))
if _p: ng.append('#618 '+_p)
# 12/29 #606・#607 対策338：確かめていない行・法律の状態・開いた時刻
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import facts as _fc
if os.path.exists(W+'site_src.md'): ng+=_fc.src_ng(open(W+'site_src.md',encoding='utf-8').read())
if ng: print('\n'.join('NG '+x for x in ng)); sys.exit('design NG（05 POST「■ 設計表」を開いて作り直す｜対策295）')
open(W+'design.ok','w').write(hashlib.sha256(t.encode()).hexdigest())
print(f'design OK 表2枚・14列・{N}行×2・40字以内・発見 A{ty.count("A")} B{ty.count("B")} C{ty.count("C")}・学びと持ち帰りの同文0 → design.ok')
