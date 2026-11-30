{
cd /Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125/hp
RAW=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125-raw/I1125-mac
DATA=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125-raw
nice -n 10 ~/venv-314/bin/python3 ladder_d1e6.py real --ladder=x20 --cal=$RAW/planted_main.json --ref=$DATA/I1098-mac-a/fit20/real20.json --shift=10 --loobar=151.2 --out=$RAW/real_x20_bar_all.json $DATA/I1098-mac-a/ladder_records > $RAW/real_x20_bar_all.log 2>&1 &
nice -n 10 ~/venv-314/bin/python3 ladder_d1e6.py real --ladder=x21 --cal=$RAW/planted_main.json --shift=10 --loobar=204.7 --out=$RAW/real_x21_bar_all.json --extra=20000:1.644412438391850587614423322259381020717:2e-26 $DATA/I1098-mac-a/ladder_records > $RAW/real_x21_bar_all.log 2>&1 &
wait
nice -n 10 ~/venv-314/bin/python3 ladder_d1e6.py real --ladder=x20 --cal=$RAW/planted_main.json --ref=$DATA/I1098-mac-a/fit20/real20.json --shift=10 --loobar=6.7 --loodmin=896 --out=$RAW/real_x20_bar_d896.json $DATA/I1098-mac-a/ladder_records > $RAW/real_x20_bar_d896.log 2>&1 &
nice -n 10 ~/venv-314/bin/python3 ladder_d1e6.py real --ladder=x21 --cal=$RAW/planted_main.json --shift=10 --loobar=8.0 --loodmin=896 --out=$RAW/real_x21_bar_d896.json --extra=20000:1.644412438391850587614423322259381020717:2e-26 $DATA/I1098-mac-a/ladder_records > $RAW/real_x21_bar_d896.log 2>&1 &
wait
echo done > $RAW/p7_runs.done
exit
}
