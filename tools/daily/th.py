#!/usr/bin/env python3
# Threads 用の本文を ja.json／en.json／cn.json から機械で作り th_ja.json／th_en.json／th_zh.json に固定する（契約台帳 5′章：500字以内・同じ言語の本文から要約・URL入り）
# 使い方: python3 tools/th.py build   → 2ファイルを作る
#         python3 tools/th.py arg en 3 → 投稿引数（json.dumps）を出す
import json, re, sys
W = '/home/claude/work/'
LIM = 480

def split_sents(p, zh):
    pat = r'(?<=[。！？])' if zh else r'(?<=[.!?])\s+'
    return [s for s in re.split(pat, p) if s.strip()]

def summarize(t, zh):
    if len(t) <= LIM:
        return t
    paras = t.split('\n\n')
    title = paras[0]
    urls = [p for p in paras if p.startswith('http')]
    tags = [p for p in paras if p.startswith('#')]
    rate = [p for p in paras if p.startswith('Rate:') or p.startswith('汇率')]
    body = [p for p in paras[1:] if p not in urls + tags + rate]
    tail = []
    if urls: tail.append(urls[0])
    if rate and re.search(r'\$|美元|人民币', ' '.join(body[:1] + body[-1:])): tail.append(rate[0])
    if tags: tail.append(' '.join(tags[0].split()[:3]))
    first = split_sents(body[0], zh)
    last = body[-1] if len(body) > 1 else ''
    def build(nf, use_last):
        parts = [title, (''.join(first[:nf]) if zh else ' '.join(first[:nf]))]
        if use_last and last: parts.append(last)
        return '\n\n'.join([p for p in parts if p] + tail)
    for use_last in (True, False):
        for nf in range(len(first), 0, -1):
            s = build(nf, use_last)
            if len(s) <= LIM:
                return s
    return build(1, False)[:LIM]

if sys.argv[1] == 'build':
    for l, f in (('ja', 'ja.json'), ('en', 'en.json'), ('zh', 'cn.json')):
        src = json.load(open(W + f))
        if isinstance(src, list): src = {str(p['n']): p['text'] for p in src}
        out = {k: summarize(v, l in ('zh', 'ja')) for k, v in src.items()}
        bad = [k for k, v in out.items() if len(v) > 500]
        json.dump(out, open(W + 'th_' + l + '.json', 'w'), ensure_ascii=False, indent=1)
        print(l, len(out), '本', '最大', max(len(v) for v in out.values()), '字', '超過', bad)
elif sys.argv[1] == 'arg':
    print(json.dumps(json.load(open(W + 'th_' + sys.argv[2] + '.json'))[sys.argv[3]]))
