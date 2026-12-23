# I1326-dh370/start8: form_s.py jump with its start in eight parts against float64 (#1326)

Machine: dh370, 2026-12-23. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

fit/: D 24 from one solved state. m48 (M 48, eight parts) converges, m48_f64 (float64, the old start) does not; m32_o8 and
m32_f64 are the same pair at M 32; k21 frees harmonics up to 21. n262/: the held solves of near250/ at D 262 and 240 again,
with the new start (_o8), the old one (_f64) and with --own 1 (_own, the only one that converges).
