#!/usr/bin/env python3
"""Readers of the D-keyed tables of hp/data that parse D, and the rule that keeps a new one from reading D wrongly (#1224).

A Delta of delta_all.csv and the tables beside it is the value at the double the solver ran at (the dd, qd, pinned and kf21 rows) or at the decimal of
the D string (the direct, ladder_fit and chain rows): hp/exact_d.py. A reader that takes D from a row with float(), or from a rounded key, uses the
wrong abscissa for the second family (up to 1.4e-14 at D 128-256, and 5e-7 with round(D, 6)), which moves Delta by up to 4e-18 against rows of err 1e-21.

    python3 d_readers.py check [--mutate=registry|source|import] [--root=DIR]    exit 1 on any failure
    python3 d_readers.py audit [--root=DIR]                                      every registered reader: class, rows, float-D lines, note
    python3 d_readers.py regen [--root=DIR]                                      the REGISTRY literal with the line counts of a tree

REGISTRY[path] = (class, rows, n, note): class a (display, label, threshold), b (key, match, select), c (numeric: fit, interpolation, difference,
quoted below the shift's size), n (not a reader of a Delta table); rows double | decimal | mixed | -; n the number of lines that parse D with float().
check: (P) planted readers: a fit that takes D from float(r["D"]) must be found and flagged unregistered, the same fit through exact_d.key must not;
(R1) every tracked .py that names a D-keyed table (or a loader of one) and parses D with float() is registered; (R2) its count of such lines equals
n, so a new float(D) line in a registered file is reviewed again; (R3) a class c file imports exact_d; (R4) a class c file has no round(D, k) key;
(R5) every registered file exists. --mutate=registry removes a registered class a file (R1 must fail), --mutate=source appends the old reading
to hp/track_c.py (R2 must fail), --mutate=import takes the exact_d import out of hp/track_c.py (R3 must fail). --root=DIR scans another tree, for
example an export of the commit before the fix, where hp/track_c.py reads D with float() and round(D, 6) (R2, R3 and R4 fail there).
"""
import csv
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))

FLOAT_D = re.compile(r"""float\(\s*[\w\.\[\]"']*?\[\s*f?["'](?:D|D_str|D_to|Db)["']\s*\]\s*\)|float\(\s*\w+\.get\(\s*["']D["']|"""
                     r"""round\(\s*float\(\s*\w+\[\s*["']D["']""")
FLOAT_POS = re.compile(r"""float\(\s*\w+\[0\]\s*\)|float\(\s*c\[0\]|round\(float\(\s*\w+\[0\]""")      # positional CSV rows (delta_dd.csv)
ROUND_VAR = re.compile(r"""round\(\s*D\s*,\s*\d+\s*\)""")
HELP = re.compile(r"\b(dd_fits_mp|load_points|export_delta_all|track_c|freezing_cut|err_classes|delta_rows)\b")
DELTA_TABS = {"delta_all", "delta_qd", "delta_series", "delta_replaced", "ladder_fit_band", "delta_dd", "delta_dd_lowD", "delta_kf21",
              "delta_pinned_qd", "delta_fits", "delta_err_terms", "delta_published_compare"}


def tables_of(root):
    """the csv files of root/hp/data whose header has a D column"""
    out = []
    d = os.path.join(root, "hp", "data")
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".csv"):
            with open(os.path.join(d, f), errors="replace") as fh:
                h = fh.readline().strip().split(",")
            if "D" in h or "D_str" in h:
                out.append(f[:-4])
    return out


def scan_text(text, tables):
    """line numbers that parse D with float() in a file that names a D-keyed table or a loader of one; [] for any other file"""
    pat = re.compile(r"\b(" + "|".join(re.escape(t) for t in tables) + r")(\.csv)?\b")
    names = pat.search(text) is not None
    if not names and not HELP.search(text):
        return []
    return [i + 1 for i, ln in enumerate(text.splitlines())
            if FLOAT_D.search(ln) or (names and FLOAT_POS.search(ln) and re.search(r"delta_|csv", text))]


def py_files(root):
    r = subprocess.run(["git", "-C", root, "ls-files", "-z", "--", "*.py"], capture_output=True, text=True)
    files = [f for f in r.stdout.split("\0") if f] if r.returncode == 0 else []
    if not files:
        for d, ds, fs in os.walk(root):
            ds[:] = [x for x in ds if x not in {".git", "lean", "target", "node_modules", "__pycache__", ".venv", "venv"}]
            files += [os.path.relpath(os.path.join(d, f), root) for f in fs if f.endswith(".py")]
    return [f.replace(os.sep, "/") for f in files]


