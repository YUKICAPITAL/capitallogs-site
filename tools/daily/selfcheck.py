# 自動の点検と自動の直し（2026-12-07 本人「自動でミスをチェックして直す機能・失敗を繰り返さない機能をつけてほしい」）
# 過去に本人が指摘したミスを RULES に1件ずつ持ち、成果物を見て「見つける」→「直せるものは直す」→「直せないものは止める」。
# 使い方:
#   python3 tools/selfcheck.py q work/q.md [--fix]      便・候補を送る前（qcheck.py が先に呼ぶ）
#   python3 tools/selfcheck.py posts [--fix]            ja/en/cn.json を固定した後（gate.py post が先に呼ぶ）
#   python3 tools/selfcheck.py note work/note1.md [--fix] note の下書き保存の前（note_check.py の前）
#   python3 tools/selfcheck.py report work/report.md [--fix] 最後の報告の前（gate.py report が先に呼ぶ）
#   python3 tools/selfcheck.py coverage <記録.md>       その日の失敗の全番号が RULES か NO_TOOL にあるか（ro.py p7 が呼ぶ＝失敗を繰り返さない機能）
#   python3 tools/selfcheck.py list                     登録済みのルールの一覧
# 終了コード：直せないミスが1件でも残れば1
import sys,re,os,json,datetime
W='/home/claude/work/'; S=W+'site/'
TODAY=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y-%m-%d')
DISCL='本記事は筆者自身の記録であり、投資助言ではありません。投資判断はご自身の責任で行ってください。'
def kw_answered():
    out=[]
    for f in (W+'answered.txt', os.path.join(os.path.dirname(os.path.abspath(__file__)),'answered_base.txt'), W+'tools/answered_base.txt'):
        if os.path.exists(f): out+=[l.strip() for l in open(f,encoding='utf-8') if l.strip() and not l.startswith('#')]
    return sorted(set(out))
def toks(s): return set(re.findall(r'[ァ-ヴー]{3,}|[一-龥]{2,}|[A-Za-z][A-Za-z0-9&.\-]{2,}',s))-{'する','理由','日本','円安','銀行','投資','会社','年間','今年','来年'}
def past_titles():
    try:
        d=json.load(open(S+'data/site.json')); return [a.get('title','') for a in d.get('articles',[]) if a.get('date')!=TODAY]+[n.get('title','') for n in d.get('note',[]) if n.get('date')!=TODAY]
    except Exception: return []

def bare_domains(t):
    b=re.sub(r'https?://[!-~]+','',t)
    return re.findall(r'[A-Za-z0-9-]+\.(?:com|net|org|co|jp|ai|io|me|tv|app|dev|info|biz)(?![A-Za-z0-9])',b)
def f_bare_domain(t=None):
    # 12/22 #571：本文の裸のドメイン（Cars.com など）を X がリンクと見なし、告知のカードが相手のサイトになる
    if t is not None: return [(0,x) for x in bare_domains(t)]
    out=[]
    for f in ('ja.json','en.json','cn.json'):
        if not os.path.exists(W+f): continue
        P=json.load(open(W+f,encoding='utf-8')); it=[(str(p['n']),p['text']) for p in P] if isinstance(P,list) else list(P.items())
        out+=[f'{f} #{n} {"・".join(bare_domains(x))}' for n,x in it if bare_domains(x)]
    return out

# ── ルール：(番号, 対象, 何を見るか, 見つける関数 → [(行, 中身)], 直す関数 or None)
# 見つける関数は本文 t を受け取り、ミスの一覧を返す。直す関数は t を受け取り、直した t を返す。
def f_fence(t): return [(i,l) for i,l in enumerate(t.split('\n'),1) if l.strip().startswith('```')]
def x_fence(t): return '\n'.join(l for l in t.split('\n') if not l.strip().startswith('```'))
def f_desk(t): return [(i,l) for i,l in enumerate(t.split('\n'),1) if re.search(r'デスクトップ(アプリ|版)|会社の ?Mac|Claude ?Desktop',l) and not re.search(r'使わない|出さない|提案しない|使えない',l)]
def x_desk(t): return '\n'.join(l for l in t.split('\n') if not f_desk(l))
def f_answered(t):
    ks=kw_answered(); return [(i,l) for i,l in enumerate(t.split('\n'),1) for k in ks if k in l and re.search(r'？|\?|ますか|ですか|でしょうか',l)]
def x_answered(t):
    ks=kw_answered(); return '\n'.join(l for l in t.split('\n') if not (any(k in l for k in ks) and re.search(r'？|\?|ますか|ですか|でしょうか',l)))
def f_today(t): return [(i,l) for i,l in enumerate(t.split('\n'),1) if re.search(r'今日(あった|は何|の出来事|、何|何を)',l)]
def f_csv_weekend(t):
    wd=datetime.datetime.strptime(TODAY,'%Y-%m-%d').weekday()
    return [(i,l) for i,l in enumerate(t.split('\n'),1) if wd>=5 and re.search(r'CSV|ポートフォリオ.*(添付|共有|送)',l)]
def f_overlap(t):
    P=past_titles(); out=[]
    for i,l in enumerate(t.split('\n'),1):
        if not re.match(r'^\s*([0-9０-９]+[.．、)）]|[①-⑳])',l): continue
        a=toks(l)
        for p in P:
            sh=a & toks(p)
            if len(sh)>=2: out.append((i,l[:30]+' ／過去「'+p[:24]+'」と '+'・'.join(sorted(sh)[:3]))); break
    return out
