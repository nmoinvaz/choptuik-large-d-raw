#!/bin/bash
# renew_test.sh : renew.sh, lane_b6.sh and lane_a6.sh against stub interpreters in fresh temp directories (as build_gate_test.sh
# does). A planted walk of 60 points (M 8, Delta a quadratic in the point, so its 5th and 6th differences are 0 exactly) on an
# old chart, a fake march_rn.py (controls, builds, the --at_z1 and --chart_from modes), a fake pilot launcher (it copies the
# start's chart into its state, as pilot.py does, and writes Delta_new = Delta_old + 4.5e-9 + 1e-12 K) and a fake
# point_check.sh. The checks of the renewal run for real: build_gate.py, chk_rp_b.py, lane_tools.py and h22_tools.py of the
# walk, chart_same.py, offsets.py, lt_equiv.py and lane_tools.py of this folder. Every case that must end "RENEW no" is a way
# the real renewal could go wrong; the "RENEW yes" cases show it can pass, and the lane cases run one point past the renewal.
# Nothing outside the temp directories is written; nothing is removed. Exit 1 if any case is misjudged.
# Usage: bash renew_test.sh [PY] (PY: a python with numpy; default venv-1274's). REAL: the folder of the walk's own tools.
TOOLS=$(cd "$(dirname "$0")" && pwd)
PYN=${1:-${PY:-$HOME/Source/venv-1274/bin/python}}
REAL=${REAL:-$HOME/Source/raw-1274/I1153-mm5/frontier/h22}
for f in lane_tools.py h22_tools.py build_gate.py chk_rp_b.py build_start.sh; do
  [ -f "$REAL/$f" ] || { echo "REAL=$REAL has no $f"; exit 2; }
done
"$PYN" -c "import numpy" 2> /dev/null || { echo "$PYN has no numpy"; exit 2; }
W=$(mktemp -d) || exit 2
mkdir -p "$W/refs/I1067-dh610" "$W/refs/I1153-mac/p3" "$W/hp/i1153" "$W/hp_old/i1153"
touch "$W/refs/I1067-dh610/series_D3.0475_M512_N12.npz" "$W/refs/I1153-mac/p3/pilot_predictions.csv"
echo "# a march_rn.py without the renewal's flags" > "$W/hp_old/i1153/march_rn.py"

cat > "$W/fake_walk.py" <<'PYEOF'
# the planted walk: Delta_old(K) a quadratic, the new chart's offset 4.5e-9 + 1e-12 K, the charts' h and h'
from decimal import Decimal, getcontext
import numpy as np
getcontext().prec = 60
M, NODES, VALLEY = 8, [0.0025, 0.005, 0.02, 0.5], [0.005, 0.02]
TH = np.pi * np.arange(M) / M
H_OLD, HP_OLD = 1e-3 * np.cos(2 * TH), -2e-3 * np.sin(2 * TH)
H_NEW, HP_NEW = 1.2e-3 * np.cos(2 * TH) + 1e-4 * np.cos(4 * TH), -2.4e-3 * np.sin(2 * TH) - 4e-4 * np.sin(4 * TH)
def old(k):
    return Decimal("2.0729") - Decimal("0.0004987") * k - Decimal("1.3e-7") * k * k
def delta(k):
    return Decimal("4.5e-9") + Decimal("1e-12") * k
def segs(valley_steps):
    return [[float(x) for x in np.linspace(NODES[i], NODES[i + 1], 3 if [NODES[i], NODES[i + 1]] != VALLEY else valley_steps + 1)]
            for i in range(len(NODES) - 1)]
def meta(D, h, hp, valley_steps):
    return dict(D=float(D), M=M, nodes=NODES, valley=VALLEY, segs=segs(valley_steps), h=[float(v) for v in h], hp=[float(v) for v in hp],
                kt=36, kc=60, ks=100, kfreeze=None, match_node=None)
def save(path, zh, zl, m):
    import json
    with open(path, "wb") as f:
        np.savez(f, zh=zh, zl=zl, meta=json.dumps(m))
def load(path):
    import json
    d = np.load(path)
    return d["zh"], d["zl"], json.loads(str(d["meta"]))
PYEOF

