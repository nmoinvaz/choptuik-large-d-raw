bin/rtshoot-i predict st/far20_p.rts walk/low/D11.rts walk/low/D12.5.rts walk/low/D14.rts st/own_15.5_qd.rts st/own_17.629495_qd.rts --to=20.043653 --by=1/D
./cut.sh i far20_dd st/far20_p.rts st/far20_dd.rts --prec=d --weak=110 --iter=12 --cut=1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14

