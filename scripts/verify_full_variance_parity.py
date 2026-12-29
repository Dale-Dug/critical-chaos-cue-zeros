"""Finite exact audit of the full-packet parity variance bounds.

The mathematical proof is in phase_expectation.md, equations (10)--(12).
This audit sums the actual Gaussian innovation weights at every alternating
frequency, so it also checks the shift j+2 in those bounds.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import factorial
from pathlib import Path
import json


def check():
    checks = 0
    maximum_fraction_of_bound = Fraction(0)
    worst = None
    for n in range(5, 19):
        for k in range(1, n - 2):
            m = n - 1 - k
            weights = {}
            for q in range(1, min(8, m) + 1):
                sums = defaultdict(Fraction)
                for increasing in combinations(range(k, n - 1), q):
                    indices = tuple(reversed(increasing))
                    d = sum((1 if a % 2 == 0 else -1) * (j + 1)
                            for a, j in enumerate(indices))
                    v = Fraction(1)
                    for j in indices:
                        v /= j + 2
                    sums[d] += v
                weights[q] = sums
            for q, sums in weights.items():
                base_order = 1 if q % 2 else 2
                shift = q - base_order
                multiplier = (Fraction(n, k + 2) ** base_order
                              * Fraction(m, k + 2) ** shift
                              / factorial(shift))
                for d, variance_weight in sums.items():
                    bound = multiplier * weights[base_order][d]
                    assert variance_weight <= bound, (n, k, q, d)
                    fraction = variance_weight / bound
                    if fraction > maximum_fraction_of_bound:
                        maximum_fraction_of_bound = fraction
                        worst = [n, k, q, d]
                    checks += 1
    return {
        "status": "PASS",
        "matrix_sizes": [5, 18],
        "maximum_chaos_order": 8,
        "exact_rational_frequency_checks": checks,
        "maximum_fraction_of_stated_bound": str(maximum_fraction_of_bound),
        "maximizer_N_K_q_d": worst,
        "scope": "Finite algebra audit; the uniform theorem is proved in the note.",
    }


if __name__ == "__main__":
    result = check()
    here = Path(__file__).resolve().parent
    out = here.parent / 'replay_logs' if here.name == 'scripts' else here
    out.mkdir(parents=True, exist_ok=True)
    destination = out / "full_variance_parity_replay.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
