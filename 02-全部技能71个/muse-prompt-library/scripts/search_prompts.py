#!/usr/bin/env python3
"""Search the bundled awesome-muse-prompts dataset (MIT, museaigen)."""
import argparse, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / 'references' / 'prompts.json'

def main():
    ap = argparse.ArgumentParser(description='Search Muse prompt library')
    ap.add_argument('query', nargs='*', help='keywords, Chinese or English')
    ap.add_argument('--topic', default='', help='topicSlug filter')
    ap.add_argument('--kind', choices=['video', 'image', ''], default='')
    ap.add_argument('--ratio', default='', help='e.g. 16:9')
    ap.add_argument('--limit', type=int, default=5)
    ap.add_argument('--full', action='store_true', help='print full Chinese prompt')
    args = ap.parse_args()
    items = json.loads(DATA.read_text())['prompts']
    q = ' '.join(args.query).lower()
    scored = []
    for x in items:
        if args.topic and x.get('topicSlug') != args.topic: continue
        if args.kind and x.get('kind') != args.kind: continue
        if args.ratio and x.get('ratio') != args.ratio: continue
        hay = ' '.join(str(x.get(k, '')) for k in
                       ['titleZh','titleEn','promptZh','promptEn','topicSlug']).lower()
        hay += ' ' + ' '.join(x.get('tagsZh') or []) + ' ' + ' '.join(x.get('tagsEn') or [])
        score = sum(hay.count(tok) for tok in q.split()) if q else 1
        if score: scored.append((score, x))
    scored.sort(key=lambda s: -s[0])
    print(f'matched {len(scored)} / {len(items)}')
    for score, x in scored[:args.limit]:
        print(f"\n[{x.get('topicSlug') or 'standalone'}] {x.get('titleZh')} | {x.get('modelName')} | {x.get('ratio')} | score={score}")
        print('tags:', ' '.join(x.get('tagsZh') or []))
        prompt = x.get('promptZh') or ''
        print(prompt if args.full else prompt[:300].replace('\n', ' ') + ('…' if len(prompt) > 300 else ''))
if __name__ == '__main__':
    main()
