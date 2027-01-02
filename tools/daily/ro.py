# 対策280：工程表は項目ごとに証拠を書いて1つずつ済にする。一括で済にしない（24 #481〜#483）
# usage: ro.py init | ro.py done KEY "証拠（URL・件数・時刻など8字以上）" | ro.py check
import json,sys,os,datetime,re
TODAY=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y-%m-%d')
F='/home/claude/work/ro.json'
# 12/10 対策313：並びは承認①の後の順番。note → X → Threads → 解析 → サイト → サイト告知。サイトがそろうまで X を待たせない
ITEMS=[
('pre', '朝の前提の確認（note のマガジン3つが実在・X の安全確認なし｜Cloudflare のログインは要らない（訪問者数は記録係で取る｜#580）｜便1の直後に Chrome で。欠けは便1の直後に本人へ1行｜対策289）'),
('trend', 'X のトレンド・ニュースタブを便1の直後に Chrome で取った（work/trend_x.txt｜対策299）'),
('rate', 'レートを 01 WORKFLOW【1-Y】の出典で取った（work/rate.txt に値・出典・時刻。CSV の評価レートは不可｜対策301）'),
('prevcnt', '前日の X 本数を from: で数えた（3言語）'),
('site_src', 'サイト2本の資料（数字と出典 URL・1本5件以上）を work/site_src.md に。承認①の前に済ませる（承認①の後はネット検索をしない｜対策314・#542）'),
('design', '設計表 design_check.py OK（05 POST の14列・表2枚・8点申告｜対策295）を承認①の前に'),
('q_ok', '便2・便3を送る前に qcheck.py OK（コードブロック0・トレンド候補6要素｜対策293・294）'),
('reply', '返信案の承認分を送った（無ければ「対象外（返信なし）」）'),
('note1', 'note 1本目 下書き保存・見出し画像・予約'),
('note2', 'note 2本目 下書き保存・見出し画像・20:00予約（API で reserved を確かめたら済。公開とマガジンは翌朝の 61 2章5′｜12/14 本人「50％くらい短縮」）'),
('mag1', 'note 1本目を該当マガジンに追加（26 PRODUCT 0章(c)）'),
('notechk', 'note_check.py 2本とも OK（対策257）'),
('scan', '英中 scan.py 0件'),
('scan_x', '英中 scan_extra.py 0本（対策259）'),
('img1', '#1 グラフ画像 URL を img_1.txt に'),
('x', 'X 3言語 全本（runs_all.txt の本数）'),
('series', 'シリーズ #2〜#7 を3言語とも Chrome の引用でつなぐ（work/series_new.txt に 言語 番号 status URL を18行｜12/19 単独投稿の失敗）'),
('n1', 'note告知 N1（公開確認の後）'),
('threads', 'Threads 3言語 全本（X の直後・日→英→中の交互。サイト告知は前日の持ち越しより先｜対策317）'),
('ana_xja', '解析 X 日本語'),
('ana_xen', '解析 X 英語'),
('ana_xzh', '解析 X 中国語'),
('ana_note', '解析 note（PV・スキ）'),
('ana_cf', '解析 サイト：記録係を Chrome で読む（https://yuki-capital.com/ を開き、その画面で fetch('https://api.yuki-capital.com/s')。WebFetch は許可の確認で止まるので使わない｜対策345・#618）。24時間・7日・28日の訪問者と PV を取る（ログイン不要。Cloudflare の画面は使わない｜#580）'),
('site', 'サイト 記事2本×3言語＋日々の値 同じ commit・本番確認'),
('note_prev', '前日の note 2本目をサイトの note 欄へ'),
('n2', 'note告知 N2 予約 20:05'),
('verify', '照合：verify.py（jsonl が無い日は Chrome で各言語の最初・最後と #1 の本文の先頭がファイルと一致）＋サイト告知と note 告知のカードがその言語の記事か（#534）'),
('gsc', 'Search Console：当日のサイト記事2本×3言語＝6本を、その日のうちにリクエスト（朝へ回さない｜対策339）'),
('late', '20時台の後片づけの予約：send_later 20:10（この会話）で note 2本目の公開とマガジン・N2・サイトの note 欄まで、その日のうちに終える。証拠は trig_…。20:05 を過ぎていれば、その場で済ませて結果を書く（対策339）'),
('jcheck', '最後の報告を work/report.md に書き jcheck.py 0件（対策260）'),
('p7', 'フェーズ7 プロジェクトと archive の両方'),
('wake', '翌朝 8:16 の朝の準備（Chrome）が予約済み（list_triggers で確認。無ければこの会話から入れる）。証拠は trig_… と翌日の日付（12/8 本人「クロム見れば良くない？」・claude/61）'),
]
# 12/7 #524：曜日の作業（継続事項294・314・26 PRODUCT 0章(d)）を ITEMS に足す。済にしないと gate.py report が「できなかったこと」に書かせる
_WD=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).weekday()
# 12/14 本人「作業時間長すぎ」→ 月曜の作業（x_weekly・note_pv・profile）・Search Console・mag2 は翌朝の朝の準備（claude/61 2章5′）へ移した
if _WD==4: ITEMS+=[('weekly_report','金曜：週報（継続事項294）')]
d=json.load(open(F)) if os.path.exists(F) else {}
c=sys.argv[1] if len(sys.argv)>1 else 'check'
if c=='init':
    if not d or d.get('_date')!=TODAY: d={k:None for k,_ in ITEMS}
    for k,_ in ITEMS: d.setdefault(k,None); d['_date']=TODAY; json.dump(d,open(F,'w'),ensure_ascii=False)
    print('ro init',d['_date'],len(ITEMS),'項目')
