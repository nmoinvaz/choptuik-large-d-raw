# #1119 step 3: the series tests of multidouble's perf/relaxed-window (Relaxed::release_below) on x86 backends, in my own
# checkout and target dir: portable, SSE2 (default), AVX2+FMA. This CPU (Core Ultra 7 265K) has no AVX-512.
. C:\Users\nathan\Source\i1119-run\common.ps1
$st = "$run\status_mdtest.log"
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content $st }
$c, $l, $h = Commit
if ($h -lt 30) { Log "headroom $h GB under 30: not started"; exit 1 }
$dir = "$src\i1119-mdtest"
if (-not (Test-Path $dir)) { git clone -q https://github.com/nmoinvaz/multidouble $dir 2>&1 | Out-Null }
git -C $dir fetch -q origin perf/relaxed-window
git -C $dir checkout -q --detach origin/perf/relaxed-window
Log ("multidouble at " + (git -C $dir log --oneline -1))
$env:CARGO_TARGET_DIR = "$src\i1119-mdtarget"
$env:CARGO_BUILD_JOBS = "2"
$cfgs = @(
    @("portable", "", "--features portable"),
    @("sse2", "", ""),
    @("avx2fma", "-C target-feature=+avx2,+fma", "")
)
Set-Location $dir
foreach ($c in $cfgs) {
    $env:RUSTFLAGS = $c[1]
    $out = "$run\out\mdtest_$($c[0]).txt"
    $t0 = Get-Date
    $cmd = "cargo test --release --test series $($c[2])"
    "RUSTFLAGS=$($env:RUSTFLAGS) $cmd" | Out-File $out -Encoding ascii
    cmd /c "cargo test --release --test series $($c[2]) -- --nocapture >> `"$out`" 2>&1"
    $rc = $LASTEXITCODE
    Log ("series tests $($c[0]) exit $rc, {0:N1} min" -f ((Get-Date) - $t0).TotalMinutes)
}
Log "mdtest done"
