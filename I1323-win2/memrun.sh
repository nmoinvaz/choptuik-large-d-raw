export PYTHONUTF8=1 HP_HORIZON_RELAXED=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; L=D:/choptuik-count-out/lad23; Q=D:/choptuik-count-out/mem_probe.py
A=$(ls /d/choptuik-count-out/lad23/release_ls_h*_D1291.0000.npz | sed 's#^/d/#D:/#'); B=$(ls /d/choptuik-count-out/lad23/release_ls_h*_D2828.0000.npz | sed 's#^/d/#D:/#')
$P $Q $A 13 2.0023321
$P $Q $A 5 2.0023321 & $P $Q $B 5 2.0010687 & wait; echo MEM-END
