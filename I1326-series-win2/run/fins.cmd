@echo off
set OPENBLAS_NUM_THREADS=4
set OMP_NUM_THREADS=4
set PYTHONIOENCODING=utf-8
cd /d D:\choptuik-1326ser\solver\inner_conv
echo ### D:\choptuik-1326ser\solver\inner_conv\next_solution.py check D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610 >> D:\choptuik-1326ser-out\logs\fins.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\next_solution.py check D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610 >> D:\choptuik-1326ser-out\logs\fins.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fins.log
echo ### D:\choptuik-1326ser\solver\inner_conv\next_solution.py check D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610 --mutate=nodeflate >> D:\choptuik-1326ser-out\logs\fins.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\next_solution.py check D:\choptuik-1326ser-out\raw_in\I361-ladder-dh610 --mutate=nodeflate >> D:\choptuik-1326ser-out\logs\fins.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fins.log
echo ### D:\choptuik-1326ser\solver\inner_conv\conv_ladder.py check >> D:\choptuik-1326ser-out\logs\fins.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\conv_ladder.py check >> D:\choptuik-1326ser-out\logs\fins.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fins.log
echo ### D:\choptuik-1326ser\solver\inner_conv\conv_ladder.py check --mutate=swap >> D:\choptuik-1326ser-out\logs\fins.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\conv_ladder.py check --mutate=swap >> D:\choptuik-1326ser-out\logs\fins.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fins.log
echo ### D:\choptuik-1326ser\solver\inner_conv\conv_ladder.py check --mutate=full >> D:\choptuik-1326ser-out\logs\fins.log
C:\Users\nathan\Source\venv-forms-rate\Scripts\python.exe -u D:\choptuik-1326ser-out\scripts\wrap.py D:\choptuik-1326ser\solver\inner_conv\conv_ladder.py check --mutate=full >> D:\choptuik-1326ser-out\logs\fins.log 2>&1
call echo exit %%ERRORLEVEL%% >> D:\choptuik-1326ser-out\logs\fins.log
echo done > D:\choptuik-1326ser-out\run\fins.exit
