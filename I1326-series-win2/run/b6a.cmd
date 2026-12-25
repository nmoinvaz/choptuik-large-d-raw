@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### next_solution.py 6 21:100 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz,5=D:\choptuik-1326ser-out\states\c5_17_80_46.npz --law=sqrt --dry=1 --out=D:\choptuik-1326ser-out\states\blend6.npz >> D:\choptuik-1326ser-out\logs\b6a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py 6 21:100 2=D:\choptuik-1326ser-out\states\c2_17_80_46.npz,3=D:\choptuik-1326ser-out\states\c3_17_80_46.npz,4=D:\choptuik-1326ser-out\states\c4_17_80_46.npz,5=D:\choptuik-1326ser-out\states\c5_17_80_46.npz --law=sqrt --dry=1 --out=D:\choptuik-1326ser-out\states\blend6.npz >> D:\choptuik-1326ser-out\logs\b6a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\b6a.log
echo ### conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 17:80,21:100 --a=0.045 --base=D:\choptuik-1326ser-out\states\blend6.npz --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\s6b46.npz >> D:\choptuik-1326ser-out\logs\b6a.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py conv_seed.py D:\choptuik-1326ser-out\rows\full6.json states/6_D46 17:80,21:100 --a=0.045 --base=D:\choptuik-1326ser-out\states\blend6.npz --go=1 --show=1 --out=D:\choptuik-1326ser-out\states\s6b46.npz >> D:\choptuik-1326ser-out\logs\b6a.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\b6a.log
echo done > D:\choptuik-1326ser-out\run\b6a.exit
