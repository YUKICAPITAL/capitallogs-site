#!/bin/bash
# 対策275：毎朝の道具は capitallogs-site の tools/daily/ から取り出す。打ち直さない（24 #471）
set -e
mkdir -p /home/claude/work/tools
cp /home/claude/work/site/tools/daily/*.py /home/claude/work/tools/
cp /home/claude/work/site/tools/daily/nx.sh /home/claude/work/ && chmod +x /home/claude/work/nx.sh
for f in p_core conv arg ov scan qcheck ro graph fix verify stale size scan_extra note_check jcheck view gate scan_rules design_check mkq mk2; do test -s /home/claude/work/tools/$f.py || { echo "STOP: $f.py が無い"; exit 1; }; done
rm -f /home/claude/work/posting.lock
echo "tools OK: $(ls /home/claude/work/tools | tr '\n' ' ')"
python3 /home/claude/work/tools/ro.py init
