# Full M 256 solve (#1070 follow-up, t5 m442): lowD_gamma.py at D 3.125, 18 threads, BelowNormal, cap 6 h.
# Stops on: F after the polish above 1e-27; both lam0 +-4e-2 determinants printed with no sign change (the bracket
# limit; the script itself would go on to +-1e-1, which is not allowed); 6 h; working set > 20 GB or commit > 28 GB.
$env:HP_DENSE_M_MAX = '256'
$py = 'C:/Users/nathan/Source/venv-i1239/Scripts/python.exe'
$d = 'D:/i1070-runs/full_m256b'
$state = 'D:/choptuik-raw-i1070/I1231-dh170/inputs/lowDhm_x0.000625-0.95_D3.1250_M256.npz'
$pargs = @('-u','lowD_gamma.py',"$d/D3.125_M256.jsonl",$state,'--threads=18','--polish=2','--xtol=1e-11','--lam0=4.655')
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
    elseif ($el -gt 21600) { $kill = 'killed: 6 h cap' }
    else {
      $txt = if (Test-Path "$d/run.log") { Get-Content "$d/run.log" -Raw } else { '' }
      if ($txt -match '\|F\| ([0-9.]+e[+-]?[0-9]+), guess lam ([0-9.]+)') {
        $lam0 = [double]$Matches[2]
        if ([double]$Matches[1] -gt 1e-27) { $kill = "killed: polish gate, F $($Matches[1]) above 1e-27" }
        else {
          $ms = [regex]::Matches($txt, '(?m)^\s+lam ([0-9.]+): sign ([+-]\d)')
          $lo = $false; $hi = $false; $sg = @{}
          foreach ($m in $ms) { $l = [double]$m.Groups[1].Value; $sg[$m.Groups[2].Value] = 1
            if ([math]::Abs($l - ($lam0 - 0.04)) -lt 1e-9) { $lo = $true }
            if ([math]::Abs($l - ($lam0 + 0.04)) -lt 1e-9) { $hi = $true } }
          if ($lo -and $hi -and $sg.Count -eq 1) { $kill = 'stopped: bracket limit +-4e-2 reached without a sign change' }
        }
      }
    }
    if ($kill) { $why = $kill; Stop-Process -Id $kid -Force -ErrorAction SilentlyContinue; Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue; break }
  }
  Start-Sleep -Seconds 20
}
Start-Sleep -Seconds 2
$wall = [int]((Get-Date) - $t0).TotalSeconds
$code = if ($p.HasExited) { $p.ExitCode } else { 'running' }
"exit=$code wall=${wall}s cpu=${cpu}s peak_ws_GB=$([math]::Round($peakws/1GB,2)) peak_commit_GB=$([math]::Round($peakpm/1GB,2)) reason: $why end $(Utc) UTC" | Out-File "$d/full.exit" -Encoding ascii
