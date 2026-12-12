import re, json
from collections import Counter
RANGE={'告知':(150,400),'資本移動':(400,600),'ニュース':(600,700),'長文':(900,1200),'判断枠':(700,900),'トレンド':(300,500),'日記':(600,800),'シリーズ':(900,1200),'資本枠':(400,600),'週間の振り返り':(600,800),'来週の予定':(400,600)}
PARAS={'ニュース':7,'長文':10,'判断枠':8,'トレンド':4,'日記':5,'シリーズ':10,'週間の振り返り':5,'来週の予定':4}
BAN=['いつも','必ず','まさに','に他ならない','ぶっちゃけ','じゃん','っしょ','ヤバい','馬鹿','アホ','歴史的転換点','いかがでしたでしょうか','以上を踏まえると','じゃないでしょうか','心当たりはある','と一瞬思った','そこで思った','僕はそう感じた','正直','率直に言って','ここで気づいた','考えてみた',
 '間違いない','明らかに','当然','絶対に','しかない','に決まっている','べきだ','言うまでもなく','決して','以外にない','疑いようがない',
 'ということになる','という点だ','というのは、要するに','という状態になっている','という意味では','ということだ','とはいえ','もっとも','そうは言っても',
 '参考までに','念のため','あらかじめ','一応','も書いておく','を置いておく','しておきたい','と言っておく','というわけだ','と言えるだろう',
 '引っかかっているのは','気になるのは','確認しておきたいのは','革命的','パラダイムシフト','ゲームチェンジャー','まとめると','皆さん','ですよね']
OUTSIDE=['興味深い','面白い','つもりだ','気がする','楽しみ','安心した','驚いた','感じた','ずっと']
CUISINE=['シューマイ','焼売','春巻','酢豚','ビーフン','ザーサイ','ピータン','麻婆','餃子','炒飯','チャーハン','担々','小籠包','点心','回鍋肉','青椒肉絲','中華料理','チャーシュー','叉焼','蒸し鶏']
GENERIC=['大事だ','重要だ','考えさせられ','勉強になる','大切だ','学びがある']
TAKE_MARK=r'[0-9０-９]|なら|たら|ときは|時は|順番|順に|条件|見るのは|分けて|割って|比べ|並べ|だけを見|先に|後に'
REV=[r'ではなく',r'ではない。[^。]*だ。',r'じゃなくて']
UNITS=('億円','万円','万人','億ドル','ドル','千円')
ME=r'僕|昨日|今朝|最近|今週|先週|今月|私'
ABSTRACT_EN=('AI','KPI','ETF','IPO','CPI','VC')
POSTS=[]
DAN={'ニュース':2,'トレンド':2,'日記':2,'長文':3,'シリーズ':3,'判断枠':3,'週間の振り返り':2,'来週の予定':2}
DAN_RE=r'(?<!よう)(?<!そう)(だ|である)[。！]$'
SRC_OK=r'^(2-|U\d|20 PERSONA|02|03|10|22|CSV|本人|承認)'
def concrete(s,tw): return bool(re.search(r'[0-9０-９]|[ァ-ヶー]{3,}|[A-Za-z]',s)) or any(t and t in s for t in tw)
def xlen(s):
    s2=re.sub(r'https?://\S+','U'*23,s); return sum(1 if ord(c)<128 else 2 for c in s2)
def sents(p): return [x for x in re.split(r'(?<=[。？！])',p) if x.strip()]
def P(*xs): return list(xs)
# 対策278・286：本人の段落は src.md の原文ラベル（2-A-1・Q12 など）に戻れること。完了の言い方は原文に同じ語があるときだけ（24 #476）
import os as _os
_DONE=[('買い増した','買い増'),('買った','買'),('売った','売'),('乗り換えた','乗り換え'),('替えた','替え'),('購入した','購入'),('契約した','契約'),('申し込んだ','申し込'),('注文した','注文'),('利益確定した','利益確定'),('始めた','始め'),('やめた','やめ'),('決めた','決め'),('辞めた','辞め'),('引っ越した','引っ越')]
def _srcmd():
    f='/home/claude/work/src.md'
    return open(f,encoding='utf-8').read().split('\n') if _os.path.exists(f) else None
