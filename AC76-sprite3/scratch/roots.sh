for pair in 5:4.37 6:3.395 7:3.0 8:2.782 9:2.643 10:2.546 11:2.475 12:2.420; do
  d=${pair%%:*}; g=${pair##*:}
  nice -n 10 ~/venv/bin/python -I solver/harmony/nlw/nlw_ss.py root --d $d --ell 0 --guess $g --dps 50 --N 400 | jq -c '{d,ell,lam,N,dps}'
  nice -n 10 ~/venv/bin/python -I solver/harmony/nlw/nlw_ss.py root --d $d --ell 0 --guess 0.9 --dps 50 --N 400 | jq -c '{d,ell,lam_timetransl:.lam}'
done
