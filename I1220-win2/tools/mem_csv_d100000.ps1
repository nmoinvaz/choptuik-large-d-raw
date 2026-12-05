# alert-only sampler (#1220 order of t5, 5 Dec): every 30 min append to d100000_mem.csv the largest python process's working set, the free physical memory and the commit headroom;
# every 60 s check the working set against 75 GB and write d100000_mem_ALERT.txt once when it passes. It never stops or changes any process.
$dir = 'C:\Users\nathan\Source\i1177-run'
$csv = "$dir\d100000_mem.csv"
$alert = "$dir\d100000_mem_ALERT.txt"
if (-not (Test-Path $csv)) { Add-Content -Path $csv -Value 'utc,pid,ws_gb,private_gb,free_phys_gb,total_phys_gb,commit_headroom_gb' -Encoding ASCII }
$last = [DateTime]::MinValue
while ($true) {
    $p = Get-Process python -ErrorAction SilentlyContinue | Sort-Object WorkingSet64 -Descending | Select-Object -First 1
    $os = Get-CimInstance Win32_OperatingSystem
    $ws = if ($p) { [math]::Round($p.WorkingSet64 / 1GB, 2) } else { 0 }
    $pv = if ($p) { [math]::Round($p.PrivateMemorySize64 / 1GB, 2) } else { 0 }
    $now = (Get-Date).ToUniversalTime()
    if (($now - $last).TotalMinutes -ge 30) {
        $row = '{0},{1},{2},{3},{4:N2},{5:N2},{6:N2}' -f $now.ToString('yyyy-MM-dd HH:mm:ss'), $(if ($p) { $p.Id } else { 0 }), $ws, $pv, ($os.FreePhysicalMemory / 1MB), ($os.TotalVisibleMemorySize / 1MB), ($os.FreeVirtualMemory / 1MB)
        Add-Content -Path $csv -Value $row -Encoding ASCII
        $last = $now
    }
    if ($ws -gt 75 -and -not (Test-Path $alert)) {
        Add-Content -Path $alert -Value ("{0} UTC: python pid {1} working set {2} GB passed 75 GB; free physical {3:N1} GB" -f $now.ToString('yyyy-MM-dd HH:mm:ss'), $p.Id, $ws, ($os.FreePhysicalMemory / 1MB)) -Encoding ASCII
    }
    Start-Sleep -Seconds 60
}