cat > "$W/make_walk.py" <<'PYEOF'
# make_walk.py H N : the planted walk's records of points 0 .. N-1 in H (the walk's tools must already be in H)
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fake_walk as fw
H, N = sys.argv[1], int(sys.argv[2])
sys.path.insert(0, H)
os.environ["LANE_MAP"] = os.path.join(H, "none.txt")
import lane_tools
fixed = {0: "R1fin/fin3109375h22_D3.010937_M320.json", 1: "F/nh31090625h22_D3.010906_M320.json",
         2: "W/nh3108750h22w_D3.010875_M320.json", 3: "W2/nh31084375h22w_D3.010844_M320.json"}
rng = np.random.default_rng(7)
for k in range(N):
    p = os.path.join(H, fixed[k]) if k in fixed else os.path.join(H, f"W{k - 1}", f"{lane_tools.tag(k)}_D{lane_tools.dstr(k)[:8]}_M320.json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(dict(converged=True, reason="tol", F=1e-27, Delta_str=str(fw.old(k))), open(p, "w"))
    n = 4 * (len(fw.NODES) + 1) * fw.M + 1
    fw.save(p[:-5] + ".npz", rng.standard_normal(n), np.zeros(n), fw.meta(lane_tools.dstr(k), fw.H_OLD, fw.HP_OLD, 9 + k % 2))
    if k >= 4:
        open(os.path.join(H, f"W{k - 1}", "check.txt"), "w").write("yes True tol F 1e-27 (planted)\n")
open(os.path.join(H, "probe_stop.txt"), "w").write("00:00:00 W2 walk check: yes (planted)\n")
open(os.path.join(H, "lane_stop.txt"), "w").write("planted: the lanes are stopped\n")
PYEOF

cat > "$W/hp/i1153/march_rn.py" <<'PYEOF'
# fake march_rn.py --build (it names --at_z1 and --chart_from, as the renewal's preflight greps): controls, builds, records
import json, os, sys
sys.path.insert(0, os.environ["FAKE_DIR"])
import numpy as np
import fake_walk as fw
a = sys.argv
out, z1, tag = a[2], a[3], a[a.index("--tag") + 1]
mu = a[a.index("--mutate") + 1] if "--mutate" in a else ""
keep, at = "--keep_chart" in a, "--at_z1" in a
cf = a[a.index("--chart_from") + 1] if "--chart_from" in a else None
D = a[6]
open(os.environ["ARGV_LOG"], "a").write(f"march cwd {os.getcwd()} tag {tag} mutate {mu or '-'} at_z1 {at} keep {keep} chart_from {cf}\n")
mode = os.environ.get("FAKE", "good") if os.environ.get("FAKE_AT", "") in tag else "good"
if mu in ("sign", "zero"):
    if mode == "ctl_pass":
        sys.exit(0)
    print("00:00:00 B1: FAIL: model margin -5.9e-04 (bar 4.0000e-04), min x_xi 0.7 (bar 0.2)"); sys.exit(1)
if mu == "keep":
    if mode == "keepctl_pass":
        sys.exit(0)
    print("00:00:00 B1: pass: model margin 5.9e-04 (bar 4.0000e-04), min x_xi 0.7 (bar 0.2)\n00:00:01 KEEP: FAIL: x"); sys.exit(1)
if mode == "build_fail":
    print("00:00:00 B2: FAIL: kernel margin 0"); sys.exit(1)
zh, zl, m = fw.load(z1)
if keep and cf:
    c = fw.load(cf)[2]
    m.update(h=c["h"], hp=c["hp"], segs=c["segs"])
elif not keep:
    m.update(h=[float(v) for v in fw.H_NEW], hp=[float(v) for v in fw.HP_NEW], segs=fw.segs(6))
if not at:
    m["D"] = float(D)
base = os.path.join(out, tag + f"s_D{float(D):.6f}_M320")
lines = ["00:00:00 B1: pass: model margin 5.9300e-04 (bar 4.0000e-04), min x_xi 0.697 (bar 0.2)",
         "00:00:01 B2: pass: kernel margin 5.9300e-04 (bar 3.5000e-04), model 5.9300e-04, difference 1e-10 (bar 5.0e-05)"]
if keep:
    lines.append("00:00:02 KEEP: pass: h, h' and the plan bit for bit the kept chart's stored ones")
open(base + ".log", "w").write("\n".join(lines) + "\n")
plan = "Z1" if mode == "fallback" else ("Z1 (kept)" if keep and not cf else ("C (kept)" if keep else "predicted state"))
print("\n".join(lines))
print(f"00:00:03 kernel on the new chart: 6 tilted steps (plan {plan}), |F| 3e-4, margin 5.93e-4")
F = float(os.environ.get("FAKE_F", "3e-4")) if mode == "bigF" else 3e-4
json.dump(dict(mutate="none", kernel=dict(F=F), Delta0="2.05", rev="fake", wall_s=1.0), open(base + ".json", "w"))
fw.save(base + ".npz", zh, zl, m)
PYEOF

cat > "$W/pjo_stub.sh" <<'EOF'
#!/bin/bash
# the lanes' pilot launcher, stubbed: LOG START OUTDIR --tag TAG ... ; writes OUTDIR/TAG_D..._M320.json and .npz
echo "pjo $*" >> "$PJO_LOG"
LOG=$1; shift
"$FAKE_PY" -I - "$@" <<'PYEOF'
import json, os, sys
sys.path.insert(0, os.environ["FAKE_DIR"])
import numpy as np
import fake_walk as fw
a = sys.argv[1:]
start, outdir, tag = a[0], a[1], a[a.index("--tag") + 1]
m = int(os.path.basename(outdir.rstrip("/"))[1:]); k = m + 1
at = os.environ.get("FAKE_PILOT_AT", "")
mode = os.environ.get("FAKE_PILOT", "good") if (not at or at == f"W{m}") else "good"
zh, zl, meta = fw.load(start)
if "--D" in a:
    meta["D"] = float(a[a.index("--D") + 1])
d = fw.old(k) + (0 if mode == "same" else fw.delta(k))
if mode == "jump":
    d += fw.Decimal("6e-11")
if mode == "big":
    d = fw.old(k) + fw.Decimal("1.2e-8")
conv, reason, F = (False, "it_max", 1e-10) if mode == "fail" else ((True, "floor", 2e-26) if mode == "F2e26" else (True, "tol", 3e-28))
if mode == "ulp":
    meta["h"][0] = float(np.nextafter(meta["h"][0], np.inf))
os.makedirs(outdir, exist_ok=True)
base = os.path.join(outdir, f"{tag}_D{meta['D']:.6f}_M320")
json.dump(dict(converged=conv, reason=reason, F=F, Delta_str=str(d), newton_calls=1, chord_rows=1, wall_s=1.0, own_plan_steps=6,
               steps_tilted=6), open(base + ".json", "w"))
if conv:
    fw.save(base + ".npz", zh, zl, meta)
PYEOF
[ -n "$STOP_AFTER" ] && touch "$STOP_AFTER"
exit 0
EOF

cat > "$W/pc_stub.sh" <<'EOF'
#!/bin/bash
echo "point_check $*" >> "$PJO_LOG"
for w in "$@"; do echo "${w}_pt_own own-plan |F| 3.000e-28 (limit 1e-20): ok"; done
exit ${FAKE_PC:-0}
EOF

# the template walk: the walk's own tools, then 60 points
T0=$W/template/h22; mkdir -p "$T0"
for f in lane_tools.py h22_tools.py build_gate.py chk_rp_b.py; do cp "$REAL/$f" "$T0/"; done
"$PYN" -I "$W/make_walk.py" "$T0" 60 || { echo "the template walk failed"; exit 2; }
sed "s|^H=\$HOME/Source/raw-1274/I1153-mm5/frontier/h22$|H=\${TEST_H}|" "$REAL/build_start.sh" > "$T0/build_start.sh"
grep -q '^H=${TEST_H}$' "$T0/build_start.sh" || { echo "build_start.sh's H line not found"; exit 2; }

bad=0; i=0
fresh() { i=$((i+1)); C=$W/case$i; mkdir -p "$C"; cp -R "$W/template/h22" "$C/h22"; TH=$C/h22; : > "$C/argv.log"; : > "$C/pjo.log"; }
renew() {  # extra env as VAR=value words before the call: renew [ENV...]
  env FAKE_DIR="$W" FAKE_PY="$PYN" ARGV_LOG="$C/argv.log" PJO_LOG="$C/pjo.log" R="$W" H="$TH" OUT="$TH/chart2" TOOLS="${TT:-$TOOLS}" PY="$PYN" BPY="$PYN" \
    HPR="${HPRX:-$W/hp}" MARCH=i1153/march_rn.py REFS="$W/refs" PJO="$W/pjo_stub.sh" PCHK="$W/pc_stub.sh" PROBE="$TH/probe_stop.txt" \
    LANE_PGREP='renew_test_lane_[0-9]+\.sh' "$@" bash "$TOOLS/renew.sh" 60 2>&1 | tail -n 1
}
judge() {  # NAME EXPECT_PREFIX OUT [EXTRA_OK]
  case "$3" in "$2"*) if [ "${4:-0}" -eq 0 ]; then echo "ok        $1: $(echo "$3" | cut -c1-150)"; return; fi ;; esac
  echo "MISJUDGED $1 (expected '$2'): $(echo "$3" | cut -c1-260)"; bad=1
}
calls() { grep -c "^$1" "$C/$2" 2> /dev/null; }

