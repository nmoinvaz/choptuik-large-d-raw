# inventory3.py: the #1175 step-1 inventory. Rule output (inventory2) + imports of each check + the hand-resolved producers.
import ast, csv, json, os, re, subprocess
from collections import Counter

ROOT = 'D:/choptuik-i1175'
S = 'C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/'
OUT = os.environ.get('INV_OUT', S + 'inv_out/')
os.makedirs(OUT, exist_ok=True)
rule = {r['check']: r for r in json.load(open(S + 'inv_rule.json', encoding='utf-8'))}
usage = json.load(open(S + 'inv_usage.json', encoding='utf-8'))
cen = json.load(open(S + 'inv_census.json', encoding='utf-8'))
files = [l.strip() for l in open(S + 'repo_files.txt', encoding='utf-8') if l.strip()]
by_base = {}
for f in files:
    if f.endswith('.py'):
        by_base.setdefault(os.path.basename(f)[:-3], []).append(f)

src = open(ROOT + '/check_numbers.py', encoding='utf-8').read()
tree = ast.parse(src)
funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
checks = [n for n in tree.body if isinstance(n, ast.FunctionDef) and any(isinstance(d, ast.Name) and d.id == 'check' for d in n.decorator_list)]


def repo_imports(node, seen=None):
    """repo modules imported inside a function, and inside the module-level helpers it calls (one level of recursion)"""
    seen = seen if seen is not None else set()
    out = []
    for n in ast.walk(node):
        mods = []
        if isinstance(n, ast.Import):
            mods = [a.name for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module:
            mods = [n.module]
        for m in mods:
            b = m.split('.')[-1]
            if b in by_base and b != 'check_numbers':
                out.append(by_base[b][0] if len(by_base[b]) == 1 else sorted(by_base[b], key=lambda p: (not p.startswith(('hp/', 'solver/proof/')), p))[0])
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in funcs and n.func.id not in seen and funcs[n.func.id] not in checks:
            seen.add(n.func.id)
            out += repo_imports(funcs[n.func.id], seen)
    return list(dict.fromkeys(out))


imps = {n.name: repo_imports(n) for n in checks}

# hand-resolved producers: check -> (kind, [producer scripts], command, inputs, cost, how found, note). A field left out keeps the rule's.
H = {
 'lemma_lc_theta': dict(prod=['solver/proof/b8m_lc.py'], cmd='python3 b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip --log=b8m_lc_K4.log  (proof/B_chain.md:582)', inputs='repo', cost='~12 min (B_chain.md)', how='notes command', kind='S'),
 'b7_chain': dict(prod=['solver/proof/b7_adjoint.py', 'solver/proof/b7_ift.py', 'solver/proof/b5_jump.py'], cmd='b7_adjoint.py box / adjoint, b7_ift.py, b5_jump.py (proof/B_chain.md section 8 commands)', inputs='repo', how='notes command', kind='S'),
 'data_points': dict(prod=['hp/export_dd.py'], cmd='cd hp && python3 export_dd.py [scan_dir] [--allow_drop] [--raw ROOT]', inputs='raw (the continuation runs)', how='adding commit', kind='S'),
 'formula_dd': dict(prod=['solver/formula_all.py', 'hp/export_dd.py'], cmd='python3 ../formula_all.py --refit (from solver/data); hp/export_dd.py for the points', inputs='repo + raw', how='docstring', kind='S'),
 't79_values': dict(prod=['hp/export_lowD.py'], cmd='cd hp && python3 export_lowD.py [--raw ROOT]', inputs='raw (T79-win ...)', how='docstring of the sibling check', kind='S'),
 'lowD_limits': dict(prod=['hp/plot_lowD_limits.py', 'hp/plot_lowD_values.py'], cmd='python3 plot_lowD_limits.py [RAWDIR]; C_DELTA of plot_lowD_values.py', inputs='repo', how='docstring', kind='S'),
 'lowD_formula_bound': dict(prod=['hp/plot_lowD_values.py', 'hp/export_lowD.py'], cmd='cd hp && python3 export_lowD.py && python3 plot_lowD_values.py', inputs='raw', how='docstring', kind='S'),
 'formula_table': dict(prod=['solver/formula_all.py'], cmd='python3 ../formula_all.py [--refit | --exact]  (from solver/data)', inputs='repo', how='docstring of formula_refit', kind='S'),
 'formula_refit': dict(prod=['solver/formula_all.py'], cmd='the check calls formula_all.exact_refit(), planted_exact(), exact_restart_spread() (mpmath)', inputs='repo', cost='seconds', how='the check', kind='C'),
 'f64_dinf_range': dict(prod=['solver/final_fit.py'], cmd='the check calls final_fit.step_converged() and limit_range(); python3 ../final_fit.py --range', inputs='repo', how='docstring', kind='C'),
 'lowD_logslope': dict(prod=['hp/lowD_logslope.py', 'hp/plot_lowD_values.py'], cmd='the check calls lowD_logslope.table(3.3) on hp/data/delta_dd_lowD.csv', inputs='repo', how='docstring', kind='C'),
 'omega_quotes': dict(prod=[], cmd='arithmetic on the constants DINF and BAR of check_numbers.py (2 pi / Delta_inf)', inputs='-', how='the check', kind='A'),
 'eeg2026_delta_inf': dict(prod=[], cmd='arithmetic on a published number (mu_0 = 0.130818 of arXiv:2611.07007, Eq. 7)', inputs='-', how='the check', kind='A'),
 'saved_states': dict(prod=['hp/build.sh', 'hp/scan_hp.py'], cmd='count of hp/data/states/*.npz and their D (a file listing)', inputs='repo', how='the check', kind='A'),
 'dinf_quotes': dict(prod=['hp/review/rv2_fits.py', 'hp/planted_dinf.py'], cmd='the 48-fit range is read from hp/review/rv2_fits_rules.log (rv2 independent refit; the command is not recorded in the log or the notes I found); planted offsets from hp/planted_dinf.py (planted_offsets())', inputs='repo', how='adding commit / inference', kind='S', note='command of rv2_fits_rules.log not recorded'),
 'planted_grid': dict(prod=['hp/planted_dinf.py', 'hp/dinf_budget.py'], cmd='python3 planted_dinf.py --selftest (seconds); the grid of dinf_budget.py', inputs='repo', how='docstring', kind='C'),
 'k19_stages': dict(prod=['solver/inner_amp/planted_k19.py'], cmd='nice -n 10 python3 planted_k19.py STAGE [--scratch DIR] (stages: converge, plants, real, ring, calib, recomplete, project, combine)', inputs='repo (node files scan41J1250)', how='docstring of the producer', kind='S'),
 'k19_converge_nodes': dict(prod=['solver/inner_amp/planted_k19.py', 'solver/inner_amp/amp_flint_par.py'], cmd='planted_k19.py converge; the node files by amp_flint_par.py wf K J bits --procs N --fit phys', inputs='repo + hours-long runs', how='docstring', kind='S'),
 'k19_real': dict(prod=['solver/inner_amp/planted_k19.py'], cmd='nice -n 10 python3 planted_k19.py real', inputs='repo', how='docstring of the producer', kind='S'),
 'k20_stages': dict(prod=['solver/inner_amp/planted_k20.py'], cmd='nice -n 10 python3 planted_k20.py STAGE', inputs='repo', how='docstring of the producer', kind='S'),
 'k21_stages': dict(prod=['solver/inner_amp/planted_k21.py'], cmd='nice -n 10 python3 planted_k21.py STAGE', inputs='repo', how='docstring of the producer', kind='S'),
 'k22_stages': dict(prod=['solver/inner_amp/planted_k22.py'], cmd='nice -n 10 python3 planted_k22.py STAGE', inputs='repo', how='docstring of the producer', kind='S'),
 'selection_range': dict(prod=['solver/inner_amp/planted_k22.py', 'solver/inner_amp/planted_k21.py', 'solver/inner_amp/planted_k20.py', 'solver/inner_amp/planted_k19.py'], cmd='the combine stage of each planted_kNN.py (planted_checks_kNN.json)', inputs='repo', how='docstring', kind='S'),
 'first_order': dict(prod=['solver/inner_pert/first_order_fits.py'], cmd='python3 first_order_fits.py (log solver/inner_pert/logs/first_order_fits.log)', inputs='repo', how='docstring of the producer', kind='S'),
 'first_order_lam': dict(prod=['solver/inner_pert/first_order_hier.py'], cmd='python3 -u first_order_hier.py M [--xi1=0.2] [--rtol=1e-12] (notes/FIRST_ORDER.md section 8)', inputs='repo', how='notes', kind='S'),
 'gamma_slope': dict(prod=['hp/gamma_compare.py'], cmd='python3 gamma_compare.py GAMMA_DD.jsonl [more.jsonl ...] > hp/data/local/gamma_compare.txt', inputs='repo', how='docstring of the producer', kind='S'),
 'gamma_free_fit': dict(prod=['hp/gamma_dd.py', 'hp/gamma_batch.py'], cmd='the check refits hp/data/gamma_dd.jsonl in mpmath (no float64 by design); the rows by gamma_batch.py OUT.jsonl --procs N', inputs='repo + raw states', how='docstring', kind='C'),
 'gamma_points': dict(prod=['hp/gamma_dd.py', 'hp/gamma_batch.py'], cmd='python3 gamma_batch.py OUT.jsonl [--procs=N] [STATE.npz ...]', inputs='saved states', how='docstring of the producer', kind='S'),
 'gamma_61': dict(prod=['hp/gamma_dd.py', 'hp/gamma_batch.py'], cmd='python3 gamma_batch.py OUT.jsonl [--procs=N] [STATE.npz ...]', inputs='saved states', how='docstring of the producer', kind='S'),
 'gamma_formula_dd': dict(prod=['hp/gamma_dd.py', 'solver/rational_fit.py'], cmd='gamma_batch.py for the points; the stored rational gamma coefficients', inputs='saved states', how='docstring of the producer', kind='S'),
 'gamma_tau_3044': dict(prod=['hp/export_lowD.py'], cmd='cd hp && python3 export_lowD.py [--raw ROOT]', inputs='raw', how='docstring', kind='S'),
 'five_harmonics': dict(prod=['solver/inner_stokes/hier.py'], cmd='python3 hier.py 5 --schur (log hier_M5_full_schur.log; commit f507fa22 "T22 (b) hier.py M 5 full --schur log")', inputs='repo', how='adding commit', kind='S'),
 'certificate': dict(prod=['solver/proof/mutation_controls.py', 'solver/proof/krawczyk.py', 'solver/proof/validated_int.py'], cmd='the check assembles solver/proof/validated_int_krawczyk_1e-9.json with mutation_controls.assemble (python-flint arb)', inputs='repo', how='the check', kind='C'),
 'm5_structure_harmonic_rows': dict(prod=['solver/proof/certify_M2_fd.py'], cmd='python3 certify_M2_fd.py structure 5 --centre=data/A_M_refine_M5_d.json --fd=data/A_M2_fd_M5.json (proof/A_M2.md:517) > logs/A_M2_structure_M5.log', inputs='repo', how='notes command', kind='S'),
 'full_solves': dict(prod=['hp/ladder_fit.py', 'hp/export_delta_all.py'], cmd='cd hp && python3 ladder_fit.py real --out data/ladder_fit_real.json (plot_ladder_fit.py docstring); export_delta_all.py RAWDIR for delta_all.csv', inputs='raw (the ladder states)', how='docstring of the plotter', kind='S'),
 'd4_ladder': dict(prod=['hp/lowD_highM.py', 'hp/export_lowD.py'], cmd='lowD_highM.py (lift_D4_points.jsonl); cd hp && python3 export_lowD.py [--raw ROOT]', inputs='raw', how='adding commit', kind='S'),
 'eeg_profile_sec7': dict(prod=['solver/eeg_profile/tuned_profile.py'], cmd='python3 tuned_profile.py --A 2.72 > solver/eeg_profile/data/tuned_profile_A2.72.txt (the file names scan45J1250 as its input)', inputs='repo', how='the file header + producer docstring', kind='S'),
 'm5_plan_schur': dict(prod=['solver/proof/certify_M.py'], cmd='python3 certify_M.py plan --centre=data/A_M_refine_M3_c.json > logs/A_M_plan_M3.log (proof/A_M.md:589); M 5: A_M_plan_M5_it0.log', inputs='repo', how='notes command', kind='S'),
 'm5_enclosure': dict(prod=['solver/proof/certify_M2.py'], cmd='python3 certify_M2.py krawczyk --box=data/A_M2_box_M5_1e-10.json ... > logs/A_M2_krawczyk_M5_1e-10.log (proof/A_M2.md section 6.4)', inputs='repo', how='notes', kind='S'),
 'm3_enclosure': dict(prod=['solver/proof/certify_M.py', 'solver/proof/certify_M_recheck.py'], cmd='python3 certify_M.py krawczyk --box=data/A_M_box_M3_1e-10.json --hier (proof/A_M.md:332); certify_M_recheck.py (A_M.md:348)', inputs='repo', how='notes command', kind='S'),
 'theorem_A5': dict(prod=['solver/proof/certify_M2.py', 'solver/proof/lemma6b1_cover_M.py', 'solver/proof/start_cover_lemmas_M.py'], cmd='certify_M2.py krawczyk (log); lemma6_sector_M5 by start_cover_lemmas_M.py; lemma6b1_cover_M.py constants', inputs='repo', how='adding commit', kind='S'),
 'lemma6b1': dict(prod=['solver/proof/lemma6b1_cover.py'], cmd='python3 lemma6b1_cover.py rows ; check -> lemma6b1_check_1e-9.json (docstring of lemma6b1_cover.py)', inputs='repo', how='docstring', kind='S'),
 'sigma_fold': dict(prod=['solver/matter/sigma_fold.py'], cmd='python3 sigma_fold.py (matter/SIGMA.md:233) -> solver/matter/data/sigma_fold_eta0.14.jsonl', inputs='repo', how='notes', kind='S'),
 'css_lambda_table': dict(prod=['solver/matter/css_fit.py'], cmd='python3 css_fit.py [BG.jsonl] [GAMMA.jsonl] -> css_fit_k1.json', inputs='repo', how='docstring', kind='S'),
 'other_matter_css': dict(prod=['solver/matter/css_fit.py', 'solver/matter/css_table.py', 'solver/matter/complex_css.py'], cmd='css_fit.py [BG.jsonl] [GAMMA.jsonl]; css_table.py; css_bg_k0.jsonl by complex_css.py', inputs='repo', how='docstring', kind='S'),
 'other_matter_ell': dict(prod=['solver/matter/ell_validate.py', 'solver/matter/ell_fit.py', 'solver/matter/ell_march.py', 'solver/matter/ell_table.py'], cmd='ell_validate.py D seedfile kc; ell_fit.py; ell_march.py (march_l1kc23hi.jsonl); ell_table.py', inputs='repo', how='docstring', kind='S'),
 'other_matter_sigma': dict(prod=['solver/matter/sigma_runs.py', 'solver/matter/sigdss_etac.py', 'solver/matter/sigdss_diff.py', 'solver/matter/sigdss_fit.py'], cmd='sigma_runs.py d4; sigdss_etac.py; sigdss_diff.py; sigdss_fit.py (matter/SIGMA_DSS.md:332)', inputs='repo', how='docstring', kind='S'),
 'ell_table': dict(prod=['solver/matter/ell_table.py'], cmd='python ell_table.py (data from ell_fit / the l1 runs)', inputs='repo', how='docstring', kind='S'),
 'hopf_law': dict(prod=['hp/hopf_amp_mode.py'], cmd='amplitude_law() of hp/hopf_amp_mode.py on hp/data/echo_shapes.csv (written by hp/plot_echo.py)', inputs='repo', how='docstring', kind='S'),
}

rows = []
for node in checks:
    n = node.name
    r = rule[n]
    h = H.get(n, {})
    prod = h.get('prod', [p for p in r['producers'].split(';') if p])
    kind = h.get('kind')
    im = imps[n]
    if not kind:
        kind = 'C' if im else 'S'
    if kind == 'S' and im and n not in H:
        kind = 'S+C'
    cmd = h.get('cmd', r['command'])
    how = h.get('how', r['found_by'])
    inputs = h.get('inputs', r['inputs'])
    cost = h.get('cost', '')
    c = {}
    for p in prod + [i for i in im if i not in prod]:
        for k, v in cen.get(p, {}).items():
            c[k] = c.get(k, 0) + v
    found = bool(prod) or kind == 'A'
    conf = 'strong' if how not in ('adding commit', 'adding commit / inference') else 'weak'
    rows.append(dict(check=n, confidence=conf, line=r['line'], items=r['items'], kind=kind, producers=';'.join(prod), imports=';'.join(im), command=cmd[:330], inputs=inputs, cost=cost, found_by=how,
                     producer_found='yes' if found else 'NO', reads=r['reads'], census=json.dumps(c, sort_keys=True), note=h.get('note', '')))
with open(OUT + 'inventory.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
json.dump(rows, open(OUT + 'inventory.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(rows), 'checks;', sum(r['items'] for r in rows), 'items')
print('kind:', Counter(r['kind'] for r in rows))
print('found_by:', Counter(r['found_by'] for r in rows))
print('producer found:', Counter(r['producer_found'] for r in rows))
print('NO producer:', [r['check'] for r in rows if r['producer_found'] == 'NO'])
print('raw inputs:', sum(1 for r in rows if 'raw' in r['inputs']))
tot = Counter()
for r in rows:
    for k in json.loads(r['census']):
        tot[k] += 1
print('routine families on a check\'s producer path (number of checks):', dict(tot))
print('check_numbers.py own census:', cen.get('check_numbers.py'))
