@echo off
rem the forward-port to main: wait for the release/5.1 final-tree run (cmd pid 16072), then the matrix on wip/i1121-ntt-series-main
:w
powershell -NoProfile -Command "if (Get-Process -Id 16072 -ErrorAction SilentlyContinue) { exit 1 } else { exit 0 }"
if errorlevel 1 ( ping -n 61 127.0.0.1 >nul & goto w )
cd /d C:\Users\nathan\Source\multidouble-i1121
git fetch -q origin wip/i1121-ntt-series-main > C:\Users\nathan\Source\i1121-main-fetch.log 2>&1
if not exist C:\Users\nathan\Source\multidouble-i1121-main git worktree add -q -f --detach C:\Users\nathan\Source\multidouble-i1121-main origin/wip/i1121-ntt-series-main >> C:\Users\nathan\Source\i1121-main-fetch.log 2>&1
cd /d C:\Users\nathan\Source\multidouble-i1121-main
git checkout -q --detach origin/wip/i1121-ntt-series-main >> C:\Users\nathan\Source\i1121-main-fetch.log 2>&1
call C:\Users\nathan\Source\i1121-main1.bat "" sse2 ""
call C:\Users\nathan\Source\i1121-main1.bat "-C target-feature=+avx2,+fma" avx2 ""
call C:\Users\nathan\Source\i1121-main1.bat "" portable "--features portable"
echo done > C:\Users\nathan\Source\i1121-main.done
