"""check_numbers.py: the two quotes of table_errs_all that the #1231 lifts move (old -> new, each old string once)."""
import sys

p = sys.argv[1]
txt = open(p, encoding='utf8', newline='').read()

R = [
    ('("low-D rows with the neighbouring dM", len(kinds("dM neighbours")), 6, 1, []),',
     '("low-D rows with the neighbouring dM", len(kinds("dM neighbours")), 0, 1, []),'),
    ('("M 80 err at 3.72 (dM neighbours)", err("dd", 3.72), 1.3e-9, 0.1e-9, []),',
     '("M 160 err at 3.72 (dM)", err("dd", 3.72), 5.5e-15, 0.1e-15, []),'),
]
bad = [(o[:60], txt.count(o)) for o, n in R if txt.count(o) != 1]
if bad:
    sys.exit('not exactly once: %r' % bad)
for o, n in R:
    txt = txt.replace(o, n)
open(p, 'w', encoding='utf8', newline='').write(txt)
print(len(R), 'replacements')
