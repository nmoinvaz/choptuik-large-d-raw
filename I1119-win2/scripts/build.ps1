# #1119 step 3: hp's wheel with the memprof feature (release-dev: thin LTO, 16 codegen units), 2 jobs, normal priority.
# Starts only with 25 GB of commit headroom (t5, 2026-11-29).
. C:\Users\nathan\Source\i1119-run\common.ps1
$st = "$run\status_build.log"
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content $st }
$c, $l, $h = Commit
if ($h -lt 25) { Log "headroom $h GB under 25: not started (committed $c, limit $l)"; exit 1 }
Log "committed $c limit $l headroom $h GB"
Log ("multidouble " + (git -C "$src\multidouble-i1119-r51" log --oneline -1) + "; hp " + (git -C "$src\choptuik-i1119-mem" log --oneline -1))
$env:CARGO_TARGET_DIR = "$src\i1119-target"
$env:CARGO_BUILD_JOBS = "2"
$env:RUSTFLAGS = "-C target-cpu=native"
Set-Location "$src\choptuik-i1119-mem\hp"
New-Item -ItemType Directory -Force -Path "$run\dist", "$run\site_mem" | Out-Null
Log "build start"
& "$src\venv-i1058\Scripts\maturin.exe" build --profile release-dev --features python,memprof -i "$src\venv-i1058\Scripts\python.exe" --out "$run\dist" *> "$run\build.log"
Log "build exit $LASTEXITCODE"
$w = Get-ChildItem "$run\dist\hpkernel-*.whl" | Sort-Object LastWriteTime | Select-Object -Last 1
if (-not $w) { Log "no wheel"; exit 1 }
& "$src\venv-i1058\Scripts\python.exe" -m zipfile -e $w.FullName "$run\site_mem"
Copy-Item "$src\choptuik-i1119-mem\hp\python\hpkernel\__init__.py", "$src\choptuik-i1119-mem\hp\python\hpkernel\driver.py" "$run\site_mem\hpkernel\"
Log "done"
