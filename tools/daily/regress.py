# 再発テスト（12/8 本人「今日やったミス今後99%繰り返さないって言える？言えないならもっと仕組みを考えて」）
# 過去に実際に出したミスの文（実物）を道具に通し、今も止まるかを毎朝確かめる。
# 止まらなければ start.sh ごと止まる＝道具が壊れたり緩んだりしたまま本番に入らない。
# 正しい文（ok）が誤って止まらないことも確かめる（止めすぎで手が止まるのを防ぐ）。
# ミスを1件足すたびに、その実物をここへ1行足す（24 の対策と同じ日に）。
import sys,os,re,subprocess
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import selfcheck as s

# (失敗#, 関数名, 実物＝止まるべき文, 正しい文＝止まってはいけない文)
CASES=[
 ('#571','f_bare_domain','キャピタル・ワンは12月21日、Cars.comを全額現金で買うと発表した。','キャピタル・ワンは車の売買サイトを買うと発表した。\nhttps://yuki-capital.com/articles/capital-one/'),
 ('#562','f_news_fmt','ニュースの候補は16個用意しています。14本を選んでください。\n1【日経平均】12/16 財経\n一文目。二文目。三文目。\nA 甲／B 乙／C 丙／D 丁\nhttps://example.com/a','ニュースの候補は14個用意しています。\n1【日経平均】12/16 財経\n一文目。二文目。三文目。\nA 甲／B 乙／C 丙／D 丁\nhttps://example.com/a'),
 ('#560','f_kana_choice','原油安：効いてくるところは？ ア 光熱費 イ 仕入れ','原油安：効いてくるところは？ A 光熱費／B 仕入れ'),
 ('#556','f_news_fmt','■ニュース候補\nP1 ANA、会員サービスを停止（12/13）','ニュースの候補は1個用意しています。\n1【ANA、会員サービスを停止】12/13 Impress Watch\n一文目。二文目。三文目。\nA 甲／B 乙／C 丙／D 丁\nhttps://example.com/a'),
 ('#543','breakdown_hits','Japanese stocks down $8,434, funds up $1,000, foreign stocks down $9,000.','The breakdown is an estimate from the weightings: Japanese stocks down about $6,214, funds up about $2,299.'),
 ('#545','f_reply_style','僕のほうこそ心強いです。','読んでくださり、ありがとうございます。'),
 ('#527','f_answered','ホビットとロード・オブ・ザ・リング、どちらが好きですか？','昨日は何をしましたか？'),
 ('#528','f_reply_style','ありがとうございます。これからもどうぞよろしくお願いします。','丁寧に読んでくださり、ありがとうございます。励みになります。'),
 ('#528','f_reply_style','これからも見てくださいね！','言葉を選んで書いた部分なので、届いて嬉しいです。'),
 ('#530','f_reply_round','返信案：ありがとうございます。','返信案：ありがとうございます。\n往復：0（from:capitallogs to:abc で確認）'),
 ('#529','f_cause','総資産は前日比+1.2%、主因は米国株の上昇。','総資産は前日比+1.2%、主因は米国株の上昇（外株の基準日 12/5）。'),
 ('#531','f_stopask','ここまで終わりました。続けますか？','残りも続けて仕上げます。'),
 ('#531','f_stopask','容量が近いので新しい会話で続きをお願いします。','N2 まで済ませました。'),
 ('#534','f_site_lang','Read more: https://yuki-capital.com/articles/oltz-cfo/',None),
 ('#534','x_site_lang_en','https://yuki-capital.com/articles/oltz-cfo/','https://yuki-capital.com/en/articles/oltz-cfo/'),
]
ng=[]
for no,fn,bad,good in CASES:
    if fn=='x_site_lang_en':
        if s.x_site_lang(bad)!=good: ng.append(f'{no} x_site_lang が en/ に直さない')
        continue
    f=getattr(s,fn,None)
    if f is None: ng.append(f'{no} {fn} が selfcheck に無い'); continue
    if not f(bad): ng.append(f'{no} {fn} が実物を止めない：{bad[:30]}')
    if good is not None and f(good): ng.append(f'{no} {fn} が正しい文まで止める：{good[:30]}')

