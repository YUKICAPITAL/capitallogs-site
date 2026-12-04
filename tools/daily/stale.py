# 使い方: python3 tools/stale.py（7-Z(8)｜対策227）。廃止した手順の語を OLD に足す。廃止・失効・履歴の注記がある行は数えない
import re,sys
D=(sys.argv[1].rstrip('/')+'/') if len(sys.argv)>1 else '/home/claude/work/proj/'
F=['00 SYSTEM','00 起動パック','01 COMMANDER','01 WORKFLOW','02 PORTFOLIO','03 DIARY','04 NEWS','05 WRITER AGENT','06 AUDIT','13 STRATEGY','19 LOCALIZATION AGENT','25 ファイル管理台帳','26 PRODUCT','28 TOOLS','30 契約台帳','31 SITE','52 起動パック 詳細','05 POST','10 MEMORY','12 FEEDBACK LOG']
END={'05 POST':'容量の半減','10 MEMORY':'# 作業日誌','12 FEEDBACK LOG':'## 投稿へ使わず','03 DIARY':'## 保持期間を超えた','25 ファイル管理台帳':'## 納品記録'}
OLD=['一問一答','1通1問','1問ずつ',r'(?<![A-Za-z_])(en|cn)\.py','/mnt/project の','その場でWeb取得','スクショ2枚',r'トレンド.{0,12}スクリーンショット','今日は商材を3本作る日です」と伝える。','json.dumps の出力をそのまま','ensure_ascii=False をそのまま','許可したときのみ下限割れ','無断で提示',r'(?<![\d,])21本','上書きアップロード','全ファイル再共有','直近確定値ログ','tweet_text','sitegen/gen.py','5-B の質問','承認②の後','承認②を求め','平日79本','土日祝37本','実業投稿','火＝保有銘柄','設計表は11列',r'(?<!\d)8:30','1回に1問','聞き直して書き直す','削除を1回で依頼','削除を本人へ1回で依頼','本人が削除 → 直した本文で再投稿','誤投稿は本人がXで削除し','フェーズ7で data/site.json を当日の値に更新して push','整理線以下へ戻す','90%以下へ戻す','同じ日に同じ量を削る','何分で返す','どれくらいかかるかを1〜2行','所要を伝える','目安を超えたらその場で理由']
SKIP=r'^OLD=|廃止|失効|旧「|旧規定|履歴|★[^。]*(停止|破棄|置換)|当時|（★?現行|スクリーンショットは(不要|求めない)|不要・求めない|失敗#|の失敗\*\*|「直近確定値ログ」 \||^#|本人発言|本人「|「[^」]*」と(言|指摘)'
n=0
import os
missing=[f for f in F if not os.path.exists(D+f+'.md')]
if missing: print('★proj/ に無い本（走査できない）:',missing)
for f in F:
    if f in missing: continue
    for i,l in enumerate(open(D+f+'.md',encoding='utf-8'),1):
        if f in END and END[f] in l: break
        if re.search(SKIP,l): continue
        for w in OLD:
            if re.search(w,l): n+=1; print(f'{f}:{i}: {w} | {l.strip()[:90]}')
print('旧い手順の残存',n,'件'+(f'（★走査できなかった本 {len(missing)}本＝0件と見なさない）' if missing else '')); sys.exit(1 if (n or missing) else 0)
