import json,sys,os
l,n=sys.argv[1],sys.argv[2]
CHECK='--check' in sys.argv
# 対策276：note告知は公開確認の記録が無ければ出さない（24 #464・#472）
if l=='ja' and n in ('N1','N2'):
    f='/home/claude/work/note_pub_'+n+'.txt'
    if n=='N1' and not os.path.exists(f):
        sys.exit('STOP: N1 は note 1本目の公開を Chrome で確かめ、'+f+' に「HH:MM 題」を書いてから（対策276）')
# 対策279：#1 資本移動は推移グラフ画像つきでしか出さない（24 #479・継続事項309）
_k=[p.get('kind','') for p in json.load(open('/home/claude/work/ja.json')) if str(p['n'])=='1'] if os.path.exists('/home/claude/work/ja.json') else []
if n=='1' and _k and _k[0]=='資本移動':   # 平日の資本移動だけ。土日祝の資本枠・お休みの資本枠は金額を出さないので画像を付けない
    f='/home/claude/work/img_1.txt'
    u=open(f).read().strip() if os.path.exists(f) else ''
    png='/home/claude/work/site/images/capital/'+u.rsplit('/',1)[-1]
    if not u.startswith('https://') or not os.path.exists(png) or os.system('cd /home/claude/work/site && git ls-files --error-unmatch images/capital/'+u.rsplit('/',1)[-1]+' >/dev/null 2>&1') or os.popen('cd /home/claude/work/site && git rev-list --count @{u}..HEAD 2>/dev/null').read().strip()!='0':
        sys.exit('STOP: #1 は総金融資産の推移グラフ画像つき。python3 tools/graph.py で画像を作り、サイトの commit に入れて push してから。IFTTT は post_new_tweet_with_image（対策279）')
    if CHECK: print('#1 画像 OK'); sys.exit(0)
    # 12/28 #599 対策335：画像が本番で開くのを確かめた記録（ro.py img1 の証拠に 200）が無ければ出さない
    if not CHECK:
        try: _i=str(json.load(open('/home/claude/work/ro.json')).get('img1') or '')
        except Exception: _i=''
        import re as _re
        if not _re.search(r'\b200\b',_i): sys.exit('STOP: #1 の画像が本番で 200 になるのを Chrome で確かめ、ro.py done img1 に「URL 200 HH:MM」を書いてから（#599）')
    sys.stderr.write('★ #1 は post_new_tweet_with_image／photo_url='+u+'\n')
# 対策287：③の出口の関所（gate.py post）を通っていなければ、どの番号も出さない
if not CHECK:
    import hashlib
    g='/home/claude/work/gate_post.ok'
    fpv=hashlib.sha256(b''.join(open('/home/claude/work/'+f,'rb').read() for f in ('ja.json','en.json','cn.json'))).hexdigest()
    if not os.path.exists(g) or open(g).read().strip()!=fpv: sys.exit('STOP: gate.py post を通っていない、または通った後に ja/en/cn.json が変わった（対策287）')
# 12/19 #(シリーズ単独投稿)：シリーズは Chrome の mkq.py（#2〜#7）だけ。IFTTT 用の呼び出しでは出さない
if l in ('ja','en','zh') and n.isdigit() and '--via-chrome' not in sys.argv:
    _kk=[p.get('kind','') for p in json.load(open('/home/claude/work/ja.json')) if str(p['n'])==n]
    if _kk and _kk[0]=='シリーズ': sys.exit('STOP: #'+n+' はシリーズ。IFTTT で出さない。mkq.py send → check（#2〜#7）で Chrome から出す')
