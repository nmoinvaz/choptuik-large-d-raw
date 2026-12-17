# Launcher for chain.sh on win2 (replaces systemd's chain-h22f-1274, gate-h22h-1274 and stamps units of I1274-dh370).
# BelowNormal, samples memory/cpu of the chain's process tree every 60 s into memlog.txt, applies gate.sh's rules to
# rii_m320_block.log (step 1: stop if |F| is cut by less than 3x; step 2: stop if |F| above 1e-26, noting whether the
# cut was at least 3x, which is gate.sh's restart branch, done by hand), writes chain.exit. Alert only on memory.
$F = 'D:/choptuik-raw-i1070/I1274-win2/d3009000_m320_h22'
function Utc { (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss') }
function Tree($root) {
  $all = Get-CimInstance Win32_Process | Select-Object ProcessId, ParentProcessId, Name
  $ids = @($root); $grow = $true
  while ($grow) { $grow = $false
    foreach ($q in $all) { if (($ids -contains $q.ParentProcessId) -and -not ($ids -contains $q.ProcessId)) { $ids += $q.ProcessId; $grow = $true } } }
  $ids
}
$t0 = Get-Date
$p = Start-Process -FilePath 'C:/Program Files/Git/bin/bash.exe' -ArgumentList @("$F/chain.sh") -RedirectStandardOutput "$F/chain.out" -RedirectStandardError "$F/chain.err" -PassThru -NoNewWindow
$null = $p.Handle
$p.PriorityClass = 'BelowNormal'
"$(Utc) start launcher pid $($p.Id)" | Out-File "$F/memlog.txt" -Encoding ascii
$peakws = 0; $peakpm = 0; $why = 'process ended'; $cpu = 0; $minfree = 1e9; $gate = 0; $tick = 0
while (-not $p.HasExited) {
  $ids = Tree $p.Id
  $ws = 0; $pm = 0; $c = 0
  foreach ($i in $ids) {
    $q = Get-Process -Id $i -ErrorAction SilentlyContinue
    if ($q) { $q.PriorityClass = 'BelowNormal' ; $ws += $q.WorkingSet64; $pm += $q.PagedMemorySize64; $c += $q.TotalProcessorTime.TotalSeconds }
  }
  if ($ws -gt $peakws) { $peakws = $ws }
  if ($pm -gt $peakpm) { $peakpm = $pm }
  if ($c -gt $cpu) { $cpu = [int]$c }
  $free = (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB
  if ($free -lt $minfree) { $minfree = $free }
  $el = [int]((Get-Date) - $t0).TotalSeconds
  $al = if ($free -lt 5) { ' ALERT free physical below 5 GB' } else { '' }
  "$(Utc) $el s ws $([math]::Round($ws/1GB,2)) GB commit $([math]::Round($pm/1GB,2)) GB cpu $cpu s free_phys $([math]::Round($free,1)) GB$al" | Out-File "$F/memlog.txt" -Append -Encoding ascii
  $log = "$F/rii_m320_block.log"
  if ((Test-Path $log) -and $gate -lt 2) {
    $txt = Get-Content $log -Raw
    $k = $gate + 1
    if ($txt -match "newton ${k}: \|F\| ([0-9.e+-]+) -> ([0-9.e+-]+),") {
      $B = [double]$Matches[1]; $A = [double]$Matches[2]; $cut3 = ($A -le $B / 3)
      $line = "$(Utc) newton ${k}: |F| $B -> $A"
      if ($k -eq 1) {
        if ($cut3) { "$line gate 1: cut at least 3x, goes on to step 2" | Out-File "$F/gate.out" -Append -Encoding ascii }
        else { "$line gate 1: cut less than 3x, stopping" | Out-File "$F/gate.out" -Append -Encoding ascii; $why = 'gate 1 stop'; Tree $p.Id | % { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue }; break }
      } else {
        if ($A -le 1e-26) { "$line gate 2: passes (at most 1e-26), goes on to the factor" | Out-File "$F/gate.out" -Append -Encoding ascii }
        else {
          $w = if ($cut3) { 'cut at least 3x: restart branch (by hand)' } else { 'cut less than 3x: no restart' }
          "$line gate 2: above 1e-26, $w; stopped before the factor" | Out-File "$F/gate.out" -Append -Encoding ascii
          $why = 'gate 2 stop'; Tree $p.Id | % { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue }; break
        }
      }
      $gate = $k
    }
  }
  Start-Sleep -Seconds 60
}
Start-Sleep -Seconds 2
$wall = [int]((Get-Date) - $t0).TotalSeconds
$code = if ($p.HasExited) { $p.ExitCode } else { 'killed' }
"exit=$code wall=${wall}s cpu=${cpu}s peak_ws_GB=$([math]::Round($peakws/1GB,2)) peak_commit_GB=$([math]::Round($peakpm/1GB,2)) min_free_phys_GB=$([math]::Round($minfree,1)) reason: $why end $(Utc) UTC" | Out-File "$F/chain.exit" -Encoding ascii
