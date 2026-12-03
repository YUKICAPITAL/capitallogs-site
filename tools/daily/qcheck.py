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
}
t=open(sys.argv[1],encoding='utf-8').read()
hit=[(k,m.group(0)) for k,p in SETTLED.items() for m in [re.search(p,t)] if m]
for k,w in hit: print('NG 記録済みの方針:',k,'←',w)
if hit: sys.exit('STOP: 問い直しを外してから送る（対策274）')
print('qcheck OK 0件')
