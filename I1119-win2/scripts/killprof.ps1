# stops my profile driver and its python run (command lines naming i1119-run's prof.ps1, prof2.ps1, ks_mem.py or ks_memcols.py), nothing else;
# the driver first, so that it starts no further run; not this script nor the shell that runs it
$mine = Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -ne $PID -and $_.Name -in @("powershell.exe", "python.exe") -and $_.CommandLine -and $_.CommandLine -like "*i1119-run*" -and $_.CommandLine -notlike "*killprof*" -and ($_.CommandLine -like "*prof.ps1*" -or $_.CommandLine -like "*prof2.ps1*" -or $_.CommandLine -like "*ks_mem.py*" -or $_.CommandLine -like "*ks_memcols.py*") }
$mine = @($mine | Sort-Object { if ($_.Name -eq "powershell.exe") { 0 } else { 1 } })
foreach ($p in $mine) { "{0} {1} :: {2}" -f $p.ProcessId, $p.Name, $p.CommandLine.Substring(0, [math]::Min(110, $p.CommandLine.Length)) }
foreach ($p in $mine) { taskkill /T /F /PID $p.ProcessId 2>&1 | Out-Null }
"stopped $($mine.Count)"
