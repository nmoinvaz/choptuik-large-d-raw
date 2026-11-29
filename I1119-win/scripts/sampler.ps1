# one line every 30 s: UTC, free RAM GB, the largest rustc working set of mine, ALERT under 6 GB free (t5). It only
# logs: stopping my build is my decision. Stops when $w\stop_sampler exists.
. C:\Users\nathan\Source\i1119-win\common.ps1
while (-not (Test-Path "$w\stop_sampler")) {
    $f = FreeGB
    $mine = @(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and $_.CommandLine -like '*i1119-win*' -and $_.ProcessId -ne $PID })
    $rs = ($mine | Where-Object { $_.Name -eq 'rustc.exe' } | ForEach-Object { (Get-Process -Id $_.ProcessId -ErrorAction SilentlyContinue).WorkingSet64 / 1GB } | Measure-Object -Maximum).Maximum
    if (-not $rs) { $rs = 0 }
    $a = ""
    if ($f -lt 6) { $a = " ALERT free RAM under 6 GB" }
    "{0} free {1} GB rustc_max_ws {2} GB mine {3}{4}" -f (Utc), $f, [math]::Round($rs, 1), $mine.Count, $a | Add-Content "$w\mem.log"
    Start-Sleep -Seconds 30
}
