# #1177 below D 216, step 2 (degree-2 chain): D 196.0 on win2, 6 threads (the later step that measures the scaling), BelowNormal through WMI, KMAX 23
$d = 'C:\Users\nathan\Source\i1177-run'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 14) { "refuse: commit headroom {0:N1} GB is under 14 GB" -f $head; exit 2 }
if (Test-Path "C:\Users\nathan\Source\raw-i1177-win2\I1177-win2\below216\D196.0\job.log") { "refuse: the job.log of D 196.0 exists"; exit 3 }
$in = 'C:/Users/nathan/Source/i1177-run/inputs_m32/'
$src = $in + 'release_ls_h13_D206.0000.npz,' + $in + 'release_ls_h13_D216.1312.npz,' + $in + 'release_ls_h13_D228.1312.npz'
$cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; export SRC=' + $src + ' DEG=2 KMAX=23 TRIES=10; bash /c/Users/nathan/Source/i1177-run/run_point_deg.sh 196.0 6 D196.0" 1>> ' + $d + '\run_D196b.out 2>&1'
[IO.File]::WriteAllText("$d\run_D196b.cmd", $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\run_D196b.cmd"; CurrentDirectory = $d }
"{0} D 196.0 cmd.exe pid {1} return {2}; commit headroom {3:N1} GB" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue, $head
