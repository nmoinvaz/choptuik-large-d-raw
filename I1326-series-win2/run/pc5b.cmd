@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser-out\scripts\exactrow.py D:\choptuik-1326ser-out\rows\x5.json D:\choptuik-1326ser-out\states\ref5_17_80_46.npz 5_exact >> D:\choptuik-1326ser-out\logs\pc5b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser-out\scripts\exactrow.py D:\choptuik-1326ser-out\rows\x5.json D:\choptuik-1326ser-out\states\ref5_17_80_46.npz 5_exact >> D:\choptuik-1326ser-out\logs\pc5b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\pc5b.log
echo ### next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c5_from234.json >> D:\choptuik-1326ser-out\logs\pc5b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 5 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c5_from234.json >> D:\choptuik-1326ser-out\logs\pc5b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\pc5b.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\x5.json 5_exact 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --out=D:\choptuik-1326ser-out\states\pc5_exact.npz >> D:\choptuik-1326ser-out\logs\pc5b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\x5.json 5_exact 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --out=D:\choptuik-1326ser-out\states\pc5_exact.npz >> D:\choptuik-1326ser-out\logs\pc5b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\pc5b.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\c5_from1234.json 5_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --L=2 --out=D:\choptuik-1326ser-out\states\pc5_sqrtL2.npz >> D:\choptuik-1326ser-out\logs\pc5b.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\c5_from1234.json 5_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --L=2 --out=D:\choptuik-1326ser-out\states\pc5_sqrtL2.npz >> D:\choptuik-1326ser-out\logs\pc5b.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\pc5b.log
echo done > D:\choptuik-1326ser-out\run\pc5b.exit
