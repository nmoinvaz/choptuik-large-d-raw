//! asm probe for #1122: hot multidouble paths instantiated through `dispatch` and on `Native`, as a dependent crate
//! written to the Kernel docs (`run` is `#[inline(always)]`, plain `for` loops over lanes).
#![allow(clippy::all)]
use multidouble::dual::{Du, Ou, Qu};
use multidouble::dv::DV;
use multidouble::field::Fl;
use multidouble::jet::{Jet, OJet, QJet};
use multidouble::ov::OV;
use multidouble::qv::QV;
use multidouble::series::{self, Cfg, Relaxed};
use multidouble::simd::{dispatch, Kernel, Native, Simd};


#[inline(always)]
fn st_dd<S: Simd>(v: DV<S>, o: &mut [f64]) {
    let (a, b) = o[..16].split_at_mut(8);
    v.store(a, b);
}
#[inline(always)]
fn st_qd<S: Simd>(v: QV<S>, o: &mut [f64]) {
    let (a, r) = o[..32].split_at_mut(8);
    let (b, r) = r.split_at_mut(8);
    let (c, d) = r.split_at_mut(8);
    v.store(a, b, c, d);
}
#[inline(always)]
fn st_od<S: Simd>(v: OV<S>, o: &mut [f64]) {
    let [o0, o1, o2, o3, o4, o5, o6, o7]: [&mut [f64]; 8] = o[..64].chunks_mut(8).collect::<Vec<_>>().try_into().ok().unwrap();
    v.store([o0, o1, o2, o3, o4, o5, o6, o7]);
}

macro_rules! probe {
    ($name:ident, $nat:ident, $disp:ident, |$x:ident, $o:ident, $s:ident| $body:block) => {
        pub struct $name<'a> {
            pub x: &'a [f64],
            pub o: &'a mut [f64],
        }
        impl<'a> Kernel for $name<'a> {
            type Output = ();
            #[inline(always)]
            fn run<$s: Simd>(self) {
                let $x = self.x;
                let $o = self.o;
                $body
            }
        }
        #[no_mangle]
        #[inline(never)]
        pub fn $disp(x: &[f64], o: &mut [f64]) {
            dispatch($name { x, o })
        }
        #[no_mangle]
        #[inline(never)]
        pub fn $nat(x: &[f64], o: &mut [f64]) {
            $name { x, o }.run::<Native>()
        }
    };
}

macro_rules! dd_load {
    ($S:ty, $x:ident, $k:expr) => {
        DV::<$S>::load(&$x[$k * 16..$k * 16 + 8], &$x[$k * 16 + 8..$k * 16 + 16])
    };
}
macro_rules! qd_load {
    ($S:ty, $x:ident, $k:expr) => {
        QV::<$S>::load(
            &$x[$k * 32..$k * 32 + 8],
            &$x[$k * 32 + 8..$k * 32 + 16],
            &$x[$k * 32 + 16..$k * 32 + 24],
            &$x[$k * 32 + 24..$k * 32 + 32],
        )
    };
}
macro_rules! od_load {
    ($S:ty, $x:ident, $k:expr) => {
        OV::<$S>::load(std::array::from_fn(|i| &$x[$k * 64 + i * 8..$k * 64 + i * 8 + 8]))
    };
}

