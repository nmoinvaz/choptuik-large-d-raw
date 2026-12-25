# I1328-rt-logs: the logs of rtshoot that solver/rt/data/rt_values.csv is read from

Machine: macbook-air-m3 (second to tenth, low2, s7b, v96), dh170-fedora (b4 to b21), dh610-fedora (chk1 to chk8, valsC, s7), Fly sprite (s2_walk_eps2.csv), 2026-12-24 and 25 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328

`collect.sh` holds the command that builds the table (set W to a checkout and run it from this folder). known.csv: the second solution's values of the other forms, for the
comparison. rtshoot solves the equations of Reiterer and Trubowitz as a multiple-shooting system in quad-double; its source is solver/rt/shoot on branch merge/i1328-rt of the
code repository. tenth.log was still being written when it was copied.
