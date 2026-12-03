/-! Kernel throughput pilot, fixed point: a real ball is m·2^-S ± r·2^-S (m : Int, r : Nat). -/
namespace Pilot

def S : Nat := 256

structure Rb where
  m : Int
  r : Nat

def mul (x y : Rb) : Rb :=
  ⟨(x.m * y.m) >>> S, ((x.m.natAbs * y.r + y.m.natAbs * x.r + x.r * y.r) >>> S) + 2⟩

def add (x y : Rb) : Rb := ⟨x.m + y.m, x.r + y.r⟩
def neg (x : Rb) : Rb := ⟨-x.m, x.r⟩

structure Cb where
  re : Rb
  im : Rb

def cadd (a b : Cb) : Cb := ⟨add a.re b.re, add a.im b.im⟩
def cmul (a b : Cb) : Cb := ⟨add (mul a.re b.re) (neg (mul a.im b.im)), add (mul a.re b.im) (mul a.im b.re)⟩

/-- w ≈ 0.6 + 0.8i -/
