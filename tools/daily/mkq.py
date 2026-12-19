import sys,subprocess,json
l,n,prevtitle=sys.argv[1],sys.argv[2],sys.argv[3]
t=subprocess.run(['python3','/home/claude/work/tools/arg.py',l,n,'--via-chrome'],capture_output=True,text=True).stdout.strip()
js='''await new Promise(r=>setTimeout(r,2500));await (async()=>{const T=%s;const P=%s;
const art=document.querySelector('article');art.querySelector('[data-testid="retweet"]').click();await new Promise(r=>setTimeout(r,1200));
const mi=[...document.querySelectorAll('[role="menuitem"]')].find(e=>['Quote','引用','引用する'].includes(e.innerText.trim()));mi&&mi.click();await new Promise(r=>setTimeout(r,2500));
const dl=document.querySelector('[role="dialog"]');const ta=dl.querySelector('[data-testid="tweetTextarea_0"]');ta.focus();
const dt=new DataTransfer();dt.setData('text/plain',T);ta.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));await new Promise(r=>setTimeout(r,1500));
const norm=s=>s.replace(/\\s+/g,'');
const ok=[!!mi,norm(ta.innerText)===norm(T),dl.innerText.includes(P),ta.innerText.indexOf('【')===0,document.querySelector('[data-testid="SideNav_AccountSwitcher_Button"]')?.innerText.split('\\n').pop()];
if(!(ok[0]&&ok[1]&&ok[2]&&ok[3]))return ['NG',ok];
dl.querySelector('[data-testid="tweetButton"]').click();
for(let i=0;i<14;i++){await new Promise(r=>setTimeout(r,500));const a=[...document.querySelectorAll('[data-testid="toast"] a, [role="alert"] a')].map(a=>a.href).filter(h=>/status/.test(h));if(a.length)return ['OK',ok,a];}
return ['no toast',ok];})()'''%(json.dumps(json.loads(t),ensure_ascii=False),json.dumps(prevtitle,ensure_ascii=False))
print(js)
