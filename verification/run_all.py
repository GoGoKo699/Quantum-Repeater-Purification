"""Deterministic checks for phase-noisy repeater chains. Standard library only."""

import json
import sys
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import ceil, comb, prod
from pathlib import Path


def krawtchouk(n, w, j):
    """Coefficient of z^j in (1-z)^w (1+z)^(n-w)."""
    return sum((-1)**i * comb(w, i) * comb(n - w, j - i)
               for i in range(max(0, j - n + w), min(j, w) + 1))


def verify_parities():
    sizes = [1, 2, 4, 8, 15, 27, 49, 91, 171, 325, 627, 1221,
             2395, 4723, 9351, 18567, 36943]
    special = {8: (1, 3, 8), 15: (9, 2, 12)}
    for n in (27, 91, 171, 627):
        special[n] = (1, 1, n - 1)
    minima = {}
    for d, n in enumerate(sizes[1:], 1):
        cap = sizes[d - 1]
        assert 2 * cap >= n >= ceil(Q(5, 9) * 2**d)
        if n in special:
            a, b, j = special[n]
            scores = [a * krawtchouk(n, w, 2) - b * krawtchouk(n, w, j)
                      for w in range(n + 1) if max(w, n - w) > cap]
            assert min(scores) > 0
            minima[str(n)] = min(scores)
        else:
            # Any bad split has discrepancy at least this integer.
            assert (2 * cap + 2 - n)**2 >= n
            assert n == 2 * cap or (2 * cap + 1 - n)**2 < n + 1

    density = Q(sizes[16], 2**16)
    root_bound = Q(752, 1000)
    assert root_bound**2 > density and Q(1415, 1000)**2 > 2
    floor = density - root_bound * (1 + Q(1415, 1000)) / 256
    assert floor > Q(5, 9)
    return {"bad_split_minima": minima, "size_at_depth_16": sizes[-1],
            "tail_density_lower_bound": str(floor)}


def ranks(law):
    """Return the mixing weights of the uniform prefixes of a sorted law."""
    p = sorted(law, reverse=True) + [Q(0)]
    weights = {r: r * (p[r-1] - p[r]) for r in range(1, len(p)) if p[r-1] > p[r]}
    assert sum(weights.values()) == 1
    for i, mass in enumerate(p[:-1]):
        assert sum(w / r for r, w in weights.items() if i < r) == mass
    return weights


def top(law, s):
    # Includes a fraction of the last item when s is nonintegral.
    return sum(p * min(1, max(0, s - i)) for i, p in enumerate(sorted(law, reverse=True)))


def cut_and_lists(laws, capacities, f):
    ys = [[(min(1, Q(m, r)), w) for r, w in ranks(p).items()]
          for p, m in zip(laws, capacities)]
    cut = sum(min(y for y, _ in branch) * prod(w for _, w in branch)
              for branch in product(*ys))
    factors = [sum(w * min(1, y / f) for y, w in link) for link in ys]
    assert factors == [top(p, m / f) for p, m in zip(laws, capacities)]
    if cut >= f:
        assert prod(factors) >= cut
    return cut, prod(factors)


def verify_prefixes():
    # Generate every nonincreasing probability vector on four labels in eighths.
    laws = [tuple(Q(a, 8) for a in reversed(row))
            for row in combinations_with_replacement(range(9), 4) if sum(row) == 8]
    trials = eligible = strict = 0
    for left, right in product(laws, repeat=2):
        for f in (Q(1, 2), Q(2, 3), Q(9, 10), Q(1)):
            c, p = cut_and_lists((left, right), (1, 1), f)
            trials += 1
            eligible += c >= f
            strict += p > c >= f
    assert strict > 0
    return {"law_count": len(laws), "trials": trials,
            "cut_at_least_target": eligible, "strict_transfer": strict}


def parity(x):
    return x.bit_count() % 2


def sign(x):
    return (-1)**parity(x)


def remove_bit(x, bit):
    return (x & (bit - 1)) | ((x >> 1) & -bit)


def bilateral_test(z, n, mask):
    """Compute signed amplitudes for all four X readouts of a sacrificed pair."""
    pivot = mask & -mask
    expected = parity(z & mask)
    residual = remove_bit(z, pivot)
    for a, b in product(range(2), repeat=2):
        amplitudes = [0] * 2**(n - 1)
        for x in range(2**n):
            # Both ends apply CNOTs from pivot to the other selected bits.
            y = x ^ (mask ^ pivot) if x & pivot else x
            phase = (-1)**(a + b) if y & pivot else 1
            amplitudes[remove_bit(y, pivot)] += phase * sign(x & z)
        probability = Q(sum(s*s for s in amplitudes), 4 * 2**n)
        if (a ^ b) == expected:
            assert probability == Q(1, 2)
            assert amplitudes == [2 * sign(x & residual) for x in range(2**(n-1))]
        else:
            assert probability == 0
    return expected, residual


