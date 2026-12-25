cd ~/Source/out-1328d
export E=1e-8 X=--inner=1e-20
B=1e-14,1e-18,1e-22,1e-30,1e-36
L=$B,1e-20 ./checks5.sh z n 20.043653 p 0
./cut.sh z n_20.043653_m_qd st/n_20.043653_p_dd.rts st/n_20.043653_m_qd.rts --prec=q --chord=1e-20 --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-14,1e-18,1e-22 --mutate=strong
export S=1e-3,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14 L=$B,1e-40,1e-44,1e-48,1e-52,1e-55,1e-20
./checks5.sh z n 100 p 0 48 24
