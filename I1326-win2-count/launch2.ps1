param([string]$Name, [string]$ArgLine, [string]$Cwd = "C:\Users\nathan\Source\choptuik-1326c\hp")
$py = "C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe"
$log = "C:\Users\nathan\Source\out-1326c\logs\$Name.log"
$bat = "C:\Users\nathan\Source\out-1326c\logs\$Name.cmd"
@("@echo off", "set OPENBLAS_NUM_THREADS=1", "set OMP_NUM_THREADS=1", "set RAYON_NUM_THREADS=1", "set PYTHONUNBUFFERED=1",
  "cd /d $Cwd", "`"$py`" -u $ArgLine > `"$log`" 2>&1", "echo exit %errorlevel% >> `"$log`"") | Set-Content -Encoding ascii $bat
$p = Start-Process -FilePath "cmd.exe" -ArgumentList "/c", "`"$bat`"" -PassThru -WindowStyle Hidden
$p.PriorityClass = 'Idle'
"$Name pid $($p.Id)"
