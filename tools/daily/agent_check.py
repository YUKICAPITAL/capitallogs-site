#!/usr/bin/env python3
"""エージェントへの指示を渡す前の点検（12/17 #563・対策322）。
使い方：指示を work/agent_A.md などに書き、python3 tools/agent_check.py work/agent_A.md が OK になってから Agent に渡す。"""
import re,sys
def check(t):
    ng=[]
    if not re.search(r'WebFetch.*WebSearch.*使わない|WebSearch.*WebFetch.*使わない',t):
        ng.append('「WebFetch・WebSearch は使わない」の1行が無い（許可確認で止まる｜#563）')
    if not re.search(r'IFTTT.*投稿.*(しない|使わない)|X の投稿は(しない|本体)',t):
        ng.append('「IFTTT で X に投稿しない（投稿は本体）」の1行が無い（#563）')
    body=re.sub(r'.*(使わない|しない|禁止).*','',t)
    if re.search(r'run_action|post_new_tweet|arg\.py (ja|en|zh)',body):
        ng.append('X の投稿（run_action／post_new_tweet／arg.py）を仕事として渡している。投稿は本体だけ（#563）')
    if not re.search(r'ro\.py',t): ng.append('終わりの条件（ro.py のどの項目を済にするか）が無い（★34④）')
    return ng
if __name__=='__main__':
    ng=check(open(sys.argv[1],encoding='utf-8').read())
    for x in ng: print('NG',x)
    print('OK 0件' if not ng else f'NG {len(ng)}件：直してから渡す'); sys.exit(1 if ng else 0)
