export O=16 Y=D^-1/2 S=1e-3,1e-6,1e-10,1e-14 L=1e-20,1e-26,1e-32,1e-38,1e-44 W=140 I=5
cp walk/own.txt walk/own_first.txt
(ls st/g10.rts walk/low/D{10.5,11,11.75,12.5,13.125,14}.rts; grep own_ walk/own_first.txt) > walk/own_low.txt && cp walk/own_low.txt walk/own.txt
./walk2.sh j own "35.833229 38.855379 40.020065 42.180364 45.050722 48.106854 51.167648 54.391398 58.52882 62.928802 67.664478 74 80 86 92 100"
