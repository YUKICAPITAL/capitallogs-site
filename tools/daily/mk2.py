import sys,subprocess,json
l=sys.argv[1]
t=subprocess.run(['python3','/home/claude/work/tools/arg.py',l,'2','--via-chrome'],capture_output=True,text=True).stdout.strip()
T=json.dumps(json.loads(t),ensure_ascii=False)
print('''await new Promise(r=>setTimeout(r,3000));await (async()=>{const T=%s;
const ta=document.querySelector('[data-testid="tweetTextarea_0"]');ta.focus();
const dt=new DataTransfer();dt.setData('text/plain',T);ta.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));await new Promise(r=>setTimeout(r,1500));
const norm=s=>s.replace(/\\s+/g,'');
const ok=[norm(ta.innerText)===norm(T),ta.innerText.indexOf('【')===0,document.querySelector('[data-testid="SideNav_AccountSwitcher_Button"]')?.innerText.split('\\n').pop()];
if(!(ok[0]&&ok[1]&&ok[2]===%s))return ['NG',ok];
document.querySelector('[data-testid="tweetButton"]').click();
for(let i=0;i<14;i++){await new Promise(r=>setTimeout(r,500));const a=[...document.querySelectorAll('[data-testid="toast"] a, [role="alert"] a')].map(a=>a.href).filter(h=>/status/.test(h));if(a.length)return ['OK',ok,a];}
return ['no toast',ok];})()'''%(T,json.dumps(sys.argv[2])))
