import re
def sub(p, pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
sub('src/main.rs',[
("/// A solve's last state, whether it converged, its first step's contraction theta_0, and with --slope=1 d eps / d Delta\ntype Solved = (StateFile, bool, f64, f64);",
 "/// A solve's last state, whether it converged, its first step's contraction theta_0, with --slope=1 d eps / d Delta, and\n/// what --cut left out\ntype Solved = (StateFile, bool, f64, f64, String);"),
("z: with_last(&zr, mu), ..s.clone() }, ok, theta, slope.get()));","z: with_last(&zr, mu), ..s.clone() }, ok, theta, slope.get(), String::new()));"),
("Ok((StateFile { z, ..s.clone() }, ok, theta, slope.get()))","Ok((StateFile { z, ..s.clone() }, ok, theta, slope.get(), String::new()))"),
("let (r, mut ok, _, _) = solve::<B>(s, o)?;","let (r, mut ok, _, _, left_out) = solve::<B>(s, o)?;"),
('println!("{} {} {} Delta {} M {}; {q}", if ok','println!("{}{left_out} {} {} Delta {} M {}; {q}", if ok'),
("let (r, true, theta, slope) = solved? else {","let (r, true, theta, slope, left_out) = solved? else {"),
("        self.slope = slope;\n","        self.slope = slope;\n        self.left_out = left_out;\n"),
('println!("[{:5.0} s] SOLVED D {} Delta {} next step {}", self.from.elapsed().as_secs_f64(), s.d.hi','println!("[{:5.0} s] SOLVED{} D {} Delta {} next step {}", self.from.elapsed().as_secs_f64(), self.left_out, s.d.hi'),
("    slope: f64,\n    var: Var,","    slope: f64,\n    /// what --cut left out there\n    left_out: String,\n    var: Var,"),
("        slope: f64::NAN,\n","        slope: f64::NAN,\n        left_out: String::new(),\n"),
("//! are there); --harm=h solves","//! are there), whose SOLVED line says how many it left out, up to which value, and what they could move Delta by to first\n//! order; --harm=h solves"),
])
sub('src/galerkin.rs',[("r.first_contraction(), f64::NAN))","r.first_contraction(), f64::NAN, String::new()))")])
sub('src/strong.rs',[
("    if let Some(p) = o.kw.get(\"dirs\") {\n","    let mut left_out = String::new();\n    if out > 0 || o.kw.contains_key(\"dirs\") {\n"),
("        let mut text = \"sigma","        let mut moves = 0.0;\n        let mut text = \"sigma"),
("            text += &format!(\"{s:.2e},{},{c:.2e},{pull:.2e},{r:.2e},{:.2e},{:.2e},{}\\n\", u8::from(i < out), -r / s, -r / s * pull, names.join(\"; \"));\n        }\n        std::fs::write(p, text).map_err(|e| format!(\"{p}: {e}\"))?;\n",
 "            let missing = -r / s * pull;\n            moves += if i < out { missing.abs() } else { 0.0 };\n            text += &format!(\"{s:.2e},{},{c:.2e},{pull:.2e},{r:.2e},{:.2e},{missing:.2e},{}\\n\", u8::from(i < out), -r / s, names.join(\"; \"));\n        }\n        if out > 0 {\n            left_out = format!(\" ({out} directions left out, up to s {:.1e}, Delta can move by {moves:.1e})\", sv[out - 1]);\n        }\n        if let Some(p) = o.kw.get(\"dirs\") {\n            std::fs::write(p, text).map_err(|e| format!(\"{p}: {e}\"))?;\n        }\n"),
("theta.unwrap_or(0.0), f64::NAN))","theta.unwrap_or(0.0), f64::NAN, left_out))"),
])
