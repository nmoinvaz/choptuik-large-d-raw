#!/bin/sh
cd ~/w361chainrev/solver/inner_conv; R=$HOME/out361chainrev/run
nice -n 10 ~/venv/bin/python chain_review_check.py $R/c5.json 1/36 125 5 5 --Jc=175 --Mc=5 --dN=160 --d1=70 > $R/final_M5.log 2>&1; echo "M5 exit $?" >> $R/final.txt
nice -n 10 ~/venv/bin/python chain_review_check.py $R/c3.json 1/34 150 3 3 --Jc=200 --Mc=3 --dN=180 --d1=70 > $R/final_M3.log 2>&1; echo "M3 exit $?" >> $R/final.txt
nice -n 10 ~/venv/bin/python chain_review_check.py $R/c7.json 1/36 125 7 7 --Jc=175 --Mc=7 --dN=160 --d1=70 > $R/final_M7.log 2>&1; echo "M7 exit $?" >> $R/final.txt
