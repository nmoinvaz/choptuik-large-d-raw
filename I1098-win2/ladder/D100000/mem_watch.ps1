# mem_watch.ps1 -Out DIR [-Once]: alert-only sampler, once a minute (the coordinator's order for #1098's D 100000); never kills anything.
# mem.log: one line per sample (UTC time, commit used/limit/headroom GB, free physical GB, the number of python.exe processes, the largest python
# working set GB with its pid, script and private GB, the sum of all python working sets and the peaks so far).
# mem_alerts.txt: a line when the headroom falls below 8 GB ("ALERT", again at each further 2 GB) and when it is back above 12 GB ("CLEAR").
# Stops when DIR\mem_watch.stop exists. -Once takes one sample and ends (a test).
param([string]$Out, [switch]$Once)
$log = Join-Path $Out 'mem.log'; $alerts = Join-Path $Out 'mem_alerts.txt'; $stop = Join-Path $Out 'mem_watch.stop'
$lastAlert = 1e9; $alerted = $false; $peakTop = 0.0; $peakCommit = 0.0; $minHead = 1e9
while (-not (Test-Path $stop)) {
  $ts = (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')
  $os = Get-CimInstance Win32_OperatingSystem
  $lim = $os.TotalVirtualMemorySize / 1MB; $used = ($os.TotalVirtualMemorySize - $os.FreeVirtualMemory) / 1MB; $head = $lim - $used
  $free = $os.FreePhysicalMemory / 1MB
  $py = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'")
  $top = $py | Sort-Object WorkingSetSize -Descending | Select-Object -First 1
  $topWs = 0.0; $topPv = 0.0; $topPid = 0; $topScript = '-'
  if ($top) {
    $topWs = $top.WorkingSetSize / 1GB; $topPv = $top.PrivatePageCount / 1GB; $topPid = $top.ProcessId
    if ($top.CommandLine -match '([A-Za-z0-9_\-]+\.py)') { $topScript = $Matches[1] }
  }
  $sumWs = (($py | Measure-Object WorkingSetSize -Sum).Sum) / 1GB
  if ($topWs -gt $peakTop) { $peakTop = $topWs }; if ($used -gt $peakCommit) { $peakCommit = $used }; if ($head -lt $minHead) { $minHead = $head }
  ("{0} commit_used_GB={1:N1} limit_GB={2:N1} headroom_GB={3:N1} free_phys_GB={4:N1} python_n={5} top_pid={6} top_script={7} top_ws_GB={8:N2} top_priv_GB={9:N2} python_ws_sum_GB={10:N2} peak_top_ws_GB={11:N2} peak_commit_GB={12:N1} min_headroom_GB={13:N1}" -f $ts, $used, $lim, $head, $free, $py.Count, $topPid, $topScript, $topWs, $topPv, $sumWs, $peakTop, $peakCommit, $minHead) | Add-Content -Path $log
  if ($head -lt 8 -and $head -lt ($lastAlert - 2)) { ("{0} ALERT commit headroom {1:N1} GB (used {2:N1} of {3:N1}); largest python {4:N1} GB working set (pid {5}, {6}). Alert only: nothing is killed." -f $ts, $head, $used, $lim, $topWs, $topPid, $topScript) | Add-Content -Path $alerts; $lastAlert = $head; $alerted = $true }
  if ($alerted -and $head -gt 12) { ("{0} CLEAR commit headroom back to {1:N1} GB" -f $ts, $head) | Add-Content -Path $alerts; $lastAlert = 1e9; $alerted = $false }
  if ($Once) { break }
  Start-Sleep -Seconds 60
}
if (-not $Once) { ("{0} stopped; peak_top_ws_GB={1:N2} peak_commit_GB={2:N1} min_headroom_GB={3:N1}" -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss'), $peakTop, $peakCommit, $minHead) | Add-Content -Path $log }
