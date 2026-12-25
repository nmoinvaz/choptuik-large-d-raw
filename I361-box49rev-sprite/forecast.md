# Forecast (written 2026-12-25 before reading the program in depth)

Most likely places for an error:
1. Disc interpolation (Lemma 5). The program bounds tau = max(Mh,Mw) r^-(PD+1)/(1-1/r) with r = rdisc/h. Lemma 5's
   statement needs a bound on the whole interval [-1,1] for the interpolant at nodes in [-1,1]; at 10 half-widths and
   PD = 11 it is r^-12 ~ 1e-12 times M. Risks: (a) M is computed with the disc constants at e_r but d, q are taken for
   the disc while the real-t block uses 1 (fine); (b) Lambda (Lebesgue constant) must be that of the actual nodes;
   (c) Lemma 5 as written bounds g - I_p g for Taylor series about t = 0 only, with nodes in [-1,1] -- ok if the
   disc is centred at the interval midpoint. Likely finding class: wording / gap in what Lemma 5's proof assumes
   (||I_p tau|| <= Lambda ||tau||_[-1,1], not 1+Lambda times the sup on the disc but fine).
2. Lemma 1 on the disc at e_r 0.0043: N, J+1 levels, d = 1/(1 - e1 (2J+4)) must be >0; at J = 66, e_r = 0.0043:
   e1 (2J+4) = 0.00432*136 = 0.588 < 1 OK. The condition q < 1 checked; the condition x<1 checked.
3. Join / assembly: the zero-width change cannot touch nonzero-width records (3 hunks, all guarded by s.h or wide).
Expected result: the claim stands for all D >= 240.1, findings only wording (e.g. "the same program", "no gap in D"
rounding of 240.10) and maybe one gap about the nodes' Lebesgue constant at degree 11.
Time forecast: whole job 4-5 h.

# Score (written 2026-12-25 05:01 UTC after the runs)

1. Disc interpolation: Lemma 5's bound is right (derived in the review, section 3); it needs r > 1, which the program does
   not test (finding 1, a gap, not triggered: r >= 10). The Lebesgue constant, which I suspected, is fine: the earlier
   review's piecewise Markov argument is valid for the sum, and the program's 2.5603 is above the rigorous 2.5486 and the
   maximum 2.5448. Forecast "likely a gap about Lebesgue": wrong; "a gap about r": right in kind.
2. Lemma 1 near its limit: it closes on all 17; on the last interval it closes at rdisc 1/6400 and not at 1/6000, the run
   used 1/8000. Forecast "e_r 0.0043 is close": right (0.7%), and not a soundness issue because the test is a SystemExit.
3. Join / zero-width change: forecast "four hunks inert": right (syntax-tree comparison equal).
Result forecast "claim stands, only wording and small gaps": right. Time forecast 4 to 5 h: wrong, about 50 min of work in all
(the program's own records made the assembly cheap; no interval was rerun).