def f_reply_in_b2(t):
    # 12/7 #523：便1の直後に to: で見つけた返信（work/replies.txt）を、便2で全部（相手・原文・訳・元の投稿の URL つき）聞く
    if '便2' not in t: return []
    f=W+'replies.txt'
    if not os.path.exists(f): return [('replies.txt','便1の直後の to: 検索の結果が無い（返信が無い日は「返信なし」と1行）')]
    rows=[l.strip() for l in open(f,encoding='utf-8') if l.strip() and not l.startswith('#')]
    if rows and rows[0].startswith('返信なし'): return []
    out=[]
    for r in rows:
        h=re.search(r'@\w+',r)
        if h and h.group(0) not in t: out.append(('返信案',h.group(0)+' を便2に入れていない'))
    if rows and not re.search(r'原文',t): out.append(('返信案','相手の原文が無い'))
    if rows and not re.search(r'訳',t): out.append(('返信案','日本語訳が無い'))
    return out
def f_kana_choice(t):
    # 12/15 #560：便3で選択肢を「ア／イ／ウ」で出した（本人「あいうえおの選択方法をやめてほしい。ABCD にして」）。選択肢は A・B・C… だけ
    return [(i,l.strip()[:30]) for i,l in enumerate(t.split('\n'),1) if re.search(r'(^|[\s？?：／])[アイウエオ] \S',l)]
def f_wait_words(t): return [(i,l) for i,l in enumerate(t.split('\n'),1) if re.search(r'少しお時間|お時間をいただ|少々お待ち|[0-9０-９]+分ほど|[0-9０-９]+分で|早めに|しばらく|これから作業|作業を開始します|準備ができ次第|作成に入ります',l) and not re.match(r'^(原文|(\d+/\d+ )?相手)',l)]
def f_site_daily(_):
    out=[]
    try:
        d=json.load(open(S+'data/site.json'))
        if not str(d.get('updated','')).startswith(TODAY): out.append(('site.json','updated が当日でない：'+str(d.get('updated'))))
        a=d.get('archive') or []
        if a and a[0].get('date')!=TODAY and datetime.datetime.strptime(TODAY,'%Y-%m-%d').weekday()<5: out.append(('site.json','毎日の記録（archive）の先頭が当日でない'))
    except Exception as e: out.append(('site.json',str(e)[:40]))
    return out
def f_cn_date(t): return re.findall(r'\d{4}年12月0\d日|(?<!\d)\d+月0\d日',t)
def x_cn_date(t): return re.sub(r'(\d+)月0(\d)日',r'\1月\2日',t)
def f_yueyue(t): return re.findall(r'约[为合]?约|超过约|约为约',t)
def x_yueyue(t): return re.sub(r'约为约|约合约|超过约',lambda m:{'约为约':'约为','约合约':'约合','超过约':'超过'}[m.group(0)],re.sub(r'约约','约',t))
def f_zhizhen(t): return re.findall(r'指针',t)
def x_zhizhen(t): return t.replace('指针','指南')
def f_keitai(t):
    b=t.replace(DISCL,''); return re.findall(r'[^。\n]{0,12}(?:です|ます|でした|ました|ません|でしょう)[。」）]',b)
def f_note_footer(t): return re.findall(r'よければ[^。\n]*ご覧ください。?',t)
def x_note_footer(t): return re.sub(r'よければ[^。\n]*ご覧ください。?','日々の数字と判断は、Xで記録している。x.com/capitallogs',t)
def f_note_url_in_post(t): return re.findall(r'note\.com/capitallogs/n/\w+|noteに(書いた|まとめた)',t)
def _is_zh(t): return len(re.findall(r'[\u4e00-\u9fff]',t))>200
def f_site_lang(t): return re.findall(r'yuki-capital\.com/articles/[\w-]+/?',t)  # 英中の告知が日本語版の記事を指す（12/8 #534）
def x_site_lang(t): return re.sub(r'yuki-capital\.com/articles/', 'yuki-capital.com/'+('zh' if _is_zh(t) else 'en')+'/articles/', t)
def f_breakdown(t):
    # 12/10 #543：fixed.json の「内訳合計＝前日比」が false の日に、区分ごとの増減を概算と断らずに #1 へ書かない
    try: ok=json.load(open(W+'fixed.json'))['check'].get('内訳合計＝前日比',True)
    except Exception: ok=True
    return [] if ok else breakdown_hits(t)
def breakdown_hits(t):
    cls=r'(?:国内株|投信|外国株|Japanese stocks|[Ff]unds|[Ff]oreign stocks|日本股票|基金|海外股票)'
    return [(i,l[:80]) for i,l in enumerate(re.split(r'\n|\\n',t),1) if len(re.findall(cls+r'[^。.，,、；;]{0,14}(?:[+−-]|up |down |增加|减少)',l))>=2 and not re.search(r'概算|比率から|estimate|概数|推算',l)]
def f_reply_style(t):
    # 12/8 #528：返信案に押し売りの締め・定型の挨拶を入れない（継続事項340）
    return [(i,l) for i,l in enumerate(t.split('\n'),1) if re.search(r'これからも(どうぞ)?よろしく|これからも見て|見てくださいね|ぜひフォロー|フォローお願い|お待ちしております|僕の(ほう|方)こそ心強い|1円単位',l)]
