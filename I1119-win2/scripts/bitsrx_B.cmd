@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\nathan\Source\i1119-run\bits2.ps1 ref
powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\nathan\Source\i1119-run\bits2.ps1 win -mut 53 -only S13_j0,S13_j2,S13_j8_t1