def read(root, rel, mutate=None):
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        return None
    t = open(p, encoding="utf-8", errors="replace").read()
    if mutate == "source" and rel == "hp/track_c.py":
        t += '\nD = float(r["' + 'D"])\n'                # the old reading, split so that this line does not match itself
    if mutate == "import" and rel == "hp/track_c.py":
        t = t.replace("exact_d", "exact" + "_x")
    return t


PLANT_BAD = 'import csv\nfor r in csv.DictReader(open("hp/data/delta_all.csv")):\n    D = float(r["D"])\n    xs.append(1 / (D - 2))\n'
PLANT_GOOD = ('import csv\nfrom exact_d import key\nfor r in csv.DictReader(open("hp/data/delta_all.csv")):\n    D = key(r["D"], r["kind"])\n'
              '    xs.append(1 / (D - 2))\n')


def check(mutate=None, root=ROOT):
    """[(label, ok, detail)]"""
    out = []
    tabs = tables_of(root)
    reg = dict(REGISTRY)
    if mutate == "registry":
        reg.pop("hp/plot_big_picture.py", None)
    # (P) planted readers
    bad, good = scan_text(PLANT_BAD, tabs), scan_text(PLANT_GOOD, tabs)
    out.append(("P1 a planted fit with D = float(r['D']) is found and is not registered", bool(bad) and "hp/planted_fit.py" not in reg,
                f"lines {bad}"))
    out.append(("P2 the same fit through exact_d.key is not found", not good, f"lines {good}"))
    out.append(("P3 the planted reader without the import fails R3's test, with it passes",
                "exact_d" not in PLANT_BAD and "exact_d" in PLANT_GOOD, ""))
    found, missing = {}, []
    for rel in py_files(root):
        t = read(root, rel, mutate)
        if t is None:
            continue
        ln = scan_text(t, tabs)
        if ln:
            found[rel] = ln
    new = sorted(f for f in found if f not in reg)
    out.append(("R1 every reader that parses D with float() is registered", not new,
                f"{len(new)} not registered: " + ", ".join(new[:6]) + (" ..." if len(new) > 6 else "") if new else f"{len(found)} files"))
    drift = sorted((f, len(found.get(f, [])), reg[f][2]) for f in reg if reg[f][0] != "n" and len(found.get(f, [])) != reg[f][2])
    out.append(("R2 each registered file has the registered number of float(D) lines", not drift,
                "; ".join(f"{f}: {a} found, {b} registered" for f, a, b in drift[:6]) if drift else f"{len(reg)} files"))
    noimp, rnd = [], []
    for f, v in sorted(reg.items()):
        if v[0] != "c":
            continue
        t = read(root, f, mutate)
        if t is None:
            missing.append(f)
            continue
        if "exact_d" not in t:
            noimp.append(f)
        if ROUND_VAR.search(t):
            rnd.append(f)
    out.append(("R3 every class c reader imports exact_d", not noimp, ", ".join(noimp) if noimp else
                f"{sum(v[0] == 'c' for v in reg.values())} files"))
    out.append(("R4 no class c reader keys a row by round(D, k)", not rnd, ", ".join(rnd) if rnd else "none"))
    gone = sorted(f for f in reg if read(root, f) is None and f not in missing)
    out.append(("R5 every registered file exists", not (gone or missing), ", ".join(gone + missing) if (gone or missing) else "all"))
    return out


def cmd_check(opts):
    root = os.path.abspath(opts.get("root", ROOT))
    ok = True
    for label, good, detail in check(opts.get("mutate"), root):
        print(f"{'ok  ' if good else 'FAIL'} {label}: {detail}")
        ok &= good
    print("d_readers check: " + ("PASS" if ok else "FAIL") + (f" (mutation {opts['mutate']})" if opts.get("mutate") else "")
          + (f" (root {root})" if root != ROOT else ""))
    return 0 if ok else 1


