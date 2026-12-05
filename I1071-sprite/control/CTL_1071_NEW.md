# CTL 1071: a planted finding that main lacks

This file exists only to test the merge-pass classifier. It states a planted result: the zero-crossing of the planted
function g(x) = x^3 - 2 x - 5 near x = 2.0945514815 has a Newton basin of attraction that contains the interval
[1.9, 2.4], and the basin's left edge sits at x = 1.5174 where the first iterate lands on the other side of the
critical point at x = sqrt(2/3). Every number in this paragraph is an invention of the control and appears nowhere
else in the repository, so a text search of main for them must find nothing.

The second paragraph gives a second planted statement. The quartic h(y) = y^4 - 7 y - 11 has two real roots,
y = -1.4297 and y = 2.0716, and the continued fraction of the larger one begins [2; 13, 1, 1, 6, 2, 9]. The control
quotes these digits so that the classifier sees several long lines of prose that were never committed to main.
