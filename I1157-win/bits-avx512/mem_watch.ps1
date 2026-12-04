# mem_watch.ps1 -Root PID -Out DIR [-MinMB 1500] [-Period 30]: logs the machine's available memory and the rustc / cargo working sets every
# Period seconds until process Root ends. If available memory is below MinMB twice in a row, it kills Root's process tree (the build
# this folder runs, nothing else) and writes MEMORY_SHORT.txt. It reads other processes' sizes but never touches them.
param([int]$Root, [string]$Out, [int]$MinMB = 1500, [int]$Period = 30)
$log = Join-Path $Out 'memory_log.csv'
'utc,avail_mb,commit_free_gb,rustc_ws_max_mb,cargo_rustc_ws_sum_mb' | Out-File $log -Encoding ascii
$low = 0
while ($true) {
    if (-not (Get-Process -Id $Root -ErrorAction SilentlyContinue)) { break }
    $a = [math]::Round((Get-Counter '\Memory\Available MBytes').CounterSamples[0].CookedValue)
    $cf = [math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory / 1MB, 1)
    $r = Get-Process -Name rustc -ErrorAction SilentlyContinue | Measure-Object WorkingSet64 -Maximum
    $s = Get-Process -Name rustc, cargo -ErrorAction SilentlyContinue | Measure-Object WorkingSet64 -Sum
    $rm = if ($r.Maximum) { [math]::Round($r.Maximum / 1MB) } else { 0 }
    $sm = if ($s.Sum) { [math]::Round($s.Sum / 1MB) } else { 0 }
    ('{0},{1},{2},{3},{4}' -f (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss'), $a, $cf, $rm, $sm) | Out-File $log -Append -Encoding ascii
    if ($a -lt $MinMB) { $low++ } else { $low = 0 }
    if ($low -ge 2) {
        taskkill /T /F /PID $Root | Out-Null
        ('memory short: available {0} MB below {1} MB twice in a row at {2} UTC; the process tree of pid {3} was killed' -f $a, $MinMB, (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss'), $Root) | Out-File (Join-Path $Out 'MEMORY_SHORT.txt') -Encoding ascii
        break
    }
    Start-Sleep -Seconds $Period
}
