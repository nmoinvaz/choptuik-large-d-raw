for ell in 0 1; do
  nice -n 10 ~/venv/bin/python -I solver/harmony/nlw/nlw_ss.py count --d 50 --ell $ell --dps 110 --N 700 --re0 0.02 --re1 20 --im 20 | jq -c '{d,ell,count,winding,winding_fine,max_phase_step,ok,N,dps,seconds}'
done
