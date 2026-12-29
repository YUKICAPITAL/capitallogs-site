# 対策287：工程の関所。通らなければ次の工程の道具が動かない
# usage: python3 tools/gate.py post   → ③の出口。通れば work/gate_post.ok（3つの json の指紋）。arg.py はこれが無い・指紋が違うと止まる
#        python3 tools/gate.py report → 報告の前。ro.py check の残りが work/report.md の「できなかったこと」に全部あり、jcheck 0件、最終行が「？」
import json,os,re,sys,hashlib,subprocess
W='/home/claude/work/'; T=W+'tools/'
def sh(c): r=subprocess.run(c,shell=True,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
def fp(): return hashlib.sha256(b''.join(open(W+f,'rb').read() for f in ('ja.json','en.json','cn.json'))).hexdigest()
ng=[]
if sys.argv[1]=='post':
    c,o=sh(f'python3 {T}selfcheck.py posts --fix'); print(o)
    if c: ng.append('selfcheck posts：直せないミスが残っている')
    ja=json.load(open(W+'ja.json')); en=json.load(open(W+'en.json')); cn=json.load(open(W+'cn.json'))
    jn={str(p['n']) for p in ja}; want=jn-{'N1','N2'}
    for nm,d_ in (('en',en),('cn',cn)):
        miss=sorted(want-set(d_)); extra=sorted(set(d_)-jn)
        if miss or extra: ng.append(f'{nm}.json の番号が ja と違う：不足{miss} 余分{extra}')
    # ★恒久 12/26 #589（対策330）：本人が禁じた一文（英中も同じ）
    _pr=re.compile(r'全公開している|→\s*(プロフィール|Profile|个人主页)|Every day I publish my total assets, holdings and decisions|每天公开(全部)?总资产、持仓和判断')
    _h=[f'ja{p["n"]}' for p in ja if _pr.search(p['text'])]+[f'en{k}' for k,v in en.items() if _pr.search(v)]+[f'cn{k}' for k,v in cn.items() if _pr.search(v)]
    if _h: ng.append('本人が恒久で禁じた一文「毎日…全公開している。→ プロフィール」が入っている：'+'・'.join(_h))
    bad=[p['n'] for p in ja if p.get('err')]
    if bad: ng.append(f'ja.json に add() の不合格 {bad}')
    for l in ('en','zh'):
        c,o=sh(f'python3 {T}scan.py {l}'); 
        if '合計の違反 0本' not in o: ng.append(f'scan.py {l}: '+o.split('\n')[-1])
        c,o=sh(f'python3 {T}scan_extra.py {l}')
        if c: ng.append(f'scan_extra.py {l}: '+o.split('\n')[-1])
    w=open(W+'ov_words.txt').read().split() if os.path.exists(W+'ov_words.txt') else None
    if w is None: ng.append('work/ov_words.txt（その日の主題の固有名詞）が無い')
    else:
        c,o=sh(f'python3 {T}ov.py '+' '.join(w))
        if not o.endswith('一致文 0'): ng.append('ov.py: '+o.split('\n')[-1])
    for f in ('note1.md','note2.md'):
        if os.path.exists(W+f): sh(f'python3 {T}selfcheck.py note {W}{f} --fix')
        c,o=sh(f'python3 {T}note_check.py {W}{f}') if os.path.exists(W+f) else (1,'無い')
        if c: ng.append(f'note_check {f}: '+o.split('\n')[-1])
    # 12/6 対策297：朝の確認（pre・prevcnt・reply）が済んでいなければ投稿に進めない
    ro=json.load(open(W+'ro.json')) if os.path.exists(W+'ro.json') else {}
    miss=[k for k in ('pre','prevcnt','reply','trend','q_ok','rate') if not ro.get(k)]
    if miss: ng.append('朝の確認・便・レートが済んでいない：'+'・'.join(miss)+'（便1の直後に Chrome で｜対策297・299〜301）')
    # 12/7 #516：その日のサイト記事は自作の図2枚以上（31 SITE｜画像3枚以上・自作の図表2枚以上）
    try:
        today=__import__('datetime').datetime.now(__import__('datetime').timezone(__import__('datetime').timedelta(hours=9))).strftime('%Y-%m-%d')
        S='/home/claude/work/site/'
        for a in json.load(open(S+'data/site.json'))['articles']:
            if a.get('date')!=today: continue
            h=open(S+'articles/'+a['slug']+'/index.html',encoding='utf-8').read()
            ch=[x for x in re.findall(r'images/articles/'+re.escape(a['slug'])+r'/([^"]+)',h) if not x.startswith('hero')]
            if len(ch)<2: ng.append(f"サイト記事 {a['slug']} の自作の図が {len(ch)} 枚（2枚以上｜31 SITE・#516）")
    except Exception as e: ng.append('サイト記事の図を数えられない：'+str(e)[:60])
    # 対策295：設計表の関所（design_check.py が通っていなければ投稿に進めない）
    if not os.path.exists(W+'design.ok') or not os.path.exists(W+'design.md') or open(W+'design.ok').read()!=hashlib.sha256(open(W+'design.md',encoding='utf-8').read().encode()).hexdigest():
        ng.append('設計表の関所：design_check.py が通っていない（05 POST の形で work/design.md｜対策295）')
    # 12/29 対策338：note と X のニュース・トレンドの数字は全部、資料か計算に戻れること
    c,o=sh(f'python3 {T}facts.py post')
    if c: ng.append('facts post：'+o)
    k=[p.get('kind') for p in ja if str(p['n'])=='1']
    if k and k[0]=='資本移動':
        c,o=sh(f'python3 {T}arg.py ja 1 --check')
        if 'STOP' in o: ng.append('#1 の画像：'+o.split('\n')[-1][:80])
    if ng: print('\n'.join('NG '+x for x in ng)); print('gate post NG',len(ng)); sys.exit(1)
    open(W+'gate_post.ok','w').write(fp()); print('gate post OK → gate_post.ok')
elif sys.argv[1]=='report':
    R=W+'report.md'
    if not os.path.exists(R): print('NG work/report.md が無い'); sys.exit(1)
    c,o=sh(f'python3 {T}selfcheck.py report {R} --fix'); print(o)
    if c: ng.append('selfcheck report：直せないミスが残っている')
    rep=open(R,encoding='utf-8').read()
    c,o=sh(f'python3 {T}ro.py check')
    rest=[l[4:].split(' ',1) for l in o.split('\n') if l.startswith('[ ] ') and not l.startswith('[ ] jcheck')]  # jcheck は gate report の OK で済にするので数えない（12/8 循環の修正）
    miss=[k for k,t in rest if t.split('（')[0][:8] not in rep and k not in rep]
    if rest and 'できなかったこと' not in rep: ng.append('残りがあるのに「できなかったこと」が無い')
    if miss: ng.append('「できなかったこと」に書いていない残り：'+'・'.join(miss))
    if re.search(r'すべて終わ|全部終わ|全て完了|すべて完了',rep) and rest: ng.append('残りがあるのに「すべて終わった」と書いている（#481）')
    c,o=sh(f'python3 {T}jcheck.py {R}')
    if c: ng.append('jcheck：'+o.split('\n')[-1])
    last=[l for l in rep.strip().split('\n') if l.strip()][-1]
    if not last.rstrip().endswith('？'): ng.append('最終行が「？」で終わっていない')
    if ng: print('\n'.join('NG '+x for x in ng)); print('gate report NG',len(ng)); sys.exit(1)
    print('gate report OK（report.md をそのまま送る）')
