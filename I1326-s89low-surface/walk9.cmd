@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set PYTHONUTF8=1
"C:\Users\nathan\Source\venv-i1326u\Scripts\python.exe" -B -u "C:\Users\nathan\Source\choptuik-1326s89\solver\inner_conv\series_low_a.py" walk C:\Users\nathan\Source\out-1326s89\walk9 9 43 40 37 34 31 29 27 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 --seed=C:\Users\nathan\Source\out-1326s89\seeds_walk --exe=C:\Users\nathan\Source\out-1326s89\bin\ladder_newton_m.exe --above=46:2.033855911566,50:1.948220176121,56:1.844514371073,60.6557:1.779180135260 --a=0.028 --M=49 --J=300 --threads=2 --aim=3e-7 --afit --ustar=C:\Users\nathan\Source\out-1326s89\scan\ustar.json --setJ=1040 --leadM=0 --Jmax=1600 --setM=73 --cap=0.0499 --dJ=60 >> C:\Users\nathan\Source\out-1326s89\walk9.log 2>&1
echo exit %errorlevel% >> C:\Users\nathan\Source\out-1326s89\walk9.log
