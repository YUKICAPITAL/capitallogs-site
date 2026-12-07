// YUKI CAPITAL サイトの記録係（2026-12-07 新設｜53 サイト計測 計画）
// POST /e  … 各ページの assets/s.js が表示ごとに1通送る（本文は JSON 文字列・text/plain）
// GET  /s  … トップの「メディアの数字」が読む集計（訪問者・PV・日別・ページ別・参照元）
// GET  /health … 生存確認
// 個人を特定する値は残さない：IP は保存せず、「日付＋IP＋UA＋塩」のハッシュ（16桁）だけを持つ。Cookie も使わない。

const ALLOWED = ['https://yuki-capital.com', 'https://www.yuki-capital.com'];
const BOT = /bot|crawl|spider|slurp|bingpreview|facebookexternalhit|embedly|quora link|whatsapp|telegram|discord|slack|preview|headless|lighthouse|pagespeed|playwright|puppeteer|phantom|selenium|python|curl|wget|httpclient|java\/|go-http|okhttp|axios|node-fetch|scrapy|ahrefs|semrush|mj12|dotbot|petal|bytespider|gptbot|claudebot|anthropic|ccbot|perplexity|applebot/i;
const DAY = 86400;
const KEEP_DAYS = 400; // 生の記録の保管期間。日別の集計（daily）は消さない

const jst = (sec) => new Date((sec + 9 * 3600) * 1000).toISOString().slice(0, 10);
const now = () => Math.floor(Date.now() / 1000);

function cors(origin) {
  const o = ALLOWED.includes(origin) ? origin : ALLOWED[0];
  return { 'Access-Control-Allow-Origin': o, 'Vary': 'Origin', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type' };
}
const json = (obj, origin, extra = {}) => new Response(JSON.stringify(obj), { headers: { 'Content-Type': 'application/json; charset=utf-8', ...cors(origin), ...extra } });

function refSource(ref) {
  if (!ref) return '直接';
  let h;
  try { h = new URL(ref).hostname.replace(/^www\./, ''); } catch { return 'その他'; }
  if (h === 'yuki-capital.com') return null; // サイト内の移動は参照元に数えない
  if (h === 'x.com' || h === 'twitter.com' || h === 't.co' || h.endsWith('.twitter.com')) return 'X';
  if (h === 'note.com' || h.endsWith('.note.com')) return 'note';
  if (/(^|\.)google\.|(^|\.)bing\.com$|(^|\.)yahoo\.|duckduckgo\.com$|(^|\.)baidu\.com$|(^|\.)naver\.com$|(^|\.)yandex\./.test(h)) return '検索';
  if (/facebook\.com$|instagram\.com$|threads\.net$|linkedin\.com$|reddit\.com$|weibo\.com$/.test(h)) return 'SNS';
  return h.slice(0, 60);
}

const SCHEMA = [
  'CREATE TABLE IF NOT EXISTS hits (ts INTEGER NOT NULL, day TEXT NOT NULL, path TEXT NOT NULL, lang TEXT, src TEXT, vid TEXT NOT NULL, country TEXT)',
  'CREATE INDEX IF NOT EXISTS hits_ts ON hits (ts)',
  'CREATE INDEX IF NOT EXISTS hits_day ON hits (day)',
  'CREATE TABLE IF NOT EXISTS daily (day TEXT PRIMARY KEY, pv INTEGER, visitors INTEGER)',
  'CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT)',
];
let ready = false; // 表が無ければ作る（ダッシュボードから作った場合も動くように）
async function ensure(env) {
  if (ready) return;
  await env.DB.batch(SCHEMA.map((q) => env.DB.prepare(q)));
  ready = true;
}

async function salt(env) {
  const r = await env.DB.prepare("SELECT v FROM meta WHERE k='salt'").first();
  if (r) return r.v;
  const v = crypto.randomUUID() + crypto.randomUUID();
  await env.DB.prepare("INSERT OR IGNORE INTO meta (k, v) VALUES ('salt', ?)").bind(v).run();
  return (await env.DB.prepare("SELECT v FROM meta WHERE k='salt'").first()).v;
}

async function hash(s) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(b)].slice(0, 8).map((x) => x.toString(16).padStart(2, '0')).join('');
}

