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
    # 12/29 #603 対策336：サイト記事ごとに「一次資料：N件」の行。5件未満なら「（不足・設計表で本人へ申告）」が要る（承認①の前に足りないことを見せる）
    _s=[x for x in re.findall(r'^## サイト.*?(?=^## |\Z)',s,re.M|re.S)]
    if len(_s)<2: return '#603 site_src.md に「## サイト1」「## サイト2」の節が無い'
    for _i,x in enumerate(_s,1):
        c=re.search(r'一次資料[：:]\s*(\d+)\s*件([^\n]*)',x)
        if not c: return f'#603 サイト{_i} に「一次資料：N件」の行が無い（会社・役所・取引所の発表だけを数える）'
        if int(c.group(1))<5 and '申告' not in c.group(2): return f'#603 サイト{_i} の一次資料が {c.group(1)} 件（5件以上。足りなければ「不足・設計表で本人へ申告」と書き、設計表の返信で伝える）'
    m=datetime.datetime.fromtimestamp(os.path.getmtime(path),datetime.timezone.utc)+datetime.timedelta(hours=9)
    if m.strftime('%Y-%m-%d')!=today: return 'site_src.md が当日の版ではない'
    return ''
_x=site_src_ng(W+'site_src.md',(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y-%m-%d'))
if _x: ng.append('#585 '+_x)
if ng: print('\n'.join('NG '+x for x in ng)); sys.exit('design NG（05 POST「■ 設計表」を開いて作り直す｜対策295）')
open(W+'design.ok','w').write(hashlib.sha256(t.encode()).hexdigest())
print(f'design OK 表2枚・14列・{N}行×2・40字以内・発見 A{ty.count("A")} B{ty.count("B")} C{ty.count("C")}・学びと持ち帰りの同文0 → design.ok')
