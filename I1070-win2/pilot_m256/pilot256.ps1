# M 256 pilot (#1070 follow-up): lowD_gamma.py at D 3.125, 18 threads, BelowNormal. Stops at the first determinant line,
# at F after the polish above 1e-27, at 90 min, or if working set > 20 GB / commit > 28 GB (protects the D 100000 job).
$env:HP_DENSE_M_MAX = '256'
$py = 'C:/Users/nathan/Source/venv-i1239/Scripts/python.exe'
$d = 'D:/i1070-runs/pilot_m256'
$state = 'D:/choptuik-raw-i1070/I1231-dh170/inputs/lowDhm_x0.000625-0.95_D3.1250_M256.npz'
$pargs = @('-u','lowD_gamma.py',"$d/D3.125_M256.jsonl",$state,'--threads=18','--polish=2','--xtol=1e-11')
function Utc { (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss') }
$t0 = Get-Date
$p = Start-Process -FilePath $py -ArgumentList $pargs -WorkingDirectory 'D:/choptuik-large-d/hp' -RedirectStandardOutput "$d/run.log" -RedirectStandardError "$d/run.err" -PassThru -NoNewWindow
$null = $p.Handle
$p.PriorityClass = 'BelowNormal'
"$(Utc) start launcher pid $($p.Id)" | Out-File "$d/memlog.txt" -Encoding ascii
$kid = $null
for ($i = 0; $i -lt 30 -and -not $kid; $i++) { Start-Sleep -Seconds 1; $kid = (Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | Select-Object -First 1).ProcessId }
if (-not $kid) { $kid = $p.Id }
"$(Utc) python pid $kid" | Out-File "$d/memlog.txt" -Append -Encoding ascii
$peakws = 0; $peakpm = 0; $why = 'process ended'; $cpu = 0
while (-not $p.HasExited) {
  $q = Get-Process -Id $kid -ErrorAction SilentlyContinue
  if ($q) {
    if ($q.PeakWorkingSet64 -gt $peakws) { $peakws = $q.PeakWorkingSet64 }
    if ($q.PeakPagedMemorySize64 -gt $peakpm) { $peakpm = $q.PeakPagedMemorySize64 }
    $cpu = [int]$q.TotalProcessorTime.TotalSeconds
    $el = [int]((Get-Date) - $t0).TotalSeconds
    "$el s ws $([math]::Round($q.WorkingSet64/1GB,2)) GB commit $([math]::Round($q.PagedMemorySize64/1GB,2)) GB cpu $cpu s" | Out-File "$d/memlog.txt" -Append -Encoding ascii
    $kill = ''
    if ($q.WorkingSet64 -gt 20GB -or $q.PagedMemorySize64 -gt 28GB) { $kill = 'killed: memory guard (WS 20 GB / commit 28 GB)' }
    elseif ($el -gt 5400) { $kill = 'killed: 90 min cap' }
    else {
      $txt = if (Test-Path "$d/run.log") { Get-Content "$d/run.log" -Raw } else { '' }
      if ($txt -match '\|F\| ([0-9.]+e[+-]?[0-9]+), guess lam' -and [double]$Matches[1] -gt 1e-27) { $kill = "killed: F after the polish $($Matches[1]) above 1e-27" }
      elseif ($txt -match '(?m)^\s+lam [0-9.]+: sign') { $kill = 'stopped: first determinant printed' }
    }
    if ($kill) { $why = $kill; Stop-Process -Id $kid -Force -ErrorAction SilentlyContinue; Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue; break }
  }
  Start-Sleep -Seconds 20
}
Start-Sleep -Seconds 2
$wall = [int]((Get-Date) - $t0).TotalSeconds
$code = if ($p.HasExited) { $p.ExitCode } else { 'running' }
"exit=$code wall=${wall}s cpu=${cpu}s peak_ws_GB=$([math]::Round($peakws/1GB,2)) peak_commit_GB=$([math]::Round($peakpm/1GB,2)) reason: $why end $(Utc) UTC" | Out-File "$d/pilot.exit" -Encoding ascii
