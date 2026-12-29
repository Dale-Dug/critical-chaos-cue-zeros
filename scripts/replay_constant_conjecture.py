#!/usr/bin/env python3
"""Reanalyse saved chaos samples; no new chaos or matrix samples are generated.

The linear extrapolations below are exploratory, without an asymptotic bias
bound. Whole-field bootstrap resampling retains dependence among window
widths and between the two fitted statistics. Its output is not a confidence
interval for the limiting constant.
"""
from pathlib import Path
import argparse
import json
import math
import numpy as np
from scipy.special import gammaln


def weighted_line(x, y, se):
    weights = 1 / np.square(se)
    design = np.column_stack([np.ones_like(x), x])
    inv = np.linalg.inv(design.T @ (weights[:, None] * design))
    beta = inv @ (design.T @ (weights * y))
    resid = y - design @ beta
    chi2 = float(np.sum(weights * resid**2))
    return beta, inv, chi2


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--bootstrap-replicates', type=int, default=20000)
    parser.add_argument('--seed', type=int, default=2026122906)
    args = parser.parse_args()
    rows = np.load(args.input)['rows']
    n, widths, columns = rows.shape
    assert (n, widths, columns) == (32, 9, 5)
    mean = rows.mean(axis=0)
    se = rows.std(axis=0, ddof=1) / np.sqrt(n)
    heat_widths = np.array([5, 10, 20, 40, 80, 160, 320, 640, 1280])
    c0 = math.sqrt(math.pi)/2
    rng = np.random.default_rng(args.seed)
    counts = rng.multinomial(n, np.full(n, 1/n), size=args.bootstrap_replicates)
    bootstrap_means = np.einsum('bs,sjc->bjc', counts, rows) / n
    results = {'source': args.input.name, 'source_shape': list(rows.shape),
               'sqrt_pi_over_two': c0,
               'method': 'WLS c = intercept + slope*(2-mean(V^2)), weights inverse squared SE(c). The naive SE treats x and window means as independent/fixed. Bootstrap resamples whole independent fields, preserving both coordinates and all widths, with original WLS weights fixed.',
               'bootstrap_replicates': args.bootstrap_replicates,
               'bootstrap_seed': args.seed,
               'limitation': 'Exploratory extrapolation; no proved linear bias law. Bootstrap quantifies field-sampling variability of this estimator, not limiting/cutoff/model bias or a confidence interval for c_crit.',
               'fits': [], 'gamma_proxy': []}
    for take in [6, 4]:
        x = 2 - mean[-take:, 2]
        y = mean[-take:, 0]
        err = se[-take:, 0]
        beta, inv, chi2 = weighted_line(x, y, err)
        w = 1/err**2
        xb = 2-bootstrap_means[:, -take:, 2]
        yb = bootstrap_means[:, -take:, 0]
        sw = w.sum()
        sx = xb @ w
        sy = yb @ w
        sxx = np.square(xb) @ w
        sxy = (xb*yb) @ w
        slopes = (sw*sxy-sx*sy)/(sw*sxx-sx**2)
        intercepts = (sy-slopes*sx)/sw
        rounded_beta, rounded_inv, _ = weighted_line(
            2-np.round(mean[-take:,2],5),
            np.round(mean[-take:,0],5),
            np.round(se[-take:,0],5))
        results['fits'].append({'largest_widths': take,
          'width_values': heat_widths[-take:].tolist(),
          'intercept': float(beta[0]), 'slope': float(beta[1]),
          'naive_independent_fixed_x_standard_error': float(np.sqrt(inv[0,0])),
          'residual_chi_square': chi2,
          'residual_degrees_freedom': take-2,
          'rounded_table_intercept': float(rounded_beta[0]),
          'rounded_table_naive_standard_error': float(np.sqrt(rounded_inv[0,0])),
          'whole_field_bootstrap_standard_deviation': float(intercepts.std(ddof=1)),
          'whole_field_bootstrap_quantiles_2_5_50_97_5': np.quantile(intercepts,[.025,.5,.975]).tolist(),
          'intercept_difference_from_sqrt_pi_over_two': float(beta[0]-c0)})
    for j, width in enumerate(heat_widths):
        variance = mean[j,2]-1
        shape = 1/variance
        proxy = float(np.exp(gammaln(shape+.5)-gammaln(shape)-.5*np.log(shape)))
        third_proxy = float((1+variance)*(1+2*variance))
        results['gamma_proxy'].append({'width':int(width), 'coefficient':float(mean[j,0]),
          'coefficient_standard_error':float(se[j,0]),
          'second_moment':float(mean[j,2]),
          'third_moment':float(mean[j,3]),
          'gamma_shape_from_second_moment':float(shape),
          'gamma_mean_square_root':proxy,
          'relative_coefficient_discrepancy':float((mean[j,0]-proxy)/mean[j,0]),
          'gamma_third_moment':third_proxy})
    results['raw_last_row_distance'] = {
        'coefficient_minus_conjecture': float(mean[-1,0]-c0),
        'in_coefficient_sampling_SE_units':float((mean[-1,0]-c0)/se[-1,0]),
        'comment':'This is a finite-cutoff comparison, not a test of the limiting conjecture.'}
    args.output.write_text(json.dumps(results, indent=2)+'\n')
    print(json.dumps(results, indent=2))

if __name__ == '__main__':
    main()
