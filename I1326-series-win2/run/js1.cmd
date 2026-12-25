@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py jstep D:\choptuik-1326ser-out\states\walk7\D74.npz D:\choptuik-1326ser-out\states\i6_D74_21_130.npz D:\choptuik-1326ser-out\states\i7_D74_25_130.npz >> D:\choptuik-1326ser-out\logs\js1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py jstep D:\choptuik-1326ser-out\states\walk7\D74.npz D:\choptuik-1326ser-out\states\i6_D74_21_130.npz D:\choptuik-1326ser-out\states\i7_D74_25_130.npz >> D:\choptuik-1326ser-out\logs\js1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\js1.log
echo done > D:\choptuik-1326ser-out\run\js1.exit
