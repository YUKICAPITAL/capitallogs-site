#!/bin/bash
# 対策275：毎朝の道具は capitallogs-site の tools/daily/ から取り出す。打ち直さない（24 #471）
set -e
mkdir -p /home/claude/work/tools
cp /home/claude/work/site/tools/daily/*.py /home/claude/work/tools/
cp /home/claude/work/site/tools/daily/answered_base.txt /home/claude/work/tools/
cp /home/claude/work/site/tools/daily/numbers.txt /home/claude/work/tools/
cp /home/claude/work/site/tools/daily/nx.sh /home/claude/work/ && chmod +x /home/claude/work/nx.sh
for f in p_core conv arg ov scan qcheck ro graph fix verify stale size scan_extra note_check jcheck view gate scan_rules design_check mkq mk2 selfcheck nextnum regress facts; do test -s /home/claude/work/tools/$f.py || { echo "STOP: $f.py が無い"; exit 1; }; done
rm -f /home/claude/work/posting.lock
echo "tools OK: $(ls /home/claude/work/tools | tr '\n' ' ')"
python3 /home/claude/work/tools/ro.py init
python3 /home/claude/work/tools/selfcheck.py list | tail -1 >/dev/null && echo "selfcheck: 登録 $(python3 /home/claude/work/tools/selfcheck.py list | wc -l) 件（毎回の関所で自動の点検と直し）"

# 12/8 再発テスト：過去のミスの実物が今も止まるかを毎朝確かめる。失敗なら本番に入らない
python3 /home/claude/work/tools/regress.py
