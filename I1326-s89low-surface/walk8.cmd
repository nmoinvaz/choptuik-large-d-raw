@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set PYTHONUTF8=1
"C:\Users\nathan\Source\venv-i1326u\Scripts\python.exe" -B -u "C:\Users\nathan\Source\choptuik-1326s89\solver\inner_conv\series_low_a.py" walk C:\Users\nathan\Source\out-1326s89\walk8 8 43 40 37 34 31 28 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 --seed=C:\Users\nathan\Source\out-1326s89\seeds_walk --exe=C:\Users\nathan\Source\out-1326s89\bin\ladder_newton_m.exe --above=46:1.997465128174,50:1.918980607575,56:1.823763511309,60.6557:1.763676472064 --a=0.02957 --M=41 --J=260 --threads=1 --aim=3e-7 --afit --dJ=60 --setJ=960 --leadM=0 --Jmax=1600 --cap=0.0509 --also=C:\Users\nathan\Source\out-1326s89\alad\states --setM=65 --ustar=C:\Users\nathan\Source\out-1326s89\scan\ustar.json >> C:\Users\nathan\Source\out-1326s89\walk8.log 2>&1
echo exit %errorlevel% >> C:\Users\nathan\Source\out-1326s89\walk8.log
