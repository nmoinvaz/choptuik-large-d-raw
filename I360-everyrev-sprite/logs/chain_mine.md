# My chain, written before reading "The conditions, by name" of A_every_M.md (read before: A_every_M lines 1-33, A_simple_zero.md)
date -u: $(filled below)
C1  Program closes at M=9: x*=(Y,w) solves F=0 in the program's Banach space, ||I-A+DF||<1 (certified, two programs).
    Hyp: the program's system IS the M-harmonic model of A_lemmas_M s1 (Lemma 0 / Lemma M); the program's data a* (M+1 reals) are the formal-series data.
C2  H1 (Braaksma) for the M-harmonic system: Z+- = lateral sums of formal series Zhat(a*), Gevrey-1, sectors, one singular direction arg u=0.
C3  Zhat(a*) = Y* converges => Z+ = Z- = y* (A_stokes_link Thm 1; Watson/uniqueness). Hyp: H1. Gives S(a*)=0, Delta=0 on (0,u1].
C4  Z+-(u;a) holomorphic in a with uniform asymptotics on the ray 3pi/4 (B3_borel s7.2, Lemma B4.P). Hyp: H1 with parameters, uniformity in a.
C5  Doubled system (Z,W): H1 again (leading matrix diagonalizable 0,1/2 - shown). Lemma U => d_a Z+- = W+-.  => dDelta = g=W+-W-.
C6  Lemma C (linear): fast part of g at one small u1 = 0 => g = 0 (|x|<=16Ku|f|, u1<=1/(16K)). Hyp: u1 below sector radius, rho, 1/(16K).
C7  g=0 => W+=W- => Wh converges (Thm 2 for doubled system; H1 doubled) => h analytic in |u|<rho (linear ODE, coefficients analytic in |u|<rho from y*).
C8  k=(dY,w') in ker DF(x*) coefficient by coefficient (differentiate F(Y(a),w(a))=0, a in slice C1=0), finite norm at rho'<rho; Lemma R:
    DF_rho' injective for rho' near rho from closing inequality => k=0 => a'=0. Hyp: program's DF acts on same space as k (harmonics<=M, includes any extra program unknowns e.g. delta c); phase row.
C9  => DS(a*) injective, S: R^(M+1)->R^(M+1), nonsingular; isolated zero by inverse function thm (S real-analytic).
C10 Transfer to Thm A(M) jump J_D(xi1;x): J_D = Phi(xi1,u1) * Delta(u1) with Phi invertible flow of the linear eq u^2 Delta' = Mbar Delta, Mbar = int H_Z(Z-+tDelta)dt.
    At a zero Delta=0, so DJ = Phi Dg(u1). Needs: components of J_D chosen are a coordinate system on the (M+1)-real-dim reflection-symmetric solution space (matrix?), same variables x<->a (A, w/winf, B,C with Y=2F_mu normalisation), same phase C1=0.
Points to test: C4 (analyticity in a with u1-uniformity), C6 (is "fast part" f well-defined: f = V + coupling*C; u1 depends on a*), C8 (finite norm: h analytic in |u|<rho gives finite norm of its coefficients at rho'<rho, but coefficient sequences in the program's norm need ALL harmonics |mu|<=M and the c-tail),
C10 (what selector), phase/sign convention B_nu, C_nu between charts, and "simple" for the jump of Thm A: J_D has M+1 real components? 
2026-12-25 02:02
