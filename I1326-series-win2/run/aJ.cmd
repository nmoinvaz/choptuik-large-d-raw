@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c6try_25_110_46.npz 17:90:0.045:46,17:110:0.045:46,17:130:0.045:46,17:150:0.045:46 --out=D:\choptuik-1326ser-out\states\aJ_0.045 >> D:\choptuik-1326ser-out\logs\aJ.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c6try_25_110_46.npz 17:90:0.045:46,17:110:0.045:46,17:130:0.045:46,17:150:0.045:46 --out=D:\choptuik-1326ser-out\states\aJ_0.045 >> D:\choptuik-1326ser-out\logs\aJ.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\aJ.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c6try_25_110_46.npz 17:90:0.03:46,17:110:0.03:46,17:130:0.03:46,17:150:0.03:46 --out=D:\choptuik-1326ser-out\states\aJ_0.03 >> D:\choptuik-1326ser-out\logs\aJ.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c6try_25_110_46.npz 17:90:0.03:46,17:110:0.03:46,17:130:0.03:46,17:150:0.03:46 --out=D:\choptuik-1326ser-out\states\aJ_0.03 >> D:\choptuik-1326ser-out\logs\aJ.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\aJ.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c6try_25_110_46.npz 17:90:0.055:46,17:110:0.055:46,17:130:0.055:46,17:150:0.055:46 --out=D:\choptuik-1326ser-out\states\aJ_0.055 >> D:\choptuik-1326ser-out\logs\aJ.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c6try_25_110_46.npz 17:90:0.055:46,17:110:0.055:46,17:130:0.055:46,17:150:0.055:46 --out=D:\choptuik-1326ser-out\states\aJ_0.055 >> D:\choptuik-1326ser-out\logs\aJ.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\aJ.log
echo ### conv_v.py go D:\choptuik-1326ser-out\states\c6try_25_110_46.npz 17:90:0.037:46,17:110:0.037:46,17:130:0.037:46,17:150:0.037:46 --out=D:\choptuik-1326ser-out\states\aJ_0.037 >> D:\choptuik-1326ser-out\logs\aJ.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_v.py go D:\choptuik-1326ser-out\states\c6try_25_110_46.npz 17:90:0.037:46,17:110:0.037:46,17:130:0.037:46,17:150:0.037:46 --out=D:\choptuik-1326ser-out\states\aJ_0.037 >> D:\choptuik-1326ser-out\logs\aJ.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\aJ.log
echo done > D:\choptuik-1326ser-out\run\aJ.exit
