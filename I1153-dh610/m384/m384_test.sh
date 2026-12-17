#!/bin/bash
# m384_test.sh [PY] : m384.sh end to end with the kernel faked, in fresh temp directories (as renew_test.sh does). A planted raw
# clone (git, RAW_DATA_REPO) holds the walk's three source points (W19, W19_newchart, W56; small planted states of M 16, K 3, with
# the real records' Delta strings) and the walk's own planchk/check_stored.py and own_gate.py. hp is a folder with main's
# resample_tilted.py, resample_check.py and raw_out.py (real), a fake pilot.py (it copies the start's chart and plan into its
# state, as pilot.py does, and writes the Delta of a planted model per tag) and a fake rii.py (it prints the record's |F| as the
# stored-plan value and a planted own-plan value). Real: the resample and its gates and controls, pc384.sh with the walk's
# check_stored.py and own_gate.py, m384_summary.py's bars, verdict and controls. Each case's expected outcome is written below
# before it runs; a case is misjudged when the driver's last line does not start with it (or an extra condition fails).
# Case "real inputs" runs the pinned real M 320 states through the real resample to M 384 and M 256 (about 8 min; SKIP_REAL=1
# skips it). Nothing outside the temp directories is written; nothing is removed. Exit 1 if any case is misjudged.
# Env: PY (a python with numpy, mpmath and an hpkernel whose driver has resample_z's exact path; default ~/Source/venv-md720),
# WT (the choptuik-large-d worktree whose hp/ holds resample_tilted.py), REAL (the walk's folder of the raw clone).
KIT=$(cd "$(dirname "$0")" && pwd)
PYN=${1:-${PY:-$HOME/Source/venv-md720/bin/python}}
WT=${WT:-$HOME/Source/choptuik-large-d}
REAL=${REAL:-$HOME/Source/raw-m384/I1153-mm5/frontier/h22}
for f in "$WT/hp/i1153/resample_tilted.py" "$WT/hp/resample_check.py" "$WT/hp/raw_out.py" "$REAL/planchk/check_stored.py" "$REAL/planchk/own_gate.py"; do
  [ -f "$f" ] || { echo "missing $f (WT=$WT REAL=$REAL)"; exit 2; }
done
"$PYN" -I -c "import inspect, hpkernel.driver as d; assert 'method' in inspect.signature(d.resample_z).parameters" 2> /dev/null \
  || { echo "$PYN has no hpkernel with resample_z's exact path"; exit 2; }
W=$(mktemp -d) || exit 2
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
T0=$W/template; mkdir -p "$T0/raw" "$T0/hp/i1153" "$T0/hp/i1274"
cp "$WT/hp/i1153/resample_tilted.py" "$T0/hp/i1153/"; cp "$WT/hp/resample_check.py" "$WT/hp/raw_out.py" "$T0/hp/"

# the planted walk: three M 320 records with the real Delta strings, states of M 16 (two charts)
cat > "$W/plant_walk.py" <<'PYEOF'
import json, os, sys
import numpy as np
sys.path.insert(0, sys.argv[2])
import resample_tilted as rt
H = sys.argv[1]
REAL = {"W19": ("nh3103125h22w_D3.010312_M320", "2.0695591669015242400330578793706572014625499968584", 3.0103125),
        "W19_newchart": ("nh3103125h22w_D3.010312_M320", "2.0695591713740210514011875230281032309104344640568", 3.0103125),
        "W56": ("nh30915625h22w_D3.009156_M320", "2.0509607420347057975601610797382392635814362787138", 3.00915625)}
for k, (name, d, D) in REAL.items():
    zh, zl, m = rt.planted(16)
    m["D"] = D
    if k == "W19_newchart":
        m["h"] = [1.05 * v for v in m["h"]]
        m["hp"] = [1.05 * v for v in m["hp"]]
    os.makedirs(os.path.join(H, k), exist_ok=True)
    base = os.path.join(H, k, name)
    np.savez(base + ".npz", zh=zh, zl=zl, meta=json.dumps(m))
    json.dump(dict(converged=True, reason="tol", F=6e-28, M=320, D=D, Delta_str=d), open(base + ".json", "w"))
PYEOF

