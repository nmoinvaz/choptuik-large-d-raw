@echo off
cd /d C:\Users\nathan\Source\i1121
if not exist multidouble git clone -q -b wip/i1121-ntt-series https://github.com/nmoinvaz/multidouble.git multidouble > clone.log 2>&1
cd /d C:\Users\nathan\Source\i1121\multidouble
git fetch -q origin wip/i1121-ntt-series >> ..\clone.log 2>&1
git checkout -q -B wip/i1121-ntt-series origin/wip/i1121-ntt-series >> ..\clone.log 2>&1
call C:\Users\nathan\Source\i1121\one.bat "-C target-cpu=native" native
call C:\Users\nathan\Source\i1121\one.bat "-C target-feature=+avx2,+fma" avx2
