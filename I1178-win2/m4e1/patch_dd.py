# patch_dd.py: copy err and err_kind of delta_dd.csv's rows into delta_all.csv's kind-dd rows (what export_delta_all.py does), run from hp/
import csv, io
dd = {r['D']: r for r in csv.DictReader(open('data/delta_dd.csv', encoding='utf-8'))}
p = 'data/delta_all.csv'
raw = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.reader(io.StringIO(raw)))
h = rows[0]
iD, ik, ie, iek = h.index('D'), h.index('kind'), h.index('err'), h.index('err_kind')
n = changed = 0
for r in rows[1:]:
    if r[ik] == 'dd' and r[iD] in dd and not dd[r[iD]]['run'].startswith('lowD-'):
        n += 1
        new = (dd[r[iD]]['Delta_err'], dd[r[iD]]['err_kind'])
        if (r[ie], r[iek]) != new:
            r[ie], r[iek] = new
            changed += 1
out = io.StringIO()
csv.writer(out, lineterminator=nl).writerows(rows)
open(p, 'w', encoding='utf-8', newline='').write(out.getvalue())
print(n, 'continuation dd rows;', changed, 'changed')
