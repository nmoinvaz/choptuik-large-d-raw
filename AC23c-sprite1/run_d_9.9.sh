cd ~/wac23c/solver/harmony/brownian
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for xm in 1 3; do
  echo "# cmd: python3 ks_det.py build p2_D9.9_xm$xm 9.9 2 --prec=150 --X=14 --xm=$xm --steptol=92 --zA=172599.6344993152105107727,1.99999998583296750461846293928 --out=/home/sprite/outac23c/tables_d3"
  nice -n 10 python3 ks_det.py build p2_D9.9_xm$xm 9.9 2 --prec=150 --X=14 --xm=$xm --steptol=92 --zA=172599.6344993152105107727,1.99999998583296750461846293928 --out=/home/sprite/outac23c/tables_d3
done
cp /home/sprite/outac23c/eig2/p2_D9.9.json /home/sprite/outac23c/tables_d3/p2_D9.9_xm2.json
echo "# cmd: python3 ks_det.py check p2_D9.9_xm2.json p2_D9.9_xm1.json p2_D9.9_xm3.json --acb=128 --range=-0.5,3   (all steptol 92)"
nice -n 10 python3 ks_det.py check /home/sprite/outac23c/tables_d3/p2_D9.9_xm2.json /home/sprite/outac23c/tables_d3/p2_D9.9_xm1.json /home/sprite/outac23c/tables_d3/p2_D9.9_xm3.json --acb=128 --range=-0.5,3
echo "exit code $?"
