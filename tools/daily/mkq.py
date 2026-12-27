# シリーズ #2〜#7 の投稿（#2 は単独・#3〜#7 は引用）（X の前の画面・新しい画面の両方）。12/27 #592 対策333で作り直し：同じ番号は1日1回しか送れない
# 使い方（javascript_tool に出力を貼る。送る1本ごとに send → check の順）
#   python3 tools/mkq.py send  <ja|en|zh> 2                         x.com/compose/post で実行
#   python3 tools/mkq.py send  <ja|en|zh> <N> "<1つ前の題の先頭>"   1つ前の投稿の status のページで実行（#3〜#7）
#   python3 tools/mkq.py check <ja|en|zh> <N>                       検索ページ（この道具が出す URL）で実行。題がちょうど1本なら印を付ける
#   python3 tools/mkq.py url   <ja|en|zh>                           check で開く検索ページの URL
#   python3 tools/mkq.py clear                                      その日の印を全部消す（18本の照合が終わった後だけ）
# 止まる条件：同じ番号の送信の印がある／#3 以降で1つ前の番号の check が済んでいない／本文・引用先・アカウントが違う
# send の結果が何であっても send をやり直さない。必ず check。check が0本のときだけ、本人へ報告してから印を外す
import sys,subprocess,json,datetime
H={'ja':'capitallogs','en':'YUKICAPITALen','zh':'YUKICAPITALchin'}
D=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y%m%d')
def text(l,n):
    r=subprocess.run(['python3','/home/claude/work/tools/arg.py',l,n,'--via-chrome'],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    return json.loads(r.stdout.strip())
J=lambda x:json.dumps(x,ensure_ascii=False)
ACC='''const acct=((document.querySelector('[data-testid="SideNav_AccountSwitcher_Button"]')||document.querySelector('button[aria-label="Account menu"]'))?.innerText||'').split('\\n').pop().trim();'''
def send(l,n,prev,dry=False):
    return '''await (async()=>{const T=%s,P=%s,L=%s,N=%d,D=%s,H=%s,DRY=%s;
const w=ms=>new Promise(r=>setTimeout(r,ms)),norm=s=>(s||'').replace(/\\s+/g,''),K=k=>'yk_'+k+'_'+D+'_'+L+'_'+N,KP='yk_ok_'+D+'_'+L+'_'+(N-1);
if(localStorage.getItem(K('sent')))return ['STOP 同じ番号は送信済み。check で確かめる',localStorage.getItem(K('sent'))];
if(N>2&&!localStorage.getItem(KP)&&!DRY)return ['STOP 1つ前の番号の check が済んでいない'];
%s
if(acct!=='@'+H)return ['STOP アカウントが違う',acct];
if(N>2){const art=document.querySelector('article');if(!art||!norm(art.innerText).includes(norm(P)))return ['STOP 開いている投稿が1つ前の番号ではない'];
const rb=art.querySelector('[data-testid="retweet"]')||[...art.querySelectorAll('button')].find(b=>/Repost|リポスト/.test(b.getAttribute('aria-label')||''));if(!rb)return ['STOP リポストのボタンが無い'];
rb.click();await w(1300);
const mi=[...document.querySelectorAll('[role="menuitem"]')].find(e=>['Quote','引用','引用する'].includes(e.innerText.trim()));if(!mi)return ['STOP 引用のメニューが無い'];
mi.click();await w(2500);}
const dl=[...document.querySelectorAll('[role="dialog"]')].find(d=>d.querySelector('textarea,[contenteditable="true"]'));if(!dl)return ['STOP 入力欄が無い'];
const ta=dl.querySelector('[data-testid="tweetTextarea_0"]')||dl.querySelector('textarea,[contenteditable="true"]');ta.focus();
const val=()=>ta.tagName==='TEXTAREA'?ta.value:ta.innerText;
const dt=new DataTransfer();dt.setData('text/plain',T);ta.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));await w(1500);
if(!val()&&ta.tagName==='TEXTAREA'){Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(ta,T);ta.dispatchEvent(new Event('input',{bubbles:true}));await w(1200);}
const bt=dl.querySelector('[data-testid="tweetButton"]')||[...dl.querySelectorAll('button')].find(b=>['Post','ポストする'].includes(b.innerText.trim()));
const ok={本文:norm(val())===norm(T),引用先:N===2||norm(dl.innerText).includes(norm(P)),ボタン:!!bt&&!bt.disabled&&bt.getAttribute('aria-disabled')!=='true'};
if(!(ok.本文&&ok.引用先&&ok.ボタン))return ['STOP 送る前の確認で不一致',ok];
if(DRY)return ['DRY 送る直前まで通った（送っていない）',ok];
localStorage.setItem(K('sent'),new Date().toISOString());
if(!localStorage.getItem(K('sent')))return ['STOP 印を付けられない。送っていない'];
bt.click();await w(4000);
return ['送信のボタンを1回押した。次は必ず check（send をやり直さない）',ok];})()'''%(J(text(l,n)),J(prev),J(l),int(n),J(D),J(H[l]),'true' if dry else 'false',ACC)
def check(l,n):
    ti=text(l,n).split('\n')[0]
    return '''await (async()=>{const TI=%s,L=%s,N=%d,D=%s,H=%s;const w=ms=>new Promise(r=>setTimeout(r,ms)),norm=s=>(s||'').replace(/\\s+/g,'');
if(!location.pathname.startsWith('/search')||!decodeURIComponent(location.search).includes('from:'+H))return ['STOP 検索ページではない'];
const m=new Set();let seen=0;for(let i=0;i<14;i++){document.querySelectorAll('article').forEach(a=>{const h=[...a.querySelectorAll('a[href*="/status/"]')].map(x=>x.getAttribute('href')).find(h=>new RegExp('^/'+H+'/status/\\\\d+$').test(h));if(!h)return;seen++;const f=(a.innerText.match(/【[^】]*】/)||[''])[0];if(norm(f)===norm(TI))m.add(h)});scrollBy(0,900);await w(700);}
if(!seen)return ['STOP 投稿が1つも読めない。0本と見なさない。開き直してもう一度 check'];
if(m.size===1){localStorage.setItem('yk_ok_'+D+'_'+L+'_'+N,[...m][0]);return ['OK ちょうど1本。次の番号へ',[...m][0]];}
return ['STOP '+m.size+'本。次を送らずに本人へ報告',[...m]];})()'''%(J(ti),J(l),int(n),J(D),J(H[l]))
if __name__=='__main__':
    a=sys.argv[1:]
    if not a or a[0] not in('send','dry','check','url','clear'): sys.exit(__doc__ or '使い方：mkq.py send|check|url|clear（先頭の説明を読む）')
    if a[0] in('send','dry'):
        if int(a[2])>2 and len(a)<4: sys.exit('STOP: 1つ前の題の先頭が要る')
        print(send(a[1],a[2],a[3] if int(a[2])>2 else '',a[0]=='dry'))
    elif a[0]=='check': print(check(a[1],a[2]))
    elif a[0]=='url':
        d=datetime.datetime.strptime(D,'%Y%m%d').strftime('%Y-%m-%d'); print(f'https://x.com/search?q=from%3A{H[a[1]]}%20since%3A{d}_00%3A00%3A00_JST&f=live')
    else: print("Object.keys(localStorage).filter(k=>k.startsWith('yk_')).map(k=>(localStorage.removeItem(k),k))")