def cmd_audit(opts):
    root = os.path.abspath(opts.get("root", ROOT))
    tabs = tables_of(root)
    print(f"{'file':44}{'class':>6}{'rows':>9}{'n':>4}{'found':>6}  note")
    for f, (c, rows, n, note) in sorted(REGISTRY.items(), key=lambda kv: (kv[1][0], kv[0])):
        t = read(root, f)
        k = len(scan_text(t, tabs)) if t is not None else -1
        print(f"{f:44}{c:>6}{rows:>9}{n:>4}{k:>6}  {note[:100]}")
    return 0


def cmd_regen(opts):
    root = os.path.abspath(opts.get("root", ROOT))
    tabs = tables_of(root)
    print("REGISTRY = {")
    for f, (c, rows, n, note) in sorted(REGISTRY.items()):
        t = read(root, f)
        k = len(scan_text(t, tabs)) if t is not None else n
        print(f"    {f!r}: ({c!r}, {rows!r}, {k}, {note!r}),")
    print("}")
    return 0


# REGISTRY-BEGIN
REGISTRY = {
    'check_numbers.py': ('b', 'mixed', 103, '103 sites: dict keys, windows, min/max D, labels; c-shaped: refit error (dDelta 8e-17 against unit 1e-14); items that call a (c) reader are in section 5'),
    'hp/bmode_check.py': ('a', 'double', 1, 'prints F against D'),
    'hp/chain_front.py': ('b', 'decimal', 2, 'row of the largest D'),
    'hp/chain_monitor.py': ('b', 'decimal', 3, 'D >= 100 filter, round(.,6) key of D_to; Delta through Decimal'),
    'hp/chain_vs_series.py': ('c', 'mixed', 0, 'qd reference rows keyed by the double (their solve D), chain states mp.mpf(D_str); dd series via dd_fits_mp'),
    'hp/compare_gamma_published.py': ('b', 'double', 3, 'float keys of the published D; quoted to 1e-8'),
    'hp/compare_published.py': ('b', 'mixed', 2, "round(.,6) keys and nearest-row select; the interpolation reads mp.mpf(r['D']) of every kind, quoted at 1e-11 or coarser (dDelta 5e-17)"),
    'hp/data/loader_fix/attrib.py': ('n', 'double', 1, 'historic loader-fix script: positional read of delta_dd.csv, mp.mpf(text) of Delta'),
    'hp/data/loader_fix/cleaning_compare.py': ('n', 'double', 1, 'historic loader-fix script (as attrib.py)'),
    'hp/data/loader_fix/oldrun.py': ('n', 'double', 1, 'historic loader-fix script (as attrib.py)'),
    'hp/dd_fits.py': ('n', '-', 1, 'reads data/large_d/cloud_scan_rows.csv, not a Delta table (superseded by dd_fits_mp.py)'),
    'hp/dd_fits_mp.py': ('c', 'double', 1, "load_points: round(float(c[0]), 6) key, used as the abscissa of every fit; the README's fits"),
    'hp/dd_parts.py': ('b', 'mixed', 4, 'in_series: D <= dmax and D >= 8.25 selection'),
    'hp/delta_correction_check.py': ('a', 'double', 1, 'reads a column of delta_dd.csv by position'),
    'hp/err_classes.py': ('b', 'mixed', 1, 'string keys of D (exact)'),
    'hp/err_scatter.py': ('c', 'double', 3, 'scatter of the qd and dd rows about local fits: D keyed by the double'),
    'hp/exact_recip_check.py': ('b', 'mixed', 1, 'nearest rows by |D - D0| for display'),
    'hp/export_dd.py': ('b', 'double', 1, "round(.,6) keys of the runs' points; writes D as repr of the float"),
    'hp/export_delta_all.py': ('b', 'mixed', 52, '52 sites: keys round(.,6|9), windows with TOL_D, err functions of D (err_rules, freezing_cut), sort keys; no Delta is computed from float(D)'),
    'hp/export_lowD.py': ('b', 'double', 1, 'round(.,6) keys'),
    'hp/export_pinned_qd.py': ('b', 'double', 1, 'round(.,6) keys of the qd rows'),
    'hp/export_qd.py': ('b', 'double', 1, 'key_of(D) match of starts'),
    'hp/extrap_tail.py': ('a', '-', 1, 'int(float(D)) key of harmonics_vs_D.csv'),
    'hp/fold_mirror.py': ('n', '-', 1, 'delta_series() is a function of states, not the table'),
    'hp/fold_plan.py': ('n', '-', 2, 'delta_series() is a function of states, not the table'),
    'hp/form_s.py': ('b', 'double', 2, 'delta_csv(D): the row within 1e-6 of D, for a printed comparison; D_str through mp.mpf'),
    'hp/formula_cut.py': ('a', 'double', 2, 'm48 list for a printed comparison with the cut formula'),
    'hp/formula_cut_fit.py': ('c', 'double', 0, 'keys round(float(D),6), abscissa zeta(float(D)); sigma >= 1e-15; byte-compared with data/formula_cut.json by --verify'),
    'hp/formula_refit.py': ('a', 'double', 2, 'float(D) abscissa, weights 1/max(err, 1e-12): dDelta <= 8e-17 is 8e-5 of the weight floor; c-shaped, quoted at 1e-12 or coarser'),
    'hp/fractional_powers.py': ('b', 'double', 1, 'round(float(c[0]), 6) key of Delta_err, as load_points keys it; fits go through dd_fits_mp'),
    'hp/freezing_cut.py': ('b', 'mixed', 4, 'interpolation of c(D), the err term of qd and pinned rows (relative change 1e-14)'),
    'hp/freezing_cut_dd.py': ('b', 'double', 6, 'same, for the dd rows'),
    'hp/frontier_audit.py': ('b', 'decimal', 4, 'round(.,5) keys of delta_fits.csv'),
    'hp/full_release.py': ('a', 'decimal', 1, "reference series at the state's D_str"),
    'hp/gamma_cut_fit.py': ('a', 'double', 1, 'gamma_all.csv, not Delta; sigma 1e-8'),
    'hp/held_fit.py': ('a', 'mixed', 9, "states' D_str; filters"),
    'hp/held_grip.py': ('a', '-', 1, 'writes held_grip.csv'),
    'hp/horizon_radius.py': ('a', '-', 4, 'writes horizon_radius.csv from states'),
    'hp/i1087/chain_vs_ladder.py': ('b', 'decimal', 3, 'sorts and matches chain and prediction rows by D'),
    'hp/i1087/ladder_band.py': ('b', 'decimal', 1, "writes the band's D as the string it reads (D_str); sort key"),
    'hp/jump.py': ('b', 'mixed', 2, 'series_delta(D): the row within 1e-9 of D, Delta used as a plan guess'),
    'hp/kf21_rows.py': ('b', 'double', 3, 'float keys of probe and onestep D sets, round(.,6) keys'),
    'hp/ks_chain.py': ('a', '-', 1, 'reads horizon_radius.csv'),
    'hp/ks_vs_res.py': ('a', '-', 2, 'reads horizon_radius.csv and states'),
    'hp/ladder_fit.py': ('a', 'decimal', 1, 'D list of a planned ladder (--D), not a table'),
    'hp/lam_frontier.py': ('b', 'decimal', 1, 'window on chain_fit rows'),
    'hp/lam_gauge.py': ('b', 'mixed', 6, 'float(meta D) of states; rows by repr(float(D))'),
    'hp/lam_gauge_fit.py': ('a', 'decimal', 2, 'reads D_str through mp.mpf (exact)'),
    'hp/largeD_continuation.py': ('b', 'double', 2, 'selects the next points of run up13'),
    'hp/lowD_logslope.py': ('a', 'double', 1, 'log-slope of the low-D rows, a difference quotient quoted to 3-4 digits (dDelta <= 1.7e-15 at D 3, Delta 2.4-3.4)'),
    'hp/moved_flags.py': ('a', '-', 1, 'int(float(D)) key of harmonics tables'),
    'hp/outers_saved.py': ('a', '-', 1, 'int(float(D)) key of harmonics tables'),
    'hp/plot_big_picture.py': ('a', 'mixed', 15, 'plot'),
    'hp/plot_conditioning.py': ('a', 'mixed', 5, 'plot'),
    'hp/plot_echo_harmonics.py': ('a', 'mixed', 1, 'plot'),
    'hp/plot_error_methods.py': ('a', 'mixed', 7, 'plot'),
    'hp/plot_errors.py': ('a', 'double', 4, 'plot'),
    'hp/plot_fit_steps.py': ('a', 'mixed', 7, 'plot'),
    'hp/plot_lowD_sqrt.py': ('a', 'double', 1, 'plot'),
    'hp/plot_lowD_values.py': ('a', 'double', 4, 'plot'),
    'hp/plot_point_spacing.py': ('a', 'double', 4, 'plot'),
    'hp/plot_solve_times.py': ('a', 'double', 4, 'plot'),
    'hp/plot_solver_limits.py': ('a', 'mixed', 3, 'plot'),
    'hp/plot_wave_family.py': ('a', 'mixed', 2, 'plot'),
    'hp/published_vs_series.py': ('b', 'double', 2, "published rows read as mp.mpf(r['D']) (their decimal, right for a published value); our series from dd_fits_mp"),
    'hp/qd_remainder.py': ('c', 'double', 0, 'qd rows keyed float(D) and compared with the dd series at mp.mpf(D): residuals quoted to 2 digits at 1e-16 to 1e-13'),
    'hp/release_pairs.py': ('b', 'decimal', 1, 'round(.,6) keys of release steps'),
    'hp/review/rv2_data.py': ('b', 'double', 5, 'review of delta_dd.csv against the run files: equality of floats'),
    'hp/review/rv2_fits.py': ('a', 'double', 3, 'review script RV2: an independent reimplementation of the fits; reads D = float(c[0]) of double rows on purpose and shares no code with the loader; feeds no quoted number'),
    'hp/review/rv2_restarts.py': ('b', 'double', 1, 'round(float(r[0]), 6) key'),
    'hp/short_forms.py': ('a', 'double', 1, 'float(c[0]) of fitted coefficients, not D; fits go through dd_fits_mp'),
    'hp/sing_core.py': ('c', 'mixed', 4, 'abscissa of the sigma fits: D read by kind (exact_d.key); sigma_eff and thinning use float(D)'),
    'hp/sing_data.py': ('b', 'mixed', 1, 'writes the D string unchanged; sort key'),
    'hp/stall_summary.py': ('b', 'double', 1, 'round(.,2) key of sensitivities; nearest D'),
    'hp/step_test.py': ('a', 'double', 2, 'reference Delta(D) from delta_dd local fits, compared at 1e-13 or coarser'),
    'hp/track_c.py': ('c', 'mixed', 3, 'series fit: abscissa and key of every row; round(D, 6) moved 12 chain_fit rows by up to 5e-7'),
    'hp/track_c_direct.py': ('c', 'decimal', 0, 'direct points keyed round(float(D_str), 6) and used as the abscissa of the series fit'),
    'hp/wall_model.py': ('a', 'double', 1, 'max D of a run'),
    'make_all_values.py': ('b', 'mixed', 1, 'D passes through as its string'),
    'solver/basics/eeg_gap.py': ('a', 'double', 2, "mp.mpf(r['D']) abscissa of a fit to dd rows D 10-61.1, evaluated at published D, compared at 1e-6 or coarser"),
    'solver/beyond_lc/sens_fit.py': ('a', 'double', 1, 'fits ln s of the sensitivity, not Delta'),
    'solver/factored_horizon_sympy.py': ('a', 'mixed', 3, 'linear interpolation of Delta(D), used coarse'),
    'solver/harmony/dss_explosions/compare.py': ('a', 'mixed', 1, 'compares Delta_q0 to a Hopf point'),
    'solver/lit_gaps/eeg_gap_shape.py': ('a', 'double', 1, 'published-minus-ours against D'),
    'solver/matter/ell_fit.py': ('n', '-', 3, 'delta_fits is a local function name'),
    'solver/plot_delta.py': ('a', 'double', 5, 'plot'),
    'solver/quadform/algfit.py': ('a', 'mixed', 1, "D = float(r['D']) abscissa, sigma >= 1e-15: dDelta/sigma <= 0.08, outputs quoted at 1e-11 or coarser"),
    'solver/rt/rt_run.py': ('b', 'double', 2, 'the row within 1e-9 of D'),
    'solver/rt/rt_trunc_fit.py': ('b', 'double', 4, 'published-compare rows keyed by D'),
    'video/quest_large_d.py': ('a', 'mixed', 7, 'video'),
}
# REGISTRY-END

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    opt = dict(a[2:].split("=", 1) for a in sys.argv[2:] if a.startswith("--") and "=" in a)
    if cmd == "check":
        sys.exit(cmd_check(opt))
    if cmd == "audit":
        sys.exit(cmd_audit(opt))
    if cmd == "regen":
        sys.exit(cmd_regen(opt))
    sys.exit(__doc__)
