# #1220 second test on win2: D <D> from the chain-started jump through h13 (STOP_AFTER=rls13), 4 threads, BelowNormal through WMI. usage: start_1220_rls13.ps1 -Name NAME -D D -State STATE
# (PowerShell variables are case-insensitive: the run folder is $dir, not $d, which would overwrite the parameter $D)
param([string]$Name, [string]$D, [string]$State)
$dir = 'C:\Users\nathan\Source\i1177-run'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 14) { "refuse: commit headroom {0:N1} GB is under 14 GB" -f $head; exit 2 }
if (Test-Path "C:\Users\nathan\Source\raw-i1177-win2\I1220-win2\$Name\job.log") { "refuse: $Name has run"; exit 3 }
$cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; export SRC=' + $State + ' DEG=2 KMAX=23 TRIES=10 STOP_AFTER=rls13 RAWR=C:/Users/nathan/Source/raw-i1177-win2/I1220-win2 RAWB=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2; bash /c/Users/nathan/Source/i1177-run/run_point_deg.sh ' + $D + ' 4 ' + $Name + '" 1>> ' + $dir + '\run_' + $Name + '.out 2>&1'
[IO.File]::WriteAllText("$dir\run_$Name.cmd", $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $dir\run_$Name.cmd"; CurrentDirectory = $dir }
"{0} {1} D {2} cmd.exe pid {3} return {4}; commit headroom {5:N1} GB" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $Name, $D, $r.ProcessId, $r.ReturnValue, $head
