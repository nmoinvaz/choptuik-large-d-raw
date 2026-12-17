param([int]$Pid2,[string]$Tag,[double]$T0epoch=0)
# samples process $Pid2 every 20 s: working set, commit, cpu; kills it above 40 GB working set or after 6 h
$mem = "D:/i1070-runs/$Tag.memlog"; $pk = "D:/i1070-runs/$Tag.peak"
$t0 = Get-Date; $peakws = 0; $peakpm = 0; $why = ''
"memwatch pid $Pid2 start $($t0.ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')) UTC" | Out-File $mem -Append -Encoding ascii
while ($true) {
  $q = Get-Process -Id $Pid2 -ErrorAction SilentlyContinue
  if (-not $q) { break }
  try {
    $ws = $q.WorkingSet64; $pm = $q.PagedMemorySize64
    if ($q.PeakWorkingSet64 -gt $peakws) { $peakws = $q.PeakWorkingSet64 }
    if ($q.PeakPagedMemorySize64 -gt $peakpm) { $peakpm = $q.PeakPagedMemorySize64 }
    $el = [int]((Get-Date) - $t0).TotalSeconds
    "$el s ws $([math]::Round($ws/1GB,2)) GB commit $([math]::Round($pm/1GB,2)) GB cpu $([int]$q.TotalProcessorTime.TotalSeconds) s" | Out-File $mem -Append -Encoding ascii
    if ($ws -gt 40GB) { $why = 'killed: working set above 40 GB'; Stop-Process -Id $Pid2 -Force; break }
    if ($el -gt 21600) { $why = 'killed: 6 h cap'; Stop-Process -Id $Pid2 -Force; break }
  } catch { }
  Start-Sleep -Seconds 20
}
"peak_ws_GB=$([math]::Round($peakws/1GB,2)) peak_commit_GB=$([math]::Round($peakpm/1GB,2)) $why end $((Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')) UTC" | Out-File $pk -Encoding ascii
