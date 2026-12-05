# #1177 below D 216, step 0: BelowNormal through WMI (outside the calling terminal)
$d = 'C:\Users\nathan\Source\i1177-run'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 14) { "refuse: commit headroom {0:N1} GB is under 14 GB" -f $head; exit 2 }
if (Test-Path "C:\Users\nathan\Source\raw-i1177-win2\I1177-win2\below216\step0_P3_deg2\job.log") { "refuse: step 0 has run"; exit 3 }
$cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "bash /c/Users/nathan/Source/i1177-run/step0_deg.sh" 1>> ' + $d + '\step0.out 2>&1'
[IO.File]::WriteAllText("$d\run_step0.cmd", $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\run_step0.cmd"; CurrentDirectory = $d }
"{0} step 0 cmd.exe pid {1} return {2}; headroom {3:N1} GB" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue, $head
