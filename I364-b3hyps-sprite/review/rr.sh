#!/usr/bin/env bash
# rr.sh CMD [extra args]: run a review command from the copy of the chain's records; prints the exit code last
cd ~/outhypsrev/work/run
c=$1; shift
ulimit -v 3500000
nice -n 10 ~/venv/bin/python ~/whypsrev/solver/proof/b3_hyps_review.py $c --run=. --ell=$HOME/outhypsrev/author_ell.json --s1=$HOME/outhypsrev/author_s1_96.json "$@" > /tmp/hr_$$.log 2>&1
rc=$?
cut -c1-300 /tmp/hr_$$.log | tail -n ${TAILN:-6}
rm -f /tmp/hr_$$.log
echo "exit $rc"
