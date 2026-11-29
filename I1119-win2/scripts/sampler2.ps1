# every 30 s: UTC, committed GB, commit limit GB, headroom GB, the largest and the summed working set of rustc, cc1, link and
# cargo (GB), ALERT under 12 GB of headroom (t5's hand stop is under 8). It only logs. Stops when $run\stop_sampler2 exists.
. C:\Users\nathan\Source\i1119-run\common.ps1
while (-not (Test-Path "$run\stop_sampler2")) {
    $c, $l, $h = Commit
    $m = Get-Process rustc, cc1, link, cargo, maturin -ErrorAction SilentlyContinue | Measure-Object WorkingSet64 -Maximum -Sum
    $mx = 0; $sm = 0
    if ($m.Count) { $mx = [math]::Round($m.Maximum / 1GB, 1); $sm = [math]::Round($m.Sum / 1GB, 1) }
    $a = ""
    if ($h -lt 12) { $a = " ALERT headroom under 12 GB" }
    "{0} committed {1} limit {2} headroom {3} rustc_max_ws {4} tree_ws {5}{6}" -f (Utc), $c, $l, $h, $mx, $sm, $a | Add-Content "$run\mem.log"
    Start-Sleep -Seconds 30
}
