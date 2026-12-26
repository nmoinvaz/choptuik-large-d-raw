# I1326-lowd-mm5: solutions 3 and up at low D, the center series in double-double and the shooting solver of RT's equations

macmini-m5-pro, https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch wip/i1326-lowd-speed of choptuik-large-d. Series: solver/inner_conv/ladder_newton_n.cpp built with -DDDNUM (ladder_dd.h), run by
series_low.py. RT: solver/rt/shoot (`rtshoot newton --noise`), run by solver/rt/rt_low.py and, for the first points, by scripts/rtw.sh.

series/s3/: walk.jsonl (one record a point, those of I1326-series-low-macm3 at D 8.8 to 12 included), solver.log, states/ (gzipped, the new D only).
rt/n9/: solution 3 on 48 points and nodes 0.07 ... 0.9, states and logs; the starts at D 9.4 to 12.5263 come from the series, those below from RT's own.
tests/: the timings and the controls: bench*.log (old build against new), mut.log (check_ladder_dd.py's mutations), ascan*.log (a and J, dh370),
x86.log (dh370), j*.log (tolerances of the RT solve). A file named refused_, rejected or new_ is not a point.
rt/rtwalk/: solution 3 from D 9.4 to 3.0026 (s3/, walk.jsonl; M256/ holds states on 192 points put on 256, as starts, apart from those walk.jsonl names) and
solution 4 (s4*/). rt/dh370/: dh370-fedora. x7/: solution 4 at D 11 to 6.5, start states and kicks (k_11.*). k7/: kicks of solution 3 at D 7. w5/, w6/: solution 4 at D 9.
hold1/, hold4/: `--hold` (branch wip/i1326-lowd-hold), test 1 and D 8 on 48 points. rt/kick3/: kicks of solution 3 at D 3.0065. rt/s4c64/, s4d7/, s4d9/, s4sv/: solution 4 on 64 and
96 points, the cut and its singular values; s4c64/h/: `--hold` at D 8.5 and 7.5. No Delta of solution 4 in these folders is a result.
