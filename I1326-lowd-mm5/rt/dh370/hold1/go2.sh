# go2.sh: test 1 of --hold on 64 points: solution 3 at D 7 from the starts with Delta off by 1e-5 both ways, then the control
cd ~/Source/out-rt3start/hold1; A="160 320 170 1e-4 --curve=1e-14 --tol=1e-6 --tau_c=1e-10 --noise=1e-12,1e-16,1e-20,1e-24,1e-27"
for s in + -; do bash ../h7.sh $PWD ../rth start$s.rts r$s $A; done
bash ../h7.sh $PWD ../rth start+.rts held $A --mutate=held
