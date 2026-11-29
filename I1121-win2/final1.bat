@echo off
cd /d C:\Users\nathan\Source\multidouble-i1121
set CARGO_PROFILE_RELEASE_LTO=off
set CC=
set CXX=
set RUSTFLAGS=%~1
set CARGO_TARGET_DIR=C:\Users\nathan\Source\i1121-target-%~2
set L=C:\Users\nathan\Source\i1121-final-%~2.log
date /t > %L%
time /t >> %L%
git log --oneline -n 1 >> %L%
powershell -NoProfile -c "(Get-CimInstance Win32_Processor).LoadPercentage" >> %L% 2>&1
cargo test --release %~3 -j1 >> %L% 2>&1
echo exit %errorlevel% >> %L%
powershell -NoProfile -c "(Get-CimInstance Win32_Processor).LoadPercentage" >> %L% 2>&1
time /t >> %L%
