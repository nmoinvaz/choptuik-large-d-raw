@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### center_from_state.py D:\choptuik-1326ser-out\rows\full6.json D:\choptuik-1326ser-out\full_in\I1326-ladder\states\6_D46.npz D:\choptuik-1326ser-out\full_in\I1326-ladder\states\6_D63.npz >> D:\choptuik-1326ser-out\logs\cfs1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py center_from_state.py D:\choptuik-1326ser-out\rows\full6.json D:\choptuik-1326ser-out\full_in\I1326-ladder\states\6_D46.npz D:\choptuik-1326ser-out\full_in\I1326-ladder\states\6_D63.npz >> D:\choptuik-1326ser-out\logs\cfs1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\cfs1.log
echo done > D:\choptuik-1326ser-out\run\cfs1.exit
