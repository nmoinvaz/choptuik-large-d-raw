# start_checks.ps1 [-DryRun]: starts the #1169 bit checks on win2 (dh170's commands, issue 1169 comment 7419309192) outside the session.
# Through WMI (Win32_Process.Create), checks_run.cmd written here: bash run_checks.sh at BelowNormal, output to run.out; run.done when bash returns.
param([switch]$DryRun)
$d = 'D:\choptuik-i1098-raw-live\I1169-win2\checks'
$bm = '/d/choptuik-i1098-raw-live/I1169-win2/checks'
foreach ($p in "$d\run_checks.sh", 'D:\choptuik-i1169\hp\highm_check.py', 'D:\choptuik-i1169-raw-ref\I1169-dh170\bump\la_dd_bits_6.8.0.txt') {
  if (-not (Test-Path $p)) { "refuse: missing $p"; exit 4 }
}
if (Test-Path "$d\checks.done") { "refuse: checks.done exists"; exit 3 }
if (Test-Path "$d\run.done") { "refuse: run.done exists"; exit 3 }
$os = Get-CimInstance Win32_OperatingSystem
$head = $os.FreeVirtualMemory / 1MB
if ($head -lt 20) { "refuse: commit headroom {0:N1} GB is under 20 GB" -f $head; exit 2 }
$run = '@echo off' + "`r`n" + 'start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; cd @BM@ && bash run_checks.sh" 1>> @D@\run.out 2>&1' + "`r`n" + 'type nul > @D@\run.done' + "`r`n"
$txt = $run.Replace('@D@', $d).Replace('@BM@', $bm)
[IO.File]::WriteAllText("$d\checks_run.cmd", $txt, [Text.Encoding]::ASCII)
"{0} headroom {1:N1} GB: checks_run.cmd written" -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss'), $head
if ($DryRun) { "DryRun: nothing launched"; exit 0 }
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\checks_run.cmd"; CurrentDirectory = $d }
"{0} checks_run cmd.exe pid {1} return {2}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $r.ProcessId, $r.ReturnValue
