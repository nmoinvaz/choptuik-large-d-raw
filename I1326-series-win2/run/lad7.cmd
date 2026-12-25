@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_ladder.py run D:\choptuik-1326ser-out\states\j030_D66_17_150.npz D:\choptuik-1326ser-out\rows\raw7.csv --solution=7 --ladder=21:150,25:150,25:170 --states=D:\choptuik-1326ser-out\states\states7 >> D:\choptuik-1326ser-out\logs\lad7.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_ladder.py run D:\choptuik-1326ser-out\states\j030_D66_17_150.npz D:\choptuik-1326ser-out\rows\raw7.csv --solution=7 --ladder=21:150,25:150,25:170 --states=D:\choptuik-1326ser-out\states\states7 >> D:\choptuik-1326ser-out\logs\lad7.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lad7.log
echo done > D:\choptuik-1326ser-out\run\lad7.exit
