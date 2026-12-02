"""Lean text for route 3's six remaining families of hC (#1135 item 10), from gen_fam.json.
Usage: python3 gen_lean_fam.py OUT.lean GROUP [FAM ...]  (GROUP: Minus, Zero, Plus; FAMs default to the group's)."""
import json
import re
import sys

D = json.load(open(__file__.replace('gen_lean_fam.py', 'gen_fam.json')))
W0, W1 = '(38221 / 10000)', '(38222 / 10000)'
META = {
    'm2': dict(grp='Minus', k=2, lr='(nu - 2)', F2='-1 / 4', f2='norm', S='56383 / 100000', n=28),
    'm0': dict(grp='Minus', k=0, lr='1', F2='-(I * p) / 2', f2='simp', S='92291 / 100000', n=12),
    'z1': dict(grp='Zero', k=1, lr='(-1)', F2='-(I * p) / 2', f2='normring', S='10454 / 10000', n=32),
    'z0': dict(grp='Zero', k=0, lr='1', F2='I * p / 2', f2='normring', S='95300 / 100000', n=20),
    'p2': dict(grp='Plus', k=2, lr='(nu + 2)', F2='-1 / 4', f2='norm', S='11776 / 10000', n=16),
    'p1': dict(grp='Plus', k=1, lr='(-1)', F2='I * p / 2', f2='simp', S='26324 / 10000', n=60),
}
GRP = {'Minus': dict(mu='(nu - 2)', muN='((nu : ℝ) - 2)', trip='trip_minus', fams=['m2', 'm0'],
                     desc='μ = ν − 2'),
       'Zero': dict(mu='nu', muN='(nu : ℝ)', trip='trip_zero', fams=['z1', 'z0'], desc='μ = ν'),
       'Plus': dict(mu='(nu + 2)', muN='((nu : ℝ) + 2)', trip='trip_plus', fams=['p2', 'p1'], desc='μ = ν + 2')}
F2TAC = {'norm': ['simp', 'norm_num'], 'simp': ['simp', 'ring_nf', 'simp', 'ring'],
         'normring': ['simp', 'ring_nf', 'norm_num', 'ring']}
DLEAN = ['(-I)', 'I', 'p']


def poly(s, sub):
    """sympy text to Lean text, with the variables renamed by sub."""
    s = s.replace('**', ' ^ ')
    s = re.sub(r'\b(J|nu|w|i|p)\b', lambda m: sub[m.group(1)], s)
    s = s.replace('*', ' * ')
    s = re.sub(r'(?<=\S)([+-]) ', r' \1 ', s)
    return s


def wrap(s, ind, width=118):
    """Break a long sum at its + and − signs."""
    toks = re.split(r'(?= [+-] )', s)
    lines, cur = [], ind
    for t in toks:
        if len(cur) + len(t) > width and cur.strip():
            lines.append(cur.rstrip())
            cur = ind + '  ' + t.lstrip()
        else:
            cur += t if cur.strip() else t.lstrip()
    lines.append(cur.rstrip())
    return '\n'.join(lines)


def join_terms(head, terms, ind, width=118, sep=' + '):
    lines, cur = [], head
    for i, t in enumerate(terms):
        piece = t if i == 0 else sep + t
        if len(cur) + len(piece) > width:
            lines.append(cur + sep.rstrip() if sep == ', ' else cur)
            cur = ind + (sep.lstrip() if sep != ', ' else '') + t
        else:
            cur += piece
    lines.append(cur)
    return '\n'.join(lines)


def monos(L):
    return '[' + ', '.join('(%d, %d, %d, %d)' % tuple(m) for m in L) + ']'


def wrap_list(s, ind, width=118):
    out, cur = [], ind
    for t in re.split(r'(?<=\)), ', s):
        piece = t + ', '
        if len(cur) + len(piece) > width:
            out.append(cur.rstrip())
            cur = ind + '  ' + piece
        else:
            cur += piece
    out.append(cur.rstrip().rstrip(','))
    return '\n'.join(out)


