# For the findings log: the held-to-full pattern at D 4000 to 50000

At D = 4000, 8000, 20000 and 50000 the held solves of #1088 (M 32, method lastnode, valid) lie 5.00×10⁻¹⁰, 5.66×10⁻¹⁰,
6.07×10⁻¹⁰ and 6.25×10⁻¹⁰ below the ladder's full solves (M 48), an offset that includes the change from M 32 to M 48 and
that no record bounds (`held_vs_full.log` in this folder, from the `direct_s.jsonl` of `I1088-mac-a/form_s/L4000q`,
`I1088-mm5/L8000`, `I1088-mm5/L20000`, `I1088-mm5/L50000` and `I1098-mac-a/ladder_records/D4000`, `D8000`, `D20000`,
`I1098-mm5/ladder/D50000/record`).

The held row at D 2828 lies +4.6×10⁻⁸ above its full row and is unexplained (`I1088-mac-a/form_s/fine2828`, method fine,
valid False).
