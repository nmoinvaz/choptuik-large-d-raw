param($D,$pts,$kf)
$o="C:\Users\nathan\Source\out-1326c"; $py="C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe"
$env:OPENBLAS_NUM_THREADS="1"; $env:OMP_NUM_THREADS="1"
$i=0; $ps=@()
foreach($pt in $pts.Split(";")){ $i++
 $p=Start-Process $py -ArgumentList "-u","second_low.py","precision","$o\states\formA_D$D.npz","--kf=$kf","--pts=$pt","--prec=320","--out=$o\data\prec\prec_D${D}_$i.json" -RedirectStandardOutput "$o\logs\prec_D${D}_$i.log" -RedirectStandardError "$o\logs\prec_D${D}_$i.err" -PassThru -WindowStyle Hidden -WorkingDirectory "C:\Users\nathan\Source\choptuik-1326c\hp"
 $p.PriorityClass='Idle'; $ps+=$p }
$ps | % { $_.WaitForExit(); "$($_.Id) exit $($_.ExitCode)" }