# the fake pilot.py: reads the start, writes the record, jsonl, log and state of a planted outcome (FAKE_SPEC, per tag). Modes:
# good (tol 3e-28, last step a Newton dDelta 1e-15), floor (floor_cut at 3e-11, dDelta 1e-12), chord (floor_cut at 3e-11, the last
# row a chord row whose max|dz| is the spec's dz), fail (it_max 1e-10), stall, sanity (floor_cut at 2e-10), bigdd (floor_cut, dDelta
# 6e-11), bigdd9 (dDelta 2e-9), ulp (h one ulp off), slow (60 s). --it_max 0 (the smoke call): the start's record; spec smoke=fail
# raises as a missing kernel function would.
cat > "$T0/hp/i1153/pilot.py" <<'PYEOF'
# fake pilot.py for m384_test.sh (it names --chord_from, as m384.sh's preflight greps)
import json, os, sys, time
import numpy as np
a = sys.argv[1:]
start, out, tag = a[0], a[1], a[a.index("--tag") + 1]
open(os.environ["PJO_LOG"], "a").write("pilot " + " ".join(a) + "\n")
if "--chord_from" in a and "--junk" in a:  # the real parser's refusal (pilot.py line 869)
    sys.exit("pilot.py: error: --chord_from is not for --junk or --damping nleq")
spec = json.load(open(os.environ["FAKE_SPEC"]))
its = [a[i + 1] for i, x in enumerate(a) if x == "--it_max"]
d = np.load(start)
zh, zl, meta = d["zh"], d["zl"], json.loads(str(d["meta"]))
D, M = float(meta["D"]), int(meta["M"])
dn = f"{D:.4f}" if abs(D * 1e4 - round(D * 1e4)) < 1e-6 else f"{D:.6f}"
os.makedirs(out, exist_ok=True)
base = os.path.join(out, f"{tag}_D{dn}_M{M}")
if its and its[-1] == "0":
    if spec.get("smoke", {}).get("mode") == "fail":
        raise AttributeError("'builtins.Solver' object has no attribute 'set_tilt' (planted)")
    json.dump(dict(converged=False, reason="it_max", F=2.9e-3, F_start=2.9e-3, M=M, D=D, Delta_str="0", wall_s=40.0), open(base + ".json", "w"))
    print("fake pilot smoke: it_max 0"); sys.exit(1)
base_tag = tag[:-1] if "--replan" in a else tag
s = dict(spec.get(base_tag, {}))
if "--replan" in a:
    s = dict(Delta=s["Delta"], mode=s.get("replan_mode", "good"))
mode = s.get("mode", "good")
if mode == "slow":
    time.sleep(60)
reason, F, dd, last = {"good": ("tol", 3e-28, 1e-15, "newton"), "floor": ("floor_cut", 3e-11, 1e-12, "newton"),
                       "chord": ("floor_cut", 3e-11, float(s.get("dz", 3e-11)), "chord"), "fail": ("it_max", 1e-10, 1e-8, "newton"),
                       "stall": ("stall", 3e-11, 1e-12, "newton"), "sanity": ("floor_cut", 2e-10, 1e-12, "newton"),
                       "stoplam": ("stop_lam", 3e-11, 1e-12, "newton"),
                       "bigdd": ("floor_cut", 3e-11, 6e-11, "newton"), "bigdd9": ("floor_cut", 3e-11, 2e-9, "newton"),
                       "ulp": ("tol", 3e-28, 1e-15, "newton")}[mode]
conv = reason in ("tol", "floor")
if mode == "ulp":
    meta["h"] = list(meta["h"]); meta["h"][0] = float(np.nextafter(meta["h"][0], np.inf))
if "--replan" in a:
    b = [list(map(float, meta["nodes"][i:i + 2])) for i in range(len(meta["nodes"]) - 1)].index([float(v) for v in meta["valley"]])
    g = meta["segs"][b]
    meta["segs"][b] = [float(x) for x in np.linspace(g[0], g[-1], 2 * len(g) - 1)]
