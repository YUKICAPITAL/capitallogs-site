# 毎朝の投稿ツール（2026-12-03 から保管）
毎朝 `cp -r site/tools/daily /home/claude/work/tools` で取り出す。手で打ち直さない（失敗 #471）。
- p_core.py：日本語の合否（字数・禁止語・締め・反転）
- conv.py：通貨換算 / arg.py：IFTTT 用の引数 / ov.py：一致文 / scan.py：英中の禁止表現
- nx.sh：前の run_id を記録 → sleep 20 → 次の引数を出す

## 2026-12-03 厳格化（本人指示「2度と同じ失敗を繰り返さないよう厳格化」）
- start.sh：朝いちばんに `bash site/tools/daily/start.sh`。道具6本がそろわなければ止まる（対策275）
- arg.py：`ja N1` は work/note_pub_N1.txt（Chrome で公開を確かめた「HH:MM 題」）が無ければ止まる（対策276）。中国語の「约约／约为约／约合约／超过约」も止まる（対策259）
- qcheck.py：便の問いを work/q.md に書き、`python3 tools/qcheck.py work/q.md` が OK でなければ送らない（記録済みの方針の問い直し｜対策274）
