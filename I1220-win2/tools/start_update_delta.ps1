# #1220 table branch: hp/update_delta.py on the pinned raw tree, BelowNormal through WMI, output to a log file in the scratchpad
$dir = 'C:\Users\nathan\Source\i1177-run'
$log = 'C:\Users\nathan\AppData\Local\Temp\claude\523dfab21076911b\1a0c5d8e-d913-46b1-bc96-29cee8f668ec\scratchpad\update_delta_below216.log'
$cmd = '@echo off' + "`r`n" + 'set PYTHONUTF8=1' + "`r`n" + 'set PYTHONDONTWRITEBYTECODE=1' + "`r`n" + 'cd /d D:\choptuik-i1178g\hp' + "`r`n" + 'start "" /wait /belownormal /b C:\Users\nathan\Source\venv-i1167fa\Scripts\python.exe update_delta.py C:\Users\nathan\Source\raw-pinned-i1177 1> ' + $log + ' 2>&1' + "`r`n" + 'echo update_delta rc %errorlevel% >> ' + $log
[IO.File]::WriteAllText("$dir\run_update_delta.cmd", $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $dir\run_update_delta.cmd"; CurrentDirectory = $dir }
"{0} update_delta pid {1} return {2}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue
