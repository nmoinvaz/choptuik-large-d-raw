# Derivation: every sup of 10.10.2 is finite, with a tail bound of my own (#361)

Written before reading 10.10.2's text beyond its table, D_entire.md 6.3, `route3_rest.py` and `route3_*`.
**Disclosure.** My first read of the notes (lines 380 to 460 and 1252 to 1410) also showed me B5's sentence on the
grouping (near end, `4 <= i <= j-3`, far end), and the prose under the 10.10.2 table (the same grouping, the dyadic
ranges in x = 1/j). So the idea "near end, far end, middle" was not blind. What is mine: the proof of Lemma C, the
middle bound (convexity gives `t_p t_q <= t_M t_{K-M}`), and the tail evaluation (a shift domination, no dyadic ranges).
The numbers in section 4 were computed by me first (`~/out361w/scratch/proto.py`) and agree with the table.

## 0. Setting

c = w^2/4 > 0, t_0 = 1, t_n = prod_{m<n} r_m, and for m >= 0

    r_m^2 = ((m + 1/2)^2 + c) ((m + 1)^2 + c) / (m + 1)^2 .

(R1) r_m >= m + 1/2. The numerator is at least (m+1/2)^2 (m+1)^2.

(R2) r_m is increasing for real m >= 1 when c <= 3.859 (w^2 <= 15.43). With f = r_m^2,
(m+1)^3 f'/2 = (m+1/2)(m+1)^3 + c(m+1/2)/2 - c^2 =: g(m). g is increasing in m, so f' >= 0 on m >= 1 iff
g(1) = 12 + 0.75c - c^2 >= 0, iff c <= (0.75 + sqrt(48.5625))/2 = 3.8593. The physical w = 3.8221 has c = 3.652.

(R3) r_0 > r_1 (a number: r_0^2 = (1/4 + c)(1 + c), r_1^2 = (9/4 + c)(1 + c/4)). With (R2): r_m >= r_1 for all m.

(R4) log t_a is convex on a >= 1: log t_{a+1} - log t_a = log r_a is nondecreasing for a >= 1. For integers K > 2M,
M >= 1, the function phi(a) = log t_a + log t_{K-a} is convex and symmetric about K/2 on 1 <= a <= K-1, so on
M <= a <= K-M it is at most phi(M) = phi(K-M):

    t_a t_{K-a} <= t_M t_{K-M}    (M <= a <= K-M, M >= 1).

(R5) For p <= n: t_p / t_n <= P(p, n-1) := prod_{m=p}^{n-1} (m + 1/2)^{-1}, by (R1).

## 1. Lemma C, for every n, with tau = 2 + t_1

n = 0: the sum is t_0 t_0 = 1 <= tau. n = 1: 2 t_1 <= tau t_1. n >= 2: the two end terms l = 0, n are t_n each. The
n - 1 interior terms are each at most t_1 t_{n-1} by (R4) with K = n, M = 1. Since n - 1 <= r_{n-1} (R1),

    sum_{l=1}^{n-1} t_l t_{n-l} <= (n-1) t_1 t_{n-1} <= t_1 r_{n-1} t_{n-1} = t_1 t_n .

So sum_{l=0}^n t_l t_{n-l} <= (2 + t_1) t_n. The interior is at most t_1 t_n (n-1)/r_{n-1} < t_1 t_n. tau = 2 fails at
n = 2 (t_1^2 > 0). A tail "for every n" needs nothing beyond (R1), (R4).

## 2. The sums

All sums are S = (1/t_n) sum_{p = p0}^{n-s} w(p, q) t_p t_q with q = n - s - p, in three shapes:

| constant | n | s | p0 | w(p, q) | range of n |
|---|---|---|---|---|---|
| c_S (i = n + 1) | i - 1 | 1 | 0 | 1/(p+1) | n >= 1 |
| B_a | l | 1 | 1 | (2q+1)/(p+1) | n >= 2 |
| B_b | l | 1 | 1 | 1/(p+1) | n >= 2 |
| U_j | j + 1 | 2 | 1 | (2q+1)/(p+1) | j >= 10 |
| V'_j | j + 1 | 2 | 1 | 1/(p+1) | j >= 10 |
| V_j | j + 1 | 1 | 1 | 1/(p+1) | j >= 10 |

(U_j: i = p + 1, j - i = q. V_j: i - 1 = p up to j, j + 1 - i = q.) Theta_s = sup (j^2 U_j + (w/kappa) j^3 V'_j),
Theta_v = sup j^2 V'_j, Theta_d = sup j^2 V_j, all over j >= 10.

## 3. The tail bound, M = 4, for n - s >= 7

Split p = p0..3 (near end), q = 0..3 (far end), and p, q >= 4 (middle). For n - s >= 7 these are disjoint. By (R5)
every term is at most w t_p P(n-s-p, n-1) (near) or w t_q P(n-s-q, n-1) (far; here the factor in front is t_q). The middle terms
are at most t_4 t_{n-s-4} / t_n <= t_4 P(n-s-4, n-1) by (R4) with K = n - s, M = 4, and there are at most n - s - 7
of them, each with weight at most W_mid = (2(n-s-4) + 1)/5 for (2q+1)/(p+1) and 1/5 for 1/(p+1). So

    S(n) <= sum_{p=p0}^{3} w(p, n-s-p) t_p P(n-s-p, n-1) + sum_{q=0}^{3} w(n-s-q, q) t_q P(n-s-q, n-1)
            + (n-s-7) W_mid t_4 P(n-s-4, n-1)  =:  T(n).

The near sum for p0 = 0 includes p = 0; for p0 = 1 it starts at p = 1.

**Domination lemma.** Let G(n) = K prod_{i<=a}(alpha_i n + beta_i) / prod_{k<=d}(n + b_k), alpha_i > 0, K >= 0, a <= d.
For n >= N with N > max b_k^-,

    G(n) <= K N^{a-d} prod_i (alpha_i + beta_i^+/N) / prod_k (1 - b_k^-/N).

Proof: n >= N gives alpha n + beta <= n (alpha + beta^+/N) and n + b >= n (1 - b^-/N) > 0, so G <= (the constant) n^{a-d},
and n^{a-d} is nonincreasing. QED.

Every term of T(n), times the prefactor j^e (e = 2, 3, 2 for U, V', V and 0 otherwise; j = n - 1, a factor
(n - 1) with beta^+ = 0), has the form of the lemma: the weights are 1/(n + b) or 2(n + b), and P has s + p, s + q or
s + 4 factors (m + 1/2) with m = n + b. The power of n of each term, a - d, is

| term | power of n | worst case |
|---|---|---|
| near end p, weight (2q+1)/(p+1) (U, B_a) | e + 1 - (s + p) | U: 1 - p, zero at p = 1 (the order-one term t_1) |
| near end p, weight 1/(p+1) (V', V, B_b, c_S) | e - (s + p) | V': 1 - p; V: 1 - p; zero at p = 1 |
| far end q, weight about 1/n | e - 1 - (s + q) | V', V: -q, zero at q = 0 (the far-end term) |
| middle, count n, weight W_mid | e + (1 or 2) - (s + 4) | -2 for U, V', V; -3 for B_a |

All are at most 0, so the lemma applies (the code asserts a <= d term by term).
So T(n) <= T^(N) for n >= N, where T^(N) is the lemma's constant: a finite number. The code also checks that
T(n) >= the exact S(n) at every n from N to N + 200 (it must fail when a group is dropped).

## 4. Each sup is finite, with the value max(finite part, tail)

sup over n >= n0 of the quantity = max( max over n0 <= n < N of the exact sum, sup over n >= N ) <= max(finite part, T^(N)).
For Theta_s: tail <= T_U^(N) + (w/kappa) T_V'^(N) (the sup of a sum is at most the sum of the sups). The limits are
j^2 U_j -> t_1 (near end p = 1, weight (2q+1)/2 ~ j), j^3 V'_j and j^2 V_j -> t_1/2 + 1 (the near end p = 1 gives t_1/2,
the far end q = 0, 1 gives 1), so the tail constant is near t_1 + (w/2)(t_1/2 + 1) = 10.24 for Theta_s, 0 for
Theta_v (j^2 V'_j ~ 1/j), and t_1/2 + 1 = 3.13 for Theta_d, plus O(1/N). The finite parts (prototype, mpmath 30
digits, n < 400, w = 2 pi / 1.64389375): c_S 0.5272895, B_a 1.0975309, B_b 0.2718952, Theta_s 15.741172,
Theta_v 0.5198488, Theta_d 4.3798677. Every one is at its smallest index (j = 10, or the first l), and each falls
with j after that. These are at or above their tail constants, so the tail bound does not change them.
So each sup is finite for the finite-part reason and the tail reason, and equals its finite part at the cut, to the
accuracy of the tail bound's margin.

## 5. What is not shown here

(R3) and the sign of g(1) are numbers at the chosen w (and at an interval, the upper end of the interval's w).
The constants kappa = 2 and J_0 = 10 are from the table, not derived.
