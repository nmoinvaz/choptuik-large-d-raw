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

def f (i : Nat) : Nat := (cmul ⟨⟨65542350158517637872691969508970705427701150314738255642438471845988797065603 + (i : Int), 1⟩, ⟨21847450052839212624230656502990235142567050104912751880812823948662932355201, 1⟩⟩ ⟨⟨-77037197775489434122239117703397092741524065928615527809597551822662353515625 - (i : Int), 3⟩, ⟨11005313967927062017462731100485298963074866561230789687085364546094621930803, 1⟩⟩).re.m.natAbs

def tot (n : Nat) : Nat := (List.range n).foldl (fun s i => s + f i % 7) 0

set_option maxRecDepth 100000 in
theorem tt : tot 5010 < 10 ^ 9 := by decide +kernel

end Pilot
