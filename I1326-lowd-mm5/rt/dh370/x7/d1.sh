cd ~/Source/out-rt3start/x7; ~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 1s --timeout 20m k_11.log > /dev/null 2>&1
P=~/Source/venv-1326k/bin/python
$P desc.py 8.5 5.4476156 && cp b_8.5.rts st/8.5.rts && $P desc.py 8 5.843296 && cp b_8.rts st/8.rts && $P desc.py 7.5 6.32130 1e-7 && cp b_7.5.rts st/7.5.rts && $P desc.py 7 6.9085 1e-7
echo "END rc $?"
