# the two sv.py waiters of #1177's rerun, through WMI at BelowNormal (outside the calling terminal): each waits for its solve's "job rc 0"
$d = 'C:\Users\nathan\Source\i1177-run'
foreach ($pt in '259.903', '259.0') {
  $cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "bash /c/Users/nathan/Source/i1177-run/sv_after.sh ' + $pt + '" 1>> ' + $d + '\sv_after_' + $pt + '.out 2>&1'
  [IO.File]::WriteAllText("$d\sv_after_$pt.cmd", $cmd, [Text.Encoding]::ASCII)
  $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\sv_after_$pt.cmd"; CurrentDirectory = $d }
  "{0} D {1} waiter cmd.exe pid {2} return {3}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $pt, $r.ProcessId, $r.ReturnValue
}
