"""Finite examples for Sections 3 and 4. The proof for all sizes is analytic."""

from fractions import Fraction as Q
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError("Finite example failed")


# A one denotes occupation, a zero vacuum. Allowing every occupied mode at
# the first site only enlarges the events with an occupancy threshold.
for k in range(1, 9):
    counts = [0] * (k + 1)
    for word in product((0, 1), repeat=2 * k + 1):
        events = [word[s] and not any(word[s + 1:s + k + 1]) for s in range(k + 1)]
        check(sum(events) <= 1)
        for i, seen in enumerate(events):
            counts[i] += seen
    check(set(counts) == {2 ** k})
    print(f"K = {k}, {2 ** (2*k+1)} words, {counts[0]} per event, no overlap")

for n in range(1, 101):
    q = (n + 1) // 2
    for occupied in range(n + 1):
        check(occupied <= (n if occupied >= q else Q(n, 2)))
print("Occupation threshold checked for N = 1 to 100")

# P = diag(1,0) and Q0 = projection onto (1,1) do not commute.
# Invert I + P + Q0 and test positivity of X - P/2 by principal minors.
a, b, d = Q(5, 2), Q(1, 2), Q(3, 2)
det = a * d - b * b
x, y, z = 1 - d / det, b / det, 1 - a / det
check(x >= Q(1, 2) and z >= 0 and (x - Q(1, 2)) * z >= y * y)
print(f"Noncommuting example X = [[{x}, {y}], [{y}, {z}]], X >= P/2")
