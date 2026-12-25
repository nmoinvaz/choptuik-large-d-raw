@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_ladder.py run D:\choptuik-1326ser-out\states\walk6c\Dinf.npz D:\choptuik-1326ser-out\rows\raw6inf.csv --solution=6 --ladder=25:130,33:130,33:140 --states=D:\choptuik-1326ser-out\states\states6 >> D:\choptuik-1326ser-out\logs\lad6inf.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_ladder.py run D:\choptuik-1326ser-out\states\walk6c\Dinf.npz D:\choptuik-1326ser-out\rows\raw6inf.csv --solution=6 --ladder=25:130,33:130,33:140 --states=D:\choptuik-1326ser-out\states\states6 >> D:\choptuik-1326ser-out\logs\lad6inf.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lad6inf.log
echo done > D:\choptuik-1326ser-out\run\lad6inf.exit
