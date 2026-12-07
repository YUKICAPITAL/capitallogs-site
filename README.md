# capitallogs-site

YUKI CAPITAL の公式サイト（https://yuki-capital.com）。GitHub Pages で公開し、DNS は Cloudflare。

## 構成
- `index.html` … トップ。`data/site.json` を読んで描画する（`assets/app.js`）
- `data/site.json` … 毎朝 Claude が更新する唯一のデータファイル（今日の資本・条件・保有・X の投稿・note・日記・メディアの数字・毎日の記録・記事一覧）
- `articles/` … サイト限定の記事（1記事1フォルダ `articles/<slug>/index.html`）
- `archive/` … 毎日の記録の一覧
- `about/` … プロフィールと実業・プライバシー・お問い合わせ
- `images/` … アイコンなど。日記の写真は x-images リポジトリの公開URLを使う

## 更新の手順（Claude のフェーズ7）
1. `data/site.json` の `capital` / `conditions` / `posts` / `note` / `diary` / `archive` を当日の値に書き換える
2. 記事を出す日は `articles/<slug>/index.html` を足し、`site.json` の `articles` 先頭に1件足す
3. `git add -A && git commit -m "update YYYY-MM-DD" && git push origin main`
4. 数分後に https://yuki-capital.com を開いて、日付と総金融資産が当日の値になっているか確かめる

## サイトの計測（2026-12-07 から）
- `worker/` … 記録係（Cloudflare Workers＋D1）。`https://api.yuki-capital.com/e` が表示を受け取り、`/s` が集計を返す。Cookie なし・IP は保存しない
- `assets/s.js` … 全ページの `</body>` 直前で読み込む（新しいページも同じ行を入れる。テンプレートを写せば入る）
- トップの「メディアの数字」のサイト欄は `/s` を直接読む。読めず、`site.json` の `media.site.at` も36時間より古ければ「集計中」
- 自分のアクセスを数えないとき：その端末で `https://yuki-capital.com/?nocount=1` を1回開く（戻すときは `?nocount=0`）
- デプロイは `.github/workflows/counter.yml`（push・手動・毎時の見回り）。Secrets の `CLOUDFLARE_API_TOKEN` が要る
