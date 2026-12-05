# start_d100000_hats.ps1 [-DryRun] [-Restart]: arms the hats takeover of D 100000's running tail (#1161) at once, so that it goes
# on with no session at the h13 boundary. Like start_d100000_tail.ps1 (Win32_Process.Create, outside any terminal), one .cmd:
#   d100000_hats.cmd   bash d100000_hats_win2.sh (raw I1161-mm5/hats/win2, blob 8636da0a2adfecd452bfc869496bc1cc13c819c2) at NORMAL priority, THREADS=5,
#                      HATS_K=15,17, output to hats_driver.log; tail.done only when the script ended the tail (hats.took_over).
# Before it launches anything the script runs d100000_hats_win2.sh with HATS_DRY=1: it fetches and blob-checks the tools, makes
# the hats state from the tail's own start state with the real far rows and checks it independently, and walks the running tail's
# process chain with kill_tail.ps1 without ending it. A non-zero return refuses the arming. Run it with -DryRun first (it does the
# same, writes the .cmd, prints it and launches nothing). The tail must be running (the walk needs its python), and its h15 must
# not have a record yet.
param([switch]$DryRun, [switch]$Restart)
$d = 'D:\choptuik-i1098-raw-live\I1098-win2\ladder\D100000'
$dm = 'D:/choptuik-i1098-raw-live/I1098-win2/ladder/D100000'
$bm = '/d/choptuik-i1098-raw-live/I1098-win2/ladder/D100000'
$bash = 'C:\Program Files\Git\bin\bash.exe'
if ((Test-Path "$d\hats_driver.log") -and -not $Restart) { 'refuse: hats_driver.log exists (a re-arming needs -Restart)'; exit 3 }
if (Test-Path "$d\hats.took_over") { 'refuse: hats.took_over exists, the takeover has happened'; exit 3 }
& $bash -c "git -C /d/choptuik-i1098-raw-live fetch -q origin && git -C /d/choptuik-i1098-raw-live show origin/main:I1161-mm5/hats/win2/d100000_hats_win2.sh > $bm/d100000_hats_win2.sh"
$h = (& $bash -c "git -C /d/choptuik-i1098-raw-live hash-object --no-filters $bm/d100000_hats_win2.sh").Trim()
if ($h -ne '8636da0a2adfecd452bfc869496bc1cc13c819c2') { "refuse: d100000_hats_win2.sh blob $h"; exit 4 }
$vars = 'export PATH=/usr/bin:/bin:/mingw64/bin:$PATH HP=C:/Users/nathan/Source/choptuik-nk/hp SITE=C:/Users/nathan/Source/site_d100k PY=C:/Users/nathan/Source/venv-i1098/Scripts/python.exe THREADS=5 HATS_K=15,17'
& $bash -c "$vars HATS_DRY=1; cd $bm && bash d100000_hats_win2.sh $dm"
$rc = $LASTEXITCODE
if (Test-Path "$d\hats\hats.log") { Get-Content "$d\hats\hats.log" | Select-Object -Last 6 }
if ($rc -ne 0) { "refuse: the launch checks return $rc (hats\launch_patch.log, launch_check.log, launch_walk.log)"; exit 5 }
$hats = '@echo off' + "`r`n" + 'start "" /wait /b "C:\Program Files\Git\bin\bash.exe" -c "' + $vars + '; cd @BM@ && bash d100000_hats_win2.sh @DM@" 1>> @D@\hats_driver.log 2>&1' + "`r`n" + 'if exist @D@\hats.took_over type nul > @D@\tail.done' + "`r`n"
$txt = $hats.Replace('@D@', $d).Replace('@DM@', $dm).Replace('@BM@', $bm)
[IO.File]::WriteAllText("$d\d100000_hats.cmd", $txt, [Text.Encoding]::ASCII)
"{0} launch checks passed, d100000_hats.cmd written" -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')
if ($DryRun) { Get-Content "$d\d100000_hats.cmd"; 'DryRun: nothing launched'; exit 0 }
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\d100000_hats.cmd"; CurrentDirectory = $d }
"{0} d100000_hats cmd.exe pid {1} return {2}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue
