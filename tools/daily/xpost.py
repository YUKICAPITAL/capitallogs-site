# 12/31 対策343：X の本文を会話で手で写さない。ファイルをそのままページに読み込み、送る直前に全文が一致したときだけ送る
# （12/31 は 54本＋告知7本をこの形で出し、重複0・欠け0。IFTTT は Chrome に届かない日の代わりに使う）
#   python3 tools/xpost.py pack   up/txt.json を作る（ja.json・en.json・cn.json・s.json・notice.json を1つにまとめ、arg.py の止めを全部通して切符を出す）
#   python3 tools/xpost.py js     ページで実行する JS を出す（下の手順の 3）
#   python3 tools/xpost.py rec <言語> <番号> <status URL>   記録（シリーズは series_new.txt、ほかは runs_all.txt）
# 手順：1) その言語のアカウントで x.com/<ハンドル> を開く  2) 入力欄を足して up/txt.json を file_upload で渡す（js の1行目）
#       3) js を実行  4) 1本ずつ  await __q('ja','2',null,true) で送る直前まで試す → __q('ja','2',null,false) で送る
#       シリーズ #3〜#7 は3つ目に1つ前の番号を渡す（引用）。返りが OK のときだけ次へ。CHECK・STOP なら送り直さず、画面で本数を確かめる
#       5) 言語を変えたら開き直して 3) から。最後に await __cnt('ja') が [[],本数] なら重複も欠けも無い
import sys,json,os,subprocess,datetime
W='/home/claude/work/'
def load(f): return json.load(open(W+f,encoding='utf-8')) if os.path.exists(W+f) else {}
def pack():
    d={'ja':{str(p['n']):p['text'] for p in load('ja.json')},'en':load('en.json'),'zh':load('cn.json')}
    for n,v in load('s.json').items():
        for l in d: d[l][n]=v[l]
    for n,t in load('notice.json').items(): d['ja'][n]=t
    kinds={str(p['n']):p.get('kind','') for p in load('ja.json')}
    for l in d:
        for n in list(d[l]):
            a=['python3',W+'tools/arg.py',l,n]+(['--via-chrome'] if kinds.get(n)=='シリーズ' else [])
            r=subprocess.run(a,capture_output=True,text=True)
            if r.returncode: print('入れない',l,n,(r.stdout+r.stderr).strip()[:120]); d[l].pop(n); continue
            if json.loads(r.stdout.strip().split('\n')[-1])!=d[l][n]: sys.exit(f'STOP: {l} #{n} が arg.py の本文と違う')
    os.makedirs(W+'up',exist_ok=True); json.dump(d,open(W+'up/txt.json','w',encoding='utf-8'),ensure_ascii=False)
    print('up/txt.json',{l:len(v) for l,v in d.items()})
D=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y%m%d')
JS=r"""// 1回目：入力欄を足す（この後 find → file_upload で up/txt.json を渡す）
// const i=document.createElement('input');i.type='file';i.id='ykfile';i.setAttribute('aria-label','ykfile upload');i.style.cssText='position:fixed;left:10px;bottom:10px;z-index:99999';document.body.appendChild(i);
{const f=document.querySelector('#ykfile');if(f&&f.files[0]){localStorage.setItem('yk_txt',await f.files[0].text());f.remove();}}
window.__w=ms=>new Promise(r=>setTimeout(r,ms));window.__n=s=>(s||'').replace(/\s+/g,'');
window.__T=l=>JSON.parse(localStorage.yk_txt)[l];
window.__fill=async(l,n,prev,dry)=>{const H={ja:'capitallogs',en:'YUKICAPITALen',zh:'YUKICAPITALchin'}[l],T=__T(l),t=T[n],K='yk_sent_@D@_'+l+'_'+n;
if(!t)return ['STOP no text'];if(localStorage.getItem(K))return ['STOP sent already'];
const ac=((document.querySelector('[data-testid="SideNav_AccountSwitcher_Button"]')||document.querySelector('button[aria-label="Account menu"],button[aria-label="アカウントメニュー"]'))?.innerText||'');if(!ac.includes('@'+H))return ['STOP account',ac];
const dlg=()=>[...document.querySelectorAll('[role="dialog"]')].find(d=>d.querySelector('textarea,[contenteditable="true"]'));const d=dlg();if(!d)return ['STOP no dialog'];
const ta=d.querySelector('[data-testid="tweetTextarea_0"]')||d.querySelector('textarea,[contenteditable="true"]');ta.focus();const val=()=>ta.tagName==='TEXTAREA'?ta.value:ta.innerText;
if(__n(val())!==__n(t)){if(__n(val()))return ['STOP box not empty'];const dt=new DataTransfer();dt.setData('text/plain',t);ta.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));await __w(1500);
if(!val()&&ta.tagName==='TEXTAREA'){Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(ta,t);ta.dispatchEvent(new Event('input',{bubbles:true}));await __w(1200);}}
const b=d.querySelector('[data-testid="tweetButton"]')||[...d.querySelectorAll('button')].find(b=>['Post','ポストする','ポスト'].includes(b.innerText.trim()));
const ok=[__n(val())===__n(t),!prev||__n(d.innerText).includes(__n(T[prev].split('\n')[0])),!!b&&!b.disabled&&b.getAttribute('aria-disabled')!=='true'];
if(!ok.every(Boolean))return ['STOP check',ok];if(dry)return ['DRY',ok];localStorage.setItem(K,new Date().toISOString());b.click();await __w(3500);return ['SENT',!dlg()];};
window.__art=(l,n)=>{const ti=__n(__T(l)[n].split('\n')[0]);return [...document.querySelectorAll('article')].filter(a=>__n((a.innerText.match(/【[^】]*】/)||[''])[0])===ti)};
window.__id=a=>[...a.querySelectorAll('a[href*="/status/"]')].map(x=>x.getAttribute('href')).find(h=>/^\/(capitallogs|YUKICAPITALen|YUKICAPITALchin)\/status\/\d+$/.test(h));
window.__q=async(l,n,prev,dry)=>{scrollTo(0,0);await __w(500);const open=[...document.querySelectorAll('[role="dialog"]')].some(d=>d.querySelector('textarea,[contenteditable="true"]'));
if(!open){if(prev){const A=__art(l,prev);if(A.length!==1)return ['STOP prev',A.length];const rb=A[0].querySelector('[data-testid="retweet"]')||[...A[0].querySelectorAll('button')].find(b=>/Repost|リポスト/.test(b.getAttribute('aria-label')||''));if(!rb)return ['STOP rb'];rb.scrollIntoView({block:'center'});rb.click();await __w(1200);
const m=[...document.querySelectorAll('[role="menuitem"]')].find(e=>['Quote','引用','引用する'].includes(e.innerText.trim()));if(!m)return ['STOP menu'];m.click();}
else (document.querySelector('[data-testid="SideNav_NewTweet_Button"]')||document.querySelector('a[href="/compose/post"]')).click();await __w(2300);}
const r=await __fill(l,n,prev,dry);if(r[0]!=='SENT')return r;scrollTo(0,0);await __w(1500);const B=__art(l,n);
if(B.length===1){localStorage.setItem('yk_ok_@D@_'+l+'_'+n,__id(B[0]));return ['OK',n,__id(B[0])];}return ['CHECK '+B.length,n];};
window.__cnt=async(l)=>{const T=__T(l),m={};for(let i=0;i<26;i++){document.querySelectorAll('article').forEach(a=>{const h=__id(a);if(!h)return;const f=__n((a.innerText.match(/【[^】]*】/)||[''])[0]);(m[f]=m[f]||new Set()).add(h)});scrollBy(0,700);await __w(600);}
const o=Object.keys(T).map(n=>[n,(m[__n(T[n].split('\n')[0])]||new Set()).size]);return [o.filter(x=>x[1]!==1),o.length]};
Object.keys(__T('ja')).length"""
if __name__=='__main__':
    a=sys.argv[1:]
    if a[:1]==['pack']: pack()
    elif a[:1]==['js']: print(JS.replace('@D@',D))
    elif a[:1]==['rec']:
        l,n,u=a[1:4]; k=[p.get('kind','') for p in load('ja.json') if str(p['n'])==n]
        if '/status/' not in u: sys.exit('STOP: status の URL が要る')
        if k==['シリーズ']: open(W+'series_new.txt','a').write(f'{l} {n} {u}\n'); print('記録',l,n)
        else: sys.exit(subprocess.run(['python3',W+'tools/postlog.py',l,n,u]).returncode)
    else: sys.exit('使い方：xpost.py pack｜js｜rec <言語> <番号> <URL>')
