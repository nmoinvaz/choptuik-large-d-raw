#!/bin/zsh
cd ~/out361n
./runlog.sh lzb300_mu1_2_q1_50 --lemmaz_big 300 1/2 501,1001
./runlog.sh lzb300_mu4_5_q1_50 --lemmaz_big 300 4/5 501,1001
./runlog.sh lzb300_mu9_10_q1_50 --lemmaz_big 300 9/10 501,1001
./runlog.sh tb200_mu9_10_q1_50 --template_big 200 9/10 99 301 1/50
./runlog.sh tb200_mu9_10_q7_200 --template_big 200 9/10 99 301 7/200
./runlog.sh tb460_mu9_10_q7_200 --template_big 460 9/10 99 301 7/200
