cd ~/wac23c/solver/harmony/brownian
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for xm in 1 3; do
  echo "# cmd: python3 ks_det.py build p2_D9.95_xm$xm 9.95 2 --prec=150 --X=14 --xm=$xm --steptol=99 --zA=3363171.036274908338064744,1.99999999995164582902291931224 --out=/home/sprite/outac23c/tables_d2"
  nice -n 10 python3 ks_det.py build p2_D9.95_xm$xm 9.95 2 --prec=150 --X=14 --xm=$xm --steptol=99 --zA=3363171.036274908338064744,1.99999999995164582902291931224 --out=/home/sprite/outac23c/tables_d2
done
cp /home/sprite/outac23c/eig2/p2_D9.95.json /home/sprite/outac23c/tables_d2/p2_D9.95_xm2.json
echo "# cmd: python3 ks_det.py check p2_D9.95_xm2.json p2_D9.95_xm1.json p2_D9.95_xm3.json --acb=128 --range=-0.5,3   (all steptol 99)"
nice -n 10 python3 ks_det.py check /home/sprite/outac23c/tables_d2/p2_D9.95_xm2.json /home/sprite/outac23c/tables_d2/p2_D9.95_xm1.json /home/sprite/outac23c/tables_d2/p2_D9.95_xm3.json --acb=128 --range=-0.5,3
echo "exit code $?"
