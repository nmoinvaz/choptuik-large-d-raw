"""The numbers notes/LADDER_BAND.md quotes from the band file, old band against new band, the same formulas as
check_numbers.ladder_fit_band.   python notes_numbers.py OLD_BAND NEW_BAND TABLE REPLACED"""
import csv
import sys
import mpmath as mp

old_p, new_p, tab_p, rep_p = sys.argv[1:5]
rd = lambda p: list(csv.DictReader(open(p, encoding='utf8')))
tab, rep = rd(tab_p), rd(rep_p)
by = {r['D']: r for r in tab}
bands = {'old': rd(old_p), 'new': rd(new_p)}


def fd(x, n=3):
    return '%.*e' % (n - 1, x)


mp.mp.dps = 60
for tag, band in bands.items():
    print('=====', tag, len(band))
    bf = {r['D']: r for r in band}
    rows = [r for r in band if r['use'] == 'row']
    E = [(float(r['E']), r['D']) for r in rows if 253 < float(r['D']) < 260]
    print('E rows 253-260: min', fd(min(E)[0]), min(E)[1], 'max', fd(max(E)[0]), max(E)[1])
    print('F_t of the 143 targets (D<260 rows + checks) all 1.00?',
          sorted({r['F'] for r in band if float(r['D']) < 260 and r['use'] in ('row', 'check') and float(r['D']) > 253}))
    print('-- 14 checks: direct - fit, E, err_sum, share of E')
    for r in band:
        if r['use'] != 'check':
            continue
        t = next(x for x in tab if abs(float(x['D']) - float(r['D'])) < 1e-9)
        d = mp.mpf(t['Delta']) - mp.mpf(r['Delta'])
        print('%-20s %s  E %s  err %s  share %.4f  E+err share %.4f  kind %s' % (
            r['D'], fd(float(d), 3), fd(float(r['E'])), fd(float(t['err']), 2), abs(float(d)) / float(r['E']),
            abs(float(d)) / (float(r['E']) + float(t['err'])), t['kind']))
    ch = [r for r in band if r['use'] == 'check' and float(r['D']) > 250]
    dd = []
    for r in ch:
        t = next(x for x in tab if abs(float(x['D']) - float(r['D'])) < 1e-9)
        dd.append((abs(float(mp.mpf(t['Delta']) - mp.mpf(r['Delta']))), float(r['E']), r['D']))
    print('largest |direct-fit| from D 253 up:', fd(max(dd)[0]), 'D', max(dd)[2], ' share of E at its D %.4f' % (max(dd)[0] / max(dd)[1]),
          ' max share %.4f at %s' % max((a / b, c) for a, b, c in dd))
    for D in ('245.6366177558899', '228.13125', '216.13125'):
        r = bf[D]
        print('C at', D, r['Delta'], 'E', fd(float(r['E'])), 'central', r['central'], 'F', r['F'])
    # spread rows
    def block(name, sel):
        dd_, sh_, e_ = [], [], []
        for r in sel:
            f = bf[r['D']]
            d = float(mp.mpf(r['Delta']) - mp.mpf(f['Delta']))
            dd_.append(abs(d)); sh_.append(abs(d) / float(r['err'])); e_.append(float(f['E']))
        print(name, len(sel), 'E', fd(min(e_)), fd(max(e_)), '| |row-fit|', fd(min(dd_)), fd(max(dd_)), '| share', '%.4f %.4f' % (min(sh_), max(sh_)),
              '(max at D %s)' % sel[sh_.index(max(sh_))]['D'])
    sp = [r for r in rep if r['kind'] == 'chain_fit' and 216 < float(r['D']) < 245.5 and r['D'] not in ('228.13125', '216.13125')]
    block('spread 34', sp)
    block('weak 8', [r for r in rep if r['kind'] == 'chain_fit' and 246 < float(r['D']) < 250])
    block('weak 7', [r for r in rep if r['kind'] == 'chain_fit' and 250 < float(r['D']) < 253])
    allE = [float(r['E']) for r in rows if 216 < float(r['D']) < 260]
    print('E rows 216-260', fd(min(allE)), fd(max(allE)))
    ser = [r for r in rep if r['kind'] == 'series']
    sd = [float(mp.mpf(r['Delta']) - mp.mpf(bf[r['D']]['Delta'])) for r in ser]
    sE = [float(bf[r['D']]['E']) for r in ser]
    print('series 12: E', fd(min(sE)), fd(max(sE)), '| row-fit', fd(min(sd)), fd(max(sd)), '| max share %.4f' % max(d / float(r['err']) for d, r in zip(sd, ser)))
    print('E at D 260 and 390:', fd(float(bf['260.0']['E'])), fd(float(bf['390.0']['E'])))
    fit = {r['D']: r for r in band if r['use'] in ('row', 'open')}
    old = {r['D']: r for r in rep if r['kind'] == 'direct'}
    old['1414.0'] = by['1414.0']
    for D in ('400.0', '1414.0', '2828.4271247461903', '5656.854249492381'):
        d = float(mp.mpf(old[D]['Delta']) - mp.mpf(fit[D]['Delta']))
        e = float(old[D]['err'])
        print('held', D, fd(d), 'err', fd(e, 2), 'share %.3f' % (abs(d) / e), 'E', fd(float(fit[D]['E']), 2), 'F', fit[D]['F'], 'nrec', fit[D]['n_records'])
    print('records per row:', sorted({r['n_records'] for r in band}))
