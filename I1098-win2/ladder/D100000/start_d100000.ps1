# start_d100000.ps1 [-DryRun] [-Restart]: starts the D 100000 job (#1098) on the coordinator's word only. Refuses below 70 GB of commit headroom.
# Through WMI (Win32_Process.Create, outside the calling terminal; parent chain bash <- cmd <- WmiPrvSE), three .cmd files written here:
#   d100000_driver.cmd   bash d100000_win2.sh at NORMAL priority, HP SITE PY THREADS=8 exported, output to driver.log; job.done when bash returns
#   d100000_mem.cmd      mem_watch.ps1 (alert-only sampler, once a minute, mem.log) at BelowNormal
#   d100000_push.cmd     push_ladder_win.sh (blob 7a48197b: pushes this folder at once and at each change of run.log, exit_codes.txt or the
#                        state files, every 2 min, until job.done or 600 h) at BelowNormal
# PATH is /usr/bin:/bin:/mingw64/bin followed by the inherited PATH (the driver's crun needs taskkill from System32).
param([switch]$DryRun, [switch]$Restart)
$d = 'D:\choptuik-i1098-raw-live\I1098-win2\ladder\D100000'
$dm = 'D:/choptuik-i1098-raw-live/I1098-win2/ladder/D100000'
$bm = '/d/choptuik-i1098-raw-live/I1098-win2/ladder/D100000'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 70) { "refuse: commit headroom {0:N1} GB is under 70 GB" -f $head; exit 2 }
if ((Test-Path "$d\driver.log") -and -not $Restart) { "refuse: driver.log exists (a restart needs -Restart)"; exit 3 }
foreach ($p in 'C:\Users\nathan\Source\choptuik-nk\hp\form_s.py', 'C:\Users\nathan\Source\site_d100k\multidouble\__init__.py', 'C:\Users\nathan\Source\venv-i1098\Scripts\python.exe', "$d\d100000_win2.sh", "$d\mem_watch.ps1") {
  if (-not (Test-Path $p)) { "refuse: missing $p"; exit 4 }
}
$driver = '@echo off' + "`r`n" + 'start "" /wait /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH HP=C:/Users/nathan/Source/choptuik-nk/hp SITE=C:/Users/nathan/Source/site_d100k PY=C:/Users/nathan/Source/venv-i1098/Scripts/python.exe THREADS=8; cd @BM@ && bash d100000_win2.sh @DM@" 1>> @D@\driver.log 2>&1' + "`r`n" + 'type nul > @D@\job.done' + "`r`n"
$mem = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b powershell -NoProfile -File @D@\mem_watch.ps1 -Out @D@ 1>> @D@\mem_watch.stdout 2>&1' + "`r`n"
$push = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH PY=/c/Users/nathan/Source/venv-i1098/Scripts/python.exe; bash /d/choptuik-i1098-raw-live/I1098-mac-a/tools/win2/push_ladder_win.sh 600 @DM@/job.done @BM@:I1098-win2/ladder/D100000" 1>> @D@\pusher.log 2>&1' + "`r`n"
foreach ($x in @(@('d100000_mem', $mem), @('d100000_driver', $driver), @('d100000_push', $push))) {
  $txt = $x[1].Replace('@D@', $d).Replace('@DM@', $dm).Replace('@BM@', $bm)
  [IO.File]::WriteAllText("$d\$($x[0]).cmd", $txt, [Text.Encoding]::ASCII)
}
"{0} headroom {1:N1} GB: .cmd files written" -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss'), $head
if ($DryRun) { "DryRun: nothing launched"; exit 0 }
foreach ($n in 'd100000_mem', 'd100000_driver', 'd100000_push') {
  $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\$n.cmd"; CurrentDirectory = $d }
  "{0} {1} cmd.exe pid {2} return {3}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $n, $r.ProcessId, $r.ReturnValue
}