def f_reply_round(t):
    # 12/8 #530：返信案には from:capitallogs to:相手 で数えた往復の回数を書く
    if not re.search(r'返信案',t): return []
    return [] if re.search(r'往復[：:]\s*(\d|なし（from)|from:\S+ to:',t) else [('返信案','往復の回数（from: to: で数えた結果）が無い')]
def f_cause(t):
    # 12/8 #529：前日比の要因を書くときは CSV の外株の基準日を添える
    return [(i,l) for i,l in enumerate(t.split('\n'),1) if re.search(r'前日比.*(主因|要因|の多くは|が効いた)',l) and '基準日' not in t]
def f_stopask(t): return [(i,l) for i,l in enumerate(t.split('\n'),1) if re.search(r'続けますか|続けてよい|続けても(よ|いい)|新しい会話で|別の会話で|ここで(一旦|いったん)?(区切|止め)|一旦止め|いったん止め|続きは次',l) and not re.search(r'本人「|#531|対策306',l)]
def f_postpone(t): return [(i,l) for i,l in enumerate(t.split('\n'),1) if re.search(r'明日(やり|に回|の朝に)|後で(やり|対応)|後回し|持ち越',l) and not re.search(r'本人「|できなかった|次の起動|翌朝の起動',l)]
def f_reply_ctx(t):
    if not re.search(r'返信案',t): return []
    need=[k for k,p in (('相手の原文',r'原文'),('日本語訳',r'訳'),('元の投稿のURL',r'x\.com/\S+/status/')) if not re.search(p,t)]
    return [('返信案',('欠け：'+'・'.join(need)))] if need else []
def f_english(t):
    return [(i,l) for i,l in enumerate(t.split('\n'),1) if re.search(r'(?:\b[A-Za-z][A-Za-z\'-]*\b[\s,]+){4}\b[A-Za-z]',re.sub(r'https?://\S+|`[^`]*`|@\w+','',l))]
def f_allok(t): return [(0,'残りがあるのに「すべて終わった」')] if re.search(r'すべて終わ|全部終わ|全て完了|すべて完了',t) and 'できなかった' in t else []
def f_lastq(t):
    ls=[l for l in t.strip().split('\n') if l.strip()]; return [] if ls and ls[-1].rstrip().endswith('？') else [(len(ls),'最終行が「？」で終わっていない')]
def f_site_charts(_):
    out=[]
    try:
        for a in json.load(open(S+'data/site.json'))['articles']:
            if a.get('date')!=TODAY: continue
            h=open(S+'articles/'+a['slug']+'/index.html',encoding='utf-8').read()
            ch=[x for x in re.findall(r'images/articles/'+re.escape(a['slug'])+r'/([^"]+)',h) if not x.startswith('hero')]
            if len(ch)<2: out.append((a['slug'],f'自作の図 {len(ch)} 枚'))
    except Exception as e: out.append(('site',str(e)[:40]))
    return out
def f_rate_csv(_):
    f=W+'rate.txt'
    if not os.path.exists(f): return [('rate.txt','無い')]
    return [('rate.txt','CSV の評価レート')] if re.search(r'CSV|評価レート',open(f,encoding='utf-8').read()) else []
def f_trend(_):
    f=W+'trend_x.txt'
    return [] if os.path.exists(f) and TODAY in open(f,encoding='utf-8').readline() else [('trend_x.txt','当日の X のトレンドが無い')]

def f_daily_counts(_):
    # 12/7 継続事項308：毎日 note 2本・サイト記事2本
    import json as _j
    sj='/home/claude/capitallogs-site/data/site.json'
    if not os.path.exists(sj): return [('site.json','無い')]
    d=_j.load(open(sj,encoding='utf-8')); out=[]
    na=sum(1 for a in d.get('articles',[]) if a.get('date')==TODAY)
    if na<2 and 'report' in sys.argv[1:2]: out.append(('サイト記事',f'当日 {na} 本（2本）'))  # 12/10：X を止めない。サイトの本数は報告の前に見る
    nn=sum(1 for f in ('note1.md','note2.md') if os.path.exists(W+f))
    if nn<2: out.append(('note',f'当日の原稿 {nn} 本（2本）'))
    return out
def f_weekday(_):
    # 12/7 #524：曜日の作業が ro.json で済になっているか
    import json as _j,datetime as _d
    wd=(_d.datetime.now(_d.timezone.utc)+_d.timedelta(hours=9)).weekday()
    need={0:['x_weekly','note_pv','profile'],4:['weekly_report']}.get(wd,[])
    ro=_j.load(open(W+'ro.json')) if os.path.exists(W+'ro.json') else {}
    return [(k,'曜日の作業が未済') for k in need if not ro.get(k)]

