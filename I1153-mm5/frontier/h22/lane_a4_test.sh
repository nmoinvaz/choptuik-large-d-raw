#!/bin/bash
# lane_a4_test.sh : DRY runs of lane_a4.sh at W14 (n 15, LAG1=1: points 14, 13, 12, 11) and one at W14 with no LAG1 (points 13..10); lane_b4_test.sh's cases otherwise. DRY runs of lane_b4.sh at W9 (n 10) with a fake march_rn.py in a fresh temp directory (the real states and walk checks of points 5..8 are
# read, nothing is written outside the temp directory). Cases: the build passes (the pilot command must name the built npz and carry no --D/--Delta0, the
# fake march must have been called with --keep_chart three times, controls sign, zero, keep, then the build); each way the build can fail must fall back to
# the copy start (--D and --Delta0 present). Also checks that the build ran in the worktree choptuik-1153q. Exits 1 if any case is misjudged.
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
W=$(mktemp -d) || exit 2
mkdir -p $W/refs/I1067-dh610 $W/refs/I1153-mac/p3
touch $W/refs/I1067-dh610/series_D3.0475_M512_N12.npz $W/refs/I1153-mac/p3/pilot_predictions.csv
cat > $W/fake_march.py <<'PYEOF'
import json, os, sys
a = sys.argv
out, tag = a[2], a[a.index("--tag") + 1]
mu = a[a.index("--mutate") + 1] if "--mutate" in a else ""
open(os.environ["ARGV_LOG"], "a").write(f"cwd {os.getcwd()} keep_chart {'--keep_chart' in a} mutate {mu or '-'} argv {' '.join(a[3:])}\n")
mode = os.environ.get("FAKE", "good")
if mu == "keep":
    if mode == "keepctl_pass":
        sys.exit(0)
    print("00:00:00 KEEP: FAIL: x"); sys.exit(1)
if mu:
    print("00:00:00 B1: FAIL: x"); sys.exit(1)
if mode == "build_fail":
    print("00:00:00 B2: FAIL: x"); sys.exit(1)
base = os.path.join(out, tag + "s_D3.010500_M320")
log = open(base + ".log", "w")
log.write("00:00:00 B1: pass: model margin 4.7e-04 (bar 4.0000e-04), min x_xi 0.699 (bar 0.2)\n")
log.write("00:00:01 B2: pass: kernel margin 4.7e-04 (bar 3.5000e-04), model 4.7e-04, difference 2.1e-10 (bar 5.0e-05)\n")
if mode != "no_keep_line":
    log.write("00:00:02 KEEP: pass: h, h' and the plan bit for bit Z1's stored ones\n")
log.close()
json.dump(dict(mutate="none", kernel=dict(F=5e-5), Delta0="2.07", rev="fake", wall_s=1.0), open(base + ".json", "w"))
open(base + ".npz", "w").write("x")
PYEOF
bad=0
run() {  # NAME FAKE EXPECT(built|copy)
  d=$(mktemp -d); : > $d/argv.log; : > $d/probe.txt
  out=$(DRY=1 LAG1=${LAG1T-1} FAKE=$2 ARGV_LOG=$d/argv.log MARCH=$W/fake_march.py BPY=/usr/bin/python3 REFS=$W/refs BNICE=19 BDIR=$d/build LANE_PROBE=$d/probe.txt \
    LANE_STOP=$d/none.txt LANE_STOP_A=$d/noneA.txt bash $H/lane_a4.sh A 10 15 2>&1 | tail -n 1)
  n=$(grep -c . $d/argv.log); k=$(grep -c "keep_chart True" $d/argv.log); cw=$(grep -c "cwd .*choptuik-1153q/hp " $d/argv.log)
  case "$3" in
    built) good=0; case "$out" in *"$d/build/nh"*"_D3.0105"*".npz $H/W14"*) good=1 ;; esac
           case "$out" in *"--D "*|*"--Delta0 "*) good=0 ;; esac
           [ $good -eq 1 ] && [ $n -eq 4 ] && [ $k -eq 4 ] && [ $cw -eq 4 ] ;;
    copy)  case "$out" in *"--D 3.01046875 --Delta0 2.072"*) [ $k -ge 3 ] && [ $cw -eq $n ] ;; *) false ;; esac ;;
  esac
  if [ $? -eq 0 ]; then echo "ok        $1: march calls $n (keep_chart $k, in 1153q/hp $cw); $(echo "$out" | cut -c1-150)"
  else echo "MISJUDGED $1 (expected $3): march calls $n keep_chart $k cwd $cw: $out" | cut -c1-300; bad=1; fi
}
run "build passes"                    good         built
run "keep control exits 0"            keepctl_pass copy
run "the build exits 1"               build_fail   copy
run "no KEEP pass line in the build"  no_keep_line copy
# the sources: LAG1=1 builds from W13, W12, W11, W10; no LAG1 from W12, W11, W10, W9; each run's probe line must say so
src() {  # LAG1 EXPECTED-POINTS
  d=$(mktemp -d); : > $d/argv.log; : > $d/probe.txt
  DRY=1 LAG1=$1 FAKE=good ARGV_LOG=$d/argv.log MARCH=$W/fake_march.py BPY=/usr/bin/python3 REFS=$W/refs BNICE=19 BDIR=$d/build LANE_PROBE=$d/probe.txt \
    LANE_STOP=$d/none.txt LANE_STOP_A=$d/noneA.txt bash $H/lane_a4.sh A 10 15 > /dev/null 2>&1
  if grep -q "building the start from points $2 (" $d/probe.txt; then echo "ok        sources $2 (LAG1=$1)"; else echo "MISJUDGED sources: expected points $2 (LAG1=$1): $(head -c 250 $d/probe.txt)"; bad=1; fi
  echo "          the build's last argv: $(tail -n 1 $d/argv.log | cut -c1-400)"
}
src 1 "14, 13, 12, 11"
src 2 "13, 12, 11, 10"
echo "temp dir $W (not removed)"
[ $bad -eq 0 ] && echo "all cases judged as expected" || echo "SOME CASE MISJUDGED"
exit $bad
