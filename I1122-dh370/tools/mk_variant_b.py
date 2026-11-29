#!/usr/bin/env python3
"""Variant B of choptuik-large-d#1122: from a base multidouble src/ tree, relax `#[inline(always)]` to `#[inline]`
everywhere except the lane operations (whole files) and the error-free transforms (by fn name).

usage: mk_variant_b.py <tree>   (edits <tree>/src in place; run on the base tree)
"""
import re, subprocess, sys, collections

tree = sys.argv[1]
KEEP_FILES = {'src/simd.rs', 'src/v8.rs', 'src/v8_neon.rs'}
KEEP_NAMES = {'two_sum', 'quick_two_sum', 'two_prod', 'three_sum', 'three_sum2', 'exact_two_sum', 'vecsum', 'dep', 'on'}
files = [f for f in subprocess.check_output(['git', '-C', tree, 'ls-files', 'src'], text=True).split() if f.endswith('.rs')]
PAT = '#[inline(always)]'
kept = collections.Counter(); relaxed = collections.Counter()
for f in files:
    path = f'{tree}/{f}'
    lines = open(path).read().split('\n')
    for i, l in enumerate(lines):
        if PAT not in l or l.lstrip().startswith('//'):
            continue
        name = None
        for j in range(i, min(i + 8, len(lines))):
            m = re.search(r'\bfn\s+(\w+)', lines[j])
            if m: name = m.group(1); break
        if f in KEEP_FILES or name in KEEP_NAMES:
            kept[f] += 1
        else:
            lines[i] = l.replace(PAT, '#[inline]'); relaxed[f] += 1
    open(path, 'w').write('\n'.join(lines))
print('kept', sum(kept.values()), 'relaxed', sum(relaxed.values()))
for f in sorted(set(kept) | set(relaxed)):
    print(f'  {f:24s} kept {kept[f]:4d}  relaxed {relaxed[f]:4d}')
