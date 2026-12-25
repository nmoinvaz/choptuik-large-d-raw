@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\diag.py 8a030=D:\choptuik-1326ser-out\states\ls8b_D74.npz 8a025=D:\choptuik-1326ser-out\states\w8a_17_root.npz 6a030=D:\choptuik-1326ser-out\states\i6_D74_17_130.npz 6a025=D:\choptuik-1326ser-out\states\i6a.npz 7a030=D:\choptuik-1326ser-out\states\walk7\D74.npz 7a025=D:\choptuik-1326ser-out\states\i7a.npz >> D:\choptuik-1326ser-out\logs\diag.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\diag.py 8a030=D:\choptuik-1326ser-out\states\ls8b_D74.npz 8a025=D:\choptuik-1326ser-out\states\w8a_17_root.npz 6a030=D:\choptuik-1326ser-out\states\i6_D74_17_130.npz 6a025=D:\choptuik-1326ser-out\states\i6a.npz 7a030=D:\choptuik-1326ser-out\states\walk7\D74.npz 7a025=D:\choptuik-1326ser-out\states\i7a.npz >> D:\choptuik-1326ser-out\logs\diag.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\diag.log
echo done > D:\choptuik-1326ser-out\run\diag.exit