// double-double lanes
probe!(DdAdd, probe_dd_add_native, probe_dd_add, |x, o, S| {
    let mut a = dd_load!(S, x, 0);
    let b = dd_load!(S, x, 1);
    for _ in 0..8 {
        a = a + b;
    }
    st_dd(a, o);
});
probe!(DdMul, probe_dd_mul_native, probe_dd_mul, |x, o, S| {
    let mut a = dd_load!(S, x, 0);
    let b = dd_load!(S, x, 1);
    for _ in 0..8 {
        a = a * b;
    }
    st_dd(a, o);
});
probe!(DdDiv, probe_dd_div_native, probe_dd_div, |x, o, S| {
    let mut a = dd_load!(S, x, 0);
    let b = dd_load!(S, x, 1);
    for _ in 0..8 {
        a = a / b;
    }
    st_dd(a, o);
});
// quad-double lanes
probe!(QdAdd, probe_qd_add_native, probe_qd_add, |x, o, S| {
    let mut a = qd_load!(S, x, 0);
    let b = qd_load!(S, x, 1);
    for _ in 0..8 {
        a = a + b;
    }
    st_qd(a, o);
});
probe!(QdMul, probe_qd_mul_native, probe_qd_mul, |x, o, S| {
    let mut a = qd_load!(S, x, 0);
    let b = qd_load!(S, x, 1);
    for _ in 0..8 {
        a = a * b;
    }
    st_qd(a, o);
});
probe!(QdDiv, probe_qd_div_native, probe_qd_div, |x, o, S| {
    let mut a = qd_load!(S, x, 0);
    let b = qd_load!(S, x, 1);
    for _ in 0..8 {
        a = a / b;
    }
    st_qd(a, o);
});
probe!(QdSqrt, probe_qd_sqrt_native, probe_qd_sqrt, |x, o, S| {
    let mut a = qd_load!(S, x, 0);
    for _ in 0..8 {
        a = a.sqrt();
    }
    st_qd(a, o);
});
// octo-double lanes
probe!(OdAdd, probe_od_add_native, probe_od_add, |x, o, S| {
    let mut a = od_load!(S, x, 0);
    let b = od_load!(S, x, 1);
    for _ in 0..8 {
        a = a + b;
    }
    st_od(a, o);
});
probe!(OdMul, probe_od_mul_native, probe_od_mul, |x, o, S| {
    let mut a = od_load!(S, x, 0);
    let b = od_load!(S, x, 1);
    for _ in 0..8 {
        a = a * b;
    }
    st_od(a, o);
});
probe!(OdSqrt, probe_od_sqrt_native, probe_od_sqrt, |x, o, S| {
    let mut a = od_load!(S, x, 0);
    for _ in 0..8 {
        a = a.sqrt();
    }
    st_od(a, o);
});
// duals
probe!(DuMul, probe_du_mul_native, probe_du_mul, |x, o, S| {
    let mut a = Du::<S> { v: dd_load!(S, x, 0), d: dd_load!(S, x, 1) };
    let b = Du::<S> { v: dd_load!(S, x, 2), d: dd_load!(S, x, 3) };
    for _ in 0..8 {
        a = a * b;
    }
    st_dd(a.v, o);
    st_dd(a.d, &mut o[16..]);
});
probe!(QuMul, probe_qu_mul_native, probe_qu_mul, |x, o, S| {
    let mut a = Qu::<S> { v: qd_load!(S, x, 0), d: qd_load!(S, x, 1) };
    let b = Qu::<S> { v: qd_load!(S, x, 2), d: qd_load!(S, x, 3) };
    for _ in 0..8 {
        a = a * b;
    }
    st_qd(a.v, o);
    st_qd(a.d, &mut o[32..]);
});
probe!(OuMul, probe_ou_mul_native, probe_ou_mul, |x, o, S| {
    let mut a = Ou::<S> { v: od_load!(S, x, 0), d: od_load!(S, x, 1) };
    let b = Ou::<S> { v: od_load!(S, x, 2), d: od_load!(S, x, 3) };
    for _ in 0..4 {
        a = a * b;
    }
    st_od(a.v, o);
    st_od(a.d, &mut o[64..]);
});
// jets: the truncated series' Cauchy product
probe!(JetMul, probe_jet_mul_native, probe_jet_mul, |x, o, S| {
    let a = Jet::<S, 8>::from_coeffs(std::array::from_fn(|k| dd_load!(S, x, k)));
    let b = Jet::<S, 8>::from_coeffs(std::array::from_fn(|k| dd_load!(S, x, k + 8)));
    let c = a * b;
    for k in 0..8 {
        st_dd(c.c[k], &mut o[k * 16..]);
    }
});
probe!(QJetMul, probe_qjet_mul_native, probe_qjet_mul, |x, o, S| {
    let a = QJet::<S, 8>::from_coeffs(std::array::from_fn(|k| qd_load!(S, x, k)));
    let b = QJet::<S, 8>::from_coeffs(std::array::from_fn(|k| qd_load!(S, x, k + 8)));
    let c = a * b;
    for k in 0..8 {
        st_qd(c.c[k], &mut o[k * 32..]);
    }
});
probe!(OJetMul, probe_ojet_mul_native, probe_ojet_mul, |x, o, S| {
    let a = OJet::<S, 8>::from_coeffs(std::array::from_fn(|k| od_load!(S, x, k)));
    let b = OJet::<S, 8>::from_coeffs(std::array::from_fn(|k| od_load!(S, x, k + 8)));
    let c = a * b;
    for k in 0..8 {
        st_od(c.c[k], &mut o[k * 64..]);
    }
});
// series: block-scaled products (Cauchy product of long series)
probe!(MulLowDd, probe_mullow_dd_native, probe_mullow_dd, |x, o, S| {
    let n = 64;
    let a: Vec<DV<S>> = (0..n).map(|k| dd_load!(S, x, k)).collect();
    let b: Vec<DV<S>> = (0..n).map(|k| dd_load!(S, x, n - 1 - k)).collect();
    let mut acc = vec![<DV<S> as series::Expansion<S>>::acc_zero(); n];
    series::mullow::<S, DV<S>>(&a, &b, n, &Cfg::default(), &mut acc);
    for k in 0..n {
        st_dd(<DV<S> as series::Expansion<S>>::acc_fin(&acc[k]), &mut o[k * 16..]);
    }
});
probe!(MulLowQd, probe_mullow_qd_native, probe_mullow_qd, |x, o, S| {
    let n = 64;
    let a: Vec<QV<S>> = (0..n).map(|k| qd_load!(S, x, k)).collect();
    let b: Vec<QV<S>> = (0..n).map(|k| qd_load!(S, x, n - 1 - k)).collect();
    let mut acc = vec![<QV<S> as series::Expansion<S>>::acc_zero(); n];
    series::mullow::<S, QV<S>>(&a, &b, n, &Cfg::default(), &mut acc);
    for k in 0..n {
        st_qd(<QV<S> as series::Expansion<S>>::acc_fin(&acc[k]), &mut o[k * 32..]);
    }
});
probe!(MulLowOd, probe_mullow_od_native, probe_mullow_od, |x, o, S| {
    let n = 32;
    let a: Vec<OV<S>> = (0..n).map(|k| od_load!(S, x, k)).collect();
    let b: Vec<OV<S>> = (0..n).map(|k| od_load!(S, x, n - 1 - k)).collect();
    let mut acc = vec![<OV<S> as series::Expansion<S>>::acc_zero(); n];
    series::mullow::<S, OV<S>>(&a, &b, n, &Cfg::default(), &mut acc);
    for k in 0..n {
        st_od(<OV<S> as series::Expansion<S>>::acc_fin(&acc[k]), &mut o[k * 64..]);
    }
});
// relaxed windowed product (the block multiply's squares)
probe!(RelaxedQd, probe_relaxed_qd_native, probe_relaxed_qd, |x, o, S| {
    let n = 64;
    let xs: Vec<Fl<QV<S>, 1>> = (0..n).map(|k| Fl([qd_load!(S, x, k)])).collect();
    let ys: Vec<Fl<QV<S>, 1>> = (0..n).map(|k| Fl([qd_load!(S, x, n - 1 - k)])).collect();
    let mut r = Relaxed::<QV<S>, 1>::new(n);
    let mut t = 0usize;
    for e in 0..n {
        r.step(&xs, &ys, e);
        let s = r.sum(&xs, &ys, e, 0, e);
        st_qd(s.0[0], &mut o[t..]);
        t = (t + 32) % 1024;
    }
});
