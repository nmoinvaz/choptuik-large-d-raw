{
cd /Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125/hp
RAW=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125-raw/I1125-mac
DATA=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/i1125-raw
( nice -n 10 ~/venv-314/bin/python3 ladder_d1e6.py real --ladder=x20 --cal=$RAW/planted_main.json --ref=$DATA/I1098-mac-a/fit20/real20.json --shift=10 --loobar=6.7 --loodmin=896 --dropbar=$RAW/dropbar_x20.json --ecal=$RAW/ecal_x20.json --out=$RAW/real_x20_ecal.json $DATA/I1098-mac-a/ladder_records > $RAW/real_x20_ecal.log 2>&1; echo "x20 exit $?" >> $RAW/p7ecal_runs.out ) &
( nice -n 10 ~/venv-314/bin/python3 ladder_d1e6.py real --ladder=x21 --cal=$RAW/planted_main.json --shift=10 --loobar=8.0 --loodmin=896 --dropbar=$RAW/dropbar_x21.json --ecal=$RAW/ecal_x21.json --out=$RAW/real_x21_ecal.json --extra=20000:1.644412438391850587614423322259381020717:2e-26 $DATA/I1098-mac-a/ladder_records > $RAW/real_x21_ecal.log 2>&1; echo "x21 exit $?" >> $RAW/p7ecal_runs.out ) &
wait
date -u '+%Y-%m-%d %H:%M UTC' > $RAW/p7ecal_runs.done
exit
}
