#!/usr/bin/env python3
"""Critical Fourier-chaos Rice coefficients. Finite-cutoff experiment only."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy import fft as scipy_fft


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--cutoff', type=int, default=65536)
    p.add_argument('--samples', type=int, default=32)
    p.add_argument('--grid-factor', type=int, default=8)
    p.add_argument('--seed', type=int, default=2026122905)
    p.add_argument('--precision', choices=['double', 'extended'], default='extended')
    p.add_argument('--widths', default='5,10,20,40,80,160,320,640,1280')
    p.add_argument('--out', required=True)
    a = p.parse_args()
    rng = np.random.default_rng(a.seed)
    widths = np.array([float(x) for x in a.widths.split(',')])
    size = a.grid_factor * a.cutoff
    k = np.fft.fftfreq(size, d=1.0 / size)
    j = np.arange(1, a.cutoff + 1)
    rows = []
    start = time.monotonic()
    for run in range(a.samples):
        z = (rng.normal(size=a.cutoff) + 1j * rng.normal(size=a.cutoff)) / np.sqrt(2)
        spectrum = np.zeros(size, complex)
        spectrum[j] = z / (2 * np.sqrt(j))
        spectrum[-j] = np.conj(spectrum[j])
        x = (np.fft.ifft(spectrum) * size).real
        mu = np.exp(2 * (x - x.max()))
        fft_dtype = np.longdouble if a.precision == 'extended' else np.float64
        mu_hat = scipy_fft.fft(mu.astype(fft_dtype))
        sample = []
        for width in widths:
            s = width / a.cutoff
            weighted = mu_hat * np.exp(-s * s * k * k / 4)
            q = scipy_fft.ifft(weighted).real
            qp = scipy_fft.ifft(1j * k * weighted).real
            qpp = scipy_fft.ifft(-k * k * weighted).real
            if q.min() <= 0:
                raise ArithmeticError('Nonpositive convolution')
            v = 1 + s * s / 2 * (qpp / q - (qp / q) ** 2)
            if v.min() < -1e-5:
                raise ArithmeticError(f'Negative variance {v.min()}, sample={run}, width={width}, minimum_convolution={q.min()}')
            r = np.sqrt(np.maximum(v, 0))
            sample.append([float(t) for t in [r.mean(), v.mean(), np.mean(v * v), np.mean(v ** 3),
                           r.mean() + .5 * np.mean((r - 1) ** 2) - 1]])
        rows.append(sample)
        print(json.dumps({'sample': run + 1, 'seconds': time.monotonic() - start}), flush=True)
    rows = np.array(rows)
    out = {'cutoff': a.cutoff, 'samples': a.samples, 'grid_factor': a.grid_factor,
           'seed': a.seed, 'precision': a.precision, 'widths_in_cutoff_units': widths.tolist(),
           'columns': ['c', 'mean_V', 'mean_V_squared', 'mean_V_cubed', 'defect_residual'],
           'mean': rows.mean(axis=0).tolist(),
           'standard_error_across_samples': (rows.std(axis=0, ddof=1) / np.sqrt(a.samples)).tolist(),
           'max_abs_mean_V_minus_one': float(np.max(np.abs(rows[:, :, 1] - 1))),
           'seconds': time.monotonic() - start,
           'limitations': 'Finite Fourier cutoff and mesh. No asymptotic constant or extrapolation proved; spatial grid points are correlated and do not define the sample count.'}
    path = Path(a.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=2) + '\n')
    np.savez_compressed(path.with_suffix('.npz'), rows=rows)
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
