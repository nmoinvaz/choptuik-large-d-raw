#!/bin/bash
# test_kill_win2_emu.sh SCRATCH: the Mac self-test of test_kill_win2.sh's own checks (POSIX emulation of the Windows calls, so
# the process shape and the PowerShell are NOT tested here). A clean run must PASS; each planted fault in the emulated kill
# must make the script FAIL: order (tree before cmd.exe: tail.done appears), wide (the kill reaches the decoy tail), noop
# (a kill that ends nothing and says it did), child (the old kill: the python's child is left alive and the kill says all
# ended). Needs PY= (any python 3) and about 3 minutes; the five runs go in parallel.
H=$(cd "$(dirname "$0")" && pwd); S=${1:?scratch directory}; : "${PY:?PY=python}"
mkdir -p "$S"; export EMU=1 PY
for m in clean order wide noop child; do
  mkdir -p "$S/$m"
  EMU_MUTATE=$([ $m = clean ] && echo || echo $m) bash "$H/test_kill_win2.sh" "$S/$m" > "$S/$m.out" 2>&1 &
done
wait
rc=0
for m in clean order wide noop child; do
  v=$(grep -E '^(PASS|FAILED)' "$S/$m.out" | cut -c1-60)
  if { [ $m = clean ] && [[ $v == PASS* ]]; } || { [ $m != clean ] && [[ $v == FAILED* ]]; }; then echo "ok $m: $v"; else echo "WRONG $m: $v"; rc=1; fi
done
exit $rc
