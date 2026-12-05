# #1220 on win2: a full point (the whole pipeline, no STOP_AFTER) into I1220-win2/<Name>, BelowNormal through WMI. usage: start_1220_full.ps1 -Name NAME -Dval D -Src SRC -Threads N
# (PowerShell variables are case-insensitive: the parameter is $Dval, the run folder $dir)
param([string]$Name, [string]$Dval, [string]$Src, [int]$Threads = 6, [string]$Kmax = "25")
$dir = 'C:\Users\nathan\Source\i1177-run'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 14) { "refuse: commit headroom {0:N1} GB is under 14 GB" -f $head; exit 2 }
if (Test-Path "C:\Users\nathan\Source\raw-i1177-win2\I1220-win2\$Name\job.log") { "refuse: $Name has run"; exit 3 }
$cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; export SRC=' + $Src + ' DEG=2 KMAX=' + $Kmax + ' TRIES=10 RAWR=C:/Users/nathan/Source/raw-i1177-win2/I1220-win2 RAWB=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2; bash /c/Users/nathan/Source/i1177-run/run_point_deg.sh ' + $Dval + ' ' + $Threads + ' ' + $Name + '" 1>> ' + $dir + '\run_' + $Name + '.out 2>&1'
[IO.File]::WriteAllText("$dir\run_$Name.cmd", $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $dir\run_$Name.cmd"; CurrentDirectory = $dir }
"{0} {1} D {2} threads {3} cmd.exe pid {4} return {5}; commit headroom {6:N1} GB" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $Name, $Dval, $Threads, $r.ProcessId, $r.ReturnValue, $head
