# 19 LOCALIZATION AGENT ■6 のコードの写し（proj/19 が無い日の予備｜対策288）。19 を直した日は同じ日にここも直す
import re, json
STRONG_EN = ["obviously","clearly","of course","certainly","undoubtedly","there is no doubt","without question",
  "definitely","must be","simply put","the fact is","needless to say","nothing but","the only way","everyone knows",
  "always","never","precisely","exactly","genuinely","stupid","idiotic","nonsense","ridiculous"]
EXTRA_EN = ["here is the thing","here is what i do","which made me think","that said","let me be honest","honestly",
  "so why this?","the thing is","what i actually do is","the thing that matters is","it is worth stating that",
  "worth noting","to be clear","in practice, what this means is","there is also the fact that","for reference",
  "it can look like","what snags me is","i was not looking at it this way"]
STRONG_ZH = ["当然","明显","显然","绝对","必然","毫无疑问","肯定","只能","不得不","理所当然","众所周知","无疑","唯一的办法",
  "永远","一定","恰恰","笨","蠢","废话","扯淡","无聊透顶"]
EXTRA_ZH = ["为什么是它","所谓的","换句话说","值得一提的是","顺便说一下","有一点要说清楚","话虽如此","话虽这样说","老实说","说实话",
  "某种意义上","卡住我的是","这也就意味着","于是我想","我是这么感觉的","我有一瞬间这么想","这么一想"]
WASEI_ZH = ["违和感","違和感","相场观","相場観","本日","较前日","較前日","金商法","・","「","」"]   # 検出したら追記する
INV_EN = [r"\bnot\b[^.!?]{0,60}\bbut\b", r"\brather than\b", r"\binstead of\b"]
INV_ZH = [r"不是[^。！？]{0,30}而是", r"与其[^。！？]{0,30}不如"]
LIM_EN = r"\b(?:only|solely|merely)\b"                      # 限定語（対策190）
LIM_ZH = r"只(?!要)|仅|唯一"                                  # 中国語は自然な訳にも出るため要目視
LIM_JA = r"だけ|のみ|しか|唯一"                              # ja_lim は日本語版をこの式で数えて渡す
RATE_EN = r"^Rate: 1 USD = \d+\.\d+ JPY \(as of [A-Z][a-z]{2} \d{1,2}, \d{4}\)$"          # 4章の固定書式（対策185）
RATE_ZH = r"^汇率：1 USD = \d+\.\d+ JPY / 1 USD = \d\.\d{4} CNY（截至 \d{4}年\d{1,2}月\d{1,2}日(，人民币为\d{1,2}月\d{1,2}日中间价)?）$"

def scan_foreign(path, lang, ja_inv=None, ja_lim=None):
    posts = json.load(open(path, encoding="utf-8"))          # {"1": "全文", ...}
    bad_total = 0
    for n, s in posts.items():
        low = s.lower()
        lines = s.split("\n")
        body_lines = [l for l in lines if not l.startswith("#") and not l.startswith(("Rate:", "汇率："))]
        body = "\n".join(body_lines)
        tagline = [l for l in lines if l.startswith("#")]
        tags = re.findall(r"#(\S+)", tagline[-1]) if tagline else []
        if lang == "en":
            hits = [w for w in STRONG_EN + EXTRA_EN if re.search(r"\b" + re.escape(w) + r"\b", low)]
            inv = sum(len(re.findall(p, body.lower())) for p in INV_EN)
            alien = re.findall(r"[぀-ヿ一-鿿가-힯Ѐ-ӿ]", body.replace("【", "").replace("】", ""))
            yen = re.findall(r"[\d,.]+\s*(?:trillion|billion|million|thousand)?\s*(?:yen|円)", body)
            space = []
        else:
            hits = [w for w in STRONG_ZH + EXTRA_ZH + WASEI_ZH if w in body]
            inv = sum(len(re.findall(p, body)) for p in INV_ZH)
            alien = re.findall(r"[぀-ヿ가-힯Ѐ-ӿ]", body)
            yen = re.findall(r"[\d,.]+\s*(?:万|亿)?\s*日元", body)                 # 為替水準か金額かを1件ずつ目視し、金額なら換算する
            space = re.findall(r"[一-鿿] +[0-9一-鿿]", body)
        rate_bad = [l for l in lines if l.startswith(("Rate:", "汇率：")) and not re.match(RATE_EN if lang == "en" else RATE_ZH, l)]
        orphan = [t for t in tags if re.search(r"[A-Z]", t[:1] or "") and t.lower() not in body.lower().replace(" ", "")]
        inv_flag = inv if inv > 1 or (ja_inv is not None and inv > ja_inv.get(n, 0)) else 0
        lim = len(re.findall(LIM_EN if lang == "en" else LIM_ZH, body.lower() if lang == "en" else body))
        lim_flag = lim if (lang == "en" and ja_lim is not None and lim > ja_lim.get(n, 0)) else 0
        lim_look = lim if (lang != "en" and ja_lim is not None and lim > ja_lim.get(n, 0)) else 0
        flags = {"語": hits, "反転": inv_flag, "言語外": alien, "空白": space, "レート行": rate_bad, "限定語の増加": lim_flag}
        bad = {k: v for k, v in flags.items() if v}
        look = {k: v for k, v in {"円・日元": yen, "本文に無いタグ": orphan, "限定語（中）": lim_look}.items() if v}   # 要目視（下の判定を1件ずつ書く）
        bad_total += 1 if bad else 0
        print(f"#{n} {lang} " + ("0件" if not bad else str(bad)) + (f"｜要目視 {look}" if look else ""))
    print(f"{lang} 違反のある投稿 {bad_total}本 / {len(posts)}本")
    return bad_total
