# lane29.sh: solution 4 at D 10 in quad-double with exact factors from the end state of the double-double control (lane28.sh), stages from 1e-25 to 1e-36; ended by its own watch at 11:49 UTC
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
~/.local/bin/wait-arriba log --pattern '^dd rc' --existing --interval 2s --timeout 1h quad/all.log > /dev/null
[ -f quad/dd.rts ] || { echo "q2: no quad/dd.rts" >> quad/all.log; exit 1; }
nice -n 8 ./rtl7 newton quad/dd.rts quad/q2.rts --kc=160 --ks=320 --tau_c=1e-9 --weak=130 --prior=1e-4 --tol=1e-8 --pass=1e-7 --prec=q --kt=60 --plan_tol=1e-42 --noise=1e-25,1e-27,1e-29,1e-31,1e-33,1e-36 --iter=14 > quad/q2.log 2>&1 &
P=$!; echo "q2 pid $P $(date -u +%T)" >> quad/all.log
( sleep $(( $(date -j -u -f '%Y-%m-%d %H:%M:%S' '2026-12-26 11:49:00' +%s) - $(date +%s) )); kill $P ) & W=$!
wait $P; echo "q2 rc $? $(date -u +%T) | $(tail -1 quad/q2.log | cut -c1-330)" >> quad/all.log
kill $W
