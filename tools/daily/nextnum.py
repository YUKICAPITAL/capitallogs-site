# 12/8 #532：採番の前に、24・12 の本体（archive の mirror）と最新の記録の最大値を機械で取る
# usage: python3 tools/nextnum.py [追加で見るファイル ...]
import re,sys,glob,os
M='/home/claude/capitallogs-archive/mirror/'
fs=[M+'24 失敗台帳.md',M+'12 FEEDBACK LOG.md',M+'claude/00 起動パック.md']+sys.argv[1:]+glob.glob('/home/claude/work/record*.md')
t=''.join(open(f,encoding='utf-8').read() for f in fs if os.path.exists(f))
fail=[int(x) for x in re.findall(r'^\|\s*(\d{3})\s*\|',t,re.M)]+[int(x) for x in re.findall(r'#(\d{3})\b',t)]
tai=[int(x) for x in re.findall(r'対策\s*(\d{3})',t)]
kei=[int(x) for x in re.findall(r'継続事項\s*(\d{3})',t)]+[int(x) for x in re.findall(r'^- (\d{3})（',t,re.M)]
print(f'失敗 次は #{max(fail)+1}／対策 次は {max(tai)+1}／継続事項 次は {max(kei)+1}')
