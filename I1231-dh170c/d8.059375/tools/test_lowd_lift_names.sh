#!/bin/bash
# Checks that lowd_lift.sh finds the states a lift saves, for a four-decimal D (3.1) and a five-decimal D (3.06875).
#     HP=<hp/ of the checkout the lifts use> PY=<its python> bash tools/test_lowd_lift_names.sh
# A stub highm_check.py takes the place of the lift: it saves its states under lowD_dd.dname(D), as the real lift does, and
# computes nothing. The push script is a stub too, so nothing is pushed. The script must log both points converged at both M
# and copy their states under the names written out below. The same run on a copy of the script with the old four-decimal
# rule (the mutation) must fail on D 3.06875, and for that reason; the test fails if it does not.
{
set -u
: "${PY:?}" "${HP:?}"
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
W=$(mktemp -d "${TMPDIR:-/tmp}/lowd_lift_names.XXXXXX") || exit 2

# D, expected file-name D (written out here, not taken from lowD_dd)
CASES="3.1:3.1000 3.06875:3.068750"

setup() {  # $1 = run directory
  local R=$1 d
  mkdir -p "$R/hp/data" "$R/live/I1231-test/inputs" "$R/live/I1231-test/tools"
  for f in "$HP"/*.py; do [ "$(basename "$f")" = highm_check.py ] || ln -s "$f" "$R/hp/$(basename "$f")"; done
  cat > "$R/hp/highm_check.py" <<'EOF'
import json, os, sys
import lowD_dd
a = dict(x.lstrip("-").split("=", 1) for x in sys.argv[2:] if "=" in x)
D = float(open(a["start"]).read().split()[0])
M = int(a["M"])
dn = lowD_dd.dname(D)
st = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "lowD_states")
os.makedirs(st, exist_ok=True)
for name in (f"{a['tag']}_D{dn}_M{M}.npz", f"{a['tag']}_p1_D{dn}_M{M}.npz"):
    open(os.path.join(st, name), "w").write(f"{D!r}\n")
with open(a["out"], "a") as f:
    f.write(json.dumps({"Delta": 2.5 + 1e-10 * M, "Delta_lo": 1e-17, "F": 1e-29}) + "\n")
EOF
  printf '#!/bin/bash\necho "stub push: $3"\n' > "$R/live/I1231-test/tools/push_far.sh"
  : > "$R/live/I1231-test/inputs/list.txt"
  for c in $CASES; do
    d=${c%%:*}
    echo "$d" > "$R/live/I1231-test/inputs/start_D$d.npz"
    echo "$d start_D$d.npz 384,512" >> "$R/live/I1231-test/inputs/list.txt"
  done
}

# 0 when every point is logged converged at both M and its states are copied, else 1 with what is missing
run_case() {  # $1 = script, $2 = run directory
  local R=$2 O=$2/live/I1231-test c d n bad=0
  setup "$R"
  env HP="$R/hp" LANES=1 THREADS=1 HOURS=1 bash "$1" "$R/live" I1231-test > "$R/stdout.log" 2>&1
  for c in $CASES; do
    d=${c%%:*}; n=${c##*:}
    for M in 384 512; do
      grep -q "D $d M $M converged" "$O/run.log" || { echo "  D $d M $M: not logged converged"; bad=1; }
      for s in lift1231_D${n}_M$M.npz lift1231_p1_D${n}_M$M.npz; do
        [ -s "$O/states/$s" ] || { echo "  D $d: states/$s not copied"; bad=1; }
      done
    done
  done
  return $bad
}

rc=0
echo "script as committed:"
if run_case "$HERE/lowd_lift.sh" "$W/fixed"; then echo "  pass"; else echo "  FAIL"; rc=1; fi

# the mutation: the four-decimal rule the script had
sed 's|^    Df=.*|    Df=$("$PY" -c "print(f'"'"'{float(\\"$D\\"):.4f}'"'"')")|' "$HERE/lowd_lift.sh" > "$W/mutant.sh"
if cmp -s "$HERE/lowd_lift.sh" "$W/mutant.sh" || ! grep -q ':.4f' "$W/mutant.sh"; then
  echo "mutation did not apply"; rc=1
else
  echo "mutant (four-decimal name, must fail on D 3.06875 only):"
  if run_case "$W/mutant.sh" "$W/mutant"; then
    echo "  FAIL: the mutant passed, the test cannot fail"; rc=1
  elif grep -q "D 3.06875 M 384 failed" "$W/mutant/live/I1231-test/run.log" && grep -q "D 3.1 M 512 converged" "$W/mutant/live/I1231-test/run.log"; then
    echo "  fails as it must"
  else
    echo "  FAIL: the mutant failed for another reason, see $W/mutant"; rc=1
  fi
fi
[ "$rc" = 0 ] && echo "ALL PASS (runs in $W)" || echo "FAIL (runs in $W)"
exit $rc
}
