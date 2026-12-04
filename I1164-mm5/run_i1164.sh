#!/bin/bash
# #1164 (t5, 2026-12-04): the second-platform check of dh170's det_ivp pilot at xi1 0.3: the three commands of comment
# 7406194744 ("Pilot, xi 0.3"), from solver/proof of a worktree at efcd81e9, venv-314's python (python-flint 0.9.0, FLINT
# 3.6.0), nice 10, the default environment. The x-hat and p-hat runs go side by side (they read no common output). The
# files are symlinks into this folder so the commands stay as written. Control: five digits of xhat.log flipped must
# change its digest. Also compared, not gated: the digests of the stored pilot files at this commit.
{
set -u
W=$HOME/Source/choptuik-i1164; O=$HOME/Source/choptuik-large-d-raw/I1164-mm5; PY=$HOME/venv-314/bin/python
t() { date -u '+%F %T'; }
echo "start $(t)" > $O/exits.txt
[ "$(git -C $W rev-parse --short=8 HEAD)" = efcd81e9 ] || { echo "worktree is not at efcd81e9" >> $O/exits.txt; exit 4; }
cd $W/solver/proof || exit 2
{ uname -a; $PY -c "import sys, flint; print(sys.version.split()[0], 'python-flint', flint.__version__, 'FLINT', flint.__FLINT_VERSION__)"
  env | grep -iE "OPENBLAS|DETLA|OMP_|MKL|PYTHON" || echo "(no OPENBLAS, DETLA, OMP, MKL or PYTHON variables set)"; } > $O/env.txt 2>&1
for f in xhat.log phat.log phat.json; do : > $O/$f; ln -sf $O/$f $f; done
nice -n 10 $PY lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.3 --rho=0.2 --verbose > xhat.log 2>&1 &
p1=$!
nice -n 10 $PY lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.3 --rho=0.2 --x=2.7264758856308800372834,1.0156030948577332959818,0.1444194784700768938200,0.0110874258881167086245 --json=phat.json > phat.log 2>&1 &
p2=$!
echo "started xhat pid $p1, phat pid $p2 $(t)" >> $O/exits.txt
wait $p1; echo "xhat exit $? $(t)" >> $O/exits.txt
wait $p2; echo "phat exit $? $(t)" >> $O/exits.txt
nice -n 10 $PY -c "import sys, la_chain_hashes as H; print(*(H.digest(p)[:16] for p in sys.argv[1:]))" xhat.log phat.log phat.json > $O/hashes.txt 2>&1
echo "hashes exit $? $(t): $(tail -1 $O/hashes.txt)" >> $O/exits.txt
echo "expected: 05f194f01b79ef03 9b77e50bf83a70ef b3973e25dd66ea27" >> $O/exits.txt
[ "$(tail -1 $O/hashes.txt)" = "05f194f01b79ef03 9b77e50bf83a70ef b3973e25dd66ea27" ] && echo "hashes: EQUAL to the expected line" >> $O/exits.txt || echo "hashes: NOT equal to the expected line" >> $O/exits.txt
grep -n "start box at xi1 = 0.3" phat.log > $O/phat_start_box.txt; echo "p-hat start box line: $(cat $O/phat_start_box.txt)" >> $O/exits.txt
nice -n 10 $PY - xhat.log $O <<'PYEOF' >> $O/exits.txt 2>&1
import re, sys
import la_chain_hashes as H
src, out = sys.argv[1], sys.argv[2] + "/control_xhat_flipped.log"
s = open(src).read()
pos = [m.start() for m in re.finditer(r"[0-9]", s)]
for k in (1, 2, 3, 4, 5):
    i = pos[len(pos) * k // 6]
    s = s[:i] + str((int(s[i]) + 1) % 10) + s[i + 1:]
open(out, "w").write(s)
a, b = H.digest(src)[:16], H.digest(out)[:16]
print(f"control: xhat.log {a}, with five digits flipped {b}: " + ("differ, as required" if a != b else "EQUAL, the control failed"))
for n in ("lemma6a_pilot_M3_xi0.3.log", "lemma6a_pilot_M3_xi0.3_phat.log", "lemma6a_pilot_M3_xi0.3_phat.json"):
    print("stored", n, H.digest("lemmas_M_runs/" + n)[:16])
PYEOF
echo "done $(t)" >> $O/exits.txt
exit 0
}
