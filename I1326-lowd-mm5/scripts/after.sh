# after.sh: bench4 once j2 has ended, so that the two do not share the thread allowance
$HOME/.local/bin/wait-arriba log --pattern "^END" --existing --interval 5s --timeout 40m $HOME/Source/out-rt3low/j48/j2.log > wait.log 2>&1 || exit 1
bash bench4.sh
