@echo off
rem #1157 laptop (winb): build main's hp natively (AVX-512) and run the four bit checks. One driver, BelowNormal, started by WMI (conhost.exe --headless cmd.exe /c this file). Order: t5 hc 2026-12-04.
set "OUT=C:\Users\nathan\Source\choptuik-large-d-raw-754\I1157-win\bits-avx512"
set "REFS=C:\choptuik-main-avx512-refs"
set "VENV=C:\choptuik-main-avx512-venv"
set "PY=%VENV%\Scripts\python.exe"
set "VIRTUAL_ENV=/c/choptuik-main-avx512-venv"
set "PATH=%VENV%\Scripts;C:\Users\nathan\.cargo\bin;C:\Program Files\Git\cmd;%PATH%"
set "PYTHONDONTWRITEBYTECODE=1"
set "CARGO_BUILD_JOBS=4"
set "RUSTFLAGS=-C target-cpu=native"
set "OMP_NUM_THREADS=1"
set "OPENBLAS_NUM_THREADS=1"
set "MKL_NUM_THREADS=1"
set "RAYON_NUM_THREADS=4"
cd /d C:\choptuik-main-avx512\hp
"%PY%" -c "import datetime;print(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))" > "%OUT%\build.start"
rem hp/build.sh: maturin build (release, fat LTO, RUSTFLAGS -C target-cpu=native), pip install of the wheel, then multidouble's Python package
"C:\Program Files\Git\bin\bash.exe" build.sh > "%OUT%\build.log" 2>&1
set "RC=%errorlevel%"
>"%OUT%\build.exit" echo %RC%
"%PY%" -c "import datetime;print(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))" > "%OUT%\build.end"
if not "%RC%"=="0" goto done
"%PY%" -c "import hpkernel; print(hpkernel.isa())" > "%OUT%\isa.txt" 2>&1
findstr /i "avx512" "%OUT%\isa.txt" > nul
if errorlevel 1 goto noisa
rem the four checks (win2's and dh170's commands); the stored references are copies of the raw repository's files (blobs in README)
"%PY%" highm_check.py ref --compare=%REFS%\ref_new.json --Ms=48,64,80 > "%OUT%\check_ref.log" 2>&1
>"%OUT%\check_ref.exit" echo %errorlevel%
"%PY%" highm_check.py scaled --compare=%REFS%\scaled_main.json > "%OUT%\check_scaled.log" 2>&1
>"%OUT%\check_scaled.exit" echo %errorlevel%
"%PY%" highm_check.py jets --compare=%REFS%\jets_inputs.json > "%OUT%\check_jets.log" 2>&1
>"%OUT%\check_jets.exit" echo %errorlevel%
"%PY%" highm_check.py jets --compare=%REFS%\jets_inputs.json --mutate=kappa > "%OUT%\check_jets_mutate_kappa.log" 2>&1
>"%OUT%\check_jets_mutate_kappa.exit" echo %errorlevel%
rem extra, not asked (dh170's control, since ref has none of its own): ref against a reference with one hash character changed must exit 1
"%PY%" highm_check.py ref --compare=%REFS%\ref_new_tampered.json --Ms=48 > "%OUT%\check_ref_control.log" 2>&1
>"%OUT%\check_ref_control.exit" echo %errorlevel%
goto done
:noisa
>"%OUT%\NO_AVX512.txt" echo hpkernel.isa() does not report avx512; the checks were not run
:done
"%PY%" -c "import datetime;print(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))" > "%OUT%\driver.end"
