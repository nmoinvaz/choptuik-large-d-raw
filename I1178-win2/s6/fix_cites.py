# fix_cites.py: move each err_kinds.csv formed_at line to the nearest line that holds its anchor (run from hp/)
import csv, io, os
p = 'data/err_kinds.csv'
raw = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
lines = raw.split(nl)
hdr = next(csv.reader([lines[0]]))
iF, iA = hdr.index('formed_at'), hdr.index('anchor')
cache, n = {}, 0
for k, l in enumerate(lines[1:], 1):
    if not l.strip():
        continue
    row = next(csv.reader([l]))
    f, _, ln = row[iF].rpartition(':')
    path = os.path.join('..', f)
    if path not in cache:
        cache[path] = open(path, encoding='utf-8').read().split('\n')
    src = cache[path]
    ln = int(ln)
    if row[iA] and ln <= len(src) and row[iA] in src[ln - 1]:
        continue
    hits = [i + 1 for i, s in enumerate(src) if row[iA] in s]
    if not hits:
        print('NO HIT', row[0], f, ln)
        continue
    new = min(hits, key=lambda i: abs(i - ln))
    print(f'{row[0]:28s} {f}:{ln} -> {new}  ({len(hits)} hits)')
    row[iF] = f'{f}:{new}'
    b = io.StringIO()
    csv.writer(b, lineterminator='').writerow(row)
    lines[k] = b.getvalue()
    n += 1
open(p, 'w', encoding='utf-8', newline='').write(nl.join(lines))
print(n, 'citations moved')