rec = dict(converged=conv, reason=reason, F=F, M=M, D=D, Delta_str=s["Delta"], newton_calls=2, chord_rows=1, wall_s=1.0, F_start=2.9e-3)
json.dump(rec, open(base + ".json", "w"))
rows = [dict(it=0, F=2.9e-3, dDelta=None), dict(it=1, F=1e-6, dDelta=1e-6, dz=1e-2, lam=1.0)]
rows.append(dict(it=2, F=F, dDelta=dd, dz=dd * 10, lam=1.0) if last == "newton" else dict(it=2, F=F, chords=4, dz=dd, dDelta=None))
open(base + ".jsonl", "w").write("".join(json.dumps(r) + "\n" for r in rows))
open(base + ".log", "w").write(f"fake pilot {tag}: {reason}\n")
np.savez(base + (".npz" if reason in ("tol", "floor", "floor_cut", "stall", "it_max") else "_fail.npz"), zh=zh, zl=zl, meta=json.dumps(meta))
print(f"fake pilot {tag}: {reason}, converged {conv}")
sys.exit(0 if conv else 1)
PYEOF

# the fake rii.py --check_only: the record's |F| (x stored_x) on the stored plan; own_x x the record's |F| on its own plan
cat > "$T0/hp/i1274/rii.py" <<'PYEOF'
import json, os, sys
a = sys.argv[1:]
st, plan = a[1], a[a.index("--plan") + 1]
open(os.environ["PJO_LOG"], "a").write("rii " + " ".join(a) + "\n")
tag = os.path.basename(st).split("_D")[0]
rec = json.load(open(st[:-4] + ".json"))
spec = json.load(open(os.environ["FAKE_SPEC"])).get(tag, {})
F = rec["F"] * (spec.get("stored_x", 1.0) if plan == "stored" else spec.get("own_x", 1.0))
if spec.get("noline") == plan:
    print("rii: no |F| line"); sys.exit(0)
print(f"[     1 s] {os.path.basename(st)}: D {rec['D']} M {rec['M']} map None match None tilt True chart designed plan {plan}; |F| {F:.3e}")
PYEOF

# the fake spectrum reader (lowD_spectrum.py's arguments and jsonl fields): |F_1| 273.5653 and beta 0.0157048 at M 320 (the name's
# M, as the planted states are M 16), +0.01 and -1e-5 at the case's M; spectrum mode=fail exits 1 as a broken reader would
cat > "$T0/fake_spec.py" <<'PYEOF'
import json, os, sys
import numpy as np
a = [x for x in sys.argv[1:] if not x.startswith("--")]
opt = dict(x[2:].split("=", 1) for x in sys.argv[1:] if x.startswith("--") and "=" in x)
if json.load(open(os.environ["FAKE_SPEC"])).get("spectrum", {}).get("mode") == "fail":
    print("Traceback (planted): the reader failed"); sys.exit(1)
with open(opt["json"], "a") as f:
    for p in a:
        d = np.load(p); m = json.loads(str(d["meta"]))
        M = 320 if "_M320" in os.path.basename(p) else int(m["M"])
        f.write(json.dumps(dict(file=os.path.basename(p), D=float(m["D"]), res=M, F1=273.5653 + (M != 320) * 0.01,
                                beta=0.0157048 - (M != 320) * 1e-5, fit=[21, 63])) + "\n")
        print(f"{os.path.basename(p)} res {M}")
PYEOF

# the template raw clone
H0=$T0/raw/I1153-mm5/frontier/h22; mkdir -p "$H0/planchk"
cp "$REAL/planchk/check_stored.py" "$REAL/planchk/own_gate.py" "$H0/planchk/"
"$PYN" -I "$W/plant_walk.py" "$H0" "$T0/hp/i1153" || { echo "planting failed"; exit 2; }
touch "$T0/raw/RAW_DATA_REPO"; git -C "$T0/raw" init -q -b main && git -C "$T0/raw" add -A && git -C "$T0/raw" commit -qm planted || exit 2

