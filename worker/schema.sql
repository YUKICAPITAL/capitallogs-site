-- 記録係のデータベース（何度実行しても同じ結果）
CREATE TABLE IF NOT EXISTS hits (
  ts INTEGER NOT NULL,      -- UNIX 秒
  day TEXT NOT NULL,        -- 日本時間の日付 YYYY-MM-DD
  path TEXT NOT NULL,
  lang TEXT,
  src TEXT,                 -- 参照元（X・note・検索・SNS・直接・ドメイン名）。サイト内の移動は NULL
  vid TEXT NOT NULL,        -- 日付＋IP＋UA＋塩のハッシュ16桁（IP そのものは残さない）
  country TEXT
);
CREATE INDEX IF NOT EXISTS hits_ts ON hits (ts);
CREATE INDEX IF NOT EXISTS hits_day ON hits (day);
CREATE TABLE IF NOT EXISTS daily (day TEXT PRIMARY KEY, pv INTEGER, visitors INTEGER);
CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT);
