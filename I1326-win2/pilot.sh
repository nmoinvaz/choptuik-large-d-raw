#!/bin/bash
# the pilot at D 1291: the control, and the search only when the control's verdict is PASS
cd "$(dirname "$0")"; export HP=C:/Users/nathan/Source/choptuik-second/hp PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
bash second.sh known 1291 220 8 6 1.6514 1.6524 1.651913434024554246867331104714243251391
grep -q '^VERDICT known D 1291: PASS' known_D1291/run.log || exit 2
bash second.sh second 1291 220 8 8 1.5084 1.5094
grep '^VERDICT' second_D1291/run.log
