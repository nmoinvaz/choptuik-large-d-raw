p='solver/rt/shoot/src/eqs.rs'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
s=s.replace('.mulp(','.mulk(')
r("use multishoot::{cs, horner, Equations, Fl, LaneConst, Rate, State, Work, DD};\n","use multishoot::{cs, horner, Equations, Fl, LaneConst, Rate, State, Work, DD};\nuse std::ops::{Add, Div, Mul, Neg, Sub};\n")
r("/// The coefficients of the quadratic terms:","""/// A constant made of D: `p` the lanes' parameter arithmetic, which carries a jet's derivatives in D but is only
/// double-double on every other lane, and `v` in octo-double. At large D a constant off by 1e-32 moves the centre by that over
/// the smallest singular value, 1e-41 at D = 40 (notes/RT_LARGE_D.md).
#[derive(Clone, Copy)]
pub struct K<P> {
    p: P,
    v: OD,
}

impl<P: Param> K<P> {
    fn var(d: DD) -> Self {
        K { p: P::var(d), v: OD::from_dd(d) }
    }
    fn from_f64(x: f64) -> Self {
        K { p: P::from_f64(x), v: OD::from_f64(x) }
    }
    fn one() -> Self {
        K { p: P::one(), v: OD::ONE }
    }
    fn mul_f(self, s: f64) -> Self {
        K { p: self.p.mul_f(s), v: self.v.mul_f(s) }
    }
}

macro_rules! by_parts {
    ($($t:ident $f:ident),*) => {$(
        impl<P: Param> $t for K<P> {
            type Output = Self;
            fn $f(self, o: Self) -> Self {
                K { p: self.p.$f(o.p), v: self.v.$f(o.v) }
            }
        }
    )*};
}
by_parts!(Add add, Sub sub, Mul mul, Div div);

impl<P: Param> Neg for K<P> {
    type Output = Self;
    fn neg(self) -> Self {
        K { p: -self.p, v: -self.v }
    }
}

trait MulK<P> {
    /// times a constant of D, in the lane's own precision
    fn mulk(self, k: K<P>) -> Self;
}

impl<T: Lane, const B: usize> MulK<T::P> for Fl<T, B> {
    #[inline(always)]
    fn mulk(self, k: K<T::P>) -> Self {
        if T::NJ == 0 && LaneConst::parts::<T>() > 2 {
            LaneConst::new(k.v).mul(self)
        } else {
            self.mulp(k.p)
        }
    }
}

/// The coefficients of the quadratic terms:""")
r("""    g: P,
    kw: P,
    kd: P,
    k23: P,
    n2: P,
""","""    g: K<P>,
    kw: K<P>,
    kd: K<P>,
    k23: K<P>,
    n2: K<P>,
""")
r("""    pub k3: P,
    pub kt2: P,
    pub n2: P,
    pub c3: P,
    pub q: Q<P>,
    pub ke: Option<P>,
""","""    pub k3: K<P>,
    pub kt2: K<P>,
    pub n2: K<P>,
    pub c3: K<P>,
    pub q: Q<P>,
    pub ke: Option<K<P>>,
""")
r("ke: Option<T::P>","ke: Option<K<T::P>>")
s=s.replace("T::P::var(","K::var(").replace("T::P::one()","K::one()").replace("T::P::from_f64(","K::from_f64(")
s+='''
#[cfg(test)]
mod tests {
    use super::*;
    use multishoot::multidouble::jet::QJet;
    use multishoot::multidouble::qd::QD;
    use multishoot::multidouble::qv::QV;
    use multishoot::Native;

    /// 1 / (n + D - 2) as the centre's orders use it, times n + D - 2, less 1: in the lane's precision with `K`, and only in
    /// double-double by the parameter alone
    #[test]
    fn constants_of_d_have_the_lanes_precision() {
        type V = QV<Native>;
        let d = DD::from_f64(40.020065);
        let k = |n: f64| K::<<V as MatLane>::P>::from_f64(n) + K::var(d) - K::from_f64(2.0);
        let one = Fl::<V, 1>::splat(DD::ONE);
        let off = |x: Fl<V, 1>, n: f64| {
            let q: QD = x.0[0].at(0);
            let exact = OD::from_f64(n) + OD::from_dd(d) - OD::from_f64(2.0);
            (OD::from_qd(q) * exact - OD::ONE).to_f64().abs()
        };
        let (mut worst, mut old) = (0.0f64, 0.0f64);
        for n in 1..=90 {
            let r = K::one() / k(n as f64);
            worst = worst.max(off(one.mulk(r), n as f64));
            old = old.max(off(one.mulp(r.p), n as f64));
        }
        assert!(worst < 1e-60, "{worst:e}");
        assert!(old > 1e-33, "{old:e}");
    }
}
'''
open(p,'w').write(s)
