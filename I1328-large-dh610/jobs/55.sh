cd ~/Source/out-1328d
A="--prec=q --chord=1e-20 --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --inner=1e-20"
B=1e-10,1e-14,1e-18,1e-22,1e-30,1e-36,1e-40,1e-44,1e-48,1e-52,1e-55,1e-20
S=1e-3,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14
./cut.sh z n_100_e_dd st/n_100_e_p.rts st/n_100_e_dd.rts --prec=d --weak=110 --iter=12 --cut=$S
./cut.sh z n_100_e_qd st/n_100_e_dd.rts st/n_100_eq.rts $A --cut=$B --dirs=log/dirs_n_100_eq.csv
