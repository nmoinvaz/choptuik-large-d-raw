{
cd /Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125/hp
RAW=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125-raw/I1125-mac
( nice -n 10 ~/venv-314/bin/python3 ladder_d1e6.py ecal --ladder=x20 --cal=$RAW/planted_main.json --out=$RAW/ecal_x20.json > $RAW/ecal_x20.log 2>&1; echo "x20 exit $?" >> $RAW/ecal_runs.out ) &
( nice -n 10 ~/venv-314/bin/python3 ladder_d1e6.py ecal --ladder=x21 --cal=$RAW/planted_main.json --out=$RAW/ecal_x21.json > $RAW/ecal_x21.log 2>&1; echo "x21 exit $?" >> $RAW/ecal_runs.out ) &
wait
date -u '+%Y-%m-%d %H:%M UTC' > $RAW/ecal_runs.done
exit
}