# arg.py の英中サイト告知の止め（#534）が残っているか
a=open(os.path.join(D,'arg.py'),encoding='utf-8').read()
if not re.search(r"l in\('en','zh'\).*yuki-capital",a): ng.append('#534 arg.py の英中サイト告知の止めが消えている')
# ro.py verify がカードの証拠を求めるか（#534）
if 'カード' not in open(os.path.join(D,'ro.py'),encoding='utf-8').read(): ng.append('#534 ro.py verify のカード確認が消えている')
# サイトの訪問者数は記録係で取る（#580）
if '記録係.*訪問者' not in open(os.path.join(D,'ro.py'),encoding='utf-8').read(): ng.append('#580 ro.py ana_cf の記録係の止めが消えている')
# サイトの資料は承認①の前（#585）：design_check.py の止めが残っているか
if '#585' not in open(os.path.join(D,'design_check.py'),encoding='utf-8').read(): ng.append('#585 design_check.py のサイト資料の止めが消えている')
# 引用の二重投稿（#592）・note の出典（#594）
if '#592' not in open(os.path.join(D,'ro.py'),encoding='utf-8').read(): ng.append('#592 ro.py series の重複の止めが消えている')
_q=open(os.path.join(D,'mkq.py'),encoding='utf-8').read()
for _w in ("if(localStorage.getItem(K('sent')))return","if(N>2&&!localStorage.getItem(KP)","localStorage.setItem(K('sent')","if(m.size===1)"):
    if _w not in _q: ng.append('#592 mkq.py の二重送信の止めが消えている：'+_w)
if 0<=_q.find('bt.click()')<_q.find("localStorage.setItem(K('sent')"): ng.append('#592 mkq.py が印を付ける前に送信を押している')
if '#594' not in open(os.path.join(D,'design_check.py'),encoding='utf-8').read(): ng.append('#594 design_check.py の note の出典の止めが消えている')
# サイト記事の一次資料の件数（#603・対策336）
_dc=open(os.path.join(D,'design_check.py'),encoding='utf-8').read()
if '#603' not in _dc or '#606' not in _dc or '【一次】' not in _dc or '本人へ申告' in _dc: ng.append('#603・#606 design_check.py の一次資料5件と題の数字の止めが消えている（抜け道が戻っている）')
# 本人が恒久で禁じた一文（#589・対策330）：gate.py と arg.py の止めが残り、実物3本を拾うか
for _f in ('gate.py','arg.py'):
    _s=open(os.path.join(D,_f),encoding='utf-8').read()
    if '#589' not in _s or '全公開している' not in _s or 'Every day I publish my total assets' not in _s or '每天公开' not in _s: ng.append('#589 '+_f+' の禁止の一文の止めが消えている')
# #1 の画像が本番で開く前に出さない（#599・対策335）
for _f in ('ro.py','arg.py'):
    if '#599' not in open(os.path.join(D,_f),encoding='utf-8').read(): ng.append('#599 '+_f+' の画像 200 の止めが消えている')
