@echo off
cd /d C:\Users\nathan\Source\multidouble-i1121
git fetch -q origin wip/i1121-ntt-series > C:\Users\nathan\Source\i1121-final-fetch.log 2>&1
git checkout -q -B wip/i1121-ntt-series origin/wip/i1121-ntt-series >> C:\Users\nathan\Source\i1121-final-fetch.log 2>&1
call C:\Users\nathan\Source\i1121-final1.bat "" sse2 ""
call C:\Users\nathan\Source\i1121-final1.bat "-C target-feature=+avx2,+fma" avx2 ""
call C:\Users\nathan\Source\i1121-final1.bat "" portable "--features portable"
