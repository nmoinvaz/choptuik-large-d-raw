# #1119 step 3: clippy of multidouble's perf/relaxed-window on x86 backends in my own checkout and target dir, as CLAUDE.md asks:
# --all-targets --features mutate -D warnings on SSE2 (default), AVX2+FMA, and once with portable,mutate. No AVX-512 CPU here, and
# clippy needs none for a build: AVX-512 is linted with its target features set.
. C:\Users\nathan\Source\i1119-run\common.ps1
$st = "$run\status_mdclippy2.log"
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content $st }
$c, $l, $h = Commit
if ($h -lt 30) { Log "headroom $h GB under 30: not started"; exit 1 }
$dir = "$src\i1119-mdtest"
git -C $dir fetch -q origin perf/relaxed-window
git -C $dir checkout -q --detach origin/perf/relaxed-window
Log ("multidouble at " + (git -C $dir log --oneline -1))
$env:CARGO_TARGET_DIR = "$src\i1119-mdtarget"
$env:CARGO_BUILD_JOBS = "2"
# an explicit --target keeps RUSTFLAGS off the build scripts, which run on this CPU (no AVX-512)
$cfgs = @(
    , @("avx512", "-C target-feature=+avx512f,+avx512dq,+avx512vl,+fma", "--target x86_64-pc-windows-msvc --features mutate")
)
Set-Location $dir
foreach ($c in $cfgs) {
    $env:RUSTFLAGS = $c[1]
    $out = "$run\out\mdclippy2_$($c[0]).txt"
    $t0 = Get-Date
    "RUSTFLAGS=$($env:RUSTFLAGS) cargo clippy --all-targets $($c[2]) -- -D warnings" | Out-File $out -Encoding ascii
    cmd /c "cargo clippy --all-targets $($c[2]) -- -D warnings >> `"$out`" 2>&1"
    Log ("clippy $($c[0]) exit $LASTEXITCODE, {0:N1} min" -f ((Get-Date) - $t0).TotalMinutes)
}
Log "mdclippy2 done"