def purify(weights, list_size):
    """Keep two pairs, including on every off-list branch."""
    n = len(weights).bit_length() - 1
    labels = sorted(range(2**n), key=lambda z: (-weights[z], z))[:list_size]
    output = Counter()
    paths = set()
    for raw, weight in enumerate(weights):
        candidates, actual, path = labels, raw, []
        for width in range(n, 2, -1):
            def imbalance(mask):
                return abs(sum(sign(mask & z) for z in candidates))

            mask = min(range(1, 2**width), key=imbalance)
            path.append(mask)
            syndrome, actual = bilateral_test(actual, width, mask)
            candidates = [remove_bit(z, mask & -mask) for z in candidates
                          if parity(z & mask) == syndrome]
            assert len(candidates) == len(set(candidates))
        assert len(candidates) <= 1
        corrected = actual ^ (candidates[0] if candidates else 0)
        if raw in labels:
            assert corrected == 0
        output[corrected] += weight
        paths.add(tuple(path))
    assert sum(output.values()) == sum(weights)
    return output, len(paths)


def verify_swap():
    """Project the two middle registers onto each Bell vector and correct."""
    dim = 4
    for left, right, flip, phase in product(range(dim), repeat=4):
        amplitudes = []
        for x in range(dim):
            y = x ^ flip
            source = sign(left & x) * sign(right & y)
            measured = sign(phase & x)
            corrected = sign(phase & (y ^ flip))
            amplitudes.append(source * measured * corrected)
        assert Q(sum(a*a for a in amplitudes), dim**3) == Q(1, dim**2)
        assert amplitudes == [sign(right & flip) * sign((left ^ right) & x)
                              for x in range(dim)]


def verify_chain():
    left, right = [1] * 32, [1] * 16
    left[0], left[1], left[2], left[4], left[8] = 300, 250, 240, 165, 18
    right[0], right[3], right[5] = 550, 418, 19
    assert sum(left) == sum(right) == 1000
    laws = [[Q(w, 1000) for w in block] for block in (left, right)]
    target = Q(9, 10)
    cut, fractional = cut_and_lists(laws, (4, 2), target)
    rounded = top(laws[0], 5) * top(laws[1], 3)
    a, paths = purify(left, 5)
    b, _ = purify(right, 3)
    assert paths > 1
    verify_swap()
    # Residual phase errors combine by XOR, including off-list cancellations.
    overlap = Q(sum(a[z] * b[z] for z in range(4)), 1000**2)
    assert overlap >= rounded >= fractional >= cut >= target
    return {"three_pair_cut_bound": str(cut), "fractional_list_mass": str(fractional),
            "rounded_list_mass": str(rounded), "two_pair_overlap": str(overlap),
            "left_query_sequences": paths}


def missed_mass(s):
    """Complement of a top-s list for 256 independent flips at p=1/10."""
    covered = 0
    for w in range(257):
        take = min(s, comb(256, w))
        covered += take * 9**(256 - w)
        s -= take
        if s == 0:
            return 1 - Q(covered, 10**256)
    raise ValueError("list exceeds phase alphabet")


def verify_distance():
    rows = []
    for links, d in ((1, 149), (10**6, 191)):
        success_test = links * missed_mass(2**d)
        exclusion_test = links * missed_mass(ceil(Q(100 * 2**(d - 1), 99)))
        assert success_test <= Q(1, 100)
        assert exclusion_test > Q(1, 99)
        rows.append({"links": links, "lower_pairs": 256 - d - 1, "upper_pairs": 256 - d,
                     "achieving_scaled_tail": format(float(success_test), ".10g"),
                     "excluded_scaled_tail": format(float(exclusion_test), ".10g")})
    return rows


def verify_final_pair():
    """At f=0.9 certify one pair at a critical length and none at a longer length."""
    critical = 5**256 // 3**256
    # Counting the entire tie shell as a failure is conservative.
    majority = critical * missed_mass(sum(comb(256, w) for w in range(128)))
    exclude_two = critical * missed_mass(ceil(Q(10 * 2**254, 9)))
    exclude_one = 2**256 * missed_mass(ceil(Q(10 * 2**255, 9)))
    assert majority < Q(56, 1000) < Q(1, 10)
    assert exclude_two > 867 > Q(1, 9)
    assert exclude_one > 10**17 > Q(1, 9)
    return {"critical_pairs": 1, "longer_chain_pairs": 0,
            "majority_error_bound": format(float(majority), ".10g"),
            "exclude_two_scaled_tail": format(float(exclude_two), ".10g"),
            "exclude_one_scaled_tail": format(float(exclude_one), ".10g")}


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run without -O or PYTHONOPTIMIZE so that assertions are enabled.")
    results = {"parity": verify_parities(), "prefixes": verify_prefixes(),
               "two_links": verify_chain(), "distance": verify_distance(),
               "final_pair": verify_final_pair()}
    print(json.dumps(results, indent=2, sort_keys=True))
    path = Path(__file__).with_name("expected.json")
    if json.loads(path.read_text(encoding="utf-8")) != results:
        sys.exit("Mismatch with expected.json")
