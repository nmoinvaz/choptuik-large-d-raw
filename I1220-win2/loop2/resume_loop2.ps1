# Resume loop2 after the 2026-12-09 04:33 UTC reboot: the interrupted D 204.0 and 201.0 are moved aside, then the loop starts again.
$b = 'C:\Users\nathan\Source\raw-i1177-win2\I1220-win2'
$k = Join-Path $b 'killed_20261209'
New-Item -ItemType Directory -Force -Path $k, (Join-Path $b 'loop2\claim_killed') | Out-Null
foreach ($n in 'X_D204.0', 'D204.0_chain', 'X_D201.0', 'D201.0_chain') { Move-Item (Join-Path $b $n) $k }
foreach ($n in 'D204.0', 'D201.0') { Move-Item (Join-Path $b "loop2\claim\$n") (Join-Path $b 'loop2\claim_killed') }
$dir = Join-Path $b 'loop2'
$cmdf = "$dir\start_resume.cmd"
if (Test-Path $cmdf) { "refuse: $cmdf exists"; exit 3 }
$cmd = '@echo off' + "`r`n" + 'set DLIST=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2/loop2/d_list.txt' + "`r`n" + 'set LANES=2' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "bash /c/Users/nathan/Source/raw-i1177-win2/I1220-win2/loop2/loop2_1220.sh" 1>> C:\Users\nathan\Source\raw-i1177-win2\I1220-win2\loop2\loop2_resume.out 2>&1'
[IO.File]::WriteAllText($cmdf, $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $cmdf"; CurrentDirectory = $dir }
"{0} loop2 resume cmd.exe pid {1} return {2}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue
Get-ChildItem $k | Select-Object -ExpandProperty Name