# 1. the renewal passes
fresh; out=$(renew)
x=0; [ "$(grep -c '^[0-9]' "$TH/chart_map.txt" 2> /dev/null)" -eq 6 ] || x=1
grep -q LANE_MAP "$TH/lane_tools.py" || x=1
[ "$(env -u LANE_MAP "$PYN" -I "$TH/lane_tools.py" json 59)" = "$(ls "$TH"/chart2/W58/*c2_D*_M320.json)" ] || x=1
[ "$(calls march argv.log)" -eq 23 ] && [ "$(calls pjo pjo.log)" -eq 6 ] && [ "$(calls point_check pjo.log)" -eq 1 ] || x=1
[ "$(grep -c 'chart_from .*W58/build/nh30909375h22wc2bs_D' "$C/argv.log")" -eq 20 ] || x=1
grep -q '^offsets yes' "$TH/chart2/offsets.txt" && [ "$(grep -c '^control .*offsets no' "$TH/chart2/offsets.txt")" -eq 3 ] || x=1
cmp -s "$TH/chart2/lane_tools_before.py" "$REAL/lane_tools.py" || x=1
judge "the renewal passes (map, lane_tools.py installed, 23 march calls, 6 solves, 20 from C, offsets and controls)" "RENEW yes" "$out" $x
GOOD=$C
# 2. DRY: nothing runs
fresh; out=$(renew DRY=1)
x=0; [ "$(calls march argv.log)" -eq 0 ] && [ "$(calls pjo pjo.log)" -eq 0 ] && [ ! -f "$TH/chart_map.txt" ] || x=1
grep -q 'DRY: cd .* --at_z1 --keep_chart --chart_from' "$TH/chart2/renew.log" || x=1
judge "DRY=1 prints every step, runs nothing" "RENEW dry" "$out" $x
DRYLOG=$TH/chart2/renew.log
# 3. a solve that does not converge, then the rerun skips what passed
fresh; out=$(renew FAKE_PILOT=fail FAKE_PILOT_AT=W55)
judge "a solve that stops at it_max" "RENEW no point 56: FAIL" "$out"
mv "$TH/chart2/renew_stop.txt" "$C/renew_stop_first.txt"; : > "$C/argv.log"; : > "$C/pjo.log"
out=$(renew); x=0; [ "$(calls march argv.log)" -eq 0 ] && [ "$(calls pjo pjo.log)" -eq 3 ] || x=1
judge "the rerun skips the six builds and the three solves that passed, runs W55, W54, W53" "RENEW yes" "$out" $x
# 4-19: each must stop
fresh; out=$(renew FAKE=ctl_pass FAKE_AT=nh30909375); judge "the design's sign control exits 0" "RENEW no point 59 design: control sign did not fail at B1:" "$out"
fresh; out=$(renew FAKE=fallback FAKE_AT=nh30909375); judge "the design fell back to Z1's plan" "RENEW no point 59 design: the plan is not a fresh one" "$out"
fresh; out=$(renew FAKE=keepctl_pass FAKE_AT=nh309125h); judge "a re-chart's keep control exits 0" "RENEW no point 58 rechart: control keep did not fail at KEEP:" "$out"
fresh; out=$(renew FAKE=build_fail FAKE_AT=nh30915625); judge "a re-chart build exits 1" "RENEW no point 57 rechart: the build exited 1" "$out"
fresh; out=$(renew FAKE=bigF FAKE_F=2e-3 FAKE_AT=nh30915625); judge "a re-chart's state 0 |F| 2e-3" "RENEW no point 57 rechart: build gate: state 0 max|F|" "$out"
fresh; out=$(renew FAKE_PILOT=F2e26 FAKE_PILOT_AT=W55); judge "a solve at the floor with |F| 2e-26" "RENEW no point 56: FAIL" "$out"
fresh; out=$(renew FAKE_PC=3); judge "point_check.sh: an own-plan |F| above 1e-20" "RENEW no point_check.sh rc 3" "$out"
fresh; out=$(renew FAKE_PILOT=ulp FAKE_PILOT_AT=W54); judge "a solved state one ulp off the chart" "RENEW no the renewed states are not on one chart" "$out"
fresh; out=$(renew FAKE_PILOT=jump FAKE_PILOT_AT=W58); judge "an anchor's Delta 6e-11 off the smooth offset" "RENEW no offsets:" "$out" "$(echo "$out" | grep -q 'O1 FAIL'; echo $?)"
fresh; out=$(renew FAKE_PILOT=big); judge "offsets of 1.2e-8 at every anchor" "RENEW no offsets:" "$out" "$(echo "$out" | grep -q 'O2 FAIL'; echo $?)"
fresh; mv "$TH/lane_stop.txt" "$C/"; out=$(renew); judge "lane_stop.txt absent" "RENEW no lane_stop.txt is absent" "$out"
fresh; printf '#!/bin/bash\nsleep 20\n' > "$C/renew_test_lane_1.sh"; bash "$C/renew_test_lane_1.sh" & lp=$!; sleep 1
out=$(renew); kill $lp 2> /dev/null; wait $lp 2> /dev/null; judge "a lane script still running" "RENEW no a lane, walk check or walk pilot is running" "$out"
fresh; echo "x" > "$TH/chart_map.txt"; out=$(renew); judge "a chart map already installed" "RENEW no chart_map.txt already in" "$out"
fresh; mkdir -p "$TH/W59"; echo "{}" > "$TH/W59/nh3090625h22w_D3.009062_M320.json"; out=$(renew); judge "point N already has a record" "RENEW no point 60 (W59) already has a record" "$out"
fresh; "$PYN" -I - "$W" "$TH" <<'PYEOF'
import glob, sys
sys.path.insert(0, sys.argv[1]); import fake_walk as fw
p = glob.glob(sys.argv[2] + "/W55/nh*_M320.npz")[0]; zh, zl, m = fw.load(p); m["h"][3] += 1e-9; fw.save(p, zh, zl, m)
PYEOF
out=$(renew); judge "the old anchors on two charts" "RENEW no the anchors are not on one chart before the renewal" "$out"
fresh; out=$(HPRX="$W/hp_old" renew); judge "march_rn.py without --at_z1 and --chart_from" "RENEW no $W/hp_old/i1153/march_rn.py has no --at_z1" "$out"
fresh; mkdir -p "$C/tools"; cp "$TOOLS"/*.py "$TOOLS"/*.sh "$C/tools/"; sed -i.orig 's/^STEP = Decimal("0.00003125")/STEP = Decimal("0.00003126")/' "$C/tools/lane_tools.py"
out=$(TT="$C/tools" renew); judge "a lane_tools.py that answers differently with no map" "RENEW no lane_tools.py of $C/tools differs" "$out"
x=0; [ -f "$TH/chart_map.txt" ] && x=1; grep -q LANE_MAP "$TH/lane_tools.py" && x=1
judge "  and nothing was installed" "RENEW no" "$out" $x

# lanes: one point past a renewal (fresh copies of case 1's folder)
lane() {  # SCRIPT NAME N [ENV...]: runs the lane until the stub pilot writes its stop file
  local s=$1 nm=$2 n=$3; shift 3
  env FAKE_DIR="$W" FAKE_PY="$PYN" ARGV_LOG="$C/argv.log" PJO_LOG="$C/pjo.log" TEST_H="$TH" LANE_H="$TH" LANE_PY="$PYN" LANE_S="$C" \
    LANE_PROBE="$TH/probe_stop.txt" PJO="$W/pjo_stub.sh" HPQ="$W/hp" MARCH=i1153/march_rn.py BPY="$PYN" REFS="$W/refs" BNICE=19 \
    STOP_AFTER="$TH/lane_stop_$nm.txt" CS="$TOOLS/chart_same.py" FIRST_CTL=1 "$@" bash "$TOOLS/$s" "$nm" 1 "$n" > "$C/lane.out" 2>&1
}
lfresh() { i=$((i+1)); C=$W/case$i; mkdir -p "$C"; cp -R "$GOOD/h22" "$C/h22"; TH=$C/h22; : > "$C/argv.log"; : > "$C/pjo.log"; mv "$TH/lane_stop.txt" "$C/"; }
# L1. lane B at W59 (point 60): built start from the renewed 58..55, walk check yes against the renewed anchors, both controls no
lfresh; lane lane_b6.sh B 60
x=0; grep -q 'lane B: W59 build states on one chart: same' "$TH/probe_stop.txt" || x=1
grep -q 'lane B: W59 build passed' "$TH/probe_stop.txt" || x=1
grep -q "^pjo .*W59/build/nh3090625h22wbs_D.*npz $TH/W59 --tag" "$C/pjo.log" || x=1
grep -q '^yes' "$TH/W59/check.txt" || x=1
[ "$(grep -c ': no ' "$TH/W59/check_controls.txt")" -eq 2 ] || x=1
grep -q 'lane B: STOP file present, W61 not started' "$TH/probe_stop.txt" || x=1
[ "$(grep -c 'mutate keep at_z1 False keep True chart_from None' "$C/argv.log")" -eq 1 ] || x=1
judge "lane_b6.sh: W59 built on the new chart, walk check yes, both controls no" "yes" "$(cat "$TH/W59/check.txt")" $x
# L2. lane A at W60 (point 61), the other lane's first point
lfresh; mkdir -p "$TH/W59"; cp "$GOOD/h22/chart2/W58/"*c2_D*_M320.json "$TH/W59/nh3090625h22w_D3.009062_M320.json"
"$PYN" -I - "$W" "$TH" <<'PYEOF'
import json, sys
sys.path.insert(0, sys.argv[1]); import fake_walk as fw
p = sys.argv[2] + "/W59/nh3090625h22w_D3.009062_M320.json"; j = json.load(open(p)); j["Delta_str"] = str(fw.old(60) + fw.delta(60)); json.dump(j, open(p, "w"))
open(sys.argv[2] + "/W59/check.txt", "w").write("yes (planted)\n")
PYEOF
lane lane_a6.sh A 61
x=0; grep -q '^yes' "$TH/W60/check.txt" || x=1; [ "$(grep -c ': no ' "$TH/W60/check_controls.txt")" -eq 2 ] || x=1
grep -q "^pjo .*W60/build/nh30903125h22wbs_D.*npz $TH/W60 --tag" "$C/pjo.log" || x=1
judge "lane_a6.sh: W60 built on the new chart, walk check yes, both controls no" "yes" "$(cat "$TH/W60/check.txt")" $x
# L3. a map that points 56 back at the old chart: the build's four states differ, the lane stops before any march
lfresh; sed -i.orig "s|^56 .*|56 W55/$(basename "$(ls "$TH"/W55/nh*_M320.json)")|" "$TH/chart_map.txt"; lane lane_b6.sh B 60
x=0; [ "$(calls march argv.log)" -eq 0 ] && [ "$(calls pjo pjo.log)" -eq 0 ] && [ -f "$TH/lane_stop_B.txt" ] || x=1
judge "lane_b6.sh: Z1..Z4 on two charts stop the lane" "STOP, the four build states of W59 are not on one chart" "$(grep -o 'STOP, the four build states of W59 are not on one chart.*' "$TH/probe_stop.txt")" $x
# L4. control of the old-chart control: a map that lists the old records, a new point with no offset; that control must fire
lfresh; for k in 54 55 56 57 58 59; do echo "$k W$((k-1))/$(basename "$(ls "$TH"/W$((k-1))/nh*_M320.json)")"; done > "$TH/chart_map.txt"
lane lane_b6.sh B 60 FAKE_PILOT=same
x=0; grep -q '^yes' "$TH/W59/check.txt" || x=1
judge "lane_b6.sh: a walk check that cannot see the old chart stops the lane" "STOP, W59's walk check passed with point 54 from the old chart" "$(grep -o 'STOP, W59.s walk check passed with point 54 from the old chart' "$TH/probe_stop.txt")" $x
echo "temp dir $W (not removed); the DRY run's log: $DRYLOG"
[ $bad -eq 0 ] && echo "all cases judged as expected" || echo "SOME CASE MISJUDGED"
exit $bad
