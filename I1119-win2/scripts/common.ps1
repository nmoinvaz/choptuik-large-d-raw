# #1119 step 3 on win2: shared helpers. Commit charge, not free memory, is the rule here (t5, 2026-11-29).
$src = "C:\Users\nathan\Source"
$run = "$src\i1119-run"
function Utc { (Get-Date).ToUniversalTime().ToString("yyyy-MM-dd HH:mm:ss") }
# committed GB, commit limit GB, headroom GB
function Commit {
    $v = @{}
    foreach ($s in (Get-Counter '\Memory\Committed Bytes', '\Memory\Commit Limit').CounterSamples) { $v[$s.Path.Split('\')[-1]] = $s.CookedValue }
    $c = $v['committed bytes'] / 1GB
    $l = $v['commit limit'] / 1GB
    [math]::Round($c, 1), [math]::Round($l, 1), [math]::Round($l - $c, 1)
}
