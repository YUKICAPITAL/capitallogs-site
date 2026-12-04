# 対策260：本人への返信は日本語だけ。URL・コード・社名を除き英字の語が5語以上続く行0件
# usage: python3 tools/jcheck.py work/report.md
import re,sys
t=open(sys.argv[1],encoding='utf-8').read(); bad=0
for i,l in enumerate(t.split('\n'),1):
    s=re.sub(r'https?://\S+|`[^`]*`|@\w+','',l)
    if re.search(r'(?:\b[A-Za-z][A-Za-z\'-]*\b[\s,]+){4}\b[A-Za-z]',s): bad+=1; print(i,l[:80])
print('英字5語以上の行',bad); sys.exit(1 if bad else 0)
