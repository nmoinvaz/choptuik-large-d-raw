# #1119 step 3 on win2: two memprof builds of hp's extension (profile dev-o1 as on the Mac and the laptop, 2 jobs, Normal
# priority): ref = wip/i1119-mem at aaf596f (the profiler only), new = e94cc905 (the same plus the four horizon rings; only
# hp/src/form_s.rs differs). Starts only with 40 GB of commit headroom (t5, 2026-11-29). Each build is capped at 3 h and
# logs its wall time and the peak working set (largest rustc, and the sum of rustc, cc1, link, cargo and maturin).
. C:\Users\nathan\Source\i1119-run\common.ps1
$st = "$run\status_build.log"
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content $st }
$c, $l, $h = Commit
if ($h -lt 40) { Log "headroom $h GB under 40: not started (committed $c, limit $l)"; exit 1 }
Log "committed $c limit $l headroom $h GB"
$wt = "$src\choptuik-i1119-mem"
$py = "$src\venv-i1058\Scripts\python.exe"
$env:CARGO_TARGET_DIR = "$src\i1119-target"
$env:CARGO_BUILD_JOBS = "2"
$env:RUSTFLAGS = "-C target-cpu=native"
function Build($tag) {
    Log ("build $tag start; multidouble " + (git -C "$src\multidouble-i1119-r51" log --oneline -1) + "; hp " + (git -C $wt log --oneline -1) + "; form_s.rs " + ((Get-FileHash "$wt\hp\src\form_s.rs" -Algorithm SHA256).Hash.Substring(0, 12)))
    New-Item -ItemType Directory -Force -Path "$run\dist_$tag", "$run\site_$tag" | Out-Null
    $t0 = Get-Date
    $p = Start-Process -FilePath "$src\venv-i1058\Scripts\maturin.exe" -ArgumentList @("build", "--profile", "dev-o1", "--features", "python,memprof", "-i", $py, "--out", "$run\dist_$tag") `
        -WorkingDirectory "$wt\hp" -RedirectStandardOutput "$run\build_$tag.out.log" -RedirectStandardError "$run\build_$tag.err.log" -PassThru -NoNewWindow
    $mx = 0.0; $sm = 0.0; $capped = $false
    while (-not $p.HasExited) {
        Start-Sleep -Seconds 15
        $m = Get-Process rustc, cc1, link, cargo, maturin -ErrorAction SilentlyContinue | Measure-Object WorkingSet64 -Maximum -Sum
        if ($m.Count) { $mx = [math]::Max($mx, $m.Maximum / 1GB); $sm = [math]::Max($sm, $m.Sum / 1GB) }
        if (((Get-Date) - $t0).TotalHours -ge 3) {
            $capped = $true
            taskkill /T /F /PID $p.Id | Out-Null
            Log "build $tag reached the 3 h cap and was stopped"
            break
        }
    }
    $p.WaitForExit()
    $mins = [math]::Round(((Get-Date) - $t0).TotalMinutes, 1)
    Log ("build $tag exit $($p.ExitCode) wall $mins min, peak working set: largest process {0:N1} GB, sum {1:N1} GB" -f $mx, $sm)
    if ($capped -or $p.ExitCode -ne 0) { exit 1 }
    $w = Get-ChildItem "$run\dist_$tag\hpkernel-*.whl" | Sort-Object LastWriteTime | Select-Object -Last 1
    if (-not $w) { Log "no wheel for $tag"; exit 1 }
    & $py -m zipfile -e $w.FullName "$run\site_$tag"
    Copy-Item "$wt\hp\python\hpkernel\__init__.py", "$wt\hp\python\hpkernel\driver.py" "$run\site_$tag\hpkernel\"
}
Build ref
git -C $wt fetch -q origin wip/i1119-mem
git -C $wt checkout e94cc905 -- hp/src/form_s.rs
Log ("form_s.rs from " + (git -C $wt rev-parse --short e94cc905))
Build new
git -C $wt checkout aaf596f5 -- hp/src/form_s.rs
Log "done"
