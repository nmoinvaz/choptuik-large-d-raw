@echo off
start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "export PATH=/usr/bin:/bin:/mingw64/bin:$PATH; cd /d/choptuik-i1098-raw-live/I1157-win2/bits-main && bash run_main1157.sh" 1>> D:\choptuik-i1098-raw-live\I1157-win2\bits-main\run.out 2>&1
type nul > D:\choptuik-i1098-raw-live\I1157-win2\bits-main\run.done
