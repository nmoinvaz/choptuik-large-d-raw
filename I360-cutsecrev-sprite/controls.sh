cd ~/w360cutsecrev/solver/inner_conv
D=~/out360cutsecrev/fresh
OPENBLAS_NUM_THREADS=1 nice -n 10 ~/venv/bin/python nk_cut_second.py verify --centre $D/centre_M9.json --probe 3; echo "plain exit $?"
for m in wshift ainv drop early late; do echo "== $m"; OPENBLAS_NUM_THREADS=1 nice -n 10 ~/venv/bin/python nk_cut_second.py verify --centre $D/centre_M9.json --mutate $m; echo "mutate $m exit $?"; done
for m in tabs farj; do echo "== $m"; OPENBLAS_NUM_THREADS=1 nice -n 10 ~/venv/bin/python nk_cut_second.py verify --centre $D/centre_M9.json --probe 3 --mutate $m; echo "mutate $m exit $?"; done