def check_src(paras,srcs):
    L=_srcmd(); out=[]
    if L is None: return ['work/src.md が無い（本人の原文を先に貼る｜対策278）']
    for i,(t,sr) in enumerate(zip(paras,srcs),1):
        if sr is None: continue
        if sr.strip()=='本人': out.append(f'P{i} 出典が「本人」だけ（Q番号か 2-A-n を書く）'); continue
        if re.match(r'^2-(C-1|T-1|S-1)\b',sr) and not re.search(r'Q\d+\s*$',sr): continue   # 候補の材料（記事・トレンド）。本人の発言ではない
        m=re.search(r'(Q\d+)\s*$',sr) or re.search(r'^2-C-2\s+(\d+)\s*$',sr) or re.match(r'(2-[A-Z]-\d)',sr)
        if not m: continue
        lab=m.group(1); lab=('Q'+lab) if lab.isdigit() else lab; hit=[l for l in L if re.match(re.escape(lab)+r'(?![0-9])',l.strip()) or re.search(r'(^|[（(\s・。])'+re.escape(lab)+r'(?![0-9])[:：\s]',l)]
        if not hit: out.append(f'P{i} 出典 {lab} が src.md に無い'); continue
        src_t=''.join(hit)
        for w,stem in _DONE:
            if re.search(re.escape(w)+r'(?=[。、]|ので|から|ばかり|ところ|$)',t) and stem not in src_t: out.append(f'P{i} 「{w}」が原文 {lab} に無い（意向を完了にしない｜対策278）')
        for h,hp in (('ことにしている','ことにしている'),('いつも','いつも'),('毎回','毎回'),('必ず','必ず'),('毎日','毎日(?!の)'),('決まって','決まって'),('欠かさず','欠かさず')):
            if re.search(hp,t) and h not in src_t: out.append(f'P{i} 習慣の言い方「{h}」が原文 {lab} に無い（1回の話を習慣にしない｜対策286）')
    return out

