# start_d100000_resume.ps1 [-DryRun]: starts D 100000's resumed M 48 tail and k* stage (#1098) after the reboot of
# 2026-12-09, through WMI (Win32_Process.Create, outside any terminal), with two .cmd files written here:
#   d100000_resume.cmd      bash d100000_resume_win2.sh (blob-checked below) at NORMAL priority, THREADS=5, output to
#                           resume_driver.log; resume.done when bash returns.
#   d100000_resumepush.cmd  push_ladder_win.sh until resume.done or 800 h, at BelowNormal.
# HP, SITE and PY are those of the first tail (d100000_tail.cmd).
param([switch]$DryRun)
$d = 'D:\choptuik-i1098-raw-live\I1098-win2\ladder\D100000'
$dm = 'D:/choptuik-i1098-raw-live/I1098-win2/ladder/D100000'
$bm = '/d/choptuik-i1098-raw-live/I1098-win2/ladder/D100000'
$bash = 'C:\Program Files\Git\bin\bash.exe'
if (Test-Path "$d\resume_driver.log") { "refuse: resume_driver.log exists"; exit 3 }
if (Test-Path "$d\tail_r") { "refuse: tail_r exists"; exit 3 }
$h = (& $bash -c "git -C /d/choptuik-i1098-raw-live hash-object --no-filters $bm/d100000_resume_win2.sh").Trim()
if ($h -ne 'cb6d5d7876d04e3248e4185baeb49476f11a06ab') { "refuse: d100000_resume_win2.sh blob $h"; exit 4 }
$run = '@echo off' + "`r`n" + 'start "" /wait /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH HP=C:/Users/nathan/Source/choptuik-nk/hp SITE=C:/Users/nathan/Source/site_d100k PY=C:/Users/nathan/Source/venv-i1098/Scripts/python.exe THREADS=5; cd @BM@ && bash d100000_resume_win2.sh @DM@" 1>> @D@\resume_driver.log 2>&1' + "`r`n" + 'type nul > @D@\resume.done' + "`r`n"
$push = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH PY=/c/Users/nathan/Source/venv-i1098/Scripts/python.exe; sleep 120; bash /d/choptuik-i1098-raw-live/I1098-mac-a/tools/win2/push_ladder_win.sh 800 @DM@/resume.done @BM@:I1098-win2/ladder/D100000" 1>> @D@\resume_pusher.log 2>&1' + "`r`n"
foreach ($x in @(@('d100000_resume', $run), @('d100000_resumepush', $push))) {
  $txt = $x[1].Replace('@D@', $d).Replace('@DM@', $dm).Replace('@BM@', $bm)
  [IO.File]::WriteAllText("$d\$($x[0]).cmd", $txt, [Text.Encoding]::ASCII)
}
"{0} script blob ok, .cmd files written" -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')
if ($DryRun) { Get-Content "$d\d100000_resume.cmd", "$d\d100000_resumepush.cmd"; "DryRun: nothing launched"; exit 0 }
foreach ($n in 'd100000_resume', 'd100000_resumepush') {
  $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\$n.cmd"; CurrentDirectory = $d }
  "{0} {1} cmd.exe pid {2} return {3}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $n, $r.ProcessId, $r.ReturnValue
}
