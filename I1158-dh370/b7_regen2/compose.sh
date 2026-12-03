#!/bin/bash
# Composes b7_point.log and b7_checks.log in the layout of the stored files (bc236d13) from the runs of run_b7_regen2.sh:
# b7_point.log = the stdout of `point` and `adjoint`, then the exit status; b7_checks.log = the check, the transposed-adjoint
# check (each followed by its exit status) and the last two lines of the b7_ift JD run with its exit status.
set -u
R=$HOME/Source/choptuik-large-d-raw/I1158-dh370/b7_regen2
P=$HOME/Source/choptuik-1158/solver/proof
{ cat $R/point.log $R/adjoint.log; echo "exit $(( $(cat $R/point.exit) + $(cat $R/adjoint.exit) ))"; } > $P/b7_point.log
{ cat $R/check.log; echo "exit $(cat $R/check.exit)"
  cat $R/check_mutT.log; echo "exit $(cat $R/check_mutT.exit)"
  tail -2 $R/ift_mutJD.log; echo "exit $(cat $R/ift_mutJD.exit)"; } > $P/b7_checks.log
cp $R/b7_box_point.json $R/b7_adjoint_point.json $R/b7_adjoint_point_mutT.json $P/
