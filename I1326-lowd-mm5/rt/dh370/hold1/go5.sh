# go4b.sh: test 1 of --hold, solution 3 at D 7 from Delta off by 1e-7 and by 1e-5 on both sides; R is read at the stage 1e-16, which the state reaches at a wrong Delta too
cd ~/Source/out-rt3start/hold1; A="--curve=1e-14 --tol=1e-7 --tau_c=1e-10 --pass=1e-5 --hold_tol=1e-9 --enclose=1e-8 --perturb=1e-8 --noise=1e-12,1e-16"
bash ../h7.sh $PWD ../rth6 u+.rts z+ 160 320 170 1e-6 $A
bash ../h7.sh $PWD ../rth6 $1 z5+ 160 320 170 2e-5 $A
bash ../h7.sh $PWD ../rth6 u-.rts z- 160 320 170 1e-6 $A
bash ../h7.sh $PWD ../rth6 $2 z5- 160 320 170 2e-5 $A
bash ../h7.sh $PWD ../rth6 u+.rts zheld 160 320 170 1e-6 $A --mutate=held
