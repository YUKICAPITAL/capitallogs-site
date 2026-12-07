/* サイトの記録係へ、表示を1回だけ知らせる（Cookie なし・個人情報なし｜worker/ 参照）
   数えないもの：自動操作のブラウザ（Playwright など）、検索ロボット、?nocount=1 で開いた端末 */
(function(){
  try{
    if(navigator.webdriver) return;
    if(/bot|crawl|spider|headless|lighthouse|preview/i.test(navigator.userAgent)) return;
    if(location.hostname!=='yuki-capital.com'&&location.hostname!=='www.yuki-capital.com') return;
    if(/[?&]nocount=1/.test(location.search)) localStorage.setItem('nocount','1');
    if(/[?&]nocount=0/.test(location.search)) localStorage.removeItem('nocount');
    if(localStorage.getItem('nocount')==='1') return;
  }catch(e){}
  var body=JSON.stringify({p:location.pathname,r:document.referrer||'',l:document.documentElement.getAttribute('data-lang')||''});
  var url='https://api.yuki-capital.com/e';
  try{ if(navigator.sendBeacon&&navigator.sendBeacon(url,body)) return; }catch(e){}
  try{ fetch(url,{method:'POST',body:body,mode:'no-cors',keepalive:true}); }catch(e){}
})();