def f_news_fmt(t):
    # 12/14 #556：ニュース候補を「P1 見出し」の1行だけで出した（本人「ニュース投稿だけ頭おかしい」）。形は「ニュースの候補はN個用意しています。」＋ N【見出し】日付 媒体／事実3〜4文／A…／B…／C…／D…／URL（52 ■1・前日の便）
    if not re.search(r'ニュース', t): return []
    out=[]
    for i,l in enumerate(t.split('\n'),1):
        if re.match(r'^\s*[PXNT]\d+\s', l): out.append((i,'記号つきの番号（P1・X1 ほか）：番号は1〜Nの数字だけ'))
    if re.search(r'ニュース候補|ニュースの候補', t):
        if not re.search(r'ニュースの候補は\d+個用意しています', t): out.append((0,'冒頭「ニュースの候補はN個用意しています。」が無い'))
        # 12/17 #562：16個出して「14本を選んで」と本人に選ばせた（本人「14本を自分で選んで出して。今後は14本」）。平日は14個ちょうど・「選んでください」と書かない
        mm=re.search(r'ニュースの候補は(\d+)個', t)
        if mm and int(mm.group(1))>14: out.append((0,'ニュース候補は14個まで。Claude が14本に絞って出す（いま '+mm.group(1)+' 個｜#562）'))
        if re.search(r'\d+本を選んで', t): out.append((0,'「N本を選んで」と本人に選ばせない。14本を Claude が選んで出す（#562）'))
        blocks=re.split(r'\n(?=\d+【)', t.split('ニュースの候補は',1)[-1])
        cand=[b for b in blocks if re.match(r'\d+【',b)]
        if not cand: out.append((0,'N【見出し】の候補ブロックが無い'))
        for b in cand:
            body=b.split('\n■',1)[0]
            ln=b.split('\n',1)[0][:20]
            if not re.search(r'^A .+／B .+／C .+／D .+', body, re.M): out.append((ln,'A／B／C／D の1行が無い'))
            if not re.search(r'https?://', body): out.append((ln,'URL が無い'))
            facts=[x for x in body.split('\n')[1:] if x and not x.startswith(('A ','http'))]
            if len(re.findall(r'。', ''.join(facts)))<3: out.append((ln,'事実が3文未満'))
    return out