def add(n,kind,title,paras,close,url=None,tags=None,take=None,mine=None,allow=(),listblock=None):
    k=([x for x in RANGE if kind.startswith(x)] or [x for x in RANGE if x in kind])[0]
    srcs=[p[1] if isinstance(p,tuple) else None for p in paras]; paras=[p[0] if isinstance(p,tuple) else p for p in paras]
    body='\n\n'.join(paras); parts=[title]+([listblock] if listblock else [])+[body]+([url] if url else [])+[' '.join(tags)]
    text='\n\n'.join(parts); count=len((title+(listblock or '')+body).replace('\n','')); err=[]
    lo,hi=RANGE[k]
    if not lo<=count<=hi: err.append(f'字数{count}({lo}-{hi})')
    # 12/12 #552（本人「サイトに書いた／ノートに書いた で統一されてると違和感」）：告知の題は記事の答えか問いで書く。決まり文句で始めない・同じ日の告知と頭をそろえない
    if k=='告知':
        if re.match(r'【\s*(サイト|note|ノート|記事)\s*(に|を)\s*(書いた|まとめた|公開)',title): err.append('告知の題が「サイトに書いた／noteを書いた」で始まる（記事の答えか問いで書く｜#552）')
        if any(p.get('kind')=='告知' and p.get('title','')[:5]==title[:5] for p in POSTS): err.append('告知の題の頭が同じ日の別の告知とそろっている（#552）')
    if k in PARAS and len(paras)!=PARAS[k]: err.append(f'段落{len(paras)}≠{PARAS[k]}')
    for i,p in enumerate(paras):
        c=len(sents(p))
        if not k.startswith('資本') and not 2<=c<=4: err.append(f'P{i+1}文数{c}')
    long=[s for p in paras for s in sents(p) if len(s)>40]
    if len(long)>2: err.append(f'40字超{len(long)}文')
    rev=sum(len(re.findall(r,body)) for r in REV)
    if rev>1: err.append(f'反転{rev}')
    err+=['禁止:'+w for w in BAN if w in text]
    err+=['料理名:'+w for w in CUISINE if w in text and w not in allow]
    err+=['発言外:'+w for w in OUTSIDE if w in body and w not in allow]
    if body.count('思っている')>2: err.append('思っている>2')
    if not (title.startswith('【') and title.endswith('】')): err.append('タイトル')
    if not tags or len(tags)<6: err.append('タグ')
    if k=='ニュース' and not url: err.append('URL')
    # 対策277（24 #475）：URL を付けてよいのはニュースと告知（S・N）だけ。note の URL は告知 N だけ。告知以外の本文で note を宣伝しない
    if url and k not in ('ニュース','告知'): err.append('URL不可（ニュース・告知以外｜対策277）')
    if url and 'note.com' in url and not str(n).startswith('N'): err.append('note のURLは告知Nだけ（対策277）')
    if k!='告知' and re.search(r'note(に|で|を|の記事)',body) and 'note' not in allow: err.append('本文で note を告知している（告知Nに分ける｜対策277）')
    if k not in ('資本移動','資本枠','告知'):
        if not take: err.append('持ち帰りの一文なし')
        else:
            if take not in body: err.append('持ち帰りが本文に無い')
            if not re.search(TAKE_MARK,take): err.append('持ち帰りに数字・条件・順序が無い')
            if any(g in take for g in GENERIC): err.append('持ち帰りが一般論')
    if mine and mine not in paras[-1]: err.append('本人の言い方が締めに無い:'+mine)
    tw=[t.lstrip('#') for t in (tags or [])]; flat=(title+body).replace(' ','').lower(); look=[]
    for t in tw:
        if t.lower() in flat: continue
        if re.match(r'[A-Za-z]',t) and t not in ABSTRACT_EN: err.append('本文に無い英字タグ:'+t)
        else: look.append(t)
    ss=[x.strip() for p in paras for x in sents(p)]
    c3=[x for x in ss if x.count('、')>=3]
    if len(c3)>1: err.append(f'読点3つ以上{len(c3)}文')
    for i,p in enumerate(paras):
        rep=[w for w,c in Counter(re.findall(r'[一-龥ァ-ヶー]{2,}',p)).items() if c>=3 and w not in UNITS and not any(w in t for t in tw)]
        if rep: err.append(f'P{i+1}同じ名詞3回:'+'・'.join(rep))
    ends=[re.sub(r'[。？！]$','',x)[-2:] for x in ss]; run=1
    for i in range(1,len(ends)):
        run=run+1 if ends[i]==ends[i-1] else 1
        if run==4: err.append(f'語尾4連続「{ends[i]}」')
    top=[w for w,c in Counter(x[:2] for x in ss).items() if c>=4]
    if top: err.append('同じ文頭4文以上:'+'・'.join(top))
    head=''.join(ss[:2]); me=bool(re.search(ME,head))
    if not concrete(title,tw): err.append('タイトルに固有名詞・数字なし')
    if ss and not concrete(head,tw): err.append('冒頭2文に数字・固有名詞なし')
    if look: print(f'#{n} 要目視｜本文に無いタグ（抽象名詞なら可・固有名詞なら不可）', look)
    dan=[x for x in ss if re.search(DAN_RE,x)]
    if k in DAN and len(dan)>DAN[k]: err.append(f'文末の断定{len(dan)}文(上限{DAN[k]})')
    err+=check_src(paras,srcs)
    weak=[i+1 for i,sr in enumerate(srcs) if sr is not None and not re.match(SRC_OK,sr)]
    if len(weak)>1: err.append(f'本人発言以外の段落{len(weak)}(P{weak})')
    # 12/6：シリーズであることを見せない（予告・前後の回への言及｜05 POST【5】・04 NEWS 3章）
    if k=='シリーズ':
        sr=re.findall(r'明日(?:から|は|以降)|次回|前回|続き|シリーズ|連載|第[0-9０-９一二三四五六]+回|[0-9０-９一二三四五六]+回目|順に追|[0-9０-９一二三四五六]つの年号|(?:歴史|行方|年表)を追(?:って|う)|この(?:発明|会社)は、?やがて',text)
        if sr: err.append('シリーズの予告・回の言及:'+'・'.join(sorted(set(map(str,sr)))))
    x=xlen(text)
    if x>3600: err.append('X換算')
    POSTS.append(dict(n=n,kind=kind,title=title,text=text,count=count,x=x,close=close,rev=rev,take=take,err=err,long=len(long),me=me))
    print(f'#{n} {kind} {count}字 X{x} 反転{rev} 締め{close}','OK' if not err else 'NG '+str(err))
    return not err
def finish(path='/home/claude/work/ja.json'):
    bad=[p['n'] for p in POSTS if p['err']]
    cl={}; [cl.__setitem__(p['close'],cl.get(p['close'],0)+1) for p in POSTS]
    body=[p for p in POSTS if not p['kind'].startswith(('資本移動','資本枠','告知'))]; me=sum(1 for p in body if p['me'])
    print('合格',len(POSTS)-len(bad),'/',len(POSTS),'不合格',bad,'締め',cl,'反転本数',sum(1 for p in POSTS if p['rev']),
          f'冒頭に本人 {me}/{len(body)}',('OK' if me*2>=len(body) else 'NG（半数以上に置く｜㉜(c)）'))
    json.dump(POSTS,open(path,'w'),ensure_ascii=False,indent=1)
