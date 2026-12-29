#!/usr/bin/env python3
"""Exhaustively verify the fixed-order alternating-index tuple counts.

The calculation uses exact Python integers. With the default ranges it
performs 38,205 comparisons. This finite replay supplements the proof; it
is not used to infer an asymptotic statement.

When installed in an archive's scripts/ directory, the default receipt is
written to the neighbouring replay_logs/ directory. Otherwise it is
written beside this script. An explicit --output path overrides this.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path


def binomial(a: int, b: int) -> int:
    """Binomial coefficient, extended by zero outside its natural range."""
    return math.comb(a, b) if 0 <= b <= a else 0


def verify(n_min: int = 5, n_max: int = 20, q_max: int = 7) -> dict:
    checks = 0
    for matrix_size in range(n_min, n_max + 1):
        for coarse_degree in range(1, matrix_size - 2):
            available = matrix_size - 1 - coarse_degree
            for order in range(1, min(q_max, available) + 1):
                counts: dict[int, int] = {}
                for ascending in itertools.combinations(
                    range(coarse_degree + 1, matrix_size), order
                ):
                    alternating_sum = sum(
                        (1 if position % 2 == 0 else -1) * index
                        for position, index in enumerate(reversed(ascending))
                    )
                    counts[alternating_sum] = counts.get(alternating_sum, 0) + 1

                half_order = order // 2
                for frequency in range(-matrix_size, 2 * matrix_size):
                    if order % 2 == 0:
                        predicted = binomial(frequency - 1, half_order - 1) * binomial(
                            available - frequency, half_order
                        )
                    else:
                        predicted = binomial(
                            frequency - coarse_degree - 1, half_order
                        ) * binomial(matrix_size - 1 - frequency, half_order)
                    observed = counts.get(frequency, 0)
                    if predicted != observed:
                        raise AssertionError(
                            {
                                "N": matrix_size,
                                "K": coarse_degree,
                                "q": order,
                                "d": frequency,
                                "predicted": predicted,
                                "observed": observed,
                            }
                        )
                    checks += 1
    return {
        "exact_integer_tuple_count_checks": checks,
        "passed": True,
        "N_range": [n_min, n_max],
        "q_max": q_max,
    }


def default_output() -> Path:
    script_dir = Path(__file__).resolve().parent
    receipt_dir = (
        script_dir.parent / "replay_logs" if script_dir.name == "scripts" else script_dir
    )
    return receipt_dir / "fixed_chaos_count_audit.json"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-min", type=int, default=5)
    parser.add_argument("--n-max", type=int, default=20)
    parser.add_argument("--q-max", type=int, default=7)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    if args.n_min < 5 or args.n_max < args.n_min or args.q_max < 1:
        parser.error("Require n-min >= 5, n-max >= n-min, and q-max >= 1.")
    result = verify(args.n_min, args.n_max, args.q_max)
    output = args.output if args.output is not None else default_output()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
