@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_ladder.py run D:\choptuik-1326ser-out\states\states6\s6_D46_M29_J130.npz D:\choptuik-1326ser-out\rows\raw6.csv --solution=6 --ladder=29:110,33:110,37:110,37:118 --states=D:\choptuik-1326ser-out\states\states6 >> D:\choptuik-1326ser-out\logs\lad6d.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_ladder.py run D:\choptuik-1326ser-out\states\states6\s6_D46_M29_J130.npz D:\choptuik-1326ser-out\rows\raw6.csv --solution=6 --ladder=29:110,33:110,37:110,37:118 --states=D:\choptuik-1326ser-out\states\states6 >> D:\choptuik-1326ser-out\logs\lad6d.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lad6d.log
echo done > D:\choptuik-1326ser-out\run\lad6d.exit
