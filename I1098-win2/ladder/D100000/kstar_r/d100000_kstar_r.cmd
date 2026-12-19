@echo off
start "" /wait /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH HP=C:/Users/nathan/Source/choptuik-nk/hp SITE=C:/Users/nathan/Source/site_d100k PY=C:/Users/nathan/Source/venv-i1098/Scripts/python.exe THREADS=10; cd /d/choptuik-i1098-raw-live/I1098-win2/ladder/D100000/kstar_r && bash d100000_kstar_r_win2.sh D:/choptuik-i1098-raw-live/I1098-win2/ladder/D100000" 1>> D:\choptuik-i1098-raw-live\I1098-win2\ladder\D100000\kstar_r\driver.log 2>&1
type nul > D:\choptuik-i1098-raw-live\I1098-win2\ladder\D100000\kstar_r\kstar_r.done
