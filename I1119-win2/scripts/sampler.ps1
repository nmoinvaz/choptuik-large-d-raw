# one line a minute: UTC, committed GB, commit limit GB, headroom GB, and ALERT under 12 GB (#1098's sampler alerts under 8).
# It only logs. Stops when $run\stop_sampler exists.
. C:\Users\nathan\Source\i1119-run\common.ps1
while (-not (Test-Path "$run\stop_sampler")) {
    $c, $l, $h = Commit
    $a = ""
    if ($h -lt 12) { $a = " ALERT headroom under 12 GB" }
    "{0} committed {1} limit {2} headroom {3}{4}" -f (Utc), $c, $l, $h, $a | Add-Content "$run\commit.log"
    Start-Sleep -Seconds 60
}