# 12/20：告知（S1・S2・N1・N2）も arg.py から取り出す。直接ファイルを読んで IFTTT に渡さない
_W='/home/claude/work/'
if n in ('S1','S2') and not any(str(p['n'])==n for p in json.load(open(_W+'ja.json'))):
    # 12/29 対策338：記事の数字の照合と、本番の確認が済むまで告知を出さない
    if not CHECK:
        import subprocess as _sp
        _r=_sp.run(['python3',_W+'tools/facts.py','site'],capture_output=True,text=True)
        if _r.returncode: sys.exit('STOP: 記事か告知の数字が資料に戻れない。直して push し直してから（対策338）\n'+_r.stdout)
        if not json.load(open(_W+'ro.json')).get('site'): sys.exit('STOP: ro.py done site（記事2本×3言語を本番で確認）が先（対策338）')
    t=json.load(open(_W+'s.json'))[n][l]
elif n in ('N1','N2') and not any(str(p['n'])==n for p in json.load(open(_W+'ja.json'))):
    if l!='ja': sys.exit('STOP: note 告知は日本語だけ')
    if not os.path.exists(_W+'note_pub_'+n+'.txt'): sys.exit('STOP: '+n+' は note の公開を API で確かめ、note_pub_'+n+'.txt に「HH:MM 題」を書いてから（対策276）')
    t=json.load(open(_W+'notice.json'))[n]
elif l=='ja': t=[p['text'] for p in json.load(open(_W+'ja.json')) if str(p['n'])==n][0]
else: t=json.load(open(_W+('en.json' if l=='en' else 'cn.json')))[n]
# 対策259：中国語の「约」の重なりを止める（24 #474）
import re
if l=='zh' and re.search(r'约[为合]?约|超过约|约为约',t): sys.exit('STOP: 约の重なり（#474）')
# 12/13 #553：f 文字列でない段に置いた換算の式がそのまま残る
if re.search(r'\{(usd|usdb|cnyp|cnyb|jpy)\(',t): sys.exit('STOP: 換算の式 {usd…(…)} が本文に残っている。en_src／cn_src の段を f 文字列にするか値を入れて再固定（#553）')
if l in('en','zh') and re.search(r'yuki-capital\.com/articles/',t): sys.exit('STOP: 英中のサイト告知が日本語版の記事を指している。/'+('en' if l=='en' else 'zh')+'/articles/ に直して gate.py post から（#534）')
# 12/22：本文に裸のドメイン（Cars.com など）があると X がリンクと見なし、カードが相手のサイトになる（S1・3言語で発生）
_b=re.sub(r'https?://[!-~]+','',t)
_m=re.findall(r'[A-Za-z0-9-]+\.(?:com|net|org|co|jp|ai|io|me|tv|app|dev|info|biz)(?![A-Za-z0-9])',_b)
if _m: sys.exit('STOP: 裸のドメイン '+'、'.join(_m)+' が本文にある。カードが相手のサイトになるので、カタカナか「カーズ・ドット・コム」のように書き換える（12/22 S1）')
# ★恒久 12/26 #589（対策330）：本人「これは今後入れないでくれる？胡散臭い」。「毎日、総資産・保有・判断を全公開している。→ プロフィール」と英中の同じ文は出さない
if re.search(r'全公開している|→\s*(プロフィール|Profile|个人主页)|Every day I publish my total assets, holdings and decisions|每天公开(全部)?总资产、持仓和判断',t): sys.exit('STOP: 本人が恒久で禁じた一文「毎日、総資産・保有・判断を全公開している。→ プロフィール」（英中も同じ）が入っている。削って gate.py post から（対策330）')
# 対策281：中国語の固定訳（24 #480）
for bad,good in (('指针','指南'),):
    if l=='zh' and bad in t: sys.exit('STOP: 中国語「'+bad+'」は「'+good+'」（対策281・#480）')
print(json.dumps(t))
# 12/19：IFTTT に渡す本文は arg.py の出力だけ。取り出した証拠（切符）を残し、postlog.py が確かめる
if not CHECK and '--via-chrome' not in sys.argv:
    os.makedirs('/home/claude/work/tickets',exist_ok=True); open('/home/claude/work/tickets/'+l+'_'+n,'w').write(hashlib.sha256(t.encode()).hexdigest() if 'hashlib' in dir() else '1')
