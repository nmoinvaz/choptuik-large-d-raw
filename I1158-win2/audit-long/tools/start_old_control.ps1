# start_old_control.ps1: starts run_old_control.sh through WMI at BelowNormal (the old-code control of the #1158 audit batch).
$d = 'D:\choptuik-i1098-raw-live\I1158-win2\audit-long'
$os = Get-CimInstance Win32_OperatingSystem; $head = $os.FreeVirtualMemory / 1MB
if ($head -lt 30) { "refuse: commit headroom {0:N1} GB is under 30 GB" -f $head; exit 2 }
if (Test-Path "$d\old_control.done") { "refuse: old_control.done exists"; exit 3 }
$txt = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH JOBS=4; cd /d/choptuik-i1098-raw-live/I1158-win2/audit-long/tools && bash run_old_control.sh" 1>> ' + "$d\old_control.out 2>&1`r`n"
[IO.File]::WriteAllText("$d\tools\old_control.cmd", $txt, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\tools\old_control.cmd"; CurrentDirectory = $d }
"{0} old_control cmd.exe pid {1} return {2}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue
