cd ~/Source/out-1328d
A="--prec=q --chord=1e-20 --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --inner=1e-20"
B=1e-10,1e-14,1e-18,1e-22,1e-30,1e-36,1e-40,1e-44,1e-48
./cut.sh z n_100_low_qd st/n_100_qd.rts st/n_100_low.rts $A --cut=1e-48,1e-52,1e-55,1e-20 --dirs=log/dirs_n_100_low.csv
./cut.sh z n_100_d_qd st/n_100_d_p.rts st/n_100_d.rts $A --cut=$B,1e-20 --dirs=log/dirs_n_100_d.csv
./cut.sh z n_100_p_dd st/n_100_qd.rts st/n_100_p_dd.rts --prec=d --weak=110 --iter=12 --cut=1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14 --perturb=1e-6
./cut.sh z n_100_p_qd st/n_100_p_dd.rts st/n_100_pq.rts $A --cut=$B,1e-52,1e-55,1e-20 --dirs=log/dirs_n_100_pq.csv
