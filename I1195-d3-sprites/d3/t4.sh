BIN=target/quick/rtshoot; W=~/out1195d3/w
for pair in "3.0075 3.01" "3.0035 3.003"; do set -- $pair; epsline=$(sed -n 3p $W/W$2.rts); sed "3s/.*/$epsline/" $W/W$1.rts > $W/start_$2.rts; done
for D in 3.01 3.003; do echo "== D $D"; ( time nice -n 10 $BIN newton $W/start_$D.rts $W/solved_$D.rts --constraint=1e-6 ) 2>&1 | grep -E "Newton|SOLVED|real|rtshoot"; done
