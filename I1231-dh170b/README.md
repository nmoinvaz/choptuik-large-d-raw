# I1231-dh170b: M 64 to M 96 lifts of the low-D rows D 5.0 to 8.2 (#1231)

Machine dh170 (dh170-fedora, Linux x86-64, i7-7700, 8 threads), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1231.

Task (t5): lift the 15 low-D rows whose top M is 64 to M 96, in order of D: 5.0, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.559265, 7.75, 7.87793, 8.0, 8.059375,
8.1375, 8.2. Recipe of I1231-macm3b: `highm_check.py lift` with `--kc=80 --ks=200 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7`, driven by
tools/lowd_lift.sh (I1231-dh370b's, with the dname fix, plus a `${LIFT_ARGS:-}` hook after --no_dtau_timing; the original is tools/lowd_lift.sh.orig).
Code: main 4b7c45fb (includes d43e1ef5), native hpkernel (multidouble 6.10.0, multisolver 0.3.3, multishoot 5.3.2) in choptuik-main-0773/.venv.

Layout: inputs/ (M 64 start states, SHA256SUMS; list_full.txt is the 15 points, list.txt the queue of the running step), desk/ (predictions written before each
step, then results), out/ (lift jsonl and logs), states/ (M 96 states), run.log, push.log.
Start states: D 5.0, 6.0, 8.0 from T79-win, D 7.0 and 8.2 from I766-win, the other ten from I775-win (copied unchanged).
Check of the script: `HP=<hp/> PY=<python> bash tools/test_lowd_lift_names.sh` (passes; its mutant fails as it must).
Command of a step: `PY=$HOME/Source/choptuik-main-0773/.venv/bin/python HP=$HOME/Source/choptuik-main-0773/hp LANES=1 THREADS=6 HOURS=14 LIFT_ARGS="--kc=80 --ks=200 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7" bash tools/lowd_lift.sh $HOME/Source/choptuik-large-d-raw I1231-dh170b`
