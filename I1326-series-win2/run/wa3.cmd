@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\w8a_17_root.npz --lift=21:130 --delta=0.5 --out=D:\choptuik-1326ser-out\states\w8a_21.npz >> D:\choptuik-1326ser-out\logs\wa3.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py solve D:\choptuik-1326ser-out\states\w8a_17_root.npz --lift=21:130 --delta=0.5 --out=D:\choptuik-1326ser-out\states\w8a_21.npz >> D:\choptuik-1326ser-out\logs\wa3.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\wa3.log
echo done > D:\choptuik-1326ser-out\run\wa3.exit
