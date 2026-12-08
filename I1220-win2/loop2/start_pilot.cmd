@echo off
set DLIST=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2/loop2/d_list_pilot.txt
set LANES=1
start "" /wait /belownormal /b "C:\Program Files\Git\bin\bash.exe" -c "bash /c/Users/nathan/Source/raw-i1177-win2/I1220-win2/loop2/loop2_1220.sh" 1>> C:\Users\nathan\Source\raw-i1177-win2\I1220-win2\loop2\loop2_pilot.out 2>&1