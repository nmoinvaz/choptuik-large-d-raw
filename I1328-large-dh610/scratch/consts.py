import re
p='/home/nathan/Source/choptuik-1328d/solver/rt/shoot/src/eqs.rs'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
i=s.index('    fn dims<T: Lane>'); j=s.index('    /// d/dt of a field')
s=s[:i]+'''    /// D + k as each lane reads it: a double-double rounding of a constant moves the centre by 1e-32 / sigma_min
    fn plus(&self, k: f64) -> OD {
        OD::from_dd(self.dim) + OD::from_f64(k)
    }

    /// D - 3, D - 2 and their product
    fn dims(&self) -> [LaneConst; 3] {
        let (n3, n2) = (self.plus(-3.0), self.plus(-2.0));
        let mut c3 = n3 * n2;
        if self.mutate == MUT_COEF {
            c3 = c3 * OD::from_f64(1.0 + 1e-3);
        }
        [n3, n2, c3].map(LaneConst::new)
    }

'''+s[j:]
s=s.replace('self.dims::<T>()','self.dims()')
s=re.sub(r'let \((n3, n2, (?:c3|_))\) = self\.dims\(\)',r'let [\1] = self.dims()',s)
r('n3: T::P, n2: T::P','n3: LaneConst, n2: LaneConst')
r('(a + cross','(a + cross',1)
r('let a = (we + dd).mulp(n3);','let a = n3.mul(we + dd);')
r('we.mulp(n3) - ss + dd.mulp(n2)','n3.mul(we) - ss + n2.mul(dd)')
r('let pn = T::P::one() / (T::P::from_f64(n as f64) + n2);','let pn = LaneConst::new(OD::ONE / self.plus(n as f64 - 2.0));')
r('let w = -(r1.mul_t(imu).mulp(pn)).mul_pwr2','let w = -pn.mul(r1.mul_t(imu)).mul_pwr2')
r('- w.mulp(n3).mul_pwr2(2.0));','- n3.mul(w).mul_pwr2(2.0));')
r('xr3.mul_t(imu).mulp(n2).mul_pwr2(0.5) - wk.mulp(c3)','n2.mul(xi_r3).mul_pwr2(0.5) - c3.mul(wk)')
r('r3.mul_t(imu).mulp(n2).mul_pwr2(0.5)','n2.mul(r3.mul_t(imu)).mul_pwr2(0.5)')
r('+ w.mulp(c3));','+ c3.mul(w));')
r('let s4 = (lift(&h[D4][q], true) + r4.mul_t(imu).mulp(n2).mul_pwr2(0.5)).mul_pwr2(sig).mulp(pn);','let s4 = pn.mul((lift(&h[D4][q], true) + n2.mul(r4.mul_t(imu)).mul_pwr2(0.5)).mul_pwr2(sig));')
r('(d * d).mulp(n2)','n2.mul(d * d)')
r('c.mulp(T::P::one() / n3)','LaneConst::new(OD::ONE / self.plus(-3.0)).mul(c)')
r('let n1 = n2 + T::P::one();','let n1 = LaneConst::new(self.plus(-1.0));')
r('m2.mulp(n1) - (*p2 - *w).mulp(n3)','n1.mul(*m2) - n3.mul(*p2 - *w)')
r('(mf - *m2).mulp(n2).mul_pwr2(0.5)','n2.mul(mf - *m2).mul_pwr2(0.5)')
r('f[W][k].mulp(n3) + f[S2][k]','n3.mul(f[W][k]) + f[S2][k]')
r('(-(f[W][k].mulp(c3).mul_t(mu)) + r.mulp(n2).mul_pwr2(0.5))','(-(c3.mul(f[W][k]).mul_t(mu)) + n2.mul(r).mul_pwr2(0.5))')
r('(f[S4][k].mul_t(mu) - r.mul_pwr2(0.5)).mulp(n2).mul_pwr2(0.5)','n2.mul(f[S4][k].mul_t(mu) - r.mul_pwr2(0.5)).mul_pwr2(0.5)')
r('let kn = T::P::from_f64(k as f64) + n2;','let kn = LaneConst::new(self.plus(k as f64 - 2.0));')
r('f[W][k].mulp(kn)','kn.mul(f[W][k])')
r('(w - w.mulp(n2))','(w - n2.mul(w))')
r('wk.mulp(T::P::from_f64(kf) + n2)','LaneConst::new(self.plus(kf - 2.0)).mul(wk)')
r('(wk.mulp(n3) + c[S2][k])','(n3.mul(wk) + c[S2][k])')
r('(c[S4][k] - xr4.mul_t(imu).mul_pwr2(0.5)).mulp(n2)','n2.mul(c[S4][k] - xr4.mul_t(imu).mul_pwr2(0.5))')
r('n2.mul(xi_r3)','n2.mul(xr3.mul_t(imu))')
r('use multishoot::multidouble::dual::Param;\n','')
open(p,'w').write(s)
