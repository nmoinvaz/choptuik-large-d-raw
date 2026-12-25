cd ~/Source/out-1328d; export T=3
# M 48 at D 100 from a start 1e-8 off in Delta, down to the cut 1e-52
./cut.sh z n_100_48m_dd st/n_100_48m_p.rts st/n_100_48m_dd.rts --prec=d --weak=160 --iter=12 --cut=1e-10,1e-14
./cut.sh z n_100_48m_qd st/n_100_48m_dd.rts st/n_100_48m_qd.rts --prec=q --chord=1e-20 --inner=1e-20 --weak=100 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-14,1e-36,1e-40,1e-44,1e-48,1e-52,1e-20 --dirs=log/dirs_n_100_48m.csv