# 原稿の数字を資料に戻す（#606・#607・対策338）と、その日のうちに終える（対策339）
import facts as _fc
_a='## サイト1 甲\n- 改正法案を国会へ提出（成立したかは未確認） https://x.example/a\n- 【一次】流出 580億円 https://www.fsa.go.jp/a\n'
_b='## サイト1 甲\n- 法律の状態：2026年7月15日成立【一次】https://www.fsa.go.jp/b 開いた 17:20\n- 【一次】流出 580億円 https://www.fsa.go.jp/a 開いた 17:21\n'
if len(_fc.src_ng(_a))!=3: ng.append('#607 facts.py が、未確認の行・法律の状態・開いた時刻のどれかを止めない')
if _fc.src_ng(_b): ng.append('#607 facts.py が正しい資料を止める：'+str(_fc.src_ng(_b)))
if _fc.missing('運賃は43倍になった。','1月 85,980 10月 1,491,934 ＝17.35')!=['43']: ng.append('#606 facts.py が資料に無い43倍を止めない')
if _fc.missing('運賃は17倍、1,491,934ドル。','85,980→1,491,934＝17.35倍'): ng.append('#606 facts.py が資料にある数字を止める')
_w=_fc.weak('X11','目立って下げたのは、クルーズ船になる。約4%安だった。','ロイヤル・カリビアンは一時約4%下げた。')
if len(_w)!=1 or not _fc.weak_ng(_w): ng.append('#608 facts.py が意味を疑う行を出さない')
if _fc.weak('X1','コアPCEは3.4%だった。','11月のコアPCEは3.4%だった。'): ng.append('#608 facts.py が正しい行を疑う')
if not _fc.lang_ng('X','2.2%増','up 2.3%','en') or _fc.lang_ng('X','3割','30%','en'): ng.append('#221 facts.py の日英中の％の照合が壊れている')
if 'facts.py push' not in open('/home/claude/work/site/tools/daily/start.sh',encoding='utf-8').read() or "'note',sys.argv[1]" not in open(os.path.join(D,'note_check.py'),encoding='utf-8').read(): ng.append('対策341 push か note の止めが消えている')
if not _fc.us_close('ダウは57ドル安。ロイヤル・カリビアンは約4%安だった。','') or _fc.us_close('ダウは57ドル安。2.3%安だった。','終値確認：RCL −2.3% https://x.example/a'): ng.append('#608 facts.py の米国株の終値の止めが壊れている')
for _f,_k in (('design_check.py','_fc.src_ng'),('gate.py','facts.py post'),('arg.py',"facts.py','site'"),('ro.py',"'gsc'"),('ro.py',"'late'")):
    if _k not in open(os.path.join(D,_f),encoding='utf-8').read(): ng.append('対策338・339 '+_f+' の止めが消えている：'+_k)
# 採番（#532）：nextnum.py が動くか
r=subprocess.run(['python3',os.path.join(D,'nextnum.py')],capture_output=True,text=True)
if r.returncode or '次は #' not in r.stdout: ng.append('#532 nextnum.py が番号を出さない')
# 告知の題の決まり文句（#552）：p_core と scan_extra に止めが残っているか
pc=open(os.path.join(D,'p_core.py'),encoding='utf-8').read(); se=open(os.path.join(D,'scan_extra.py'),encoding='utf-8').read()
if '#552' not in pc or not re.search(r"サイト\|note\|ノート",pc): ng.append('#552 p_core.py の告知の題の止め（サイトに書いた／noteを書いた）が消えている')
if '#552' not in se or 'New on my' not in se or '网站新文章' not in se: ng.append('#552 scan_extra.py の英中の告知の題の止めが消えている')
# 答え済みの常設リスト（#527）
if not os.path.exists(os.path.join(D,'answered_base.txt')): ng.append('#527 answered_base.txt が無い')

import agent_check as ac
_bad='X の #11〜#27 を IFTTT run_action で日英中の順に出してください。終わったら ro.py done x。'
_good='note 2本を Chrome で予約する。WebFetch・WebSearch は使わない。IFTTT で X に投稿しない（投稿は本体）。終わったら ro.py done note1 note2。'
if not ac.check(_bad): ng.append('#563 agent_check が投稿の受け渡しを止めない')
if ac.check(_good): ng.append('#563 agent_check が正しい指示を止める：'+str(ac.check(_good)))

