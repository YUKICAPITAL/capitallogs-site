#!/bin/bash
# 対策275：毎朝の道具は capitallogs-site の tools/daily/ から取り出す。打ち直さない（24 #471）
set -e
mkdir -p /home/claude/work/tools
cp /home/claude/work/site/tools/daily/*.py /home/claude/work/tools/
cp /home/claude/work/site/tools/daily/answered_base.txt /home/claude/work/tools/
cp /home/claude/work/site/tools/daily/numbers.txt /home/claude/work/site/tools/daily/event_dates.txt /home/claude/work/tools/
cp /home/claude/work/site/tools/daily/nx.sh /home/claude/work/ && chmod +x /home/claude/work/nx.sh
for f in p_core conv arg ov scan qcheck ro graph fix verify stale size scan_extra note_check jcheck view gate scan_rules design_check mkq mk2 selfcheck nextnum regress facts xpost; do test -s /home/claude/work/tools/$f.py || { echo "STOP: $f.py が無い"; exit 1; }; done
rm -f /home/claude/work/posting.lock
# 対策341：サイトは、当日の記事の数字の照合が通らないと push できない（git の関所）。計算・確認の控えは毎朝空から
printf '%s\n' '#!/bin/bash' 'cd /home/claude/capitallogs-site 2>/dev/null || cd "$(git rev-parse --show-toplevel)"' 'if git diff --name-only origin/main HEAD -- | grep -qE "^[a-z0-9]+_(ja|en|zh)\.py$"; then python3 tools/daily/facts.py push || { echo "STOP: 記事の数字が資料に戻れない（対策338・341）"; exit 1; }; fi' > "$(cd /home/claude/work/site && git rev-parse --absolute-git-dir)/hooks/pre-push"
chmod +x "$(cd /home/claude/work/site && git rev-parse --absolute-git-dir)/hooks/pre-push"
for f in calc.md weak.md; do [ -f /home/claude/work/$f ] && [ "$(TZ=Asia/Tokyo date -r /home/claude/work/$f +%F)" != "$(TZ=Asia/Tokyo date +%F)" ] && rm -f /home/claude/work/$f; done; true
echo "tools OK: $(ls /home/claude/work/tools | tr '\n' ' ')"
python3 /home/claude/work/tools/ro.py init
python3 /home/claude/work/tools/selfcheck.py list | tail -1 >/dev/null && echo "selfcheck: 登録 $(python3 /home/claude/work/tools/selfcheck.py list | wc -l) 件（毎回の関所で自動の点検と直し）"

# 12/8 再発テスト：過去のミスの実物が今も止まるかを毎朝確かめる。失敗なら本番に入らない
python3 /home/claude/work/tools/regress.py
