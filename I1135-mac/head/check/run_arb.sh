{
cd /Users/nathan/Source/choptuik-1135/lean/scratch1135/head
PY=/Users/nathan/venv-314/bin/python
echo "$(date -u '+%Y-%m-%d %H:%M') start $(git -C /Users/nathan/Source/choptuik-1135 rev-parse HEAD)"
nice -n 10 $PY check_head_arb.py --lean=dump/lean_balls.txt > check_head_arb.log 2>&1
echo "check_head_arb.log exit $?"
nice -n 10 $PY check_head_arb.py --lean=dump/lean_balls_f2flip.txt > check_head_arb_f2flip.log 2>&1
echo "check_head_arb_f2flip.log exit $?"
nice -n 10 $PY check_head_arb.py --lean=dump/lean_balls.txt --mut=demix > check_head_arb_demix.log 2>&1
echo "check_head_arb_demix.log exit $?"
echo "$(date -u '+%Y-%m-%d %H:%M') done"
exit
}
