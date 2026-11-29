@echo off
:wait
findstr /b "exit" C:\Users\nathan\Source\i1121-final-portable.log >nul 2>&1 && goto go
ping -n 31 127.0.0.1 >nul
goto wait
:go
for %%c in (sse2 avx2 portable) do copy /y C:\Users\nathan\Source\i1121-final-%%c.log C:\Users\nathan\Source\i1121-final-%%c-17bd785.log
call C:\Users\nathan\Source\i1121-final.bat
