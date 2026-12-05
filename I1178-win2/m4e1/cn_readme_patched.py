# cn_readme_patched.py: check_numbers.py with README.md's track C lines replaced in memory by the proposed text (README.md itself is not touched)
import os, sys
sys.path.insert(0, 'D:/choptuik-i1178e'); os.chdir('D:/choptuik-i1178e')
import check_numbers as cn
t = cn.DOCS['README.md']
pairs = (('1.684955205949', '1.684955205953'), ('± 9.1×10⁻¹¹ at D = 250', '± 9.7×10⁻¹¹ at D = 250'), ('1.678171015416 ± 1.38×10⁻¹⁰', '1.678171015420 ± 1.51×10⁻¹⁰'),
         ('1.669658064111 ± 2.49×10⁻¹⁰', '1.669658064122 ± 2.55×10⁻¹⁰'), ('1.6438937453 ± 1.85×10⁻⁹', '1.6438937453 ± 1.92×10⁻⁹'))
for a, b in pairs:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
cn.DOCS['README.md'] = t
bad_total, n = 0, 0
for fn in cn.CHECKS:
    items = fn()
    bad = cn.evaluate(items)
    n += len(items)
    bad_total += len(bad)
    for b in bad:
        print('FAIL', fn.__name__, b[0], b[1], b[2], b[4][:1])
print(n - bad_total, 'of', n, 'checks pass with the proposed README lines')
