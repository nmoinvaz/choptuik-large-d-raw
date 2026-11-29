@echo off
:wait
findstr /b "exit" C:\Users\nathan\Source\i1121\test-avx2.log >nul 2>&1 && goto go
ping -n 31 127.0.0.1 >nul
goto wait
:go
copy /y C:\Users\nathan\Source\i1121\test-native.log C:\Users\nathan\Source\i1121\test-native-17bd785.log
copy /y C:\Users\nathan\Source\i1121\test-avx2.log C:\Users\nathan\Source\i1121\test-avx2-17bd785.log
call C:\Users\nathan\Source\i1121\run.bat
