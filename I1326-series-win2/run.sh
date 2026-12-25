#!/bin/bash
# run.sh NAME CMDFILE: run the python lines of CMDFILE one after another, outside the session, below normal priority, T BLAS threads (default 2). A failing line does not stop the rest.
O='D:\choptuik-1326ser-out'; name=$1; cmd=/d/choptuik-1326ser-out/run/$name.cmd
[ -e $cmd ] && { echo "name $name used"; exit 1; }
{
  printf '@echo off\r\nset OPENBLAS_NUM_THREADS=%s\r\nset OMP_NUM_THREADS=%s\r\nset PYTHONIOENCODING=utf-8\r\ncd /d D:\\choptuik-1326ser\\solver\\inner_conv\r\n' ${T:-2} ${T:-2}
  while IFS= read -r line; do
    line=${line%$'\r'}; [ -z "$line" ] && continue
    printf '%s\r\n' "echo ### $line >> $O\\logs\\$name.log"
    printf '%s\r\n' "C:\\Users\\nathan\\Source\\venv-forms-rate\\Scripts\\python.exe -u $O\\scripts\\wrap.py $line >> $O\\logs\\$name.log 2>&1"
    printf '%s\r\n' "call echo exit %%ERRORLEVEL%% >> $O\\logs\\$name.log"
  done < $2
  printf 'echo done > %s\\run\\%s.exit\r\n' "$O" "$name"
} > $cmd
powershell -NoProfile -Command "\$s = New-CimInstance -ClassName Win32_ProcessStartup -ClientOnly -Property @{PriorityClass=[uint32]16384; ShowWindow=[uint16]0}; \$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine='cmd.exe /c $O\\run\\$name.cmd'; ProcessStartupInformation=\$s}; 'started pid ' + \$r.ProcessId + ' code ' + \$r.ReturnValue"
