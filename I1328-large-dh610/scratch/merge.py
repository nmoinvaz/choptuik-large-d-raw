import re
p='solver/rt/shoot/src/main.rs'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("//!   rtshoot jac STATE OUT ","//!   rtshoot svals STATE [--prec=d|q] [--weak=n]              the smallest singular values in the harmonics of t (`galerkin`)\n//!   rtshoot predict OUT STATE [STATE2 ...] --to=D [--by=D|1/D|D^-1/2]  the start at D, extrapolated from the states\n//!   rtshoot jac STATE OUT ")
r("//! hexadecimal. solver/rt/rt_shoot.py reads and writes them, and maps other states to them.\n","//! hexadecimal. solver/rt/rt_shoot.py reads and writes them, and maps other states to them.\n//!\n//! newton --cut=s[,...]: the solve without the directions of singular values below s, for large D (`strong`, whose options\n//! are there); --harm=h solves for the harmonics of t up to h only (`galerkin`).\n")
r("mod eqs;\nmod modes;\nmod stair;\n","mod eqs;\nmod galerkin;\nmod modes;\nmod stair;\nmod strong;\n")
r("fn solve<const B: usize>(s: &StateFile, o: &Opts) -> Result<Solved, String> {\n","""fn solve<const B: usize>(s: &StateFile, o: &Opts) -> Result<Solved, String> {
    if o.kw.contains_key("cut") {
        return if o.quad { strong::solve_in::<Quad, B>(s, o, 4) } else { strong::solve_in::<Double, B>(s, o, 2) };
    }
    if o.kw.contains_key("harm") {
        return if o.quad { galerkin::solve_in::<Quad, B>(s, o, 4) } else { galerkin::solve_in::<Double, B>(s, o, 2) };
    }
""")
r("            64 => $($f)::+::<8>($($a),*),\n            96 => $($f)::+::<12>($($a),*),\n            #[cfg(feature = \"all-sizes\")]\n            16 => $($f)::+::<2>($($a),*),\n            #[cfg(feature = \"all-sizes\")]\n            24",
"            #[cfg(not(feature = \"few-sizes\"))]\n            64 => $($f)::+::<8>($($a),*),\n            #[cfg(not(feature = \"few-sizes\"))]\n            96 => $($f)::+::<12>($($a),*),\n            #[cfg(any(feature = \"all-sizes\", feature = \"few-sizes\"))]\n            16 => $($f)::+::<2>($($a),*),\n            #[cfg(any(feature = \"all-sizes\", feature = \"few-sizes\"))]\n            24")
r("        Some(\"eps\") => MUT_EPS,\n        Some(k) => return Err(format!(\"--mutate={k}: coef, cone, early, wsrc or eps\")),",
"        Some(\"eps\") => MUT_EPS,\n        Some(\"strong\") => strong::MUT_STRONG,\n        Some(k) => return Err(format!(\"--mutate={k}: coef, cone, early, wsrc, eps or strong\")),")
r('"refine", "poly", "poly_bar", "span", "lu",\n','"refine", "poly", "poly_bar", "span", "lu",\n        "harm", "cut", "weak", "sweeps", "last", "chord", "perturb", "stage", "dirs", "by",\n')
r("""        ["regrid", f, out] =>""","""        ["svals", f] => {
            let s = StateFile::read(f)?;
            sized!(s.m, galerkin::sigma(&s, &o)).map(|_| true)
        }
        ["predict", out, files @ ..] if !files.is_empty() => {
            let mut h = files.iter().map(|f| StateFile::read(f)).collect::<Result<Vec<_>, _>>()?;
            if let Some(f) = h.iter().find(|f| f.w || f.m != h[0].m || f.nodes != h[0].nodes) {
                return Err(format!("predict: the state at {} {} is not on the first one's grid, or in W", pname(f.w), f.d.hi));
            }
            let d = kw.get("to").ok_or("predict needs --to=D")?.parse().map_err(|e| format!("--to: {e}"))?;
            h.sort_by(|a, b| a.d.hi.total_cmp(&b.d.hi));
            predict(&h, d, by(&kw)?).write(out).map(|_| true)
        }
        ["regrid", f, out] =>""")
r("| sigma STATE... | modes","| sigma STATE... | svals STATE | predict OUT STATE... --to=D | modes")
old=open('/home/nathan/Source/out-1328d/scratch/old_main.rs').read()
a=old.index("/// The variable of the prediction in D\n"); b=old.index("fn walk<const B")
r("/// The walk's variable p and what its history holds",old[a:b]+"/// The walk's variable p and what its history holds")
open(p,'w').write(s)
p='solver/rt/shoot/Cargo.toml'; s=open(p).read()
r("large-sizes = []\n","large-sizes = []\n# 16, 24, 32 and 48 only, for work on the code\nfew-sizes = []\n"); open(p,'w').write(s)
p='solver/rt/shoot/src/strong.rs'; s=open(p).read()
r("--keep=PATH the state after each stage","--stage=PATH the state after each stage"); r('o.kw.get("keep")','o.kw.get("stage")')
r("Result<(StateFile, bool), String>","Result<Solved, String>")
r("    let mut kept = None;\n","    let mut kept = None;\n    // the first step's contraction\n    let mut theta = None;\n")
r("                        x = to;\n","                        x = to;\n                        theta.get_or_insert(s / size);\n")
r("    Ok((state(&x), done))","    Ok((state(&x), done, theta.unwrap_or(0.0), f64::NAN))")
open(p,'w').write(s)
p='solver/rt/shoot/src/galerkin.rs'; s=open(p).read()
r("Result<(StateFile, bool), String>","Result<Solved, String>")
r("    Ok((StateFile { z, ..s.clone() }, r.converged || *r.fnorm.last().unwrap() < bar))","    Ok((StateFile { z, ..s.clone() }, r.converged || *r.fnorm.last().unwrap() < bar, r.first_contraction(), f64::NAN))")
r('println!("sigma D {} M','println!("svals {} {} M'); r("s.d.hi, s.m, top as f64","pname(s.w), s.d.hi, s.m, top as f64")
open(p,'w').write(s)