RULES=[
 ('#560','q','選択肢をア／イ／ウで出す（A・B・C…で出す｜12/15）',f_kana_choice,None),
 # 便・候補（q）
 ('#499','q','便・候補をコードブロックで送る',f_fence,x_fence),
 ('#556 #562','q','ニュース候補の形がいつもと違う（P1 の1行だけ・A〜D・事実3文・URL なし）／15個以上・「N本を選んで」',f_news_fmt,None),
 ('#512','q','会社の Mac・デスクトップアプリの提案',f_desk,x_desk),
 ('#513','q','答え済みの項目の聞き直し（answered.txt）',f_answered,x_answered),
 ('#495・#510','q','便1で「今日」を聞く',f_today,None),
 ('#494','q','土日祝に CSV を求める',f_csv_weekend,None),
 ('#378・#399','q','note・サイトの候補が過去の題と主題が重なる',f_overlap,None),
 ('#523','q','便2に返信案を入れない（replies.txt の全件・原文・訳）',f_reply_in_b2,None),
 ('#528','q','返信案に押し売りの締め（これからもよろしく ほか）',f_reply_style,None),
 ('#530','q','返信案に往復の回数（from: to:）が無い',f_reply_round,None),
 ('#529','q','前日比の要因を書くのに CSV の基準日が無い',f_cause,None),
 ('#511','q','X のトレンドを取らずにトレンドの便を出す',lambda t: f_trend(t) if 'トレンド' in t else [],None),
 # 投稿（posts：英中の json）
 ('#543','posts','内訳の合計が前日比と合わない日に、区分ごとの増減を概算と断らずに書く',f_breakdown,None),
 ('#545','q','返信案に「心強い」「1円単位」など（淡々と答えて丁寧に｜継続事項347）',f_reply_style,None),
 ('#534','posts','英中のサイト告知が日本語版の記事を指す（/en/・/zh/ に直す）',f_site_lang,x_site_lang),
 ('#571','posts','本文に裸のドメイン（Cars.com など）。告知のカードが相手のサイトになる。カタカナに直す',f_bare_domain,None),
 ('#519','posts','中国語の日付の0埋め（12月07日）',f_cn_date,x_cn_date),
 ('#343・#474','posts','中国語の「约」の重なり',f_yueyue,x_yueyue),
 ('#480','posts','中国語の誤訳「指针」（指南）',f_zhizhen,x_zhizhen),
 ('#475','posts','投稿の本文に note の URL・「noteに書いた」（告知 N を除く）',f_note_url_in_post,None),
 ('#515','posts','CSV の評価レートで換算',f_rate_csv,None),
 ('#516','posts','サイト記事の自作の図が2枚未満',f_site_charts,None),
 ('#508・継続308','posts','note 2本・サイト記事2本が当日そろっていない',f_daily_counts,None),
 ('#524','report','曜日の作業（月：X 上位下位・note PV・プロフィール／金：週報）が未済',f_weekday,None),
 ('#265・#326','posts','サイトの日々の更新（site.json の updated・毎日の記録）が当日でない',f_site_daily,None),
 ('#508・継続308','report','サイト記事2本が当日そろっていない（12/10 から X の後・報告の前に見る）',f_daily_counts,None),
 # note
 ('#521','note','note の本文が敬体（です・ます）',f_keitai,None),
 ('#521','note','note の末尾が「よければ…ご覧ください」',f_note_footer,x_note_footer),
 # 報告（report）
 ('#395・#447','report','報告に英語の文',f_english,None),
 ('#512','report','会社の Mac・デスクトップアプリの提案',f_desk,x_desk),
 ('#436','report','承認①の範囲を明日・後回しにする',f_postpone,None),
 ('#531','report','承認①の後に手を止めて続けるかを聞く・新しい会話を提案する',f_stopask,None),
 ('#531','q','承認①の後に手を止めて続けるかを聞く・新しい会話を提案する',f_stopask,None),
 ('#458','report','返信案に文脈（原文・訳・元の投稿の URL）が無い',f_reply_ctx,None),
 ('#481','report','残りがあるのに「すべて終わった」',f_allok,None),
 ('#522','report','最終行が「？」で終わらない',f_lastq,None),
 ('#60・#294','report','待たせる言葉・所要時間（少々お待ち・N分ほど ほか）',f_wait_words,None),
 ('#60・#294','q','待たせる言葉・所要時間（少々お待ち・N分ほど ほか）',f_wait_words,None),
]
# 道具では止められず、手順と本人の設定で止めるもの（番号と理由。coverage はここにある番号も「対策あり」と数える）
NO_TOOL={
 # 2027-01-02（claude/85）
 '#618':'承認①の後に WebFetch を呼び約1時間止まった：ro.py から WebFetch の指示を消し、design_check.py が preflight.txt（後で使う画面を先に一度ずつ開いた記録）の無い設計表を通さない（対策345）。アプリが許可を聞くこと自体と、WebFetch を呼ぶこと自体は道具では止められない',
 '#619':'1/1 のサイト1本目の公的統計が0件：設計表の前に1本ごとの公的統計・論文の件数を数える（手順。00 起動パック 13章）。1/2 は2本とも満たした',
 '#620':'1/1 の #1 を規定の IFTTT でなく Chrome で出した：全文一致を機械で確かめられる xpost.py を正とし、規定の側を直した（00 起動パック 10章）',
 '#621':'候補の事実が古かった（イラン）：進行中の出来事は候補を送る前に当日の記事で確かめる（手順。facts.py は候補の文を見ない）',
 '#622':'候補で実施日を取り違えた（丸亀の値下げ）：会社の発表の実施日を候補に書く（手順）',
 '#623':'初稿に本人の言葉に無い文：add() と読み直しで出す前に削除（対策278）',
 '#624':'数字の意味の取り違え（電気代の跳ね・客数6.8%増の期間）：weak.md の読み比べで出す前に直した（対策341）',
 '#625':'Search Console の1日の上限：Google の制限なので道具では止められない。残りは翌朝に送る',
 # 2026-12-31（claude/83）
 '#614':'過去の出来事の日付の誤り（12/2 に協調介入）：facts.py の event_ng が、起こした側の資料で日を確かめた行「日付確認：…【一次】」の無い文を gate.py post・ro.py site・push の前で止める（対策342・344：日付の台帳 event_dates.txt・12/2 の形・日付の無い介入・英中の日付違いも止める。regress が毎朝確かめる）。資料の行そのものの読み違いは残りうる',
 '#615':'note の編集で三連クリックが別の段落を消した：画面の操作なので道具では止められない。対象の段落をスクリプトで選び、保存の後に API の本文を原稿と全文で照らす',
 '#616':'サイト告知の切符を投稿の後に発行した：xpost.py pack が投稿の前に全部の切符を出す（対策343）',
 '#617':'verify.py が会話記録を使えない（環境）：Chrome で題ごとの本数と全文を照合した（#568）',
 # 2026-12-30（claude/82）
 '#609':'便1より先に道具を呼んだ（#584・#598・#602 の再発・4回目）：道具を呼ぶ前のことなので道具では止められない。指示欄の「最優先・最初の返信」と 00 ★1・次回の注意 3′（対策243）',
 '#610':'下書きに本人の言葉に無い表現：src.md との照合は add() と目で行う（対策278）',
 '#611':'投稿の途中で未投稿の番号の文を直した：直すと gate_post.ok の指紋が変わり、gate.py post を通し直すまで arg.py が止める。文の良し悪しは3言語を投稿の前に最後まで読んで確かめる',
 '#612':'サイト記事の初稿に事実と違う一文（公開の前に削除）：数字の無い文の正誤は道具では判定できない。facts.py の後に、比較・年代の文を資料と読み比べる（対策338）',
 '#613':'verify.py が会話記録を使えない（環境）：Chrome の from: 検索で本数・題・告知のカードを確かめる（#568）',
 # 2026-12-28（claude/80）
 '#598':'便1より先に PDF・検索・過去の会話を読んだ（#584 の再発）：道具を呼ぶ前のことなので道具では止められない。指示欄の「最優先・最初の返信」と 00 ★1・次回の注意 3′（対策243）',
 '#599':'#1 の画像が本番で開く前に投稿して 404：ro.py img1 が「200」の証拠を求め、arg.py がその記録の無い #1 を止める（対策335・regress が毎朝確かめる）',
 '#600':'下書きに本人の言葉に無い文：src.md との照合は add() と目で行う（対策278）',
 '#601':'verify.py が会話記録を使えない（環境）：Chrome の from: 検索で本数・題・告知のカードを確かめる（#568）',
 '#602':'便1より先に PDF・project_read・検索を読んだ（#584・#598 の再発・3回目）：道具を呼ぶ前のことなので道具では止められない。指示欄の「最優先・最初の返信」と 00 ★1・次回の注意 3′（対策243）',
 '#603':'サイト記事の一次資料が5件未満：design_check.py が【一次】の URL 5件未満の site_src.md を止める。抜け道なし（対策336・337・regress が毎朝確かめる）',
 '#604':'verify.py が会話記録を使えない（環境）：Chrome の from: 検索で本数・題・告知のカードを確かめる（#568）',
 '#605':'メディアの数字が古いまま build して push：build.py が12時間より古い数字で止まる。止まったら update_media.py → build → push の順',
 '#606':'題と結論の数字（運賃43倍）を報道の値だけで書き、利益の理由も取り違えた：design_check.py が「題の数字：…【一次】URL」の無い site_src.md を止める（対策337）',
 '#607':'成立した改正法を法案のまま書いた：design_check.py の一次資料5件の止め（対策337）と facts.py src の「法律の状態」の行（対策338）',
 '#608':'取引中の値を終値の話に混ぜた：facts.py post が「終値確認：」の行の無い米国株の投稿を止める（対策340）',
 '#587':'店の物価・仕入れ・光熱費の聞き直し：answered_base.txt の4語を qcheck・selfcheck が毎日読む',
 '#588':'軽井沢を「大学生のころ初めて」と決めて聞いた：answered_base.txt に「軽井沢に初めて」。本人の経歴を問いに書く前に 20 PERSONA LOG を検索する',
 '#589':'「毎日、総資産・保有・判断を全公開している。→ プロフィール」（英中も同じ）：gate.py post と arg.py が止める（対策330・恒久）',
 '#590':'承認①から X の1本目までが遅い：順番は道具では止められない。対策331（note 2本は承認待ちの間に書き終える・投稿の間に確認を挟まない・照合は最後に1回）',
 '#592':'引用の二重投稿：mkq.py が送る前に印を付け、同じ番号の2回目と、前の番号の check が済んでいない送信を止める（対策333・regress が毎朝確かめる）。ro.py series も重複を止める',
 '#593':'便2の候補の事実（日付・下落率・法案名）の誤り：事実の正誤は道具では判定できない。候補の数字は出典の本文を開いて1本ずつ照らしてから送る。間違いは設計表の返信で訂正する',
 '#594':'承認①の後の検索（note の出典 URL）：design_check.py が site_src.md の「## note」の節（URL 2件以上）を求める（対策334）',
 '#595':'X の2番号を1回の返信で出した：呼び出しの組み方は道具では止められない。nx.sh で1番号ずつ（00 起動パック ★34）',
 '#596':'サイトの note 欄の題に原稿の「TITLE:」が付いた：build.py が止める',
 '#597':'verify.py が会話記録を使えない（環境）：Chrome の from: 検索で本数・題・告知のカードを確かめる（#568）',
 '#591':'承認①の後の検索：呼び出しは道具では止められない。site_src.md と設計表の材料は承認①の前に集める（対策314・329）',
 '#584':'便1より先に PDF とファイルを読んだ：道具を呼ぶ前のことなので道具では止められない。指示欄の「最優先・最初の返信」と 00 ★1（対策243）',
 '#585':'サイトの資料を承認①の後に集めた：design_check.py が site_src.md（当日・出典10件以上）の無い設計表を止める（対策329）',
 '#586':'verify.py が会話記録を使えない（環境）：Chrome の from: 検索と本文の照合・告知のカードで確かめる（#568）',
 '#581':'便2の候補を送る前の検索で待たせた：呼び出しの順番は道具では止められない。朝の準備が 29Q を作り、便2を送り終えるまで検索しない（対策328・00 ★32・61 2章7′）',
 '#582':'初稿の創作と原文を確かめていない引用：src.md・site_src.md との照合は add() と目で行う。引用符の中は一次の原文がある語だけ（対策278）',
 '#583':'verify.py が会話記録を使えない（環境）：Chrome の from: 検索で本数・順番・告知のカードを照合する（#568）',
 '#574':'X の人間の確認（環境）：スマホの QR コードは本人だけが済ませられる。朝の確認で3アカウントが開けるかを見る',
 '#569':'IFTTT の一時的な接続切れ（環境）：Chrome で未投稿を確かめて1回だけ再送し、その場で本人へ報告（対策216・★36）',
 '#570':'note の見出し画像の保存漏れ：Chrome の操作で道具では止められない。予約のたびに API の eyecatch が空でないことを確かめてから ro.py を済にする（対策250）',
 '#572':'サイト記事の一次資料の不足：ro.py site_src が出典の本数を数える。1本ごとの本数は 31 SITE 3章を見て手で確かめる',
 '#573':'下書きの出典の無い数字：note_check.py は数字の出典までは見ない。site_src.md・src.md・fixed.json に無い数字を python で洗い出してから下書き保存する',
 '#563':'承認①の後の停止（エージェントの許可確認・投稿の受け渡し）：agent_check.py が指示を渡す前に止める（35aa5f4）。自動の安全確認そのものは道具では止められないので、X の投稿は本体だけ（00 ★35）',
 '#553':'換算の式 {usd…(…)} の残り：arg.py が本文に残っていれば止める（134ab41）',
 '#554':'X の新しい入力欄での execCommand の崩れ：Chrome の操作で道具では止められない。00 起動パック 13章「本文は paste で入れる」・N2 は予約一覧で本文を確かめる',
 '#555':'Search Console の二重リクエスト：Chrome の操作で道具では止められない。00 起動パック 13章「押したら結果まで60秒待つ」（対策272）',
 '#542':'承認①の後に X が1時間40分出なかった：ro.py の並び（note→X→Threads→解析→サイト）と site_src（資料は承認①の前｜対策313〜315）。止まった呼び出し自体は道具では止められない',
 '#544':'SpaceX の値動きの聞き直し：answered_base.txt（値動きを見て・割ったり戻ったり）を qcheck・selfcheck が毎日読む',
 '#546':'IFTTT の回数の上限（約200回）：ro.py threads の順番（サイト告知を持ち越しより先｜対策317）',
 '#547':'Threads 中国語 #26・#27 の段落落ち：th.py arg の出力をそのまま渡す（対策311・実行）',
 '#500':'便1より先に道具を呼ぶ：道具を呼ぶ前のことなので道具では止められない。指示欄に便1の全文（本人の設定）',
 '#496':'便2の速さ：時間の規定（00 起動パック 0′）',
 '#509':'サイトの数字の仮置き：app.js が最後の実数を「M/D 時点」付きで出す（capitallogs-site dc9610f）',
 '#514':'qcheck を回さない：qcheck.ok が無いと ro.py q_ok を済にできず gate.py post が止まる（ad23bf4）',
 '#517':'解析の未実施：ro.py の ana_* が残り、gate.py report が「できなかったこと」に書かせる',
 '#518':'本体ファイルの未反映（環境）：ro.py p7 は本体を写さないと済にできない（selfcheck coverage と同じ関所）',
 '#520':'X のアカウントのロック（環境）：00 起動パック 6章の手順',
 '#502':'設計表の形：design_check.py・gate.py post（対策295）',
 '#501':'トレンド候補の6要素：qcheck.py（対策294）',
 '#476':'創作：p_core の add() が src.md と照合（対策278・286）',
 '#472':'note の公開前の告知：arg.py が note_pub_N1.txt で止める（対策276）',
 '#479':'#1 の画像：arg.py（対策279）',
 '#469':'記録済みの方針の問い直し：qcheck.py SETTLED（対策274）',
 # 2026-11-22〜12-06 に本人が指摘したもの（12/7 の点検で全件を確かめた）
 '#391':'note の候補が時事・株式市場でない：claude/39 4章・対策267（候補の型）',
 '#408':'音声の「ええです」＝A：継続事項301（便の答えの読み方）',
 '#409':'候補に根拠が無い：継続事項302（29 今朝の材料に根拠つき）',
 '#410':'候補の遅れ：00 起動パック 0章2（29 が当日でなければその場で作る）',
 '#411':'便3の遅れ：00 起動パック 7章（便2の回答を受けたらすぐ）',
 '#412':'記録済みの半導体の方針を問う：qcheck.py SETTLED',
 '#413':'承認①の後に止める：ro.py・gate.py report（残りは「できなかったこと」へ）',
 '#430':'材料不足で字数割れ：p_core の add() の字数の下限・対策268（追加便）',
 '#438':'Anthropic の CSV の取り直し：qcheck.py SETTLED',
 '#439':'同じ型の問いの繰り返し：対策268・qcheck.py',
 '#440':'記録済みの半導体の方針を問う：qcheck.py SETTLED',
 '#441':'問いの文の崩れ：00 起動パック 7章（送る前に1本ずつ読む）',
 '#449':'朝の確認を本番の途中で：ro.py pre・gate.py post（対策297）',
 '#452':'差し替え案を設計表に：継続事項319（追加便で聞く）',
 '#456':'本体ファイルの未更新：ro.py p7（本体を写さないと済にできない）',
 '#465':'本体ファイルの未更新：ro.py p7（本体を写さないと済にできない）',
 '#466':'便1に候補を同梱しない：00 起動パック 0章2・対策273',
 '#470':'投稿の開始の遅れ：start.sh（道具を打ち直さない）・00 起動パック 6章',
 '#471':'道具の打ち直し：start.sh（対策275）',
 '#475':'日記に note の URL：p_core・scan.py（対策277）＋selfcheck posts',
 '#494':'土日祝の CSV：selfcheck q（#494）',
 '#495':'便1の自作：selfcheck q（「今日」）・指示欄（本人）',
 '#499':'便のコードブロック：selfcheck q（自動で外す）・qcheck.py',
 '#378':'候補の主題の重なり：selfcheck q（過去の題と照合）',
 '#395':'報告の英語：selfcheck report・jcheck.py',
 '#436':'後回し：selfcheck report',
 '#525':'便1の直後の Chrome の取得：ro.py trend・pre・prevcnt・reply が済でないと gate.py post が止まる（対策297・305）',
 '#526':'便2の遅さ：00 起動パック 0章 0′・対策305（便2の下書きを便1の返信の中で qcheck に通す）',
 '#527':'答え済みの聞き直し：answered.txt＋qcheck.py（対策300）',
 '#532':'継続事項の採番の衝突：00 起動パック 12章（12 本体と最新の記録の両方の最大値）',
 '#533':'IFTTT の一時的な失敗（環境）：Chrome で未投稿を確かめて再送（対策216）',
 '#447':'返信の英語：selfcheck report・jcheck.py',
 '#458':'返信案の文脈：selfcheck report',
 # 24 の再発系列（各系列の最新の番号）。12/7 の点検で系列ごとに止めを確かめた
 '#156':'ファイル名のアンダースコア：本体は project_write の path（実名）で書く。納品ファイルを作らない（対策122・163）',
 '#368':'投稿の引数の手入力：arg.py の出力だけ（対策225・254）＋投稿後の照合（対策302）',
 '#169':'メッセージの閉じ方：selfcheck report（最終行「？」）',
 '#171':'数値・文意の検算：fix.py・conv.py（対策173・251）',
 '#138':'反転構文：p_core の add()（対策136）',
 '#198':'採番の衝突：00 起動パック 12章（24 本体と最新の記録の両方の最大値）',
 '#263':'旧手順の残存：stale.py（対策227）',
 '#356':'外国語の判定：scan.py・scan_extra.py・gate post（対策259）＋selfcheck posts（约・指针・日付）',
 '#184':'投稿の分割：対策175（1返信1本・nx.sh）',
 '#158':'投稿番号と種別の表示：05 POST 出力形式（本文は会話に出さない）',
 '#335':'工程を止める・省く：ro.py・gate.py report（残りは「できなかったこと」）',
 '#321':'工程の順番：ro.py の順・gate.py post（サイトの図・日々の更新を投稿の前に確かめる）',
 '#357':'返信の言語：selfcheck report・jcheck.py',
 '#227':'返信が長い：00 起動パック 9章（原則5行）',
 '#233':'ニュースのプール不足：04 NEWS 1-1 の7（未達と明記）',
 '#281':'前日の記録の欠落：00 起動パック 2′（本体へ写していない記録を先に写す）',
 '#255':'成果物が画面に届かない：SendUserMessage（対策222）',
 '#252':'サブエージェントに材料が届かない：対策219',
 '#260':'料理名：p_core・scan.py（対策226）',
 '#360':'note の公開設定：build.py（note の画像が空なら止まる｜対策252）・API の eyecatch（対策250）',
 '#245':'日記の写真：x-images へ git push（10/19 解消）',
 '#264':'聞き間違い：対策229（決め台詞は復唱）',
 '#363':'getproj が使えない：start.sh（tools）・00 起動パック 2（mirror）',
 '#325':'サイトのフリー素材の再利用：31 SITE 3章（記録）',
 '#311':'note の質：ov.py・note_check.py・claude/39（対策233・236・242）',
 '#278':'容量の上限：size.py（対策234）',
 '#99':'監査前の共有：gate.py post（関所を通らないと投稿できない）',
 '#294':'待たせる言葉：selfcheck report・q',
 '#510':'便1で「今日」を聞く：指示欄に便1の全文（12/7 本人が貼った）＋selfcheck q',
 '#524':'月曜の作業の未実施：ro.py に曜日の項目・selfcheck report（#524）',
 '#523':'便2に返信案を入れない：selfcheck q（replies.txt）・ro.py reply（送った status URL か「返信なし」）',
}

