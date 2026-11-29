# winbuild.ps1 <variant> : hp release build of the variant in C:\Users\nathan\Source\i1122, low-memory recipe, 4 jobs,
# Normal priority, 6 h cap (#1122 step 4). Started by WMI (launch.ps1). Output: C:\Users\nathan\Source\i1122\out_<variant>\.
param([string]$V = "A", [int]$CapSec = 21600)
$R = "C:\Users\nathan\Source\i1122"
$OUT = "$R\out_$V"
New-Item -ItemType Directory -Force $OUT | Out-Null
function Stamp { (Get-Date).ToUniversalTime().ToString("yyyy-MM-dd HH:mm:ss") + " UTC" }
$env:PATH = "C:\Users\nathan\.cargo\bin;C:\Program Files\Git\cmd;$R\venv\Scripts;" + $env:PATH
$env:RUSTUP_HOME = "C:\Users\nathan\.rustup"
$env:CARGO_HOME = "$R\cargo_home"
$env:CARGO_TARGET_DIR = "$R\target_$V"
$env:RUSTFLAGS = "-C target-cpu=native"
$env:CARGO_BUILD_JOBS = "4"
$env:CARGO_PROFILE_RELEASE_LTO = "false"
$env:CARGO_PROFILE_RELEASE_CODEGEN_UNITS = "16"
$env:PYO3_PYTHON = "$R\venv\Scripts\python.exe"
if (Test-Path $env:CARGO_TARGET_DIR) { "$($env:CARGO_TARGET_DIR) exists" | Out-File "$OUT\exit.txt"; exit 2 }
Set-Location "$R\hp_A_repo\hp"
$os = Get-CimInstance Win32_OperatingSystem
@("start " + (Stamp), "host " + $env:COMPUTERNAME, (& rustc -V), (& cargo -V), "hp " + (& git -C .. rev-parse HEAD),
  "RUSTFLAGS=$($env:RUSTFLAGS) CARGO_BUILD_JOBS=$($env:CARGO_BUILD_JOBS) LTO=$($env:CARGO_PROFILE_RELEASE_LTO) CGU=$($env:CARGO_PROFILE_RELEASE_CODEGEN_UNITS)",
  "CARGO_HOME=$($env:CARGO_HOME) CARGO_TARGET_DIR=$($env:CARGO_TARGET_DIR)",
  ("free GB at start " + [math]::Round($os.FreePhysicalMemory/1MB,1) + " of " + [math]::Round($os.TotalVisibleMemorySize/1MB,1)),
  "--- top by working set at start (other jobs' memory, not ours)") | Out-File "$OUT\env.txt"
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 5 Id,ProcessName,@{n="WS_GB";e={[math]::Round($_.WorkingSet64/1GB,2)}} |
  Format-Table -AutoSize | Out-String -Width 120 | Out-File -Append "$OUT\env.txt"
$sw = [System.Diagnostics.Stopwatch]::StartNew()
$t0 = Stamp
$proc = Start-Process -FilePath "$R\venv\Scripts\maturin.exe" -PassThru -NoNewWindow `
  -ArgumentList "build","--release","-i","$R\venv\Scripts\python.exe","--out","$R\dist_$V" `
  -RedirectStandardOutput "$OUT\build.out" -RedirectStandardError "$OUT\build.log"
$null = $proc.Handle
$maxSum = 0; $maxSingle = 0; $maxPeakSingle = 0; $capped = $false
"time_utc tree_ws_GB max_proc_ws_GB max_proc_peak_ws_GB n_procs free_GB" | Out-File "$OUT\sample.log"
while (-not $proc.HasExited) {
  $all = Get-CimInstance Win32_Process | Select-Object ProcessId, ParentProcessId
  $ids = New-Object System.Collections.Generic.HashSet[int]
  $null = $ids.Add($proc.Id)
  do { $n = $ids.Count
       foreach ($p in $all) { if ($ids.Contains([int]$p.ParentProcessId)) { $null = $ids.Add([int]$p.ProcessId) } } } while ($ids.Count -ne $n)
  $sum = 0L; $single = 0L; $peak = 0L
  foreach ($id in $ids) {
    $q = Get-Process -Id $id -ErrorAction SilentlyContinue
    if ($q) { $sum += $q.WorkingSet64; if ($q.WorkingSet64 -gt $single) { $single = $q.WorkingSet64 }
              if ($q.PeakWorkingSet64 -gt $peak) { $peak = $q.PeakWorkingSet64 } }
  }
  if ($sum -gt $maxSum) { $maxSum = $sum }
  if ($single -gt $maxSingle) { $maxSingle = $single }
  if ($peak -gt $maxPeakSingle) { $maxPeakSingle = $peak }
  $fr = [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)
  "{0} {1:N2} {2:N2} {3:N2} {4} {5}" -f (Stamp), ($sum/1GB), ($single/1GB), ($peak/1GB), $ids.Count, $fr | Out-File -Append "$OUT\sample.log"
  if ($sw.Elapsed.TotalSeconds -gt $CapSec) { $capped = $true; & taskkill /T /F /PID $proc.Id | Out-Null; break }
  Start-Sleep -Seconds 10
}
$sw.Stop()
$null = $proc.WaitForExit()
$rc = $proc.ExitCode
if ($capped) { $rc = 124 }
@("start $t0", "end " + (Stamp), ("wall_s {0:N1}" -f $sw.Elapsed.TotalSeconds), ("wall {0}" -f $sw.Elapsed.ToString()), "exit $rc",
  ("peak tree working set (max over 10 s samples) {0:N2} GB" -f ($maxSum/1GB)),
  ("peak single process working set seen {0:N2} GB" -f ($maxSingle/1GB)),
  ("peak single process PeakWorkingSet64 seen {0:N2} GB" -f ($maxPeakSingle/1GB)), "capped $capped") | Out-File "$OUT\time.txt"
"exit $rc" | Out-File "$OUT\exit.txt"
if ($rc -eq 0) {
  $whl = Get-ChildItem "$R\dist_$V\hpkernel-*.whl" | Sort-Object LastWriteTime | Select-Object -Last 1
  (Get-FileHash $whl.FullName -Algorithm SHA256).Hash + "  " + $whl.Name | Out-File "$OUT\wheel.sha256"
  $site = "$R\site_$V"
  New-Item -ItemType Directory -Force $site | Out-Null
  Expand-Archive -Force $whl.FullName $site
  $env:PYTHONPATH = $site
  & "$R\venv\Scripts\python.exe" -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" 2>&1 | Out-File "$OUT\site.txt"
}