# 12/31 対策342・343
_b2='12月2日の日米協調介入の後、円は戻った。'
if not _fc.event_ng('X',_b2,'- NHK 12/2 7月31日の日米協調介入以来の160円台後半 https://news.example/a'): ng.append('#614 facts.py が確かめていない介入の日付を止めない')
if _fc.event_ng('X','7月31日の日米協調介入は1日だった。','日付確認：協調介入 7月31日【一次】https://www.mof.go.jp/a 開いた 15:20'): ng.append('#614 facts.py が確かめた日付を止める')
if not _fc.event_ng('X','7月30日の協調介入の後。','日付確認：介入 7月30日【一次】https://www.mof.go.jp/a 開いた 15:20'): ng.append('#614 facts.py が単独の介入を協調介入として通す')
if _fc.event_ng('X','12月31日は店の最終営業だった。',''): ng.append('#614 facts.py が出来事でない日付を止める')
if open(os.path.join(D,'facts.py'),encoding='utf-8').read().count('event_ng(')<4: ng.append('対策342 facts.py の event_ng の呼び出しが消えている')
# 対策344：台帳と違う日付・日付の無い介入・訳の日付違い
_l='日付確認：協調介入 12月2日【一次】https://news.example/a 開いた 15:20'
if not _fc.event_ng('X',_b2,_l): ng.append('#614 台帳と違う日付が、読み違えた確認の行で通ってしまう')
if _fc.event_ng('X',_b2,_l+' 台帳外：例'): ng.append('#614 台帳外の理由があっても止まる')
if not _fc.event_ng('X','昨日、政府が円買いの介入に踏み切った。',''): ng.append('#614 日付の無い介入の文が通る')
if not _fc.event_ng('X','12/2の協調介入の後。',''): ng.append('#614 12/2 の形の日付が通る')
if not _fc.date_ng('X','7月31日の介入。','The intervention on December 2.','en') or _fc.date_ng('X','7月31日の介入。','The intervention on July 31, 2026.','en'): ng.append('#614 英語の日付違いの止めが動かない')
if not os.path.exists(os.path.join(D,'xpost.py')) or '__n(val())===__n(t)' not in open(os.path.join(D,'xpost.py'),encoding='utf-8').read(): ng.append('対策343 xpost.py（全文一致の後だけ送る）が消えている')

# 2027-01-02：道具が文法の誤りで動かない状態のまま本番に入らない（この日 ro.py を直した後に一度壊れた）
import glob as _g
for _f in _g.glob(os.path.join(D,'*.py')):
    try: compile(open(_f,encoding='utf-8').read(),_f,'exec')
    except SyntaxError as _e: ng.append(os.path.basename(_f)+' が文法の誤りで動かない：'+str(_e))
# 2027-01-02 対策345：承認①の後に許可の確認で止まる道具を、手順の側から消してあるか
if re.search(r'/s を WebFetch',open(os.path.join(D,'ro.py'),encoding='utf-8').read()): ng.append('#618 ro.py が承認①の後の WebFetch を指示している')
_dc=open(os.path.join(D,'design_check.py'),encoding='utf-8').read()
if "ng.append('#618 '+_p)" not in _dc: ng.append('#618 design_check.py の preflight の止めが消えている')
else:
    import tempfile
    _ns={'os':os,'re':re}; exec(re.search(r'def preflight_ng.*?(?=\n_p=)',_dc,re.S).group(0),_ns); _pf=_ns['preflight_ng']
    _t=os.path.join(tempfile.mkdtemp(),'p.txt'); _ok='2027-01-02\n'+'\n'.join(h+' OK 14:50' for h in ('x.com','note.com','yuki-capital.com','search.google.com','git push'))
    open(_t,'w',encoding='utf-8').write(_ok)
    if _pf(_t,'2027-01-02'): ng.append('#618 preflight が正しい記録を止める')
    if not _pf(_t,'2027-01-03'): ng.append('#618 preflight が前日の記録を通す')
    open(_t,'w',encoding='utf-8').write(_ok.replace('note.com OK 14:50','note.com 未'))
    if not _pf(_t,'2027-01-02'): ng.append('#618 preflight が未確認の画面を通す')

if ng:
    print('STOP: 再発テストに失敗（直してから本番へ）'); [print(' ・'+x) for x in ng]; sys.exit(1)
print(f'regress OK：過去のミス {len(CASES)} 件の実物が今も止まり、正しい文は通る')
