D=$1; source ~/Source/venv-1326m/bin/activate; cd ~/Source/out-1326m/degsel
export PYTHONPATH=$HOME/Source/choptuik-1326m/hp HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
ST="$(cat ../states10.txt),$HOME/Source/out-1326m/walk3/D220/release_ls_h13_D220.0000.npz"
mkdir -p D$D
for d in 5 7; do
  nice -n 19 python3 $HOME/Source/choptuik-1326m/hp/second_walk.py $HOME/Source/in-1326m/inputs/second.json D$D/g$d.npz --D=$D --states=$ST --deg=$d --plain=1 | cut -c1-200
done
nice -n 19 python3 ../startF.py D$D/g5.npz D$D/g7.npz
