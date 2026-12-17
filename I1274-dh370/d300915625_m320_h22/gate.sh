#!/bin/bash
# gate.sh (t5's rule, hc m377 18:03 UTC, with the m380 addition of 18:15 UTC):
# step 1 stops the unit chain-h22g-1274 only if it cuts max abs F by less than 3x.
# step 2 passes if max abs F after it is at most 1e-26 (the factor goes on). Above 1e-26 the unit is stopped before the factor; if step 2 cut by at least 3x,
# the run restarts from the state saved after step 2 (restart1/, one Newton step, the same 1e-26 gate, restart1/gate.sh), otherwise it ends there (report, no restart).
F=~/Source/choptuik-large-d-raw/I1274-dh370/d300915625_m320_h22
for k in 1 2; do
  until grep -q "newton $k:" $F/run.log 2>/dev/null; do
    systemctl --user is-active chain-h22g-1274 >/dev/null || { echo "unit ended before newton $k"; exit 0; }; sleep 20; done
  L=$(grep "newton $k:" $F/run.log); B=$(echo "$L" | sed -E 's/.*\|F\| ([0-9.e+-]+) ->.*/\1/'); A=$(echo "$L" | sed -E 's/.*-> ([0-9.e+-]+),.*/\1/')
  echo "$(date -u '+%F %T') $L"
  cut3=$(python3 -c "print(1 if float('$A') <= float('$B')/3 else 0)")
  if [ $k = 1 ]; then
    if [ $cut3 = 1 ]; then echo "gate 1: |F| $B -> $A, cut at least 3x, goes on to step 2"; else echo "gate 1: |F| $B -> $A, cut less than 3x, stopping"; systemctl --user stop chain-h22g-1274; exit 0; fi
  else
    if python3 -c "import sys; sys.exit(0 if float('$A') <= 1e-26 else 1)"; then echo "gate 2: |F| $A passes (at most 1e-26), goes on to the factor"; exit 0; fi
    systemctl --user stop chain-h22g-1274
    if [ $cut3 != 1 ]; then echo "gate 2: |F| $B -> $A above 1e-26 and cut less than 3x, stopped before the factor, no restart"; exit 0; fi
    echo "gate 2: |F| $B -> $A above 1e-26, cut at least 3x, stopped before the factor; restarting from run_newton.npz"
    R=$F/restart1; cp $F/run_newton.npz $R/input_after_step2.npz; S=$(sha256sum $R/input_after_step2.npz | cut -d' ' -f1)
    cat > $R/README.md <<EOT
# I1274-dh370/d300915625_m320_h22/restart1: restart of the D 3.00915625 run from the state saved after Newton step 2

Machine dh370, issue #1274 (https://github.com/nmoinvaz/choptuik-large-d/issues/1274). Rule: t5, hc m380 2026-12-15 18:15 UTC: step 2 left max abs F above 1e-26 but cut it by at least 3x, so the run restarts from the state saved after step 2 (not from W32) with one Newton step and the same 1e-26 gate.
Started $(date -u '+%F %T') UTC by gate.sh of the parent folder. Step 2 line: $L
Input: \`input_after_step2.npz\`, a copy of the parent's \`run_newton.npz\` as saved after step 2; sha256 $S.
Main run: \`rii.py rii_m320_block input_after_step2.npz --tilt --storage block --plan stored --sigma 9.06159 --threads 10 --tol 1e-15 --max_it 16 --newton 1 --compare --save run_newton.npz\` (chain.sh), gate.sh (unit gate-h22i-r1-1274): max abs F after the Newton step above 1e-26 stops the run before the factor.
Files: chain.sh, gate.sh, run.log, probe_stop.txt, gate.out, stamps.log, run_newton.npz.
EOT
    cd $R; systemd-run --user --unit=chain-h22g-r1-1274 --property=StandardOutput=file:$R/chain.out --property=StandardError=file:$R/chain.out bash $R/chain.sh
    systemd-run --user --unit=gate-h22i-r1-1274 --property=StandardOutput=file:$R/gate.out --property=StandardError=file:$R/gate.out bash $R/gate.sh
    systemd-run --user --unit=stampsh7r1-1274 --property=StandardOutput=file:$R/stamps.log --property=StandardError=file:$R/stamps.log bash ~/Source/i1274-dh370-work/stamps.sh $R/run.log chain-h22g-r1-1274
    exit 0
  fi
done
