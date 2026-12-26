cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1
./rtq predict n9/pre_9.1.rts n9/9.4.rts n9/10.rts n9/10.7.rts n9/11.4.rts n9/12.rts n9/12.5263.rts --to=9.1 --by=1/D > n9/pre.log 2>&1
./rtq resid n9/pre_9.1.rts --kc=120 --ks=240 > n9/resid.log 2>&1
bash rtw.sh n9 4 170 9.1 8.8 8.5 8.2