# the planted outcomes, Decimal arithmetic on the real Delta strings
cat > "$W/spec.py" <<'PYEOF'
import json, sys
from decimal import Decimal as X, getcontext
getcontext().prec = 60
k320 = X("2.0695591669015242400330578793706572014625499968584"); n320 = X("2.0695591713740210514011875230281032309104344640568")
b320 = X("2.0509607420347057975601610797382392635814362787138"); d320 = n320 - k320; dm = X("-1.3e-6")
name, out = sys.argv[1], sys.argv[2]
K = k320 + dm
s = dict(k384w19=dict(Delta=K), n384w19=dict(Delta=n320 + dm - X("0.9") * d320), z384w19=dict(Delta=K + X("4e-21")),
         k256w19=dict(Delta=k320 + X("5e-7")), n256w19=dict(Delta=k320 + X("5e-7") + X("1.6") * d320), k384bw56=dict(Delta=b320 + X("-1.9e-6")))
if name == "chart":
    s["n384w19"]["Delta"] = K + X("1.02") * d320
if name == "between":
    s["n384w19"]["Delta"] = K + X("0.7") * d320
if name == "null_fail":
    s["z384w19"]["Delta"] = K + X("3e-10")
for kv in sys.argv[3:]:  # tag:key=value
    t, rest = kv.split(":", 1); k, v = rest.split("=", 1)
    s.setdefault(t, {})[k] = float(v) if k in ("own_x", "stored_x") else v
json.dump({t: {k: (str(v) if isinstance(v, X) else v) for k, v in d.items()} for t, d in s.items()}, open(out, "w"), indent=1)
PYEOF

bad=0; i=0
fresh() { i=$((i+1)); C=$W/case$i; mkdir -p "$C"; cp -R "$T0/raw" "$T0/hp" "$T0/fake_spec.py" "$C/"; : > "$C/pjo.log"; }
spec_args() { local n=$1; shift; "$PYN" -I "$W/spec.py" "$n" "$C/spec.json" "$@"; }
drive() {  # extra env as VAR=value words: drive [ENV...]
  env PJO_LOG="$C/pjo.log" FAKE_SPEC="$C/spec.json" RAW="$C/raw" H="$C/raw/I1153-mm5/frontier/h22" OUT="$C/raw/I1153-dh610/m384" \
    HPW="$C/hp" PY="$PYN" KIT="$KIT" THR=2 M384_MHI=24 M384_MLO=12 M384_PIN=0 MEM_MIN_GB=0 API=0 SPEC="$C/fake_spec.py" "$@" \
    bash "$KIT/m384.sh" 2>&1 | tail -n 1
}
judge() {  # NAME EXPECT_PREFIX OUT [EXTRA_BAD]
  case "$3" in "$2"*) if [ "${4:-0}" -eq 0 ]; then echo "ok        $1: $(echo "$3" | cut -c1-170)"; return; fi ;; esac
  echo "MISJUDGED $1 (expected '$2'${4:+, extra check $4}): $(echo "$3" | cut -c1-300)"; bad=1
}
n_pilot() { grep -c '^pilot ' "$C/pjo.log"; }
tags() { grep '^pilot ' "$C/pjo.log" | sed 's/.*--tag \([^ ]*\).*/\1/' | tr '\n' ' '; }
O() { echo "$C/raw/I1153-dh610/m384"; }
JUNK="--junk 24 --junk_edge 8 --junk_sigma_floor 1e-12"

