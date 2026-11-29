# #1119 step 3 on the laptop, second try: hp's memprof extension with make_ctx!'s sizes cut from 15 to the one the states
# need (M 32, B = 4), in this clone only. The full list put the _hpkernel rustc past 17 GB (free RAM under 6 GB, 09:22 UTC).
. C:\Users\nathan\Source\i1119-win\common.ps1
$ErrorActionPreference = "Continue"
(Get-Process -Id $PID).PriorityClass = 'BelowNormal'
$st = "$w\status.log"
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content $st }
$f = FreeGB
if ($f -lt 12) { Log "free RAM $f GB under 12: not started"; exit 1 }
$env:PYO3_PYTHON = "C:\Users\nathan\AppData\Local\Programs\Python\Python310\python.exe"
$env:CARGO_BUILD_JOBS = "2"
$env:RUSTFLAGS = "-C target-cpu=native"
$env:CARGO_TARGET_DIR = "$w\target_hp"
$f = "$w\choptuik\hp\src\python.rs"
$t = Get-Content $f -Raw
$old = '[1, 2, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 40, 48, 64]'
if ($t.Contains($old)) { Set-Content -Path $f -Value $t.Replace($old, '[4]') -NoNewline; Log "make_ctx sizes cut to [4] in this clone" }
Set-Location "$w\choptuik\hp"
Log "hp build 2 start, free RAM $(FreeGB) GB"
cargo build --profile dev-o1 --features python,memprof *> "$w\build_hp2.log"
Log "hp build 2 exit $LASTEXITCODE"
if ($LASTEXITCODE -ne 0) { exit 1 }
New-Item -ItemType Directory -Force -Path "$w\site\hpkernel" | Out-Null
Copy-Item "$w\target_hp\dev-o1\_hpkernel.dll" "$w\site\hpkernel\_hpkernel.pyd" -Force
Copy-Item "$w\choptuik\hp\python\hpkernel\__init__.py", "$w\choptuik\hp\python\hpkernel\driver.py" "$w\site\hpkernel\" -Force
Log "done"
