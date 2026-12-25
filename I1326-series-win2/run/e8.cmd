@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\lmfree.py D:\choptuik-1326ser-out\states\a8_17_130.npz 17:130 --a=0.025 --it=40 --out=D:\choptuik-1326ser-out\states\e8_17_130_a025.npz >> D:\choptuik-1326ser-out\logs\e8.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\lmfree.py D:\choptuik-1326ser-out\states\a8_17_130.npz 17:130 --a=0.025 --it=40 --out=D:\choptuik-1326ser-out\states\e8_17_130_a025.npz >> D:\choptuik-1326ser-out\logs\e8.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\e8.log
echo done > D:\choptuik-1326ser-out\run\e8.exit
