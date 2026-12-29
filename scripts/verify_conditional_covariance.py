"""Exact rational checks of the beta-two conditional Szego covariance formulas."""
from fractions import Fraction as F
import json
from pathlib import Path


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def scale(a, c):
    return [c * x for x in a]


def shift(a):
    return [F(0)] + a if any(a) else [F(0)]


checks = 0
coefficient_checks = 0
examples = []
for K in range(21):
    # A_j = aa A_K + ab B_K, B_j = ba A_K + bb B_K.
    aa, ab, ba, bb = [F(1)], [F(0)], [F(0)], [F(1)]
    for N in range(K + 1, 42):
        ca, cb = add(aa, shift(ba)), add(ab, shift(bb))
        expected_a = [F(1)] + [F(1, K + 2)] * (N - K - 1)
        expected_b = [F(0)] + [F(1, K + 2)] * (N - K - 1) + [F(1)]
        assert ca == expected_a, (K, N, ca, expected_a)
        assert cb == expected_b, (K, N, cb, expected_b)
        checks += 1
        if (K, N) in [(0, 2), (1, 4), (3, 5), (4, 5)]:
            examples.append({"K": K, "N": N,
                             "C_A": list(map(str, ca)),
                             "C_B": list(map(str, cb))})
        for m in range(K + 1, N - K):
            for ell in range(K + 1, N - K):
                for a in range(K + 1):
                    b = a - m + ell
                    if not 0 <= b <= K:
                        continue
                    r_a = m - a
                    r_b = m - (K - b)
                    actual = (aa[r_a] if r_a < len(aa) else F(0))
                    actual += ab[r_b] if r_b < len(ab) else F(0)
                    expected = F(2 * N - m - ell, N * (K + 2))
                    assert actual == expected, (K, N, m, ell, a, b)
                    coefficient_checks += 1
        # One further Szego update, with j=N-1 and denominator N+1.
        aa, ab, ba, bb = (
            add(aa, scale(shift(ba), F(1, N + 1))),
            add(ab, scale(shift(bb), F(1, N + 1))),
            add(shift(ba), scale(aa, F(1, N + 1))),
            add(shift(bb), scale(ab, F(1, N + 1))),
        )

result = {"method": "exact rational arithmetic, no random sampling",
          "conditional_kernel_checks": checks,
          "interior_coefficient_checks": coefficient_checks,
          "all_passed": True,
          "boundary_examples": examples}
base = Path(__file__).resolve().parent
path = (base.parent / 'replay_logs' / 'conditional_covariance_verification.json') if base.name == 'scripts' else base / 'conditional_covariance_verification.json'
path.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
