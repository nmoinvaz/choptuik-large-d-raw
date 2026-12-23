# My derivation (written before reading j1_labelflow_M3.py or J1_flow_M3.md)
Sources: B5_inner.md 1.1-1.3 (Lemma 1, 2), B_chain 2.1, 2.3, 17.2, J1_lemma 4.
M = 3: P, Phi in C^O (O = {+-1,+-3}, dim 4 each), C on E = {0,+-2,+-4} (dim 5): 13 x 13. (M=1: 2+2+3 = 7.)
Inner system eps=0: P' = Phi/(2z); Phi' = Phi/(2z^2) + G0; C' = [C E0]/2, E0 = [PP]/2.
 z G0 = ((Cc^2 - I)/(2z)) Phi + Cc (B0 P - D2 Q0)/2 + z [C0' Q0] - D Phi/2,
 Cc X = [C X] (odd), Q0 = Cc^{-1}(Phi + D P), B0 = [[C E0] .], C0' = [C E0]/2, D = 1+i mu w, D2 = 2+i mu w.
Secant: psi_P' = psi_Phi/(2z); psi_Phi' = psi_Phi/(2z^2) + (J_P psi_P + J_F psi_Phi + J_C psi_C)/z;
 psi_C' = K_P psi_P + K_C psi_C, J,K = int_0^1 D(zG0, C-row)(Y^- + s psi) ds (secant Jacobian).
Generator: G = J_F(0) = [F^2 .] - 3/2 - i mu w (diag), F = P(0)/2, (Ct(0) = [FF]); G = V Lam V^-1; N(z) = V z^Lam.
Label: a~ = N^-1 e^{1/(2z)} psi_Phi, L = V a~. a~' = N^-1 ((J_F - G)/z) N a~ + N^-1 e^{1/2z}(J_P psi_P + J_C psi_C)/z.
Stiff: phi = e^{1/(2z)} psi: phi_P' = -phi_P/(2z^2) + phi_Phi/(2z); phi_C' = -phi_C/(2z^2) + K_P phi_P + K_C phi_C;
 phi_Phi' = (J_P phi_P + J_F phi_Phi + J_C phi_C)/z (the Phi/(2z^2) cancels).
 So A = [[-I/(2z^2), I/(2z), 0],[J_P/z, J_F/z, J_C/z],[K_P, 0, K_C - I/(2z^2)]]. Stiff sign: -1/(2z^2) on P and C rows.
Enclosure: J on Y_N(z) + tube of lemma S (|eta_j| <= rho z^{k_j}/w_j) plus segment to Y^- = sigma(Y^+).
I + R~(u*) = N(u*)^-1 X_{Phi,Phi} N(z1) + slow-start terms; z1 lower end, ball start from 0 by lemma L (eps_1).
