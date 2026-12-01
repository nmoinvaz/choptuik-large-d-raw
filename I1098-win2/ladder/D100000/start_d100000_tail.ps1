# start_d100000_tail.ps1 [-DryRun] [-Restart]: arms D 100000's M 48 tail and k* stage (#1098) at once, so the run goes on
# after h13 at M 32 with no session to start it. Through WMI (Win32_Process.Create, outside any terminal), two .cmd files
# written here:
#   d100000_tail.cmd      bash d100000_tail_win2.sh (raw 89d9c4a53, blob 9305a3a8) at NORMAL priority, THREADS=5,
#                         output to tail_driver.log; tail.done when bash returns. The script waits for job.done itself.
#   d100000_tailpush.cmd  waits for job.done and 10 min more (the first pusher's last push), then push_ladder_win.sh
#                         until tail.done or 800 h, at BelowNormal.
# mem_watch.ps1 keeps sampling until mem_watch.stop exists, so it covers the tail too.
param([switch]$DryRun, [switch]$Restart)
$d = 'D:\choptuik-i1098-raw-live\I1098-win2\ladder\D100000'
$dm = 'D:/choptuik-i1098-raw-live/I1098-win2/ladder/D100000'
$bm = '/d/choptuik-i1098-raw-live/I1098-win2/ladder/D100000'
$bash = 'C:\Program Files\Git\bin\bash.exe'
if ((Test-Path "$d\tail_driver.log") -and -not $Restart) { "refuse: tail_driver.log exists (a restart needs -Restart)"; exit 3 }
& $bash -c "git -C /d/choptuik-i1098-raw-live fetch -q origin && git -C /d/choptuik-i1098-raw-live show 89d9c4a53:I1098-mac-a/tools/d100000_tail_win2.sh > $bm/d100000_tail_win2.sh"
$h = (& $bash -c "git -C /d/choptuik-i1098-raw-live hash-object --no-filters $bm/d100000_tail_win2.sh").Trim()
if ($h -ne '9305a3a809306b5df1200743dfc5a6ded3057bef') { "refuse: d100000_tail_win2.sh blob $h"; exit 4 }
$tail = '@echo off' + "`r`n" + 'start "" /wait /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH HP=C:/Users/nathan/Source/choptuik-nk/hp SITE=C:/Users/nathan/Source/site_d100k PY=C:/Users/nathan/Source/venv-i1098/Scripts/python.exe THREADS=5; cd @BM@ && bash d100000_tail_win2.sh @DM@" 1>> @D@\tail_driver.log 2>&1' + "`r`n" + 'type nul > @D@\tail.done' + "`r`n"
$push = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH PY=/c/Users/nathan/Source/venv-i1098/Scripts/python.exe; while [ ! -f @BM@/job.done ]; do sleep 600; done; sleep 600; bash /d/choptuik-i1098-raw-live/I1098-mac-a/tools/win2/push_ladder_win.sh 800 @DM@/tail.done @BM@:I1098-win2/ladder/D100000" 1>> @D@\tail_pusher.log 2>&1' + "`r`n"
foreach ($x in @(@('d100000_tail', $tail), @('d100000_tailpush', $push))) {
  $txt = $x[1].Replace('@D@', $d).Replace('@DM@', $dm).Replace('@BM@', $bm)
  [IO.File]::WriteAllText("$d\$($x[0]).cmd", $txt, [Text.Encoding]::ASCII)
}
"{0} script blob ok, .cmd files written" -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')
if ($DryRun) { Get-Content "$d\d100000_tail.cmd", "$d\d100000_tailpush.cmd"; "DryRun: nothing launched"; exit 0 }
foreach ($n in 'd100000_tail', 'd100000_tailpush') {
  $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\$n.cmd"; CurrentDirectory = $d }
  "{0} {1} cmd.exe pid {2} return {3}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $n, $r.ProcessId, $r.ReturnValue
}
