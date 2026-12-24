## 18. The Stokes derivative in multiprecision, and the rows at M = 5 (#1128)

**Verdict.** VERDICT

**D_k.** `stokes_mp.py` takes DJ from the variational equations along the certificate's path and M(ξ₁) from the same
Taylor integrator on the real axis, at 256 bits with a local tolerance of 10⁻³⁶. The fast solutions start at ξ = 0.063
from their asymptotic series. With y = y* + δ, D = ξP, S = zQ, z = ξ², and s = iμw, a fast solution is
(ξ u_P, z u_Q, u_C) e^(−1/(2z)), u = z^λ Σ c_j z^j, and

```math
2z^2u_P'+u_P=z\,d\Phi,\qquad 2z^2u_C'+u_C=z^2\,dCE,\qquad 2z^2u_Q'+u_Q=d[C\Phi]+z\,\big(d[CE\,P]-(2+s)u_Q\big),
```

with Φ = [C Q] − (1 + s)P, E = [P P]/2 and CE = [C E]. (λ, c_Q0) is an eigenpair of G = [F² ·] − 3/2 − iμw. The series
solves the integrator's linearized equations to RESID relative. The zero is the certificate's, refined by one Newton
step. Nothing is taken from `join2_weak.py`'s linear algebra.
