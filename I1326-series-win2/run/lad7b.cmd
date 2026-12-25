@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_ladder.py run D:\choptuik-1326ser-out\states\states7\s7_D66_M25_J150.npz D:\choptuik-1326ser-out\rows\raw7.csv --solution=7 --ladder=29:130 --states=D:\choptuik-1326ser-out\states\states7 >> D:\choptuik-1326ser-out\logs\lad7b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_ladder.py run D:\choptuik-1326ser-out\states\states7\s7_D66_M25_J150.npz D:\choptuik-1326ser-out\rows\raw7.csv --solution=7 --ladder=29:130 --states=D:\choptuik-1326ser-out\states\states7 >> D:\choptuik-1326ser-out\logs\lad7b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lad7b.log
echo done > D:\choptuik-1326ser-out\run\lad7b.exit
