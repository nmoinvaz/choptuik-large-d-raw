@echo off
start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; cd /d/choptuik-i1098-raw-live/I1169-win2/side && bash run_side.sh" 1>> D:\choptuik-i1098-raw-live\I1169-win2\side\run.out 2>&1
type nul > D:\choptuik-i1098-raw-live\I1169-win2\side\run.done
