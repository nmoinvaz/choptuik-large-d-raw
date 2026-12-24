#!/bin/bash
O=/Users/nathan/Source/out-361box3
/Users/nathan/.local/bin/wait-arriba log $O/logs/probe_p1000_L151.log -p '^end ' --existing --timeout 30m
$O/drive.sh probe_p1000_Jw130 interval 0 --cut=1 --Jw=130 --centre=$O/centre_p1000.json.gz --out=$O/probe_p1000_Jw130
$O/drive.sh probe_p300_Jw160 interval 0 --cut=1 --Jw=160 --ratio=11/10 --centre=$O/centre_p300.json.gz --out=$O/probe_p300_Jw160
