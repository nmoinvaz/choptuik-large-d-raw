# lane48w.sh: D 3.028 after the finer stage at D 9
cd ~/Source/out-rt3low; ~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 1s --timeout 2h s4d9/deep2.log > /dev/null 2>&1; bash lane48.sh
