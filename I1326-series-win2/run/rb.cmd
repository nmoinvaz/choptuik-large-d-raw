@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\rootB_17.npz --lift=21:130 --delta=0.5 --out=D:\choptuik-1326ser-out\states\rootB_21.npz >> D:\choptuik-1326ser-out\logs\rb.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\rootB_17.npz --lift=21:130 --delta=0.5 --out=D:\choptuik-1326ser-out\states\rootB_21.npz >> D:\choptuik-1326ser-out\logs\rb.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\rb.log
echo ### D:\choptuik-1326ser-out\scripts\prof.py B=D:\choptuik-1326ser-out\states\rootB_17.npz eight=D:\choptuik-1326ser-out\states\ls8b_D74.npz seven=D:\choptuik-1326ser-out\states\walk7\D74.npz six=D:\choptuik-1326ser-out\states\i6_D74_17_130.npz >> D:\choptuik-1326ser-out\logs\rb.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\prof.py B=D:\choptuik-1326ser-out\states\rootB_17.npz eight=D:\choptuik-1326ser-out\states\ls8b_D74.npz seven=D:\choptuik-1326ser-out\states\walk7\D74.npz six=D:\choptuik-1326ser-out\states\i6_D74_17_130.npz >> D:\choptuik-1326ser-out\logs\rb.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\rb.log
echo done > D:\choptuik-1326ser-out\run\rb.exit