def fam_text(f, rows=True):
    m, g, d = META[f], GRP[META[f]['grp']], D[f]
    F = f.upper()[0] + f[1:]
    fam, k, lr, mu, n = 'fam' + F, m['k'], m['lr'], g['mu'], m['n']
    L = ['1', '(-1)', mu]
    c0 = d['K0'] ** 2 // 1024
    assert c0 * 1024 == d['K0'] ** 2
    dd = d['d']
    out = []
    A = out.append
    A('/-! ## The family %s: λ = %s, d = %d, S = %s -/\n' % (f, LAM[lr], dd, dec(m['S'])))
    A('/-- n_R, n_I and the factors F_c of the family %s, with K = %d·S². -/' % (f, c0))
    A('def %s : Fam where' % fam)
    A(wrap_list('nR := ' + monos(d['nR']), '  '))
    A(wrap_list('nI := ' + monos(d['nI']), '  '))
    A(wrap_list('Fs := [' + ', '.join(monos(x) for x in d['Fs']) + ']', '  '))
    A('  K := %d * (%s) ^ 2\n' % (c0, m['S']))
    if rows:
        for a in range(n + 1):
            A('theorem %s_row%d : rowOk %s %d %s %s %d = true := by decide +kernel' % (fam, a, fam, n, W0, W1, a))
        A('')
        A('/-- The %d × %d boxes pass, row by row in the kernel. -/' % (n + 1, n + 1))
        A('theorem %s_cover : %s.cover %d %s %s = true :=' % (fam, fam, n, W0, W1))
        A('  cover_of_rows %s fun a ha => by' % fam)
        A('    interval_cases a')
        A(join_terms('    exacts [', ['%s_row%d' % (fam, a) for a in range(n + 1)], '      ', sep=', ') + ']')
        A('')
    else:
        A('theorem %s_cover : %s.cover %d %s %s = true := by sorry\n' % (fam, fam, n, W0, W1))
    # F2 and the expansion of Cg
    A('theorem F2_%s (nu : ℝ) (p : ℂ) : (M3 %s p).F2 nu %d = %s := by' % (f, mu, k, m['F2']))
    A('  simp only [Inputs.F2, M3, Fin.sum_univ_three, lab, amp, deg]')
    for t in F2TAC[m['f2']]:
        A('  ' + t)
    A('')
    terms = []
    for kind, P, Q, R in d['terms']:
        if kind == 'near':
            terms.append('near w nu %s %s %s %s %s %s J' % (L[P], L[Q], L[R], DLEAN[P], DLEAN[Q], DLEAN[R]))
        else:
            terms.append('far w nu %s %s %s J' % (DLEAN[P], DLEAN[Q], DLEAN[R]))
    terms.append('single w nu %s 1 1 (%s) %s J' % (lr, m['F2'], DLEAN[k]))
    A('/-- The terms of the family %s, by triple (p, q, r):\n%s, and the single term. -/'
      % (f, ', '.join(t[0] + str(tuple(t[1:])) for t in d['terms'])))
    A('theorem Cg_%s (w nu : ℝ) (p J : ℂ) :' % f)
    A(join_terms('    Cg (M3 %s p) w nu id %d J = ' % (mu, k), terms, '      ') + ' := by')
    A('  have hF := F2_%s nu p' % f)
    A('  simp only [Cg, Fin.sum_univ_three, adm_M3, %s, hF]' % g['trip'])
    A('  simp [M3, lab, amp]')
    if k != 2:
        A('  ring')
    A('')
    # P_R and P_I
    sub = dict(J='j', nu='nu', w='w', i='I', p='p')
    for nm, key in (('PR', 'PR'), ('PI', 'PI')):
        A('/-- %s, the %s part of %d·C·Pr/p for the family %s. -/' % (
            'P_R' if nm == 'PR' else 'P_I', 'real' if nm == 'PR' else 'imaginary', d['K0'], f))
        A('def %s%s {R : Type*} [CommRing R] (j nu w : R) : R :=' % (nm, f))
        A(wrap(poly(d[key], sub), '    '))
        A('')
    hl = '(by intro h; linarith)'
    A('/-- **%d·C·Pr = p(P_R + iP_I)** for the family %s, for real j > 2%s and ω ≠ 0. -/'
      % (d['K0'], f, ', ν > 2' if k != 2 else ''))
    hnuB, hnuA = (' (hnu : 2 < nu)', ' hnu') if k != 2 else ('', '')
    A('theorem Cg_mul_%s (w nu : ℝ) (p : ℂ) {j : ℝ} (hj : 2 < j)%s (hw : w ≠ 0) :' % (f, hnuB))
    A('    ((%d : ℝ) : ℂ) * (Cg (M3 %s p) w nu id %d (j : ℂ) * Pr w nu %s j)' % (d['K0'], mu, k, lr))
    A('      = p * (PR%s (j : ℂ) nu w + I * PI%s (j : ℂ) nu w) := by' % (f, f))
    A('  rw [Cg_%s]' % f)
    A('  simp only [add_mul, near_mul _ _ _ _ _ _ _ _ hj, far_mul _ _ _ _ _ _ hj,')
    A('    single_mul w nu %s _ _ hj %s hw]' % (lr, hl))
    A('  simp only [NP, T1, al, be, PR%s, PI%s]' % (f, f))
    A('  push_cast')
    A('  generalize (j : ℂ) = J')
    A('  generalize (nu : ℂ) = N')
    A('  generalize (w : ℂ) = W')
    qs = poly(d['q'], dict(J='J', nu='N', w='W', i='I', p='p'))
    A(wrap('linear_combination (' + qs + ') * I_sq', '  '))
    A('')
    for nm in ('PR', 'PI'):
        A('theorem %s%s_cast (j nu w : ℝ) : %s%s (j : ℂ) (nu : ℂ) (w : ℂ) = ((%s%s j nu w : ℝ) : ℂ) := by'
          % (nm, f, nm, f, nm, f))
        A('  simp only [%s%s]' % (nm, f))
        A('  push_cast')
        A('  ring\n')
    for nm, fld in (('PR', 'nR'), ('PI', 'nI')):
        A('theorem %s%s_scale (nu j w : ℝ) (hnu : nu ≠ 0) (hj : j ≠ 0) :' % (nm, f))
        A('    %s%s j nu w = j ^ 3 * nu ^ %d * ev (1 / nu) (nu / j) w %s.%s := by' % (nm, f, dd, fam, fld))
        A('  simp only [%s, ev, %s%s]' % (fam, nm, f))
        A('  push_cast')
        A('  field_simp')
        A('  ring\n')
    A('theorem prod_scale_%s (w nu j : ℝ) (hnu : nu ≠ 0) (hj : j ≠ 0) :' % f)
    A('    PF w nu %s j = j ^ 10 * evP (1 / nu) (nu / j) w %s.Fs := by' % (lr, fam))
    A('  simp only [%s, evP, ev, PF]' % fam)
    A('  push_cast')
    A('  field_simp')
    A('  ring\n')
    A('theorem evP_pos_%s (nu j w : ℝ) (hnu : 0 < nu) (hj : 2 < j) : 0 < evP (1 / nu) (nu / j) w %s.Fs := by'
      % (f, fam))
    A('  have hp := PF_pos w nu %s hj' % lr)
    A('  rw [prod_scale_%s w nu j hnu.ne\' (by linarith)] at hp' % f)
    A('  exact pos_of_mul_pos_right hp (by positivity)\n')
    A('/-- ‖C‖²·%dj⁴∏F = p²ν^%d(n_R² + n_I²) at s = 1/ν, u = ν/j for the family %s. -/' % (c0, 2 * dd, f))
    A('theorem norm_C_sq_%s (nu j w p : ℝ) (hnu : 2 < nu) (hj : 2 < j) (hw : w ≠ 0) :' % f)
    A('    ‖Cg (M3 %s p) w nu id %d (j : ℂ)‖ ^ 2 * (%d * j ^ 4 * evP (1 / nu) (nu / j) w %s.Fs)'
      % (mu, k, c0, fam))
    A('      = p ^ 2 * nu ^ (2 * %d) * (ev (1 / nu) (nu / j) w %s.nR ^ 2 + ev (1 / nu) (nu / j) w %s.nI ^ 2) := by'
      % (dd, fam, fam))
    A('  have hj0 : (0 : ℝ) < j := by linarith')
    A('  have hn0 : nu ≠ 0 := by intro h; linarith')
    A('  have hQ := Cg_mul_%s w nu p hj%s hw' % (f, hnuA))
    A('  rw [PR%s_cast, PI%s_cast] at hQ' % (f, f))
    A('  have hN := norm_id hQ')
    A('  rw [sq_norm_Pr, prod_scale_%s w nu j hn0 hj0.ne\', PR%s_scale nu j w hn0 hj0.ne\',' % (f, f))
    A('    PI%s_scale nu j w hn0 hj0.ne\'] at hN' % f)
    A('  apply mul_left_cancel₀ (pow_ne_zero 6 hj0.ne\')')
    A('  linear_combination hN\n')
    S = m['S']
    nupow = '(nu : ℝ)' if dd == 1 else '(nu : ℝ) ^ %d' % dd
    A('/-- **§10.2\'s sup for the family %s of %s:** j²‖C‖ ≤ %s·|p|ν^%d for every natural ν ≥ 3 and j ≥ 2ν. -/'
      % (f, g['desc'], S.replace(' ', ''), dd))
    A('theorem C_%s_le (nu j : ℕ) (p : ℝ) (hnu : 3 ≤ nu) (hjn : 2 * nu ≤ j) :' % f)
    A('    ‖Cg (M3 %s p) ω nu id %d j‖ ≤ %s * |p| * %s / (j : ℝ) ^ 2 := by' % (g['muN'], k, S, nupow))
    A('  have hnu\' : (3 : ℝ) ≤ nu := by exact_mod_cast hnu')
    A('  have hjn\' : 2 * (nu : ℝ) ≤ j := by exact_mod_cast hjn')
    A('  have hj : (2 : ℝ) < j := by linarith')
    A('  have hj0 : (0 : ℝ) < j := by linarith')
    A('  have hn0 : (0 : ℝ) < nu := by linarith')
    A('  have hw : ω ≠ 0 := (lt_of_lt_of_le (by norm_num) Route3Sup.ω_ge).ne\'')
    A('  rw [show ((j : ℕ) : ℂ) = (((j : ℕ) : ℝ) : ℂ) from (Complex.ofReal_natCast j).symm]')
    A('  have hE := evP_pos_%s nu j ω hn0 hj' % f)
    A('  have hsq := norm_C_sq_%s nu j ω p (by linarith) hj hw' % f)
    A('  have hcov := %s.cover_sound (n := %d) (by norm_num) (by norm_num) %s_cover (s := 1 / (nu : ℝ))' % (fam, n, fam))
    A('    (u := (nu : ℝ) / j) (w := ω) (by positivity) (by rw [div_le_iff₀ hn0]; linarith) (by positivity)')
    A('    (by rw [div_le_iff₀ hj0]; linarith) (by push_cast; exact Route3Sup.ω_ge) (by push_cast; exact Route3Sup.ω_le)')
    A('  have hK : ((%s.K : ℚ) : ℝ) = %d * (%s) ^ 2 := by' % (fam, c0, S))
    A('    simp only [%s]' % fam)
    A('    push_cast')
    A('    ring')
    A('  rw [hK] at hcov')
    if dd == 1:
        A('  simpa only [pow_one] using bound_of 1 hj0 hE (by norm_num) (by norm_num) hn0.le hsq hcov\n')
    else:
        A('  exact bound_of %d hj0 hE (by norm_num) (by norm_num) hn0.le hsq hcov\n' % dd)
    return '\n'.join(x for x in out if x is not None)


