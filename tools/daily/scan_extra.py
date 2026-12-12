# 対策259：英中の追加走査（scan.py の後に必ず｜24 #356・#433・#474・#480）
# usage: python3 tools/scan_extra.py en|zh → 違反0本でなければ終了コード1
import json,re,sys
l=sys.argv[1]; P=json.load(open('/home/claude/work/'+('en.json' if l=='en' else 'cn.json')))
R={'zh':[(r'约[为合]?约|超过约|约为约','约の重なり'),(r'(?<![\d.])0美元|(?<![\d.,])0元人民币','0美元・0元（1,000円未満は小数2桁）'),(r'指针','指针→指南')],
   'en':[(r'(?<![\d.,])\$0(?![.,\d])','$0（1,000円未満は小数2桁）'),(r'about about|approximately about','about の重なり')]}[l]
bad=0
for n,s in P.items():
    body='\n'.join(x for x in s.split('\n') if not x.startswith(('Rate:','汇率：','#')))
    ng=[lab for pat,lab in R if re.search(pat,body)]
    # #552：告知の題を決まり文句で始めない（New on my site:／网站新文章：／I wrote on note など）
    if re.match(r'【\s*(New on my (site|note)|New (article|note)|I wrote|网站新文章|网站新|新文章|我在note|note新文章)',s): ng.append('告知の題が決まり文句で始まる（#552）')
    # 円建ての金額の残り（為替レートの 150〜170 円台は除く＝1,000未満で単位語なし）
    for m in re.finditer(r'([\d][\d,]*(?:\.\d+)?)\s*(万|亿|million |billion |trillion )?(?:日元|yen)',body,re.I):
        v=float(m.group(1).replace(',',''))
        if m.group(2) or v>=1000: ng.append('円の金額の残り:'+m.group(0))
    if ng: bad+=1; print('#'+str(n),ng)
print(f'scan_extra {l}: 違反 {bad}本'); sys.exit(1 if bad else 0)
