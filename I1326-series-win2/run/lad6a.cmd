@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_ladder.py run D:\choptuik-1326ser-out\states\c6try_25_110_46.npz D:\choptuik-1326ser-out\rows\raw6.csv --solution=6 --ladder=21:110,25:110,25:140 --states=D:\choptuik-1326ser-out\states\states6 >> D:\choptuik-1326ser-out\logs\lad6a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_ladder.py run D:\choptuik-1326ser-out\states\c6try_25_110_46.npz D:\choptuik-1326ser-out\rows\raw6.csv --solution=6 --ladder=21:110,25:110,25:140 --states=D:\choptuik-1326ser-out\states\states6 >> D:\choptuik-1326ser-out\logs\lad6a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lad6a.log
echo done > D:\choptuik-1326ser-out\run\lad6a.exit