HEAD = '''import DSS.Route3SupG

%s
namespace DSS.Route3Sup%s

open Complex Finset DSS.Route3 DSS.Route3Split DSS.Route3Interior DSS.Route3Sup DSS.Route3SupG
open DSS.Route3Cancel (near far single r0 r1 r2 T1 Inputs A al be facts A_sub1 A_sub2)

'''

LAM = {'(nu - 2)': 'ν − 2', '1': '1', '(-1)': '−1', '(nu + 2)': 'ν + 2'}
# hC of tail_split_X_W: (index k, family or None for Route3Sup's family ν, S, d) and the tail constant
HC = {'Minus': ([(2, 'm2'), (0, 'm0')], '284492 / 10000', 'minus'),
      'Zero': ([(2, None), (1, 'z1'), (0, 'z0')], '568735 / 10000', 'zero'),
      'Plus': ([(2, 'p2'), (1, 'p1')], '4766110', 'plus')}


def dec(S):
    from decimal import Decimal
    if ' / ' not in S:
        return S
    a, b = S.split(' / ')
    return str((Decimal(a) / Decimal(b)).normalize())


def doc(grp, fams):
    g, (comps, _, nm) = GRP[grp], HC[grp]
    fd = ['%s (k = %d, λ = %s, d = %d, S = %s)' % (f, META[f]['k'], LAM[META[f]['lr']], D[f]['d'], dec(META[f]['S']))
          for f in fams]
    t = ('/-!\n# P6 route 3: §10.2\'s sups for %s (notes/P6_route3.md §10.2; #1135)\n\n'
         'The families of `hC` in `Route3W.tail_split_%s_W` for the inputs `M3 μ p`, by the method of `Route3Sup.lean` '
         'with the lemmas of `Route3SupG.lean`: %s.' % (g['desc'], nm, ' and '.join(fd)))
    if grp == 'Zero':
        t += ' The family k = 2 (λ = ν) is `Route3Sup.C_zero_nu_le`.'
    t += (' For each family X:\n'
          '1. `Cg_X` expands the coefficient into its triples\' near-end and far-end terms and the single term, and '
          '`Cg_mul_X` gives K₀·C·Pr = p(P_R + iP_I) with real polynomials P_R, P_I (i² = −1).\n'
          '2. `norm_C_sq_X`: ‖C‖²·c₀j⁴∏F = p²ν^{2d}(n_R² + n_I²) in s = 1/ν and u = ν/j.\n'
          '3. `famX_cover`: n_R² + n_I² ≤ c₀S²∏F on (n + 1)² boxes with ω ∈ [3.8221, 3.8222], one theorem per row of '
          'boxes (`famX_rowA`, by `decide +kernel`) joined by `cover_of_rows`.\n'
          '4. `C_X_le`: ‖C‖ ≤ S|p|ν^d/j² for every natural ν ≥ 3 and j ≥ 2ν.\n\n'
          '`hC_%s_all` assembles `hC`, and `tail_split_%s_WC` is §10\'s tail bound for %s with `hW` and `hC` '
          'proved.\n-/\n' % (nm, nm, g['desc']))
    out = []
    for para in t.split('\n'):
        ind = '   ' if para[:2] in ('1.', '2.', '3.', '4.') else ''
        words, cur = para.split(' '), ''
        for w in words:
            if cur and len(cur) + 1 + len(w) > 118:
                out.append(cur)
                cur = ind + w
            else:
                cur = cur + ' ' + w if cur else w
        out.append(cur)
    return '\n'.join(out)


