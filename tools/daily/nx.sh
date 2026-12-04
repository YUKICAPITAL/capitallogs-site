#!/bin/bash
# usage: nx.sh "<prevlang prevn runid>" lang n
cd /home/claude/work; touch posting.lock; echo "$1" >> runs_all.txt; sleep 20; python3 tools/arg.py $2 $3
