cd ~/w366q/solver/proof; ulimit -v 4500000
PY="nice -n 10 $HOME/venv/bin/python b1_ustar_E7_check.py"
r() { n="$1"; shift; "$@" > /home/sprite/out366q/o/ctl_$n.log 2>&1; echo "$n exit $?" >> /home/sprite/out366q/o/controls_exit.txt; }
rm -f /home/sprite/out366q/o/controls_exit.txt
r lemmaS $PY lemmaS --eta=/home/sprite/raw/I366-E4-sprite/E7/lemmaS_tight_rp0.139.json,b5_path_review_lemmaS_rp0.139.json
r lemmaS_half $PY lemmaS --mutate=half
r lemmaS_series $PY lemmaS --mutate=series
r cover $PY cover --eta=/home/sprite/raw/I366-E4-sprite/E7/lemmaS_tight_rp0.139.json --panels=/home/sprite/out366q/o/panels_Kf.json --cells=/home/sprite/raw/I366-E4-sprite/E7/chain/cells.json
r cover_box $PY cover --eta=/home/sprite/raw/I366-E4-sprite/E7/lemmaS_tight_rp0.139.json --panels=/home/sprite/out366q/o/panels_box.json --cells=/home/sprite/raw/I366-E4-sprite/E7/chain/cells.json
r cover_leftout $PY cover --mutate=leftout --drop=60 --eta=/home/sprite/raw/I366-E4-sprite/E7/lemmaS_tight_rp0.139.json --panels=/home/sprite/out366q/o/panels_Kf.json --cells=/home/sprite/raw/I366-E4-sprite/E7/chain/cells.json
r cover_swap $PY cover --mutate=swap --panel=250 --eta=/home/sprite/raw/I366-E4-sprite/E7/lemmaS_tight_rp0.139.json --panels=/home/sprite/out366q/o/panels_Kf.json --cells=/home/sprite/raw/I366-E4-sprite/E7/chain/cells.json
r cellsR $PY cellsR --eta=/home/sprite/raw/I366-E4-sprite/E7/lemmaS_tight_rp0.139.json --cells=/home/sprite/raw/I366-E4-sprite/E7/chain/cells.json
r cellsR_shrunk $PY cellsR --eta=/home/sprite/raw/I366-E4-sprite/E7/lemmaS_tight_rp0.139.json --cells=/home/sprite/out366q/o/cells_shrunk07.json
r b7 $PY b7 --dir=/home/sprite/raw/I366-E4-sprite/E7/chain
r b7_xphi $PY b7 --dir=/home/sprite/raw/I366-E4-sprite/E7/chain --mutate=xphi
r flow_smallest $PY flow --assign=rule --mutate=smallest --panel=250 --cellsR=/home/sprite/out366q/o/cellsR_E7.json --cells=/home/sprite/raw/I366-E4-sprite/E7/chain/cells.json --need=/home/sprite/out366q/o/cover_Kf.json --rp=0.139 --ustar=0.01359556 --r1=0.00888 --L0=62.5 --eta=/home/sprite/raw/I366-E4-sprite/E7/lemmaS_tight_rp0.139.json --b5=/home/sprite/raw/I366-E4-sprite/E7/chain/b5_path.json --start=/home/sprite/raw/I366-E4-sprite/E7/chain/b5_start_Kf.json --h8=/home/sprite/raw/I366-E4-sprite/E7/h8.json --rvflow=/home/sprite/raw/I366-E4-sprite/E7/chain/rv_flow.json --rvT=/home/sprite/raw/I366-E4-sprite/E7/chain/rv_T.json
