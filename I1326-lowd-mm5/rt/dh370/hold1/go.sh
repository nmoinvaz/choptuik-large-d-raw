# go.sh: test 1 of --hold: solution 3 at D 7 from the starts with Delta off by 1e-5 both ways
cd ~/Source/out-rt3start/hold1; for s in + -; do bash ../h7.sh $PWD ../rth start$s.rts h$s 160 320 170 5e-9 --hold_tol=1e-11 --enclose=1e-9; done
bash ../h7.sh $PWD ../rth start+.rts held 160 320 170 5e-9 --hold_tol=1e-11 --enclose=1e-9 --mutate=held