def hc_text(grp):
    g, (comps, tc, nm) = GRP[grp], HC[grp]
    mu = g['muN']
    cg = ', '.join('Cg (M3 %s p) ω nu id %d j' % (mu, k) for k, _ in comps)
    Ss = ', '.join('11028 / 10000' if f is None else META[f]['S'] for _, f in comps)
    ds = ', '.join('1' if f is None else str(D[f]['d']) for _, f in comps)
    out = ['/-! ## §10\'s tail bound for %s with `hW` and `hC` proved -/\n' % g['desc']]
    A = out.append
    A('/-- `hC` of `tail_split_%s_W`: the sups of its families. -/' % nm)
    A('theorem hC_%s_all (nu j : ℕ) (p : ℝ) (hnu : 3 ≤ nu) (hjn : 2 * nu ≤ j) :' % nm)
    A('    ∀ i, ‖![%s] i‖' % cg)
    A('      ≤ ![%s] i * |p| * (nu : ℝ) ^ ![%s] i / (j : ℝ) ^ 2 := by' % (Ss, ds))
    A('  intro i')
    A('  fin_cases i')
    for _, f in comps:
        A('  · simpa using %s nu j p hnu hjn' % ('Route3Sup.C_zero_nu_le' if f is None else 'C_%s_le' % f))
    A('')
    A('/-- **§10\'s tail bound for %s:** |ΔR_j/K_ν| ≤ %s|p|ν/j² for every natural ν ≥ 3 and j ≥ max(2ν, 10). -/'
      % (g['desc'], dec(tc)))
    A('theorem tail_split_%s_WC (nu j : ℕ) (p : ℝ) (hnu : 3 ≤ nu) (hj : 10 ≤ j) (hjn : 2 * nu ≤ j) :' % nm)
    A('    ‖dR (M3 %s p) ω nu j‖ ≤ %s * |p| * nu / (j : ℝ) ^ 2 :=' % (mu, tc))
    A('  Route3W.tail_split_%s_W nu j p hnu hj hjn (hC_%s_all nu j p hnu hjn)\n' % (nm, nm))
    return '\n'.join(out)


if __name__ == '__main__':
    rows = '--norows' not in sys.argv
    argv = [a for a in sys.argv if a != '--norows']
    outp, grp = argv[1], argv[2]
    fams = argv[3:] or GRP[grp]['fams']
    body = HEAD % (doc(grp, fams), grp)
    defs = []
    for f in fams:
        defs.append(fam_text(f, rows))
    # the Fam defs and rows are computable; the rest goes in a noncomputable section
    txt = body
    for t in defs:
        i = t.index('theorem F2_')
        txt += t[:i] + 'noncomputable section\n\n' + t[i:] + '\nend\n\n'
    if fams == GRP[grp]['fams']:
        txt += 'noncomputable section\n\n' + hc_text(grp) + '\nend\n\n'
    txt += 'end DSS.Route3Sup%s\n' % grp
    open(outp, 'w').write(txt)
    long = [(i + 1, len(l)) for i, l in enumerate(txt.split('\n')) if len(l) > 120]
    print('wrote', outp, 'lines', txt.count('\n'), 'over 120:', long[:10])
