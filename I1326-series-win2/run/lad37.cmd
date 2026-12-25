@echo off
set OPENBLAS_NUM_THREADS=3
set OMP_NUM_THREADS=3
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_ladder.py run D:\choptuik-1326ser-out\states\states7\s7_D66_M29_J130.npz D:\choptuik-1326ser-out\rows\raw7c.csv --solution=7 --ladder=37:130,37:140 --states=D:\choptuik-1326ser-out\states\states7 >> D:\choptuik-1326ser-out\logs\lad37.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_ladder.py run D:\choptuik-1326ser-out\states\states7\s7_D66_M29_J130.npz D:\choptuik-1326ser-out\rows\raw7c.csv --solution=7 --ladder=37:130,37:140 --states=D:\choptuik-1326ser-out\states\states7 >> D:\choptuik-1326ser-out\logs\lad37.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lad37.log
echo done > D:\choptuik-1326ser-out\run\lad37.exit
