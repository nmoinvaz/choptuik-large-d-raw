cd ~/Source/out-1328d
A="--prec=q --chord=1e-20 --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --inner=1e-20"
# controls: from the walk's own prediction, nothing left out
cp st/own_20.043653_p.rts st/n_20.043653_p.rts; for d in 20.043653 100; do ./cut.sh z zero_${d}_qd st/n_${d}_p.rts st/x.rts --prec=q --weak=8 --iter=4 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-90; done
# D 20: the prediction moved by 1e-6 in Delta, and with mu's direction left out as well
bin/rtshoot-z resid st/n_20.043653_p.rts | grep Delta
S=1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14; B=1e-14,1e-18,1e-22,1e-30,1e-20
/home/nathan/Source/venv-1274/bin/python scratch/shift_delta.py st/n_20.043653_p.rts st/n_20.043653_d_p.rts 1e-6
./cut.sh z n_20.043653_d_dd st/n_20.043653_d_p.rts st/n_20.043653_d_dd.rts --prec=d --weak=110 --iter=12 --cut=$S
./cut.sh z n_20.043653_d_qd st/n_20.043653_d_dd.rts st/n_20.043653_dq.rts $A --cut=$B
./cut.sh z strong_20.043653_qd st/n_20.043653_d_dd.rts st/x.rts $A --cut=1e-14,1e-18,1e-22 --mutate=strong
