cd ~/Source/out-1328d
./checks2.sh x n 100 p 24 48 0
./checks2.sh x n 20.043653 p
./cut.sh x n_20.043653_m_qd st/n_20.043653_p_dd.rts st/n_20.043653_m_qd.rts --prec=q --chord=1e-20 --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-14,1e-17,1e-20,1e-24 --mutate=strong
./cut.sh x d100_mapped_qd st/d100_dd.rts st/d100_mapped_qd.rts --prec=q --chord=1e-20 --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-10,1e-14,1e-17,1e-20,1e-23,1e-26,1e-30,1e-34,1e-36,1e-20 --dirs=log/dirs_d100_mapped.csv
