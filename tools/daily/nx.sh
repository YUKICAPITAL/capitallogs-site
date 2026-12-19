#!/bin/bash
# usage: nx.sh "<prevlang prevn runid>" lang n
# 12/19：記録は postlog.py（シリーズと arg.py を通さない本文を止める）。本文は arg.py の出力だけ
cd /home/claude/work; touch posting.lock
if [ -n "$1" ]; then python3 tools/postlog.py $1 || exit 1; fi
python3 tools/arg.py $2 $3
