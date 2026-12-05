# #1220 third test on win2: D 150.0 tail + k* from the chain-started h13 state, 6 threads, BelowNormal through WMI; refuses under 14 GB of commit headroom or when the tail has been started
$dir = 'C:\Users\nathan\Source\i1177-run'
$jl = 'C:\Users\nathan\Source\raw-i1177-win2\I1220-win2\D150.0_chain_rls13\job.log'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 14) { "refuse: commit headroom {0:N1} GB is under 14 GB" -f $head; exit 2 }
if (Select-String -Path $jl -Pattern "^start tail continued" -Quiet) { "refuse: the tail of D 150 has been started"; exit 3 }
if (-not (Test-Path 'C:\Users\nathan\Source\raw-i1177-win2\I1220-win2\D150.0_chain_rls13\rls13\release_ls_h13_D150.0000.npz')) { "refuse: no h13 state"; exit 4 }
$cmd = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; bash /c/Users/nathan/Source/i1177-run/ladder_tail_1220.sh 150.0 146 6 C:/Users/nathan/Source/raw-i1177-win2/I1220-win2/D150.0_chain_rls13 48 25; echo job rc $? $(date -u +%Y-%m-%d_%H:%M:%S) UTC >> /c/Users/nathan/Source/raw-i1177-win2/I1220-win2/D150.0_chain_rls13/job.log" 1>> ' + $dir + '\run_D150tail.out 2>&1'
[IO.File]::WriteAllText("$dir\run_D150tail.cmd", $cmd, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $dir\run_D150tail.cmd"; CurrentDirectory = $dir }
"{0} D 150 tail cmd.exe pid {1} return {2}; commit headroom {3:N1} GB" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue, $head