def run(kind,path=None,fix=False):
    bad=0; fixed=0
    targets=[]
    if kind=='posts':
        for f in ('en.json','cn.json'):
            if os.path.exists(W+f): targets.append(W+f)
    elif path: targets=[path]
    for r in RULES:
        if r[1]!=kind: continue
        num,_,name,find,repair=r
        if find is f_weekday:
            for h in find(None): print('NG',num,name,'←',h); bad+=1
            continue
        if kind=='posts' and find in (f_rate_csv,f_site_charts,f_site_daily,f_daily_counts,f_bare_domain):
            hits=find(None)
            for h in hits: print('NG',num,name,'←',h); bad+=1
            continue
        for p in targets:
            t=open(p,encoding='utf-8').read()
            if kind=='posts' and p.endswith('en.json') and find in (f_cn_date,f_yueyue,f_zhizhen): continue
            hits=find(t)
            if not hits: continue
            if fix and repair:
                t2=repair(t)
                if p.endswith('.json'): json.loads(t2)
                if t2!=t: open(p,'w',encoding='utf-8').write(t2); fixed+=1; print('直した',num,name,os.path.basename(p),len(hits),'件'); continue
            for h in hits[:5]: print('NG',num,name,os.path.basename(p),'←',h)
            bad+=1
    print(f'selfcheck {kind}: 直した {fixed}／残り {bad}')
    return bad

def coverage(rec):
    t=open(rec,encoding='utf-8').read()
    nums=sorted(set(re.findall(r'^\|\s*(\d{3})\s*\|',t,re.M)),key=int)
    have=set()
    for r in RULES: have|=set(re.findall(r'\d{3}',r[0]))
    have|={k[1:] for k in NO_TOOL}
    miss=[n for n in nums if n not in have]
    for n in miss: print(f'NG #{n} に自動の点検（RULES）も、道具で止められない理由（NO_TOOL）も無い → selfcheck.py に1件足す')
    print(f'coverage: その日の失敗 {len(nums)} 件／対策あり {len(nums)-len(miss)}／無し {len(miss)}')
    return len(miss)

if __name__=='__main__':
    a=sys.argv[1:]; fix='--fix' in a; a=[x for x in a if x!='--fix']
    if a[0]=='list':
        for r in RULES: print(r[0],r[1],r[2],'（自動で直す）' if r[4] else '')
        for k,v in NO_TOOL.items(): print(k,'別の道具・手順',v)
        sys.exit(0)
    if a[0]=='coverage': sys.exit(1 if coverage(a[1]) else 0)
    sys.exit(1 if run(a[0],a[1] if len(a)>1 else None,fix) else 0)
