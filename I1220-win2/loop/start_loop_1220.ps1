# #1220 on win2: start loop_1220.sh once at BelowNormal through WMI (it outlives any session); its children inherit the priority
$dir = 'C:\Users\nathan\Source\raw-i1177-win2\I1220-win2\loop'
if (Test-Path "$dir\run.log") { "refuse: $dir\run.log exists (the loop has started before)"; exit 3 }
$cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "bash /c/Users/nathan/Source/raw-i1177-win2/I1220-win2/loop/loop_1220.sh" 1>> ' + $dir + '\loop.out 2>&1'
[IO.File]::WriteAllText("$dir\start_loop.cmd", $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $dir\start_loop.cmd"; CurrentDirectory = $dir }
"{0} loop_1220 cmd.exe pid {1} return {2}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue
