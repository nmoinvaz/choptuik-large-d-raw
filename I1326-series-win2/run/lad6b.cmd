@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_ladder.py run D:\choptuik-1326ser-out\states\aJ_0.045_17_130_46.npz D:\choptuik-1326ser-out\rows\raw6.csv --solution=6 --ladder=21:130,25:130,29:130,29:145 --states=D:\choptuik-1326ser-out\states\states6 >> D:\choptuik-1326ser-out\logs\lad6b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_ladder.py run D:\choptuik-1326ser-out\states\aJ_0.045_17_130_46.npz D:\choptuik-1326ser-out\rows\raw6.csv --solution=6 --ladder=21:130,25:130,29:130,29:145 --states=D:\choptuik-1326ser-out\states\states6 >> D:\choptuik-1326ser-out\logs\lad6b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lad6b.log
echo done > D:\choptuik-1326ser-out\run\lad6b.exit
