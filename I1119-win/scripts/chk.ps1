# #1119 step 3, laptop: cargo check (no code generation) of the same tree, to see whether the _hpkernel rustc's 17 GB comes
# before or in LLVM. Same limits: BelowNormal, 2 jobs, own folder, stopped by hand under 6 GB free.
. C:\Users\nathan\Source\i1119-win\common.ps1
$ErrorActionPreference = "Continue"
(Get-Process -Id $PID).PriorityClass = 'BelowNormal'
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content "$w\status.log" }
$f = FreeGB
if ($f -lt 12) { Log "free RAM $f GB under 12: not started"; exit 1 }
$env:PYO3_PYTHON = "C:\Users\nathan\AppData\Local\Programs\Python\Python310\python.exe"
$env:CARGO_BUILD_JOBS = "2"
$env:RUSTFLAGS = "-C target-cpu=native"
$env:CARGO_TARGET_DIR = "$w\target_chk"
Set-Location "$w\choptuik\hp"
Log "hp check start, free RAM $(FreeGB) GB"
cargo check --profile dev-o1 --features python,memprof *> "$w\check_hp.log"
Log "hp check exit $LASTEXITCODE"
if ($LASTEXITCODE -eq 0) { Log "done" }
