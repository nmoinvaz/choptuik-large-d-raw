@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\weak2.py jstep D:\choptuik-1326ser-out\states\w8a_J160_root.npz D:\choptuik-1326ser-out\states\w8_J150.npz D:\choptuik-1326ser-out\states\w8_25.npz D:\choptuik-1326ser-out\states\ls8b_D74.npz >> D:\choptuik-1326ser-out\logs\js2.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\weak2.py jstep D:\choptuik-1326ser-out\states\w8a_J160_root.npz D:\choptuik-1326ser-out\states\w8_J150.npz D:\choptuik-1326ser-out\states\w8_25.npz D:\choptuik-1326ser-out\states\ls8b_D74.npz >> D:\choptuik-1326ser-out\logs\js2.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\js2.log
echo done > D:\choptuik-1326ser-out\run\js2.exit
