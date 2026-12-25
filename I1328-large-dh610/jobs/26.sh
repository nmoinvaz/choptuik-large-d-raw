bin/rtshoot-k regrid st/own_38.855379_qd.rts st/o38M48.rts --M=48
./cut.sh k o38M48_dd st/o38M48.rts st/o38M48_dd.rts --prec=d --weak=200 --iter=6 --cut=1e-3,1e-10,1e-14
./cut.sh k o38M48_qd st/o38M48_dd.rts st/o38M48_qd.rts --prec=q --weak=110 --iter=3 --cut=1e-20,1e-26,1e-32,1e-38 --keep=st/o38M48_k.rts --dirs=log/dirs_o38M48.csv
