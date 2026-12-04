# start_main1157.ps1 [-DryRun]: starts the #1157 bit-check build on win2 (t5's order of 2026-12-03). Refuses below 45 GB of commit headroom.
# Through WMI (Win32_Process.Create, outside the calling terminal), two .cmd files written here:
#   main1157_run.cmd   bash run_main1157.sh at BelowNormal (the build and then the checks), output to run.out; run.done when bash returns
#   main1157_mem.cmd   commit_watch.ps1 (alert-only sampler, once a minute, commit.log) at BelowNormal
param([switch]$DryRun)
$d = 'D:\choptuik-i1098-raw-live\I1157-win2\bits-main'
$bm = '/d/choptuik-i1098-raw-live/I1157-win2/bits-main'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 45) { "refuse: commit headroom {0:N1} GB is under 45 GB" -f $head; exit 2 }
if (Test-Path "$d\build.done") { "refuse: build.done exists"; exit 3 }
if (Test-Path "$d\run.done") { "refuse: run.done exists"; exit 3 }
foreach ($p in 'D:\choptuik-main-1157\hp\build.sh', 'C:\Users\nathan\Source\venv-main1157\Scripts\python.exe', "$d\run_main1157.sh", "$d\commit_watch.ps1", "$d\push_main1157.sh") {
  if (-not (Test-Path $p)) { "refuse: missing $p"; exit 4 }
}
$run = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; cd @BM@ && bash run_main1157.sh" 1>> @D@\run.out 2>&1' + "`r`n" + 'type nul > @D@\run.done' + "`r`n"
$mem = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b powershell -NoProfile -File @D@\commit_watch.ps1 -Out @D@ 1>> @D@\commit_watch.stdout 2>&1' + "`r`n"
foreach ($x in @(@('main1157_mem', $mem), @('main1157_run', $run))) {
  $txt = $x[1].Replace('@D@', $d).Replace('@BM@', $bm)
  [IO.File]::WriteAllText("$d\$($x[0]).cmd", $txt, [Text.Encoding]::ASCII)
}
"{0} headroom {1:N1} GB: .cmd files written" -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss'), $head
if ($DryRun) { "DryRun: nothing launched"; exit 0 }
foreach ($n in 'main1157_mem', 'main1157_run') {
  $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\$n.cmd"; CurrentDirectory = $d }
  "{0} {1} cmd.exe pid {2} return {3}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $n, $r.ProcessId, $r.ReturnValue
}
