@echo off
set OPENBLAS_NUM_THREADS=2
set OMP_NUM_THREADS=2
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### next_solution.py check D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610 >> D:\choptuik-1326ser-out\logs\chk.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py check D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610 >> D:\choptuik-1326ser-out\logs\chk.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\chk.log
echo ### next_solution.py check D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610 --mutate=nodeflate >> D:\choptuik-1326ser-out\logs\chk.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py next_solution.py check D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610 --mutate=nodeflate >> D:\choptuik-1326ser-out\logs\chk.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\chk.log
echo done > D:\choptuik-1326ser-out\run\chk.exit
