# 毎朝の投稿ツール（2026-12-03 から保管）
毎朝 `cp -r site/tools/daily /home/claude/work/tools` で取り出す。手で打ち直さない（失敗 #471）。
- p_core.py：日本語の合否（字数・禁止語・締め・反転）
- conv.py：通貨換算 / arg.py：IFTTT 用の引数 / ov.py：一致文 / scan.py：英中の禁止表現
- nx.sh：前の run_id を記録 → sleep 20 → 次の引数を出す
