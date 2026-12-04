# start_audit_long.ps1 [-DryRun]: starts win2's batch of #1158's audit (the 34 files skipped as over 30 min). Refuses below 30 GB of
# commit headroom. Through WMI (Win32_Process.Create, outside the calling terminal), three .cmd files written here:
#   audit_run.cmd    bash run_audit_long.sh at BelowNormal (14 units, --jobs=6), output to run.out
#   audit_mem.cmd    commit_watch.ps1 (alert-only sampler, once a minute, commit.log) at BelowNormal
#   audit_push.cmd   push_loop_audit_long.sh at BelowNormal
param([switch]$DryRun)
$d = 'D:\choptuik-i1098-raw-live\I1158-win2\audit-long'
$bm = '/d/choptuik-i1098-raw-live/I1158-win2/audit-long/tools'
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 30) { "refuse: commit headroom {0:N1} GB is under 30 GB" -f $head; exit 2 }
if (Test-Path "$d\audit.done") { "refuse: audit.done exists"; exit 3 }
foreach ($p in 'D:\choptuik-i1158w\solver\proof\certify_M.py', 'C:\Users\nathan\Source\venv-main1157\Scripts\python.exe', "$d\tools\run_audit_long.sh", "$d\tools\commit_watch.ps1", "$d\tools\push_audit_long.sh", "$d\tools\units_w.py") {
  if (-not (Test-Path $p)) { "refuse: missing $p"; exit 4 }
}
$run = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; cd @BM@ && bash run_audit_long.sh" 1>> @D@\run.out 2>&1' + "`r`n"
$mem = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b powershell -NoProfile -File @D@\tools\commit_watch.ps1 -Out @D@ 1>> @D@\commit_watch.stdout 2>&1' + "`r`n"
$push = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; cd @BM@ && bash push_loop_audit_long.sh" 1>> @D@\push_loop.stdout 2>&1' + "`r`n"
foreach ($x in @(@('audit_mem', $mem), @('audit_run', $run), @('audit_push', $push))) {
  $txt = $x[1].Replace('@D@', $d).Replace('@BM@', $bm)
  [IO.File]::WriteAllText("$d\tools\$($x[0]).cmd", $txt, [Text.Encoding]::ASCII)
}
"{0} headroom {1:N1} GB: .cmd files written" -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss'), $head
if ($DryRun) { "DryRun: nothing launched"; exit 0 }
foreach ($n in 'audit_mem', 'audit_run', 'audit_push') {
  $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\tools\$n.cmd"; CurrentDirectory = $d }
  "{0} {1} cmd.exe pid {2} return {3}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $n, $r.ProcessId, $r.ReturnValue
}
