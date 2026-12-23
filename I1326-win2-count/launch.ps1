param([string]$Name, [string]$ArgLine, [string]$Cwd = "C:\Users\nathan\Source\choptuik-1326c\hp")
$env:OPENBLAS_NUM_THREADS = "1"; $env:OMP_NUM_THREADS = "1"; $env:RAYON_NUM_THREADS = "1"; $env:PYTHONUNBUFFERED = "1"
$py = "C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe"
$log = "C:\Users\nathan\Source\out-1326c\logs\$Name.log"
$p = Start-Process -FilePath $py -ArgumentList $ArgLine -WorkingDirectory $Cwd -RedirectStandardOutput $log -RedirectStandardError "$log.err" -PassThru -WindowStyle Hidden
$p.PriorityClass = 'Idle'
"$Name pid $($p.Id)"