elif c=='done':
    k,ev=sys.argv[2],' '.join(sys.argv[3:])
    if k not in dict(ITEMS) and k not in ('x_weekly','note_pv','profile','weekly_report'): sys.exit('STOP: 無い項目 '+k)  # 12/21：曜日の作業は表に出さないが、当日に済ませたら証拠を記録できる（selfcheck #524 が見る）
    if len(ev)<8: sys.exit('STOP: 証拠が短い（URL・件数・時刻を書く）')
    if k=='img1' and not ev.startswith('対象外（') and not os.path.exists('/home/claude/work/img_1.txt'): sys.exit('STOP: img_1.txt が無い。graph.py を先に（土日祝・お休みの日は「対象外（土日祝の資本枠）」）')
    # 12/28 #599 対策335：画像が本番で開く（200）のを Chrome で見てから済に。push だけでは IFTTT が 404 で失敗する
    if k=='img1' and not ev.startswith('対象外（') and not re.search(r'\b200\b',ev): sys.exit('STOP: img1 は画像の URL を Chrome で開き「200」を確かめて書く（#599）')
    # 12/6 対策297：朝の確認は中身の証拠が無いと済にできない
    if k=='reply' and not re.search(r'to:|status/',ev): sys.exit('STOP: reply は to: 検索の結果（件数・時刻）か送った返信の status URL を書く')
    # 12/7 #523：返信は「送った」か「返信なし」でなければ済にしない（承認待ちのまま投稿に進まない）
    if k=='reply' and not re.search(r'(YUKICAPITAL\w*|capitallogs)/status/\d+|返信なし',ev): sys.exit('STOP: reply は送った返信の status URL（自分のアカウント）か「返信なし」。案を便2で聞き、OK を受けたら投稿の前に送る（#523）')
    if k=='reply' and re.search(r'承認待ち|未送信',ev): sys.exit('STOP: 承認待ち・未送信の返信があるうちは済にしない（#523）')
    if k=='verify' and not re.search(r'カード',ev): sys.exit('STOP: verify は告知のカード（英中は /en/・/zh/ の記事の題）を Chrome で見た結果も書く（#534）')
    # 12/22 継続事項359：告知のカード・リンクが違う先なら、消して出し直すまで済にしない（fixcard.md の手順）
    if k=='verify' and re.search(r'カード[^／。]*(違|別の|相手の|トップ)|リンク切れ|404',ev) and '出し直し済' not in ev: sys.exit('STOP: 告知のカードかリンクが違う先。tools/fixcard.md の手順で消して出し直し、「出し直し済 言語 番号 新しい status URL」を書く（継続事項359）')
    if k=='wake' and not re.search(r'trig_\w+.*\d{4}-\d{2}-\d{2}|\d{4}-\d{2}-\d{2}.*trig_\w+',ev): sys.exit('STOP: wake は send_later の trigger_id（trig_…）と翌朝の日付を書く（claude/61）')
    if k=='pre' and not re.search(r'マガジン|magazine',ev): sys.exit('STOP: pre は マガジン・X の確認結果を書く')
    # 12/23 #580：訪問者数は記録係で必ず取れる。Cloudflare の未ログインを理由に「取れず」にしない
    if k=='ana_cf' and not re.search(r'記録係.*訪問者\s*\d+',ev): sys.exit('STOP: ana_cf は「記録係 24h 訪問者N・PV N／7日…」を書く（https://api.yuki-capital.com/s・ログイン不要｜#580）')
    # 12/7 対策299〜301
    W='/home/claude/work/'
    # 12/10 対策314：資料は承認①の前に。1本5件以上の URL が無ければ済にしない
    # 12/19：シリーズは引用のつながり18本の証拠が無いと済にしない／失敗・欠けは本人へ報告済みでないと済にしない
    if k=='series' and not ev.startswith('対象外（'):
        _f=W+'series_new.txt'; _l=[x.split() for x in open(_f).read().splitlines() if x.strip()] if os.path.exists(_f) else []
        _k=[(x[0],x[1]) for x in _l if len(x)==3]; _u=[x[2] for x in _l if len(x)==3]
        if len(set(_k))!=len(_k) or len(set(_u))!=len(_u): sys.exit('STOP: series_new.txt に同じ番号か同じ URL が2行ある（#592）')
        if len([x for x in _l if len(x)==3 and '/status/' in x[2]])<18: sys.exit('STOP: series は series_new.txt に引用でつないだ18本（言語 番号 URL）が要る。IFTTT で出さない')
    # 12/27 #592 対策333：引用の二重投稿。from: 検索で3言語の本数を数え「重複0件」、重複があれば本人へ報告してから
    if k=='series' and not ev.startswith('対象外（') and not re.search(r'重複\s*0\s*件|重複.*報告済\s*\d{1,2}:\d{2}',ev): sys.exit('STOP: series は from: 検索で題ごとの本数を数え「重複0件」と書く。重複があれば本人へ報告して「重複N本・報告済 HH:MM」（#592）')
    if re.search(r'失敗|欠け|できず|未了',ev) and not re.search(r'報告済\s*\d{1,2}:\d{2}',ev): sys.exit('STOP: 失敗・欠けを書くなら、先に SendUserMessage で本人へ伝え「報告済 HH:MM」を添える（12/19）')
    if k=='site_src' and not ev.startswith('対象外（'):
        p=W+'site_src.md'; n=len(set(re.findall(r'https?://[^\s）)」]+',open(p,encoding='utf-8').read()))) if os.path.exists(p) else 0
        if n<10: sys.exit(f'STOP: work/site_src.md の出典 URL が {n} 件（2本で10件以上）。承認①の前に集める（対策314）')
        _t=open(p,encoding='utf-8').read(); _v=len(re.findall(r'[0-9][0-9,]*\.?[0-9]*\s*(?:%|％|円|元|ドル|点|件|倍|億|兆|万)',_t))
        if _v<16: sys.exit(f'STOP: site_src.md に本文で使う数字（単位つき）が {_v} 個。1本8個以上・2本で16個以上そろえてから（承認①の後に検索しない｜12/14 #559）')
    # 12/29 対策338・339
    if k=='site':
        _r=__import__('subprocess').run(['python3',W+'tools/facts.py','site'],capture_output=True,text=True)
        if _r.returncode: sys.exit('STOP: サイト記事の数字の照合が通っていない（対策338）\n'+_r.stdout)
    if k in ('note1','note2') and not ev.startswith('対象外（'):
        _r=__import__('subprocess').run(['python3',W+'tools/note_check.py',W+k+'.md'],capture_output=True,text=True)
        if _r.returncode: sys.exit('STOP: '+k+'.md が note_check を通っていない（数字の照合を含む｜対策341）\n'+_r.stdout[-600:])
    if k=='gsc' and not re.search(r'6\s*[/／]\s*6|上限',ev): sys.exit('STOP: gsc は「6/6 リクエスト済み」。Google の1日の上限に当たったときだけ「上限・残りN本・報告済 HH:MM」（対策339）')
    if k=='late' and not re.search(r'trig_\w+.*20:\d\d|20:\d\d.*trig_\w+|note2 公開.*N2.*note欄',ev): sys.exit('STOP: late は「trig_… 20:10」か「note2 公開・N2 1本・note欄 追加」の結果を書く（対策339）')
    if k=='design' and not d.get('site_src'): sys.exit('STOP: site_src が先。サイトの資料を集めてから設計表を送る（対策314）')
    if k=='trend' and not ev.startswith('対象外（'):
        today=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y-%m-%d')
        if not os.path.exists(W+'trend_x.txt') or today not in open(W+'trend_x.txt',encoding='utf-8').readline(): sys.exit('STOP: work/trend_x.txt（1行目に当日の日付）が無い。便1の直後に Chrome で取る（#511）')
    if k=='rate':
        if not os.path.exists(W+'rate.txt'): sys.exit('STOP: work/rate.txt（USD/JPY・USD/CNY の値・出典・時刻）が無い（#515）')
        if re.search(r'CSV|評価レート',open(W+'rate.txt',encoding='utf-8').read()+ev): sys.exit('STOP: CSV の評価レートは不可。【1-Y】の出典（株探・みんかぶ→財経新聞→外為どっとコム／新華社→中新網→新浪財経）で取る（#515）')
    if k=='q_ok' and not ev.startswith('対象外（') and not os.path.exists(W+'qcheck.ok'): sys.exit('STOP: qcheck.py を通していない（work/qcheck.ok が無い｜#514）')
    if k=='jcheck':
        r=__import__('subprocess').run('python3 '+W+'tools/gate.py report',shell=True,capture_output=True,text=True)
        if r.returncode: sys.exit('STOP: gate.py report が NG。jcheck だけで済にしない（12/7）\n'+r.stdout[-400:])
    if k=='p7':
        # 12/7 失敗を繰り返さない機能：その日の失敗の全番号に、自動の点検か道具で止められない理由があること。本体を写していなければ済にしない
        if re.search(r'未反映|一部|写していない|写せなかった|次の起動',ev): sys.exit('STOP: 本体（22・24・12・10・05 POST）を写していないので p7 は済にしない。残りとして報告の「できなかったこと」へ')
        if not os.path.exists(W+'record.md'): sys.exit('STOP: その日の記録を work/record.md に書く（claude/NN の写し）')
        r2=__import__('subprocess').run('python3 '+W+'tools/selfcheck.py coverage '+W+'record.md',shell=True,capture_output=True,text=True)
        if r2.returncode: sys.exit('STOP: 対策の無い失敗がある（selfcheck.py に足す）\n'+r2.stdout[-500:])
    if k=='x':
        import json as _j
        _ser={str(p['n']) for p in _j.load(open(W+'ja.json')) if p.get('kind')=='シリーズ'}
        for _ln in open('/home/claude/work/runs_all.txt'):
            _p=_ln.split()
            if len(_p)>=2 and _p[1] in _ser: sys.exit('STOP: runs_all.txt にシリーズ #'+_p[1]+' の IFTTT 投稿がある（引用で出す決まり）。本人へ報告して出し直す')
            if len(_p)>=2 and not os.path.exists(W+'tickets/'+_p[0]+'_'+_p[1]): sys.exit('STOP: '+_p[0]+' #'+_p[1]+' に arg.py の切符が無い（本文を arg.py 以外から取った）。postlog.py で記録する')
        r='/home/claude/work/runs_all.txt'; nr=sum(1 for l in open(r) if l.strip()) if os.path.exists(r) else 0
        if str(nr) not in ev: sys.exit(f'STOP: runs_all.txt は {nr} 行。証拠にその数を書く')
    d[k]=ev; json.dump(d,open(F,'w'),ensure_ascii=False); print('済',k,ev)
