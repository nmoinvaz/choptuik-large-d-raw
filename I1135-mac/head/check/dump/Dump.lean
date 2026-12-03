import DSS.Route3HeadKernel

/-! The kernel's balls of ΔR_j/K_ν, written out for the arb comparison. `headTerms` forms the lists once;
`headTerms_eq` shows it is the list of `headTerm`, the balls that `headAcc` sums and `headTerm_mem` encloses.
`headTermsF` is the mutation control: F2's sign flipped. -/

namespace DSS.Route3.HeadK

open DSS.Route3.Ball

def headTerms (nu : ℕ) (sh : ℤ) : List Cb :=
  let N := max (2 * nu) 10
  let X := v3 fun r => XL (ilab nu sh r) (damp r) N
  let Tn := XL nu (Cb.ofInt 1 0) N
  let U := v3 fun r => UL (ilab nu sh r) (X r) N
  let G := v3 fun p => v3 fun q => GLp (X p) (X q) N
  let Ss := (List.range N).map (SsB nu sh G U)
  let Sd := (List.range N).map (SdB nu sh G X)
  let D := D3L nu Ss Sd N
  let F := v3 (F2B nu sh)
  let E := v3 fun r => EB nu sh (F r) r
  let R := RL D Tn X E N
  (List.range N).map fun j => ((g R (j + 1)).sub (g R j)).add (dpsiB nu sh F j)

theorem headTerms_eq (nu : ℕ) (sh : ℤ) :
    headTerms nu sh = (List.range (max (2 * nu) 10)).map (headTerm nu sh) := rfl

def headTermsF (nu : ℕ) (sh : ℤ) : List Cb :=
  let N := max (2 * nu) 10
  let X := v3 fun r => XL (ilab nu sh r) (damp r) N
  let Tn := XL nu (Cb.ofInt 1 0) N
  let U := v3 fun r => UL (ilab nu sh r) (X r) N
  let G := v3 fun p => v3 fun q => GLp (X p) (X q) N
  let Ss := (List.range N).map (SsB nu sh G U)
  let Sd := (List.range N).map (SdB nu sh G X)
  let D := D3L nu Ss Sd N
  let F := v3 fun r => (F2B nu sh r).neg
  let E := v3 fun r => EB nu sh (F r) r
  let R := RL D Tn X E N
  (List.range N).map fun j => ((g R (j + 1)).sub (g R j)).add (dpsiB nu sh F j)

def ballLine (nu : ℕ) (sh : ℤ) (j : ℕ) (b : Cb) : String :=
  s!"{nu} {sh} {j} {b.re.m} {b.re.r} {b.im.m} {b.im.r} {b.ok}"

def cases : List (ℤ × List ℕ) :=
  [(-2, (List.range 10).map (2 * · + 3)), (0, (List.range 9).map (2 * · + 3)), (2, (List.range 15).map (2 * · + 3))]

def dumpLines (flip : Bool) : List String :=
  cases.flatMap fun (sh, nus) => nus.flatMap fun nu =>
    let L := if flip then headTermsF nu sh else headTerms nu sh
    ((List.range L.length).zip L).map fun (j, b) => ballLine nu sh j b

end DSS.Route3.HeadK

open DSS.Route3.HeadK in
#eval do
  IO.FS.writeFile "scratch1135/head/dump/lean_balls.txt" (String.intercalate "\n" (dumpLines false) ++ "\n")
  IO.FS.writeFile "scratch1135/head/dump/lean_balls_f2flip.txt" (String.intercalate "\n" (dumpLines true) ++ "\n")
  IO.println s!"P = 2^{DSS.Route3.Ball.S}"
