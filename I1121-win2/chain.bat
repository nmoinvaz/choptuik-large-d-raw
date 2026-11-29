@echo off
cd /d C:\Users\nathan\Source
if not exist multidouble-i1121 git clone -q -b wip/i1121-ntt-series https://github.com/nmoinvaz/multidouble.git multidouble-i1121 > C:\Users\nathan\Source\i1121-clone.log 2>&1
cd /d C:\Users\nathan\Source\multidouble-i1121
git fetch -q origin wip/i1121-ntt-series >> C:\Users\nathan\Source\i1121-clone.log 2>&1
git checkout -q -B wip/i1121-ntt-series origin/wip/i1121-ntt-series >> C:\Users\nathan\Source\i1121-clone.log 2>&1
call C:\Users\nathan\Source\i1121-test.bat "" sse2 ""
call C:\Users\nathan\Source\i1121-test.bat "-C target-feature=+avx2,+fma" avx2 ""
call C:\Users\nathan\Source\i1121-test.bat "" portable "--features portable"
