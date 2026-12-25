@echo off
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\prof.py six=D:\choptuik-1326ser-out\states\i6_D74_17_130.npz seven=D:\choptuik-1326ser-out\states\walk7\D74.npz eight=D:\choptuik-1326ser-out\states\ls8b_D74.npz six21=D:\choptuik-1326ser-out\states\i6_D74_21_130.npz seven21=D:\choptuik-1326ser-out\states\i7_D74_21_130.npz >> D:\choptuik-1326ser-out\logs\prof.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\prof.py six=D:\choptuik-1326ser-out\states\i6_D74_17_130.npz seven=D:\choptuik-1326ser-out\states\walk7\D74.npz eight=D:\choptuik-1326ser-out\states\ls8b_D74.npz six21=D:\choptuik-1326ser-out\states\i6_D74_21_130.npz seven21=D:\choptuik-1326ser-out\states\i7_D74_21_130.npz >> D:\choptuik-1326ser-out\logs\prof.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\prof.log
echo done > D:\choptuik-1326ser-out\run\prof.exit
