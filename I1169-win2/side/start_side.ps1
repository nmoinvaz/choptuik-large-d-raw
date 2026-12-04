# start_side.ps1: starts the #1169 side job (PR 1174 lu, PR 1179 resample) outside the session at BelowNormal (WMI, as the build and the checks)
$d = 'D:\choptuik-i1098-raw-live\I1169-win2\side'
if (Test-Path "$d\side.done") { "refuse: side.done exists"; exit 3 }
$run = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; cd /d/choptuik-i1098-raw-live/I1169-win2/side && bash run_side.sh" 1>> ' + $d + '\run.out 2>&1' + "`r`n" + 'type nul > ' + $d + '\run.done' + "`r`n"
[IO.File]::WriteAllText("$d\side_run.cmd", $run, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\side_run.cmd"; CurrentDirectory = $d }
"{0} side_run cmd.exe pid {1} return {2}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue
