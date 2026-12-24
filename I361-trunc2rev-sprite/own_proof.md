# My own derivation (written before reading sections 2-4 of A_all_truncation2.md)
Scaled power k coefficient fields f_k; <f>_a = sum ||f_k||_a/(k+1); Chat = exp(rho <E>_sigma / 2).
(I2) <fg>_a <= <f>_a ||g||_b (1/(l+m+1) <= 1/(l+1)); also <= <g> ||f||.
E': series phi' = (rho/2)(phi eps + s)(x), x in [0,1]; phi(1) = (rho/2) int_0^1 exp((rho/2) int_x^1 eps) s(x)dx
    <= (rho/2) Chat <s>.   c: ||c||, ||c_M|| <= Chat (E_M <= E in majorant, <E_M> <= <E>).
V': sources s = c_M d_E + (1-Pi)(c_M E_M): <s>_psi <= Chat <E> + Chat <E>  => a_c <= rho Chat^2 <E>.
    a_W <= a_c y + Chat y;  Phi-Phi_M: a_c Chat y/rho + Chat a_W/rho + Chat^2 y/rho
    = 2 Chat^3 <E> y + 2 Chat^2 y/rho = 2 Chat^2 y (Chat <E> + 1/rho)   [Theta' = Theta with gamma->Chat, eps->.<E>]
N': Y_t = Ybar + t e, |t| = tau e^{-sigma|mu|}: ||Y_t|| <= y + tau; <E_t> <= <E> + <Ybar> tau + <e^2> tau^2/2,
    <e^2> <= ||e||^2/(2j+1) <= ||e||^2 -> tau^2/2.  Cauchy: ||w'(0)||_psi <= Theta'(y+tau, <E_t>) e^{sigma|mu|}/tau.
D': delta c = 1/2 int Pi(delta c E_M + c_M delta E): ||delta c||_0 <= (rho/2) Chat_0 n_c <Ybar>_0 =: D0'
    (n_c = ||c||_0 + e^{-sigma(M+1)} a_c); tail D_sigma' = (rho/2) Chat_s^2 <Ybar>_sigma_d.
