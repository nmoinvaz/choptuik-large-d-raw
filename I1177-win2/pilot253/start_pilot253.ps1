# the #1177 step-3 pilot at D 253.06821491606533 on win2: 3 threads, BelowNormal through WMI (outside the calling terminal)
$d = 'C:\Users\nathan\Source\i1177-run'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 40) { "refuse: commit headroom {0:N1} GB is under 40 GB" -f $head; exit 2 }
$pt = '253.06821491606533'
if (Test-Path "C:\Users\nathan\Source\raw-i1177-win2\I1177-win2\pilot253\D$pt\job.log") { "refuse: the job.log of D $pt exists"; exit 3 }
$in = 'C:/Users/nathan/Source/i1177-run/inputs_m32/'
$src = $in + 'D250_h31.npz,' + $in + 'release_ls_h13_D255.0550.npz,' + $in + 'release_ls_h13_D258.0680.npz'
$cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; export SRC=' + $src + ' RAWR=C:/Users/nathan/Source/raw-i1177-win2/I1177-win2/pilot253 RAWB=/c/Users/nathan/Source/raw-i1177-win2/I1177-win2/pilot253; bash /c/Users/nathan/Source/i1177-run/run_point_win2.sh ' + $pt + ' 3" 1>> ' + $d + '\run_pilot253.out 2>&1'
[IO.File]::WriteAllText("$d\run_pilot253.cmd", $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\run_pilot253.cmd"; CurrentDirectory = $d }
"{0} D {1} cmd.exe pid {2} return {3}; commit headroom {4:N1} GB" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $pt, $r.ProcessId, $r.ReturnValue, $head
