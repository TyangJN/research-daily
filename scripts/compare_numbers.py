#!/usr/bin/env python3
"""比对中英文两份稿子的数字，译完跑一遍。只用标准库。
Compare the numbers in two language versions of a digest. Standard library only.
用法 / usage：python3 -I scripts/compare_numbers.py 中文.md english.md
按每条标题里的链接配对。日期和序号本来就会不同，其余的差别要逐个看。"""
import re, sys
from collections import Counter

def items(path):
    out, cur = {}, None
    for line in open(path, encoding='utf-8'):
        m = re.match(r'(?:## |\*\*(?:\d+\. )?)\[[^\]]+\]\(<?(https?://[^)>]+)>?\)', line)
        if m: cur = m.group(1).rstrip('/'); out[cur] = ''
        elif re.match(r'# |---|\*\*[^*]+\*\*\s*$', line): cur = None
        if cur: out[cur] += line
    return out

def nums(t):
    t = re.sub(r'\(<?https?://[^)]*\)', '', t)
    t = re.sub(r'(?<=\d),(?=\d{3})', '', t)
    return Counter(re.findall(r'\d+(?:\.\d+)?', t))

a, b = items(sys.argv[1]), items(sys.argv[2])
for k in dict.fromkeys([*a, *b]):
    if k not in a or k not in b: print('MISSING in', 'first' if k not in a else 'second', k); continue
    x, y = nums(a[k]), nums(b[k])
    print(k, '| only in first:', ' '.join((x - y).elements()) or '-', '| only in second:', ' '.join((y - x).elements()) or '-')
