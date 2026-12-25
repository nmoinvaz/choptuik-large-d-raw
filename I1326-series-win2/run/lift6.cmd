@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_v.py go D:\choptuik-1326ser-out\states\defl_6_345_sqrt_17_80_0.npz 21:100:0.037:46,25:110:0.037:46 --out=D:\choptuik-1326ser-out\states\c6try --show=1 >> D:\choptuik-1326ser-out\logs\lift6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\defl_6_345_sqrt_17_80_0.npz 21:100:0.037:46,25:110:0.037:46 --out=D:\choptuik-1326ser-out\states\c6try --show=1 >> D:\choptuik-1326ser-out\logs\lift6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\lift6.log
echo done > D:\choptuik-1326ser-out\run\lift6.exit
