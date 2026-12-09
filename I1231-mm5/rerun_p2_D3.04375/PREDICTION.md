# D 3.04375 M 512, pass 2 restarted from its call-3 checkpoint, prediction written 2026-12-09 16:39 UTC before the start (t5's rule (b), #1231)

Stopped: pid 85781, 29 h 23 min in, pass 2 call 4 (4.4 h in, retrying with the dd4 Jacobian after "no decrease along the f64-Jacobian step"). Call-start |F|: p1 end 1.13e-26,
call 2 1.25e-27 (cut 9.0x, under 10x), call 3 7.75e-28 (1.6x, lam 0.00195), call 4 8.01e-28 (no decrease). Calls took 10877, 10385, 8752 s. At 1e-28 it cannot end before its cap (2026-12-10 03:16 UTC), with no pass-2 record.
Restart: highm_check.py lift as the lane's command, --tol=2e-27, PYTHONPATH=~/Source/site_i1129_port (the lifts' kernel), resuming the checkpoint after call 3 (cutrun_ckpt_after_call3.npz; its plan matches a fresh process's,
fingerprint dfe69975dedf4332, checked with that kernel). Its |F| is 8.0e-28, below tol, so call 1 takes its last step and reports converged: ONE Newton call, 8.8-10.4 ks (2.5-2.9 h) plus 4 min setup;
if the f64 step again fails to decrease and the dd4 retry runs, up to 4.5 h. Predicted end: 19:30-21:30 UTC 2026-12-09, |F| about 8e-28, Delta 2.4364591132719133 to 1e-30.
Then the known FileNotFoundError at the timing step after the state is written. Cap 24 h, nice 10, threads 5.