elif c=='auto':
    # 対策287：道具で確かめられる項目は ro.py が自分で走らせて済にする（自己申告にしない）
    import subprocess
    def run(cmd):
        r=subprocess.run(cmd,shell=True,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip().split('\n')[-1]
    T='/home/claude/work/tools/'; auto={}
    a,b=run(f'python3 {T}scan.py en'); c2,d2=run(f'python3 {T}scan.py zh')
    if '合計の違反 0本' in b and '合計の違反 0本' in d2: auto['scan']='auto: '+b[-20:]+' / '+d2[-20:]
    a,b=run(f'python3 {T}scan_extra.py en'); c2,d2=run(f'python3 {T}scan_extra.py zh')
    if a==0 and c2==0: auto['scan_x']='auto: '+b+' / '+d2
    ok=all(run(f'python3 {T}note_check.py /home/claude/work/{f}')[0]==0 for f in ('note1.md','note2.md') if os.path.exists('/home/claude/work/'+f))
    if ok and os.path.exists('/home/claude/work/note1.md'): auto['notechk']='auto: note_check OK'
    r='/home/claude/work/runs_all.txt'
    if os.path.exists(r): nr=sum(1 for l in open(r) if l.strip()); auto['x']=f'auto: runs_all.txt {nr}行'
    if os.path.exists('/home/claude/work/report.md'):
        a,b=run(f'python3 {T}jcheck.py /home/claude/work/report.md')
        if a==0: auto['jcheck']='auto: '+b
    for k,v in auto.items():
        if not d.get(k): d[k]=v
    json.dump(d,open(F,'w'),ensure_ascii=False); print('auto で済にした',list(auto))
else:
    r=[f'[ ] {k} {t}' for k,t in ITEMS if not d.get(k)]
    for k,t in ITEMS:
        if d.get(k): print(f'[x] {k} {t} ← {d[k]}')
    print('\n'.join(r)); print('残り',len(r),'件')
    if r: print('報告の「できなかったこと」に残りを全部書く。済にしない'); sys.exit(1)
