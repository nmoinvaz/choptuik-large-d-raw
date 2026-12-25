@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### next_solution.py 5 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c5_from1234.json >> D:\choptuik-1326ser-out\logs\rows1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 5 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c5_from1234.json >> D:\choptuik-1326ser-out\logs\rows1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\rows1.log
echo ### next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c4_from123.json >> D:\choptuik-1326ser-out\logs\rows1.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 4 17:80 1=D:\choptuik-1326ser-out\states\c1_17_80_46.npz,2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c4_from123.json >> D:\choptuik-1326ser-out\logs\rows1.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\rows1.log
echo done > D:\choptuik-1326ser-out\run\rows1.exit
