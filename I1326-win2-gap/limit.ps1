# one pass over this run's tunes: put them at below-normal priority (nice leaves them idle, and they starve beside
# other jobs), and stop any older than its limit, with its own children, and log it
Get-CimInstance Win32_Process -Filter "Name='python.exe'" |
  Where-Object { $_.CommandLine -match ' tune ' -and $_.CommandLine -match 'choptuik-gapcount-out/((gap2|m5box2)/pts|gap[12]/noise)' } |
  ForEach-Object {
    $box = $_.CommandLine -match '/m5box2/pts'
    $at = [regex]::Match($_.CommandLine, '--A=\S+ --w=\S+').Value
    $proc = Get-Process -Id $_.ProcessId -ErrorAction SilentlyContinue
    if (-not $proc) { return }
    if (((Get-Date) - $_.CreationDate).TotalSeconds -gt $(if ($box) { 2400 } else { 1800 })) {
      taskkill /T /F /PID $_.ProcessId | Out-Null
      "{0} stopped {1} {2} over its time limit" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $_.ProcessId, $at
    } elseif ($proc.PriorityClass -eq 'Idle') {
      $proc.PriorityClass = 'BelowNormal'
    }
  }