async function hit(req, env) {
  const origin = req.headers.get('Origin') || '';
  if (!ALLOWED.includes(origin)) return new Response(null, { status: 204 });
  const ua = req.headers.get('User-Agent') || '';
  if (!ua || BOT.test(ua)) return new Response(null, { status: 204, headers: cors(origin) });
  let b = {};
  try { b = JSON.parse((await req.text()).slice(0, 2000)); } catch { /* 空でも数える */ }
  let path = String(b.p || '/').split('?')[0].split('#')[0].slice(0, 200);
  if (!path.startsWith('/')) path = '/' + path;
  const lang = ['ja', 'en', 'zh'].includes(b.l) ? b.l : (path.startsWith('/en/') ? 'en' : path.startsWith('/zh/') ? 'zh' : 'ja');
  const t = now();
  const day = jst(t);
  const ip = req.headers.get('CF-Connecting-IP') || '';
  const vid = await hash(day + '|' + ip + '|' + ua + '|' + (await salt(env)));
  const src = refSource(String(b.r || '').slice(0, 500));
  const country = (req.cf && req.cf.country) || '';
  await env.DB.prepare('INSERT INTO hits (ts, day, path, lang, src, vid, country) VALUES (?, ?, ?, ?, ?, ?, ?)')
    .bind(t, day, path, lang, src, vid, country).run();
  return new Response(null, { status: 204, headers: cors(origin) });
}

async function stats(req, env) {
  const origin = req.headers.get('Origin') || '';
  const t = now();
  const one = async (sql, ...a) => (await env.DB.prepare(sql).bind(...a).first()) || {};
  const all = async (sql, ...a) => (await env.DB.prepare(sql).bind(...a).all()).results || [];
  const win = async (sec) => one('SELECT COUNT(*) AS pv, COUNT(DISTINCT vid) AS visitors FROM hits WHERE ts > ?', t - sec);
  const [h24, d7, d28] = await Promise.all([win(DAY), win(7 * DAY), win(28 * DAY)]);
  const startDay = jst(t - 27 * DAY);
  const rows = await all('SELECT day, COUNT(*) AS pv, COUNT(DISTINCT vid) AS visitors FROM hits WHERE day >= ? GROUP BY day ORDER BY day', startDay);
  const byDay = Object.fromEntries(rows.map((r) => [r.day, r]));
  const dates = [], pv = [], visitors = [];
  for (let i = 27; i >= 0; i--) { const d = jst(t - i * DAY); dates.push(d); pv.push(byDay[d] ? byDay[d].pv : 0); visitors.push(byDay[d] ? byDay[d].visitors : 0); }
  const pages = await all('SELECT path, COUNT(*) AS pv, COUNT(DISTINCT vid) AS visitors FROM hits WHERE ts > ? GROUP BY path ORDER BY pv DESC LIMIT 10', t - 7 * DAY);
  const sources = await all('SELECT src, COUNT(DISTINCT vid) AS visitors FROM hits WHERE ts > ? AND src IS NOT NULL GROUP BY src ORDER BY visitors DESC LIMIT 10', t - 7 * DAY);
  const since = await one('SELECT MIN(day) AS day FROM hits');
  return json({
    generated_at: new Date(t * 1000).toISOString(),
    since: since.day || null,
    h24: { pv: h24.pv || 0, visitors: h24.visitors || 0 },
    d7: { pv: d7.pv || 0, visitors: d7.visitors || 0 },
    d28: { pv: d28.pv || 0, visitors: d28.visitors || 0 },
    daily: { dates, pv, visitors },
    pages_7d: pages,
    sources_7d: sources,
  }, origin, { 'Cache-Control': 'public, max-age=60' });
}

async function cleanup(env) {
  const t = now();
  // 前日分を日別の集計に固定してから、保管期間を過ぎた生の記録を消す
  await env.DB.prepare('INSERT OR REPLACE INTO daily (day, pv, visitors) SELECT day, COUNT(*), COUNT(DISTINCT vid) FROM hits WHERE day >= ? AND day < ? GROUP BY day')
    .bind(jst(t - 3 * DAY), jst(t)).run();
  await env.DB.prepare('DELETE FROM hits WHERE ts < ?').bind(t - KEEP_DAYS * DAY).run();
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const origin = req.headers.get('Origin') || '';
    try {
      if (url.pathname !== '/health' && req.method !== 'OPTIONS') await ensure(env);
      if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(origin) });
      if (req.method === 'POST' && url.pathname === '/e') return await hit(req, env);
      if (req.method === 'GET' && url.pathname === '/s') return await stats(req, env);
      if (url.pathname === '/health') return json({ ok: true, at: new Date().toISOString() }, origin);
      return new Response('not found', { status: 404 });
    } catch (e) {
      return json({ error: String(e && e.message || e) }, origin, { status: 500 });
    }
  },
  async scheduled(_ev, env, ctx) { ctx.waitUntil(ensure(env).then(() => cleanup(env))); },
};
