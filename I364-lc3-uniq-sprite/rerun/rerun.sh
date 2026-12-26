cd ~/choptuik-large-d && git fetch -q origin wip/i364-lc3-uniq && (test -d ~/rvlc3 || git worktree add -f --detach ~/rvlc3 FETCH_HEAD > /dev/null 2>&1); cd ~/rvlc3 && git log -1 --format='%h %s'; git status -s | head -3; date -u +%H:%M
mkdir -p ~/rvlc3out/cache; cd solver/proof; export O=~/rvlc3out PY=~/venv/bin/python
g() { nice -n 10 $PY lc3_uniq_check.py intervals --cache=$O/cache --procs=1 --groups=$1 --out=$O/g$1.json > $O/g$1.log 2>&1; echo "group $1 rc $? $(tail -1 $O/g$1.log | cut -c1-160)"; }
c() { case $1 in repro|factors) nice -n 10 $PY lc3_uniq_check.py $1 > $O/$1.log 2>&1;; tail) nice -n 10 $PY lc3_uniq_check.py tail --cache=$O/cache > $O/tail.log 2>&1;; *) nice -n 10 $PY lc3_uniq_check.py intervals --cache=$O/cache --procs=1 --groups=0 --mutate=$1 > $O/m_$1.log 2>&1;; esac; r=$?; f=$O/$1.log; test -f $f || f=$O/m_$1.log; echo "$1 rc $r $(grep -c Traceback $f) $(tail -1 $f | cut -c1-200)"; }
export -f g c
printf '%s\n' 7 4 6 5 3 2 1 0 8 | xargs -P 7 -I{} bash -c 'g {}'
printf '%s\n' repro factors tail gap sign_exp h_low theta15 wrong_dir no_interval | xargs -P 6 -I{} bash -c 'c {}'
cd ~/rvlc3 && $PY solver/proof/lc3_uniq_check.py csv $O/new.csv $O/g0.json $O/g1.json $O/g2.json $O/g3.json $O/g4.json $O/g5.json $O/g6.json $O/g7.json $O/g8.json; echo "csv rc $?"; diff $O/new.csv data/lc3_uniq.csv && echo "table the same"; date -u +%H:%M; echo ALLDONE
