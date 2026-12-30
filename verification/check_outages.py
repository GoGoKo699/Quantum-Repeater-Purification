"""Compare direct padded lists with conditional ones, and test the critical tilt."""

from fractions import Fraction
from itertools import product
from math import comb, log, prod, sqrt


def top(probabilities, size):
    ranked = sorted(probabilities, reverse=True)
    whole = int(size)
    extra = (size - whole) * ranked[whole] if whole < len(ranked) else 0
    return sum(ranked[:whole]) + extra


def phase_law(flags, p):
    for word in product((0, 1), repeat=len(flags)):
        yield prod((p if bit else 1-p) if flag else Fraction(1, 2)
                   for bit, flag in zip(word, flags))


n = 5
p = Fraction(1, 10)
eta = Fraction(4, 5)
for size in (1, 3, Fraction(10, 3), 16, 33):
    direct = 0
    for flags in product((0, 1), repeat=n):
        probability = prod(eta if flag else 1-eta for flag in flags)
        direct += probability * top(phase_law(flags, p), size)
    compact = sum(comb(n, m) * eta**m * (1-eta)**(n-m)
                  * top(phase_law((1,)*m, p), Fraction(size, 2**(n-m)))
                  for m in range(n+1))
    assert direct == compact

phase_cost = -log(2 * sqrt(p*(1-p)))
cost, fraction = min((x * log(x/eta) + (1-x) * log((1-x)/(1-eta))
                      + x * phase_cost, x) for x in (j/10000 for j in range(1, 10000)))
assert abs(cost + log(0.68)) < 1e-7 and 0.70 < fraction < 0.71
assert cost < eta * phase_cost
print(f"Five list sizes match, exponent {cost:.7f}, survivor fraction {fraction:.4f}. OK")
