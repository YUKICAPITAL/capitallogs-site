# 対策274：便の問いに記録済みの方針の問い直しが無いかを送る前に止める（24 #469）
# 使い方: python3 tools/qcheck.py work/q.md   （送る問いの全文を q.md に書いてから）
import sys,re
SETTLED={
 '為替（ドルのまま・円に替えない）':r'円に(替|換|戻)|ドルのまま|ドルを円|為替.*(理由|なぜ)',
 '銀行株（金利が下がるまで持つ・決算を見ない）':r'銀行株.*(売|理由|なぜ|持ち続け)',
 '半導体（持たない）':r'半導体.*(買わ|持たな|理由|なぜ)|エヌビディア.*(買わ|持たな)',
 '借入（借金で株を買わない）':r'借(入|金).*(株|理由|なぜ)',
 'Anthropic の口座（個人1,500株・法人0株）':r'(Anthropic|アンソロピック).*(口座|CSV|株数)',
 'テーマ株（追わない）':r'テーマ株',
 '次男の目（書いてよい・病名は書かない｜12/7）':r'(次男|目).*(書いて(よ|い)|載せて|弱視)',
 '為替介入（あまり気にしない｜12/6）':r'介入.*(気に|どう思|理由)',
}
import subprocess,os
# 12/7 本人「自動でミスをチェックして直す機能」：先に selfcheck で直せるミスを直す（コードブロック・デスクトップの提案・答え済みの問い）
_r=subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'selfcheck.py'),'q',sys.argv[1],'--fix'],capture_output=True,text=True); print(_r.stdout.strip())
t=open(sys.argv[1],encoding='utf-8').read()
hit=[(k,m.group(0)) for k,p in SETTLED.items() for m in [re.search(p,t)] if m]
# 対策293：便の質問・候補はコードブロックに入れない（24 #499）
if '```' in t: hit.append(('コードブロック（普通の文で送る｜対策293）','```'))
# 対策294：トレンド候補は1本ごとに 見出し・概要・A・B・C・D の6要素（24 #501）
sec=None; blocks=[]
for line in t.split('\n'):
    s_=line.strip()
    if s_.startswith(('■','【','##')): sec='trend' if 'トレンド' in s_ else None; continue
    if sec=='trend' and re.match(r'^[①-⑳]',s_): blocks.append([s_]); continue
    if sec=='trend' and blocks: blocks[-1].append(s_)
for b in blocks:
    body='\n'.join(b[1:])
    lack=[k for k,p in (('概要',r'^概要'),('A',r'^A[：:）)]'),('B',r'^B[：:）)]'),('C',r'^C[：:）)]'),('D',r'^D[：:）)]')) if not re.search(p,body,re.M)]
    if lack: hit.append(('トレンド候補の要素不足（対策294）',b[0][:20]+' に '+'・'.join(lack)+' が無い'))
if 'トレンド' in t and not blocks: hit.append(('トレンド候補（対策294）','「■トレンド」の節に ①〜 の候補が無い'))
# 12/7 対策300：その日に答え済みの項目を聞き直さない（24 #513）。答えを受けたら work/answered.txt に1行1語で足す
import os,datetime
A='/home/claude/work/answered.txt'
_AK=[]
for _f in (A, os.path.join(os.path.dirname(os.path.abspath(__file__)),'answered_base.txt')):
    if os.path.exists(_f): _AK+=[l.strip() for l in open(_f,encoding='utf-8') if l.strip() and not l.startswith('#')]
if _AK:
    for kw in sorted(set(_AK)):
        for line in t.split('\n'):
            if kw in line and ('？' in line or '?' in line or 'ますか' in line or 'ですか' in line): hit.append(('答え済みの項目の聞き直し（対策300）',kw+' ← '+line.strip()[:30]))
# 12/7 対策299：トレンド候補は、便1の直後にこの会話の Chrome で取った当日の X のトレンド（work/trend_x.txt・1行目に当日の日付）から作る（24 #511）
if 'トレンド' in t:
    today=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y-%m-%d')
    if not os.path.exists('/home/claude/work/trend_x.txt') or today not in open('/home/claude/work/trend_x.txt',encoding='utf-8').readline():
        hit.append(('X のトレンドを取っていない（対策299）','work/trend_x.txt の1行目に '+today+' と取得時刻、続けて Chrome で見たトレンドとニュースタブを書く'))
if _r.returncode: hit.append(('selfcheck q','直せないミスが残っている（上の NG）'))
for k,w in hit: print('NG',k,'←',w)
if hit: sys.exit('STOP: 直してから送る（対策274・293・294）')
print('qcheck OK 0件')
# 対策300：OK の記録（ro.py q_ok はこれが無いと済にできない｜24 #514）
open('/home/claude/work/qcheck.ok','a').write((datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y-%m-%d %H:%M')+' '+sys.argv[1]+'\n')
