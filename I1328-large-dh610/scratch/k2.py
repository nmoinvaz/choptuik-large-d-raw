p='solver/rt/shoot/src/eqs.rs'; s=open(p).read()
s=s.replace("    use multishoot::multidouble::qd::QD;\n    use multishoot::multidouble::qv::QV;\n","").replace("    use multishoot::multidouble::jet::QJet;\n","    use multishoot::lane::{QJet, QV};\n").replace("    use multishoot::Native;\n","")
s=s.replace("QV<Native>","QV").replace("""            let q: QD = x.0[0].at(0);
            let exact = OD::from_f64(n) + OD::from_dd(d) - OD::from_f64(2.0);
            (OD::from_qd(q) * exact - OD::ONE).to_f64().abs()
""","""            let exact = OD::from_f64(n) + OD::from_dd(d) - OD::from_f64(2.0);
            (OD::from_qd(x.0[0].lane(0)) * exact - OD::ONE).to_f64().abs()
""").replace("K::<<V as MatLane>::P>::from_f64(n)","K::from_f64(n)")
s=s.rstrip()[:-1].rstrip()+'''

    /// 1 / (D - 3) on a jet in D: the coefficient of order 1 is -1 / (D - 3)^2
    #[test]
    fn constants_of_d_keep_their_derivative() {
        type J = QJet<2>;
        let r = K::one() / (K::var(DD::from_f64(5.0)) - K::from_f64(3.0));
        let x = Fl::<J, 1>::splat(DD::ONE).mulk(r);
        assert_eq!([0, 1].map(|k| x.0[0].coef(k).lane(0).hi), [0.5, -0.25]);
    }
}
'''
open(p,'w').write(s)
