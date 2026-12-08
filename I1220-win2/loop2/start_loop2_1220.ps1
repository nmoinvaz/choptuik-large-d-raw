# #1220 follow-up on win2 (t3b): start loop2_1220.sh at BelowNormal through WMI (it outlives any session); its children inherit the priority.
# start_loop2_1220.ps1 pilot  -> d_list_pilot.txt, one lane;  start_loop2_1220.ps1 main -> d_list.txt, two lanes (the D of the pilot is skipped, its claim exists).
param([Parameter(Mandatory = $true)][ValidateSet('pilot', 'main')][string]$Tag)
$dir = 'C:\Users\nathan\Source\raw-i1177-win2\I1220-win2\loop2'
$cmdf = "$dir\start_$Tag.cmd"
if (Test-Path $cmdf) { "refuse: $cmdf exists (the $Tag run has started before)"; exit 3 }
if ($Tag -eq 'pilot') { $env1 = 'set DLIST=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2/loop2/d_list_pilot.txt'; $lanes = '1' }
else { $env1 = 'set DLIST=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2/loop2/d_list.txt'; $lanes = '2' }
$cmd = '@echo off' + "`r`n" + $env1 + "`r`n" + "set LANES=$lanes" + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "bash /c/Users/nathan/Source/raw-i1177-win2/I1220-win2/loop2/loop2_1220.sh" 1>> ' + $dir + "\loop2_$Tag.out 2>&1"
[IO.File]::WriteAllText($cmdf, $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $cmdf"; CurrentDirectory = $dir }
"{0} loop2 $Tag cmd.exe pid {1} return {2}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue
