# 対策260：本人への返信は日本語だけ。URL・コード・社名を除き英字の語が5語以上続く行0件
# usage: python3 tools/jcheck.py work/report.md
import re,sys
t=open(sys.argv[1],encoding='utf-8').read(); bad=0
for i,l in enumerate(t.split('\n'),1):
    s=re.sub(r'https?://\S+|`[^`]*`|@\w+','',l)
    if re.search(r'(?:\b[A-Za-z][A-Za-z\'-]*\b[\s,]+){4}\b[A-Za-z]',s): bad+=1; print(i,l[:80])
# 12/7 継続事項336：会社の Mac・デスクトップアプリを使う案を出さない（24 #512）
for i,l in enumerate(t.split('\n'),1):
    if re.search(r'デスクトップ(アプリ|版)|会社の ?Mac|Claude ?Desktop',l) and not re.search(r'使わない|出さない|提案しない',l): bad+=1; print(i,'デスクトップアプリの提案',l[:60])
# 12/8 継続事項341・対策306：承認①の後に手を止めて続けるかを聞かない・新しい会話を提案しない（24 #531）
for i,l in enumerate(t.split('\n'),1):
    if re.search(r'続けますか|続けてよい|続けても(よ|いい)|新しい会話で|別の会話で|ここで(一旦|いったん)?(区切|止め)|一旦止め|いったん止め|続きは次',l) and not re.search(r'本人「|#531|対策306',l): bad+=1; print(i,'途中で止める・続けるかを聞く',l[:60])
print('英字5語以上の行・禁止の提案',bad); sys.exit(1 if bad else 0)
