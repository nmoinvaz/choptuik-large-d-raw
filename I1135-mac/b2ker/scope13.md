**t5k: scope of item 13, the kernel and the eigenvectors of Lemma B2(M) on the real fields** (recommended in issuecomment-7348809672, queued after item 12; item 12's closing waits on its `ci_review.py` run)

Appendix A's row for Lemma B2 gives "the kernel and the eigenvectors on the real fields (proved on the complex coefficients)". `FastEigenvaluesMReal.lean` restricts the Jacobian to the real fields (`jacR`) and proves its characteristic polynomial there, not its kernel or its eigenvectors. New file `lean/DSS/FastEigenvaluesMRealKer.lean`, with the hypotheses of `lemmaB2M_real` (p and c real, x ≠ 0 real, x² ≠ γᵢ²) and, where named, no γᵢ = 0 (as in `lemmaB2M_kernel`).

Targets:
1. `kernel_real`, `finrank_ker`, `rootMult_zero`: with no γᵢ = 0, a real perturbation Y has 𝒥Y = 0 exactly when δp + δm = 0 and δb = 0, and 𝒥²Y = 0 gives 𝒥Y = 0. The real kernel has real dimension #odd + #even (4N + 1 for M = 2N − 1), the multiplicity of the root 0 of `jacR`'s characteristic polynomial over ℝ.
2. `eig_real`, `charpoly_CR`: [c ·] maps the real odd fields to themselves and is symmetric there for the real inner product. So it has a real orthonormal eigenbasis aⱼ with real eigenvalues dⱼ, and ∏ⱼ (X − dⱼ) = ∏ᵢ (X − γᵢ): the eigenvalues of the complex coefficients, with their multiplicities.
3. `dirs_real`: for real a with [c a] = d a, the real perturbation with (δu, δv) = (d a, x a) and δb = δc = 0 has 𝒥Y = λ_u(d) Y. For real β, Y_b(β) is real with rate −1/x. The left coordinate x δu + 2[[c δb] p] of a real perturbation is real and moves by Λ_u.
4. `eigenbasis_real`: with no γᵢ = 0, the directions of 3 for the aⱼ and for a real basis of the even fields, with the kernel's (ν, −ν, 0, 0) and (0, 0, 0, κ), form a real basis of the real system, in which `jacR` is diagonal.

Controls (false statements proved false): item 1 without "no γᵢ = 0" (M = 1, x = 1, c = 1 + 2 cos 2θ, whose γᵢ are 0 and 2: the real (2 sin θ, 2 sin θ, 0, 0) is in the kernel with δp + δm ≠ 0); item 2 without c real (c = i maps 2 cos θ to 2i cos θ); item 3 with δu and δv exchanged (M = 1, x = 2, c = 1, a = 2 cos θ: no such eigenvector).

Independent check (numerical evidence): numpy, from def:Mmodel's linearized equations written in cos/sin unknowns with pointwise products on a grid of angles, sharing none of the Lean definitions. At M = 1, 3, 5, 7 with random real c and p, it checks the real null space's dimension by SVD against #odd + #even and that of the square, the rank of the real eigenvector matrix, and the eigen-equations of the directions of 3. Mutations: c with a γ = 0, the exchanged direction. It has no solves, so the rule to seed from stored converged solves does not apply.

Review files `MustFail1135zt` (and `zu` if needed) and `Axioms1135zt`; `ci_review.py`, `check_numbers.py --selftest`; raw `I1135-mac/b2ker/`. The Lean file is at 939e2704 (it compiles; the review files come next). ETA about 4 h.

