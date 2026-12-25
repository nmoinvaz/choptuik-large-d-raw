F="--prec=q --weak=66 --iter=3 --last=1e-26 --plan_tol=1e-50 --kt=58 --kc=100 --ks=100"
./cut.sh k own_38.855379_p50 st/own_38.855379_qd.rts st/own_38.855379_p50.rts $F --cut=1e-33,1e-36,1e-39,1e-44 && echo st/own_38.855379_p50.rts >> walk/own.txt || echo st/own_38.855379_qd.rts >> walk/own.txt
d=40.020065
bin/rtshoot-k predict st/own_${d}_p.rts $(tail -n 14 walk/own.txt) --to=$d --by=D^-1/2
./cut.sh k own_${d}_dd st/own_${d}_p.rts st/own_${d}_dd.rts --prec=d --weak=140 --iter=6 --cut=1e-3,1e-10,1e-14
./cut.sh k own_${d}_qd st/own_${d}_dd.rts st/own_${d}_qd.rts $F --cut=1e-20,1e-26,1e-30,1e-33,1e-36,1e-39,1e-44 --keep=st/own_${d}_k.rts --dirs=log/dirs_own_$d.csv && echo st/own_${d}_qd.rts >> walk/own.txt
