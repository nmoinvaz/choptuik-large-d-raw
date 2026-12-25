@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### next_solution.py 6 17:80 3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz,5=D:\choptuik-1326ser-out\states\c5_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c6_from345.json >> D:\choptuik-1326ser-out\logs\p6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 6 17:80 3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz,5=D:\choptuik-1326ser-out\states\c5_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c6_from345.json >> D:\choptuik-1326ser-out\logs\p6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p6.log
echo ### next_solution.py 6 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz,5=D:\choptuik-1326ser-out\states\c5_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c6_from2345.json >> D:\choptuik-1326ser-out\logs\p6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 6 17:80 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz,5=D:\choptuik-1326ser-out\states\c5_17_80_46.npz --center=D:\choptuik-1326ser-out\rows\c6_from2345.json >> D:\choptuik-1326ser-out\logs\p6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p6.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\c6_from2345.json 6_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --out=D:\choptuik-1326ser-out\states\s6p_a40.npz >> D:\choptuik-1326ser-out\logs\p6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\c6_from2345.json 6_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.04 --go=1 --out=D:\choptuik-1326ser-out\states\s6p_a40.npz >> D:\choptuik-1326ser-out\logs\p6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p6.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\c6_from345.json 6_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.045 --go=1 --out=D:\choptuik-1326ser-out\states\s6p_a45.npz >> D:\choptuik-1326ser-out\logs\p6.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\c6_from345.json 6_sqrt 7:30,9:40,11:50,13:60,15:70,17:80 --a=0.045 --go=1 --out=D:\choptuik-1326ser-out\states\s6p_a45.npz >> D:\choptuik-1326ser-out\logs\p6.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\p6.log
echo done > D:\choptuik-1326ser-out\run\p6.exit
