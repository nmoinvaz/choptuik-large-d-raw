# #1220 on win2: the five cases at 4 threads, BelowNormal through WMI, one at a time; refuses under 14 GB of commit headroom
$d = 'C:\Users\nathan\Source\i1177-run'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 14) { "refuse: commit headroom {0:N1} GB is under 14 GB" -f $head; exit 2 }
if (Test-Path "C:\Users\nathan\Source\raw-i1177-win2\I1220-win2\X_D180.0\job.log") { "refuse: X_D180.0 has run"; exit 3 }
$cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "bash /c/Users/nathan/Source/i1177-run/run_1220_low.sh" 1>> ' + $d + '\run_1220_low.out 2>&1'
[IO.File]::WriteAllText("$d\run_1220_low.cmd", $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\run_1220_low.cmd"; CurrentDirectory = $d }
"{0} #1220 cmd.exe pid {1} return {2}; commit headroom {3:N1} GB" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue, $head
