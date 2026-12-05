# start_i1177.ps1: the two held-out points of #1177's rerun, 3 threads each, through WMI at BelowNormal (outside the calling terminal)
$d = 'C:\Users\nathan\Source\i1177-run'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 40) { "refuse: commit headroom {0:N1} GB is under 40 GB" -f $head; exit 2 }
foreach ($pt in '259.903', '259.0') {
  if (Test-Path "C:\Users\nathan\Source\raw-i1177-win2\I1177-win2\rerun\D$pt\job.log") { "refuse: the job.log of D $pt exists"; exit 3 }
}
foreach ($pt in '259.903', '259.0') {
  $cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; bash /c/Users/nathan/Source/i1177-run/run_point_win2.sh ' + $pt + ' 3" 1>> ' + $d + '\run_' + $pt + '.out 2>&1'
  [IO.File]::WriteAllText("$d\run_$pt.cmd", $cmd, [Text.Encoding]::ASCII)
  $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\run_$pt.cmd"; CurrentDirectory = $d }
  "{0} D {1} cmd.exe pid {2} return {3}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $pt, $r.ProcessId, $r.ReturnValue
}
"commit headroom {0:N1} GB" -f $head
