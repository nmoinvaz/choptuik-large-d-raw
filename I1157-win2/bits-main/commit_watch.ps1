# commit_watch.ps1 -Out DIR [-Once]: alert-only sampler for the #1157 build, once a minute; never kills anything.
# commit.log: UTC time, commit used/limit/headroom GB, free physical GB, the largest of rustc/cargo/python/link (name, pid, working set GB,
# private GB) and the peaks so far. commit_alerts.txt: a line when the headroom falls below 8 GB and when it is back above 12 GB.
# Stops when DIR\commit_watch.stop exists. -Once takes one sample and ends (a test).
param([string]$Out, [switch]$Once)
$log = Join-Path $Out 'commit.log'; $alerts = Join-Path $Out 'commit_alerts.txt'; $stop = Join-Path $Out 'commit_watch.stop'
$lastAlert = 1e9; $alerted = $false; $peakTop = 0.0; $peakCommit = 0.0; $minHead = 1e9
while (-not (Test-Path $stop)) {
  $ts = (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')
  $os = Get-CimInstance Win32_OperatingSystem
  $lim = $os.TotalVirtualMemorySize / 1MB; $used = ($os.TotalVirtualMemorySize - $os.FreeVirtualMemory) / 1MB; $head = $lim - $used
  $free = $os.FreePhysicalMemory / 1MB
  $ps = @(Get-CimInstance Win32_Process | Where-Object { $_.Name -in 'rustc.exe', 'cargo.exe', 'python.exe', 'link.exe', 'lld-link.exe' })
  $top = $ps | Sort-Object WorkingSetSize -Descending | Select-Object -First 1
  $topWs = 0.0; $topPv = 0.0; $topPid = 0; $topName = '-'
  if ($top) { $topWs = $top.WorkingSetSize / 1GB; $topPv = $top.PrivatePageCount / 1GB; $topPid = $top.ProcessId; $topName = $top.Name }
  if ($topWs -gt $peakTop) { $peakTop = $topWs }; if ($used -gt $peakCommit) { $peakCommit = $used }; if ($head -lt $minHead) { $minHead = $head }
  ("{0} commit_used_GB={1:N1} limit_GB={2:N1} headroom_GB={3:N1} free_phys_GB={4:N1} top={5} top_pid={6} top_ws_GB={7:N2} top_priv_GB={8:N2} peak_top_ws_GB={9:N2} peak_commit_GB={10:N1} min_headroom_GB={11:N1}" -f $ts, $used, $lim, $head, $free, $topName, $topPid, $topWs, $topPv, $peakTop, $peakCommit, $minHead) | Add-Content -Path $log
  if ($head -lt 8 -and $head -lt ($lastAlert - 2)) { ("{0} ALERT commit headroom {1:N1} GB (used {2:N1} of {3:N1}); largest {4} {5:N1} GB working set (pid {6}). Alert only: nothing is killed." -f $ts, $head, $used, $lim, $topName, $topWs, $topPid) | Add-Content -Path $alerts; $lastAlert = $head; $alerted = $true }
  if ($alerted -and $head -gt 12) { ("{0} CLEAR commit headroom back to {1:N1} GB" -f $ts, $head) | Add-Content -Path $alerts; $lastAlert = 1e9; $alerted = $false }
  if ($Once) { break }
  Start-Sleep -Seconds 60
}
if (-not $Once) { ("{0} stopped; peak_top_ws_GB={1:N2} peak_commit_GB={2:N1} min_headroom_GB={3:N1}" -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss'), $peakTop, $peakCommit, $minHead) | Add-Content -Path $log }
