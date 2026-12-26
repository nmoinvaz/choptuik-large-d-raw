# go3.sh: test 1 of --hold on 64 points: solution 3 at D 7 from starts with Delta off by 1e-7 both ways, then the control
cd ~/Source/out-rt3start/hold1; A="160 320 170 1e-6 --curve=1e-14 --tol=1e-7 --tau_c=1e-10 --pass=1e-5 --hold_tol=1e-10 --enclose=1e-9 --perturb=1e-8 --noise=1e-12,1e-16,1e-20,1e-22,1e-24"
bash ../h7.sh $PWD ../rth u+.rts x+ $A
bash ../h7.sh $PWD ../rth u-.rts x- $A
bash ../h7.sh $PWD ../rth u+.rts xheld $A --mutate=held
