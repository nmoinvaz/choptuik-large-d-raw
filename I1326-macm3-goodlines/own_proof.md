# Own argument, written 2026-12-24 21:17 UTC before reading lines 26 on of the note

Setting: c > 0 smooth, 2 pi-periodic in theta, extended to all x (even in x). P_l = return map of omega x' = x - l c.
P_l(x0) is increasing in x0 and strictly decreasing in l (c > 0).

Pointwise criterion, x0 in (0,1): a good closed line passes through (0,x0) iff P_1(x0) < x0.
- Only if: a good g has omega g' > g - c, so the ingoing ray X from the same point stays below g: X(2 pi) < g(2 pi) = x0.
- If: P_0(x0) = x0 e^(2 pi/omega) > x0 and P_1(x0) < x0, so one l in (0,1) has P_l(x0) = x0. It stays in (0,1):
  at x = 0 the field points down, at x = 1 up (1 - l > 0), so an exit is never undone.
Statement: P_1 - id is negative at 0 and vanishes inside only on closed ingoing rays. So no closed ray <=> P_1 < id on
(0,1) <=> every point is on a good line. TRUE.
Family: lines of different l cannot meet (all meetings cross the same way). dP/dl < 0 gives l(x0) smooth on [0,1] by
the implicit function theorem, l(0) = 0, l(1) = 1. y = dX/dx0 solves omega y' = (1 - l c_x) y - l'(x0) c with
y(0) = y(2 pi) = 1: its zeros all cross the same way, so y > 0. Smooth, strictly ordered, up to both ends.
l need NOT be monotone in x0: c independent of theta gives lines x = const with l = x / c(x), any shape in (0,1).
Then several lines share one l, and l is not a coordinate.
c of period pi: P over 2 pi is the square of an increasing map; same fixed points. No change.
