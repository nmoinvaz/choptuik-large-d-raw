# go1.sh: test 1 of --hold on 48 points: solution 3 at D 7 from the starts with Delta off by 1e-5 both ways, then the control
cd ~/Source/out-rt3start/hold4; for s in + -; do bash ../h7.sh $PWD ../rthf s3$s.rts t1$s 160 320 130 1e-4 --curve=1e-14 --tol=1e-6; done
bash ../h7.sh $PWD ../rthf s3+.rts t1held 160 320 130 1e-4 --curve=1e-14 --tol=1e-6 --mutate=held
