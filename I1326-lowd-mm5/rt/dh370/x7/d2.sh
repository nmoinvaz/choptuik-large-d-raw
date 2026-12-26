cd ~/Source/out-rt3start/x7; P=~/Source/venv-1326k/bin/python
$P desc.py 8 5.843296 && grep -q "^SOLVED" b_8.log && cp b_8.rts st/8.rts && $P desc.py 7.5 6.32130 1e-7 && grep -q "^SOLVED" b_7.5.log && cp b_7.5.rts st/7.5.rts && $P desc.py 7 6.9085 1e-7
echo "END rc $?"
