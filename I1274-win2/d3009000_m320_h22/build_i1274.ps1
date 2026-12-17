$d = 'C:/Users/nathan/Source/i1274-build'
function Utc { (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss') }
$t0 = Get-Date
$p = Start-Process -FilePath 'C:/Program Files/Git/bin/bash.exe' -ArgumentList @('C:/Users/nathan/Source/i1274-build/build_i1274.sh') -RedirectStandardOutput "$d/build.log" -RedirectStandardError "$d/build.err" -PassThru -NoNewWindow
$null = $p.Handle
$p.PriorityClass = 'BelowNormal'
"$(Utc) start launcher pid $($p.Id)" | Out-File "$d/memlog.txt" -Encoding ascii
$peak = 0; $minfree = 1e9; $why = 'process ended'
while (-not $p.HasExited) {
  $ws = (Get-Process -Name rustc,cargo,maturin,cl,link,rust-lld,build-script-build -ErrorAction SilentlyContinue | Measure-Object WorkingSet64 -Sum).Sum
  if (-not $ws) { $ws = 0 }
  if ($ws -gt $peak) { $peak = $ws }
  $os = Get-CimInstance Win32_OperatingSystem
  $free = $os.FreePhysicalMemory / 1MB
  if ($free -lt $minfree) { $minfree = $free }
  $el = [int]((Get-Date) - $t0).TotalSeconds
  "$el s build_ws $([math]::Round($ws/1GB,2)) GB free_phys $([math]::Round($free,1)) GB" | Out-File "$d/memlog.txt" -Append -Encoding ascii
  if ($free -lt 4) { $why = "stopped: free physical $([math]::Round($free,2)) GB below 4 GB"; & taskkill /T /F /PID $p.Id | Out-Null; break }
  Start-Sleep -Seconds 15
}
Start-Sleep -Seconds 2
$wall = [int]((Get-Date) - $t0).TotalSeconds
$code = if ($p.HasExited) { $p.ExitCode } else { 'running' }
"exit=$code wall=${wall}s peak_build_ws_GB=$([math]::Round($peak/1GB,2)) min_free_phys_GB=$([math]::Round($minfree,1)) reason: $why end $(Utc) UTC" | Out-File "$d/build.exit" -Encoding ascii
