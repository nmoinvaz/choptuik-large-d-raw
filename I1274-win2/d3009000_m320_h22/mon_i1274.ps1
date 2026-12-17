# Monitor for the running chain.sh (replaces run_i1274.ps1's loop, whose parent-chain walk lost the python run behind MSYS's
# timeout.exe). Finds the chain's processes by command line, samples working set, commit and cpu every 60 s into memlog.txt,
# applies gate.sh's rules to rii_m320_block.log, writes chain.exit when no chain process is left. Alert only on memory.
$F = 'D:/choptuik-raw-i1070/I1274-win2/d3009000_m320_h22'
function Utc { (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss') }
function Mine { Get-CimInstance Win32_Process | ? { $_.CommandLine -match 'd3009000_m320_h22/chain\.sh' -or $_.CommandLine -match 'hp/i1274/rii\.py' -or ($_.Name -eq 'timeout.exe' -and $_.CommandLine -match 'rii\.py') } }
$t0 = [datetime]::Parse('2026-12-17 15:42:03').ToUniversalTime()
$t0 = [datetime]::SpecifyKind([datetime]'2026-12-17 15:42:03', 'Utc')
"$(Utc) monitor start (run_i1274.ps1's loop ended; tree by command line)" | Out-File "$F/memlog.txt" -Append -Encoding ascii
$peakws = 0; $peakpm = 0; $why = 'process ended'; $cpu = 0; $minfree = 1e9; $gate = 0
while ($true) {
  $m = @(Mine)
  if ($m.Count -eq 0) { break }
  $ws = 0; $pm = 0; $c = 0
  foreach ($x in $m) {
    $q = Get-Process -Id $x.ProcessId -ErrorAction SilentlyContinue
    if ($q) { try { $q.PriorityClass = 'BelowNormal' } catch {}; $ws += $q.WorkingSet64; $pm += $q.PagedMemorySize64; $c += $q.TotalProcessorTime.TotalSeconds }
  }
  if ($ws -gt $peakws) { $peakws = $ws }
  if ($pm -gt $peakpm) { $peakpm = $pm }
  if ($c -gt $cpu) { $cpu = [int]$c }
  $free = (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB
  if ($free -lt $minfree) { $minfree = $free }
  $el = [int]((Get-Date).ToUniversalTime() - $t0).TotalSeconds
  $al = if ($free -lt 5) { ' ALERT free physical below 5 GB' } else { '' }
  "$(Utc) $el s ws $([math]::Round($ws/1GB,2)) GB commit $([math]::Round($pm/1GB,2)) GB cpu $cpu s free_phys $([math]::Round($free,1)) GB$al" | Out-File "$F/memlog.txt" -Append -Encoding ascii
  $log = "$F/rii_m320_block.log"
  if ((Test-Path $log) -and $gate -lt 2) {
    $txt = Get-Content $log -Raw
    $k = $gate + 1
    if ($txt -match "newton ${k}: \|F\| ([0-9.e+-]+) -> ([0-9.e+-]+),") {
      $B = [double]$Matches[1]; $A = [double]$Matches[2]; $cut3 = ($A -le $B / 3)
      $line = "$(Utc) newton ${k}: |F| $B -> $A"
      $stop = $false
      if ($k -eq 1) {
        if ($cut3) { "$line gate 1: cut at least 3x, goes on to step 2" | Out-File "$F/gate.out" -Append -Encoding ascii }
        else { "$line gate 1: cut less than 3x, stopping" | Out-File "$F/gate.out" -Append -Encoding ascii; $why = 'gate 1 stop'; $stop = $true }
      } else {
        if ($A -le 1e-26) { "$line gate 2: passes (at most 1e-26), goes on to the factor" | Out-File "$F/gate.out" -Append -Encoding ascii }
        else {
          $w = if ($cut3) { 'cut at least 3x: restart branch (by hand)' } else { 'cut less than 3x: no restart' }
          "$line gate 2: above 1e-26, $w; stopped before the factor" | Out-File "$F/gate.out" -Append -Encoding ascii
          $why = 'gate 2 stop'; $stop = $true
        }
      }
      if ($stop) { Mine | % { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }; break }
      $gate = $k
    }
  }
  Start-Sleep -Seconds 60
}
Start-Sleep -Seconds 2
$wall = [int]((Get-Date).ToUniversalTime() - $t0).TotalSeconds
$me = (Get-Content "$F/probe_stop.txt" | Select-String 'main exit' | Select-Object -Last 1)
"wall=${wall}s (from 15:42:03 UTC) cpu=${cpu}s (python processes' cpu at the last sample; the checks' and the build's not included) peak_ws_GB=$([math]::Round($peakws/1GB,2)) peak_commit_GB=$([math]::Round($peakpm/1GB,2)) min_free_phys_GB=$([math]::Round($minfree,1)) $me reason: $why end $(Utc) UTC" | Out-File "$F/chain.exit" -Encoding ascii
