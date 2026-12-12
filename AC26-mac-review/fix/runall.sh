#!/bin/bash
cd choptuik-large-d
P=python3; E=solver/proof/wavemap_f1_enclose.py; O=OUT
$P $E selftest > $O/selftest.log 2>&1; echo "selftest rc $?"
$P $E enclose --center $O/centre_f1.json --out $O/enc_f1.json > $O/enc_f1.log 2>&1; echo "f1 rc $?"
$P $E enclose --profile f0 > $O/enc_f0.log 2>&1; echo "f0 rc $?"
$P $E enclose --profile f0 --rm 0.062 --rl 0.063 --rr 0.9395 --ntl 400 --ntr 1300 > $O/enc_f0_f1layout.log 2>&1; echo "f0 in f1 layout rc $?"
$P $E enclose --center $O/centre_f1.json --displace 1e-12 --box 1e-10 > $O/enc_disp.log 2>&1; echo "displaced rc $?"
$P $E enclose --center $O/centre_f1.json --expect-fail > $O/enc_nomut_ef.log 2>&1; echo "no mutation with expect-fail rc $? (must be 1)"
for m in $($P -c "import sys; sys.path.insert(0,'solver/proof'); import wavemap_f1_enclose as w; print(' '.join(w.MUTATIONS))"); do
  $P $E enclose --center $O/centre_f1.json --mutate $m --expect-fail > $O/mut_f1_$m.log 2>&1; r1=$?
  $P $E enclose --profile f0 --mutate $m --expect-fail > $O/mut_f0_$m.log 2>&1; r0=$?
  echo "mutation $m: f1 rc $r1, f0 rc $r0"
done
