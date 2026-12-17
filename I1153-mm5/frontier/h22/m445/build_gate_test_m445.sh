#!/bin/bash
# build_gate_test.sh : mutation controls for build_start_m445.sh and build_gate_m445.py (a fake march_rn.py in a fresh temp directory). Every case that must
# say "BUILD no" is a way the real step could go wrong; the "BUILD yes" cases show the checks can pass. Exits 1 if any case is misjudged.
# The "keep:" cases run build_start_m445.sh with KEEP=1 (the --keep_chart build: a third control --mutate keep must exit 1 with a KEEP: FAIL line).
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
W=$(mktemp -d) || exit 2
mkdir -p $W/refs/I1067-dh610 $W/refs/I1153-mac/p3 $W/st
touch $W/refs/I1067-dh610/series_D3.0475_M512_N12.npz $W/refs/I1153-mac/p3/pilot_predictions.csv
for i in 1 2 3 4; do touch $W/st/z$i.npz; done
cat > $W/fake_march.py <<'PYEOF'
import json, os, sys
a = sys.argv
out, tag = a[2], a[a.index("--tag") + 1]
mu = a[a.index("--mutate") + 1] if "--mutate" in a else ""
mode = os.environ.get("FAKE", "good")
F = float(os.environ.get("FAKE_F", "4e-4"))
keepmode = "--keep_chart" in a
if mu == "keep" and keepmode:
    if mode == "keepctl_pass":
        sys.exit(0)
    print("00:00:00 B1: FAIL: x" if mode == "keepctl_b1" else "00:00:00 KEEP: FAIL: h, h' and the plan"); sys.exit(1)
if mu:
    if mode == "ctl_pass" or (mode == "ctl_pass_zero" and mu == "zero"):
        sys.exit(0)
    if mode == "ctl_nofail_line":
        print("series_at control failed"); sys.exit(1)
    print("00:00:00 B1: FAIL: model margin 0"); sys.exit(1)
if mode == "build_fail":
    print("00:00:00 B2: FAIL: kernel margin 0"); sys.exit(1)
base = os.path.join(out, tag + "s_D3.010500_M320")
log = open(base + ".log", "w")
if mode != "no_b1_report":
    log.write("00:00:00 B1 (reported, not gated): below its bar: model margin 1.2148e-04 (bar 4.0000e-04), min x_xi 0.699 (bar 0.2)\n")
if mode != "no_b2_margin_report":
    log.write("00:00:00 B2 margin clause (reported, not gated): below its bar: kernel margin 1.2148e-04 (bar 3.5000e-04)\n")
if mode != "no_b2":
    log.write("00:00:01 B2: pass: kernel margin 1.2148e-04 (consistency clause only), model 1.2148e-04, difference 0.00e+00 (bar 5.0e-05)\n")
if mode == "fail_line":
    log.write("00:00:02 HOLD: FAIL: x\n")
if keepmode and mode != "no_keep_line":
    log.write("00:00:02 KEEP: pass: h, h' and the plan bit for bit Z1's stored ones\n")
if keepmode and mode == "keep_fail_line":
    log.write("00:00:03 KEEP: FAIL: h, h' and the plan bit for bit Z1's stored ones\n")
if keepmode and mode == "keep_two_lines":
    log.write("00:00:03 KEEP: pass: again\n")
log.close()
json.dump(dict(mutate="sign" if mode == "rec_mutated" else "none", kernel=dict(F=F if mode != "nan" else float("nan")), Delta0="2.07",
               rev="fake", wall_s=1.0), open(base + ".json", "w"))
if mode != "no_npz":
    open(base + ".npz", "w").write("x")
sys.exit(0)
PYEOF
bad=0
run() {  # NAME EXPECT(yes|no) FAKE [FAKE_F] [MISSING_REF]
  d=$(mktemp -d)
  out=$(KEEP=${KEEP:-} FAKE=$3 FAKE_F=${4:-4e-4} MARCH=$W/fake_march.py BPY=/usr/bin/python3 REFS=$W/refs BNICE=19 \
    bash $H/build_start_m445.sh $d nhT 3.0105 $W/st/z1.npz $W/st/z2.npz $W/st/z3.npz $W/st/z4.npz 1 2>&1 | tail -n 1)
  case "$out" in "BUILD $2"*) echo "ok        $1: $out" | cut -c1-175 ;; *) echo "MISJUDGED $1 (expected BUILD $2): $out" | cut -c1-200; bad=1 ;; esac
}
run "good build"                      yes good
run "good build, F at the bar 1e-3"   yes good 1e-3
run "state 0 F above the bar (2e-3)"  no  good 2e-3
run "state 0 F is NaN"                no  nan
run "sign control exits 0"            no  ctl_pass
run "zero control exits 0"            no  ctl_pass_zero
run "control exits 1 without B1: FAIL" no ctl_nofail_line
run "the build exits 1 (B2 fails)"    no  build_fail
run "no B2 pass line"                 no  no_b2
run "no B1 report line"               no  no_b1_report
run "no B2 margin report line"        no  no_b2_margin_report
run "a FAIL line in the log"          no  fail_line
run "no npz written"                  no  no_npz
run "the record is a control"         no  rec_mutated
export KEEP=1
run "keep: good build"                      yes good
run "keep: no KEEP pass line"               no  no_keep_line
run "keep: two KEEP pass lines"             no  keep_two_lines
run "keep: a KEEP: FAIL line in the log"    no  keep_fail_line
run "keep: keep control exits 0"            no  keepctl_pass
run "keep: keep control fails at B1 not KEEP" no keepctl_b1
run "keep: sign control exits 0"            no  ctl_pass
run "keep: state 0 F above the bar (2e-3)"  no  good 2e-3
unset KEEP
# a missing refs file and a missing state must refuse before any march
d=$(mktemp -d); out=$(MARCH=$W/fake_march.py BPY=/usr/bin/python3 REFS=$W/nope bash $H/build_start_m445.sh $d nhT 3.0105 $W/st/z1.npz $W/st/z2.npz $W/st/z3.npz $W/st/z4.npz 1 2>&1 | tail -n 1)
case "$out" in "BUILD no refs file"*) echo "ok        refs missing: $out" | cut -c1-175 ;; *) echo "MISJUDGED refs missing: $out"; bad=1 ;; esac
d=$(mktemp -d); out=$(MARCH=$W/fake_march.py BPY=/usr/bin/python3 REFS=$W/refs bash $H/build_start_m445.sh $d nhT 3.0105 $W/st/z1.npz $W/st/z2.npz $W/st/z3.npz $W/st/nope.npz 1 2>&1 | tail -n 1)
case "$out" in "BUILD no missing state"*) echo "ok        state missing: $out" | cut -c1-175 ;; *) echo "MISJUDGED state missing: $out"; bad=1 ;; esac
echo "temp dir $W (not removed)"
[ $bad -eq 0 ] && echo "all cases judged as expected" || echo "SOME CASE MISJUDGED"
exit $bad
