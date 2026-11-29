# #1119 step 3 on the laptop: hp's memprof extension (dev-o1, 2 jobs, BelowNormal) and multidouble's python helpers,
# built with plain cargo (no maturin: nothing is installed) and laid out as a site dir under $w\site.
. C:\Users\nathan\Source\i1119-win\common.ps1
$ErrorActionPreference = "Continue"
(Get-Process -Id $PID).PriorityClass = 'BelowNormal'
$st = "$w\status.log"
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content $st }
$f = FreeGB
if ($f -lt 12) { Log "free RAM $f GB under 12: not started"; exit 1 }
Log "free RAM $f GB"
$py = "C:\Users\nathan\AppData\Local\Programs\Python\Python310\python.exe"
$env:PYO3_PYTHON = $py
$env:CARGO_BUILD_JOBS = "2"
$env:RUSTFLAGS = "-C target-cpu=native"
$env:GIT_TERMINAL_PROMPT = "0"
Set-Location $w
if (-not (Test-Path "$w\choptuik")) { git clone -q --depth 1 --branch wip/i1119-mem git@github.com:nmoinvaz/choptuik-large-d.git "$w\choptuik" *>> "$w\clone.log" }
if (-not (Test-Path "$w\multidouble")) { git clone -q --depth 1 --branch 5.1.0 https://github.com/nmoinvaz/multidouble.git "$w\multidouble" *>> "$w\clone.log" }
Log ("choptuik " + (git -C "$w\choptuik" log --oneline -1) + "; multidouble " + (git -C "$w\multidouble" log --oneline -1))
New-Item -ItemType Directory -Force -Path "$w\site\hpkernel", "$w\site\multidouble" | Out-Null
# multidouble's python helpers: opt-level 1 is enough for them
$env:CARGO_TARGET_DIR = "$w\target_md"
$env:CARGO_PROFILE_RELEASE_OPT_LEVEL = "1"
$env:CARGO_PROFILE_RELEASE_CODEGEN_UNITS = "16"
$env:CARGO_PROFILE_RELEASE_DEBUG_ASSERTIONS = "false"
Log "multidouble python build start"
Set-Location "$w\multidouble\python"
cargo build --release *> "$w\build_md.log"
Log "multidouble python build exit $LASTEXITCODE"
if ($LASTEXITCODE -ne 0) { exit 1 }
Copy-Item "$w\target_md\release\_multidouble.dll" "$w\site\multidouble\_multidouble.pyd" -Force
Copy-Item "$w\multidouble\python\pysrc\multidouble\*.py" "$w\site\multidouble\" -Force
Remove-Item Env:CARGO_PROFILE_RELEASE_OPT_LEVEL, Env:CARGO_PROFILE_RELEASE_CODEGEN_UNITS, Env:CARGO_PROFILE_RELEASE_DEBUG_ASSERTIONS
# hp
$env:CARGO_TARGET_DIR = "$w\target_hp"
Set-Location "$w\choptuik\hp"
Log "hp build start"
cargo build --profile dev-o1 --features python,memprof *> "$w\build_hp.log"
Log "hp build exit $LASTEXITCODE"
if ($LASTEXITCODE -ne 0) { exit 1 }
Copy-Item "$w\target_hp\dev-o1\_hpkernel.dll" "$w\site\hpkernel\_hpkernel.pyd" -Force
Copy-Item "$w\choptuik\hp\python\hpkernel\__init__.py", "$w\choptuik\hp\python\hpkernel\driver.py" "$w\site\hpkernel\" -Force
Log "done"
