# I1177-win2: proposed README text for the two held-out direct solves (not applied; branch `wip/i1177-direct-rows` 6a8b773e carries the table rows)

## One line the check needs

`check_numbers.py` (branch) expects the count below. Without this edit exactly one item of 2507 fails ("full solves with an error sum: computed 28, quoted 26"); with it 2507 of 2507 pass (tested on a copy, `readme_rows.diff`).

README 93, the Values table, "Δ(D), γ(D) computed":

    - points below D = 4 to 3.044; 26 full solves, D = 250–5×10⁴
    + points below D = 4 to 3.044; 28 full solves, D = 250–5×10⁴

## A sentence for the weak-pivot paragraph (README 748–751, after "the weak pivot's rises to 1.5 at the fold"), if you want it there

    Two full solves of the whole system at D = 259.0 and 259.903, the second 3×10⁻⁴ below the fold of the order-130 system, agree with the ladder fit's prediction
    to 2×10⁻²² (their error sums are 2.9×10⁻²¹ and 6.3×10⁻²¹), and the weakest Δ-carrying singular value and Δ's gain of the full system are smooth through them
    (σ_min,Δ changes by −0.2% and the gain by 3×10⁻⁶ from D 259.8994 to 259.903): no fold of the full system at D = 259.9033 (#1177, F458).

The numbers are in `I1177-win2/verdict_rerun.md`; every figure above is a quoted one there. I did not edit the README.
