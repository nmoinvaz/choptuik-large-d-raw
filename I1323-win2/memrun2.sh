export PYTHONUTF8=1 HP_HORIZON_RELAXED=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; Q=D:/choptuik-count-out/mem_probe.py; L=/d/choptuik-count-out/lad23
A=$(ls $L/release_ls_h*_D8000.0000.npz | sed 's#^/d/#D:/#'); B=$(ls $L/release_ls_h*_D4628.0000.npz | sed 's#^/d/#D:/#')
$P $Q $A 12 2.0003786 & $P $Q $B 2 2.0006539 & wait; echo MEM2-END
