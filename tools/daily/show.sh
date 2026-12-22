#!/bin/bash
# arg.py の出力をそのまま読みやすく表示（切符も残る）
cd /home/claude/work; touch posting.lock
for n in "$@"; do for l in ja en zh; do echo "=== $l $n"; python3 tools/arg.py $l $n 2>/dev/null | python3 -c "import json,sys;print(json.loads(sys.stdin.read()))"; done; done
