{
cd /Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125/hp
RAW=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125-raw/I1125-mac
for L in x20 x21; do
  ( nice -n 10 ~/venv-314/bin/python3 ladder_d1e6.py dropbar --ladder=$L --seeds=101:2100 --cal=$RAW/planted_main.json --out=$RAW/dropbar_$L.json > $RAW/dropbar_$L.log 2>&1; echo "$L exit $?" >> $RAW/dropbar_runs.out ) &
done
wait
date -u '+%Y-%m-%d %H:%M UTC' > $RAW/dropbar_runs.done
exit
}