# 1. truncation: the order smoke, B384, K384, N384, Z384; EXTRA on every solve; every control fires; no M 256
fresh; spec_args truncation; out=$(drive)
x=0; [ "$(tags)" = "smoke k384bw56 k384w19 n384w19 z384w19 " ] || x=1
[ "$(grep '^pilot ' "$C/pjo.log" | grep -c -- "$JUNK")" -eq 5 ] && [ ! -d "$(O)/K256" ] || x=2
[ "$(grep -c ' CASE .* pass ' "$(O)/summary.txt")" -eq 4 ] && grep -q '^NULL pass' "$(O)/verdict.txt" || x=3
[ "$(grep -c '^CONTROLS yes' "$(O)/verdict.txt")" -eq 3 ] && ! grep -q 'DID NOT FIRE' "$(O)/verdict.txt" || x=4
grep -q 'control null 3e-10: fired' "$(O)/verdict.txt" && grep -q 'x100 cannot fail' "$(O)/verdict.txt" || x=5
[ "$(grep -c 'spectrum k 21-63: |F1| 273.565300 -> 273.575300 (+1.000e-02), beta/sqrt(D-3) ' "$(O)/summary.txt")" -eq 4 ] || x=7
[ "$(grep -c '^R3: FAIL' "$(O)"/B384/start/ctl_*.out | awk -F: '{s+=$2} END {print s}')" -eq 2 ] || x=6
judge "truncation: order smoke B384 K384 N384 Z384, EXTRA on all 5, CONTROLS yes x3, NULL pass, no M 256" "M384 yes VERDICT TRUNCATION" "$out" $x
GOOD=$C
# 2. chart
fresh; spec_args chart; out=$(drive); judge "chart dependence that M does not remove" "M384 yes VERDICT CHART" "$out"
# 3. between: M 256 on both charts
fresh; spec_args between; out=$(drive)
x=0; [ -d "$(O)/K256" ] && [ -d "$(O)/N256" ] && [ "$(n_pilot)" -eq 7 ] || x=1
judge "between: M 256 runs on both charts" "M384 yes VERDICT BETWEEN, M256 TRUNCATION" "$out" $x
# 4. DRY: nothing runs
fresh; spec_args truncation; out=$(drive DRY=1)
x=0; [ "$(n_pilot)" -eq 0 ] && [ -z "$(ls "$(O)"/*/start/*.npz 2> /dev/null)" ] && grep -q 'DRY: .*pilot.py' "$(O)/m384.log" || x=1
judge "DRY=1 prints every step, runs nothing" "M384 dry" "$out" $x
# 5. rerun of case 1: everything skipped
C=$GOOD; : > "$C/pjo.log"; out=$(drive)
x=0; [ "$(n_pilot)" -eq 0 ] && [ "$(grep -c 'rii ' "$C/pjo.log")" -eq 0 ] && [ "$(grep -c 'already passed' "$(O)/m384.log")" -ge 12 ] || x=1
judge "a rerun skips every start, smoke, solve and check that passed" "M384 yes VERDICT TRUNCATION" "$out" $x
# 6. every case at the floor rule, |F| 3e-11, last |dDelta| 1e-12
fresh; spec_args truncation k384bw56:mode=floor k384w19:mode=floor n384w19:mode=floor z384w19:mode=floor; out=$(drive)
judge "floor rule at 3e-11 on every case" "M384 yes VERDICT TRUNCATION" "$out"
# 7. K384's last row a chord row, max|dz| 3e-11 (bound of |dDelta|, bar 5e-11)
fresh; spec_args truncation k384w19:mode=chord k384w19:dz=3e-11; out=$(drive); judge "K384 chord row, max|dz| 3e-11" "M384 yes VERDICT TRUNCATION" "$out"
# 8. the same at 8e-11
fresh; spec_args truncation k384w19:mode=chord k384w19:dz=8e-11; out=$(drive); judge "K384 chord row, max|dz| 8e-11" "M384 no solve k384w19: B1 FAIL" "$out"
# 9. N384 stops at it_max
fresh; spec_args truncation n384w19:mode=fail; out=$(drive); judge "N384 at it_max" "M384 no solve n384w19: B1 FAIL reason it_max" "$out"
STOPPED=$C
# 10. K384 stalls at 3e-11 with |dDelta| 1e-12: a lawful end inside the bars; the same with M384_B1_STRICT=1 fails; stop_lam fails
fresh; spec_args truncation k384w19:mode=stall; out=$(drive); judge "K384 stall at 3e-11, inside the bars" "M384 yes VERDICT TRUNCATION" "$out"
fresh; spec_args truncation k384w19:mode=stall; out=$(drive M384_B1_STRICT=1); judge "the same, M384_B1_STRICT=1" "M384 no solve k384w19: B1 FAIL reason stall" "$out"
fresh; spec_args truncation k384w19:mode=stoplam; out=$(drive); judge "K384 stop_lam at 3e-11" "M384 no solve k384w19: B1 FAIL reason stop_lam" "$out"
# 10b. the spectrum reader fails: the run goes on, the summary lines say so
fresh; spec_args truncation spectrum:mode=fail; out=$(drive)
x=0; [ "$(grep -c 'spectrum not read' "$(O)/summary.txt")" -eq 4 ] || x=1
judge "spectrum reader fails, report only" "M384 yes VERDICT TRUNCATION" "$out" $x
# 11. K384 at the floor rule at 2e-10 (sanity bar 1e-10)
fresh; spec_args truncation k384w19:mode=sanity; out=$(drive); judge "K384 floor at 2e-10" "M384 no solve k384w19: B1 FAIL reason floor_cut, |F| 2.000e-10" "$out"
# 12. |dDelta| 6e-11: B384 passes (bar 1e-9), K384 fails (bar 5e-11)
fresh; spec_args truncation k384bw56:mode=bigdd k384w19:mode=bigdd; out=$(drive)
x=0; grep -q 'CASE B384 pass' "$(O)/summary.txt" || x=1
judge "|dDelta| 6e-11: B384 passes, K384 fails" "M384 no solve k384w19: B1 FAIL" "$out" $x
# 13. B384 |dDelta| 2e-9: the run stops at B384, nothing of W19 runs
fresh; spec_args truncation k384bw56:mode=bigdd9; out=$(drive)
x=0; [ "$(tags)" = "smoke k384bw56 " ] || x=1
judge "B384 |dDelta| 2e-9, first in line" "M384 no solve k384bw56: B1 FAIL" "$out" $x
# 14. own plan 20x the final |F| on K384, the replan fixes it
fresh; spec_args truncation k384w19:own_x=20; out=$(drive)
x=0; [ -d "$(O)/K384/replan" ] && grep -q 'CASE K384 pass .* replanned' "$(O)/summary.txt" && grep -q 'pilot .*--replan' "$C/pjo.log" || x=1
judge "own-plan 20x, one --replan solve, then pass" "M384 yes VERDICT TRUNCATION" "$out" $x
# 15. own plan 20x on K384 and on its replan
fresh; spec_args truncation k384w19:own_x=20 k384w19r:own_x=20; out=$(drive); judge "own-plan 20x after the replan too" "M384 no K384: point check rc 3" "$out"
# 16. own plan 5x passes
fresh; spec_args truncation k384w19:mode=floor k384w19:own_x=5; out=$(drive)
x=0; [ ! -d "$(O)/K384/replan" ] || x=1; judge "own-plan 5x passes, no replan" "M384 yes VERDICT TRUNCATION" "$out" $x
# 17. stored-plan |F| 100x the record's; the own-plan log without an |F| line
fresh; spec_args truncation n384w19:stored_x=100; out=$(drive); judge "stored-plan |F| 100x the record" "M384 no N384: point check rc 1" "$out"
fresh; spec_args truncation k384w19:noline=own; out=$(drive); judge "own-plan log without an |F| line" "M384 no K384: point check rc 2" "$out"
# 18. the null: Z384 3e-10 off K384 (bar 2e-10)
fresh; spec_args null_fail; out=$(drive); judge "Z384 3e-10 off K384" "M384 no verdict: rc 1: NULL FAIL" "$out"
# 19. the solved state's chart one ulp off the start's
fresh; spec_args truncation n384w19:mode=ulp; out=$(drive); judge "N384's h one ulp off the start's" "M384 no N384: a bar failed" "$out"
# 20. a resample control that does not fire (the numpy method ignored)
fresh; spec_args truncation
perl -0pi -e 's/\n    if a.mutate == "numpy":\n/\n    a.method = "exact"\n    if a.mutate == "numpy":\n/' "$C/hp/i1153/resample_tilted.py"
grep -q '^    a.method = "exact"$' "$C/hp/i1153/resample_tilted.py" || { echo "case 20: perl did not apply"; bad=1; }
out=$(drive); judge "the numpy control does not fail" "M384 no B384 start: control numpy did not fail at R3" "$out"
# 21. the time cap on the first solve
fresh; spec_args truncation k384bw56:mode=slow; out=$(drive CAP_H=0.001); judge "B384 hits the cap" "M384 no solve k384bw56: the cap" "$out"
# 22. pinned inputs: the planted states are not the pinned ones
fresh; spec_args truncation; out=$(drive M384_PIN=1)
x=0; [ "$(n_pilot)" -eq 0 ] || x=1; judge "inputs not the pinned states, nothing ran" "M384 no inputs:" "$out" $x
# 23. a stop file from an earlier run
C=$STOPPED; : > "$C/pjo.log"; out=$(drive); judge "a rerun after a stop refuses" "M384 no a previous run stopped" "$out"
# 24. not a raw task folder
fresh; spec_args truncation; out=$(drive OUT="$C/hp/out"); judge "OUT outside a raw clone" "M384 no $C/hp/out is not a task folder" "$out"
# 25. the API check: the worktree's own commit passes; venv-1153's build (448c64b8) lacks junk_subspace(sigma_floor=)
fresh; spec_args truncation; out=$(drive API=1 API_HP="$WT/hp" API_ARGS=--rev=HEAD)
x=0; grep -q 'api_check: .*API yes' "$(O)/m384.log" || x=1; judge "API check on HEAD passes" "M384 yes VERDICT TRUNCATION" "$out" $x
fresh; spec_args truncation; out=$(drive API=1 API_HP="$WT/hp" API_ARGS=--rev=448c64b8)
x=0; [ "$(n_pilot)" -eq 0 ] || x=1; judge "API check on 448c64b8 stops before any call" "M384 no api: API no: 1 missing (driver.junk_subspace(sigma_floor=))" "$out" $x
fresh; spec_args truncation; out=$(drive API=1 API_HP="$WT/hp" API_ARGS="--rev=448c64b8 --driver_rev=2c5abb04f")
judge "API check on 448c64b8 with the overlay's driver 2c5abb04f passes" "M384 yes VERDICT TRUNCATION" "$out"
# 26. the smoke call fails: only the smoke ran
fresh; spec_args truncation smoke:mode=fail; out=$(drive)
x=0; [ "$(tags)" = "smoke " ] || x=1; judge "smoke call raises, no solve" "M384 no smoke: pilot.py --it_max 0" "$out" $x
# 27. real inputs: the pinned M 320 states, the real resample to 384 and 256, the fake kernel
if [ -z "$SKIP_REAL" ]; then
  fresh; spec_args between
  HR=$C/raw/I1153-mm5/frontier/h22
  for f in W19/nh3103125h22w_D3.010312_M320 W19_newchart/nh3103125h22w_D3.010312_M320 W56/nh30915625h22w_D3.009156_M320; do
    cp "$REAL/$f.npz" "$HR/$f.npz"; cp "$REAL/$f.json" "$HR/$f.json"
  done
  t0=$(date +%s)
  out=$(env PJO_LOG="$C/pjo.log" FAKE_SPEC="$C/spec.json" RAW="$C/raw" H="$HR" OUT="$C/raw/I1153-dh610/m384" HPW="$C/hp" PY="$PYN" \
        KIT="$KIT" THR=2 MEM_MIN_GB=0 API=0 SPEC="$WT/solver/lowD_spectrum.py" bash "$KIT/m384.sh" 2>&1 | tail -n 1)
  x=0; [ -f "$(O)/B384/start/k384bw56s_M384.npz" ] && [ -f "$(O)/K256/start/k256w19s_M256.npz" ] && \
    grep -q 'R3: pass' "$(O)/K384/start/start.out" && grep -q 'pinned' "$(O)/m384.log" || x=1
  # the resample's own change is rounding: at most 6e-14 in |F1| and 1e-15 in beta (it differs by platform)
  python3 - "$(O)/summary.txt" <<'PYEOF' || x=2
import re, sys
t = open(sys.argv[1]).read()
m = re.search(r'CASE B384 .*\|F1\| 273\.565298 -> 273\.565298 \(([-+0-9.e]+)\), beta/sqrt\(D-3\) 0\.164124 -> 0\.164124 \(([-+0-9.e]+)\)', t)
sys.exit(0 if m and abs(float(m[1])) <= 6e-14 and abs(float(m[2])) <= 1e-15 else 1)
PYEOF
  judge "real inputs (pinned), real resample to 384 and 256, $(( $(date +%s) - t0 )) s" "M384 yes VERDICT BETWEEN, M256 TRUNCATION" "$out" $x
fi
echo "temp folder: $W"
[ $bad -eq 0 ] && echo "m384_test: every case judged as expected" || echo "m384_test: MISJUDGED cases"
exit $bad
