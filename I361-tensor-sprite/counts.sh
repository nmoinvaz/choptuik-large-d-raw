cd ~/wtensor/solver/inner_conv
S=$HOME/outtensor/states
run() { nice -n 10 ~/venv/bin/python mode_tensor.py count "$@" --states=$S; echo "exit $? : count $*"; }
run 0 inf --parity=odd --want=1
run 0 inf --parity=odd --want=2
run 0 200 --parity=odd --want=1
run 0 inf --solution=second --parity=odd --want=2
run 2 inf --want=0
run 2 200 --want=0
run 2 1114 --want=0
run 3 inf --solution=second --want=0
run 20 200 --want=0
run 1 200 --want=0
