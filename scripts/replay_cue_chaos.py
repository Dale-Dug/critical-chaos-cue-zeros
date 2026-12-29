#!/usr/bin/env python3
"""Independent CUE/Szego replay and periodic-lift Gaussian-noise Rice model.

No external zero data. Fixed seeds; output gives sampling error, not certification.
"""
import argparse
import json
import math
import time
from pathlib import Path
import numpy as np


def cue_coefficients(n, rng):
    """Ascending monic coefficients; Killip--Nenciu beta=2 law."""
    p = np.array([1.0 + 0.0j])
    for k in range(n):
        radius = 1.0 if k == n - 1 else np.sqrt(-np.expm1(np.log(rng.random()) / (n - k - 1)))
        alpha = radius * np.exp(2j * np.pi * rng.random())
        q = np.zeros(k + 2, dtype=complex)
        q[1:] = p
        q[:-1] -= np.conj(alpha) * np.conj(p[::-1])
        p = q
    p *= np.exp(-0.5j * np.angle(p[0]))
    p /= np.linalg.norm(p)
    return p


def gaussian_coefficients(n, rng):
    p = np.zeros(n + 1, dtype=complex)
    p[n // 2] = rng.normal()
    z = (rng.normal(size=n // 2) + 1j * rng.normal(size=n // 2)) / np.sqrt(2)
    p[n // 2 + 1:] = z
    p[:n // 2] = np.conj(z[::-1])
    return p / np.linalg.norm(p)


def values(coeff, size):
    n = len(coeff) - 1
    freq = np.arange(n + 1) - n // 2
    spectrum = np.zeros(size, dtype=complex)
    spectrum[freq % size] = coeff
    return np.fft.ifft(spectrum) * size


def count_roots(coeff, heat, grid_factor):
    n = len(coeff) - 1
    freq = np.arange(n + 1) - n // 2
    v = values(coeff * np.exp(-heat * (freq / n) ** 2), grid_factor * n)
    a = v.real
    return int(np.count_nonzero(np.signbit(a) != np.roll(np.signbit(a), 1)))


def rice_model(coeff, heats, grid_factor=8):
    """Line-noise periodic control measure, not single-circle periodised noise."""
    n = len(coeff) - 1
    size = grid_factor * n
    v = values(coeff, size)
    mu_hat = np.fft.fft(v.real ** 2)
    k = np.fft.fftfreq(size, d=1.0 / size)
    result = []
    for heat in heats:
        weighted = mu_hat * np.exp(-heat * (k / n) ** 2 / 2)
        a = np.fft.ifft(weighted).real
        ap = np.fft.ifft(1j * k * weighted).real
        app = np.fft.ifft(-k * k * weighted).real
        if np.min(a) <= 0:
            raise ArithmeticError('Nonpositive Gaussian convolution; precision insufficient')
        var = 1 + (heat / n ** 2) * (app / a - (ap / a) ** 2)
        if np.min(var) < -1e-6:
            raise ArithmeticError(f'Negative weighted variance {np.min(var)}')
        root = np.sqrt(np.maximum(var, 0))
        result.append([float(root.mean()), float(var.mean()),
                       float(root.mean() + 0.5 * np.mean((root - 1) ** 2) - 1),
                       float(np.mean(var ** 2)), float(var.min())])
    return np.array(result)


def mean_se(a):
    return {'mean': np.mean(a, axis=0).tolist(),
            'se': (np.std(a, axis=0, ddof=1) / np.sqrt(len(a))).tolist()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=256)
    parser.add_argument('--samples', type=int, default=100)
    parser.add_argument('--seed', type=int, default=20261229)
    parser.add_argument('--gaussian', action='store_true')
    parser.add_argument('--heats', default='25.6,51.2,102.4,204.8,409.6,819.2,1638.4,3276.8')
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    if args.n % 2:
        raise ValueError('This replay uses even N')
    heats = np.array([float(x) for x in args.heats.split(',')])
    rng = np.random.default_rng(args.seed)
    start = time.monotonic()
    counts, models, checks, zero_heat = [], [], [], []
    max_imaginary = 0.0
    sampler = gaussian_coefficients if args.gaussian else cue_coefficients
    for sample in range(args.samples):
        coeff = sampler(args.n, rng)
        vv = values(coeff, 8 * args.n)
        max_imaginary = max(max_imaginary, float(np.max(np.abs(vv.imag)) / np.max(np.abs(vv.real))))
        c = np.array([count_roots(coeff, h, 32) for h in heats])
        counts.append(c * np.sqrt(heats) / args.n)
        if not args.gaussian:
            model = rice_model(coeff, heats)
            models.append(model)
            zero_heat.append(count_roots(coeff, 0, 64))
        if sample < min(10, args.samples):
            refined = np.array([count_roots(coeff, h, 64) for h in heats])
            check = {'sample': sample, 'root_grid_differences': (refined - c).tolist()}
            if not args.gaussian:
                check['model_grid_max_difference'] = float(np.max(np.abs(rice_model(coeff, heats, 16) - model)))
            checks.append(check)
        if (sample + 1) % 50 == 0:
            print(json.dumps({'done': sample + 1, 'seconds': time.monotonic() - start}), flush=True)
    counts = np.array(counts)
    output = {'n': args.n, 'samples': args.samples, 'seed': args.seed,
              'sampler': 'Gaussian Fourier control' if args.gaussian else 'Szego CUE beta=2',
              'heats': heats.tolist(), 'scaled_counts': mean_se(counts),
              'max_relative_imaginary': max_imaginary, 'grid_checks': checks,
              'seconds': time.monotonic() - start,
              'limitations': 'Monte Carlo, finite N; sign counting can miss close pairs; no rigorous limit or certified constant.'}
    raw = {'scaled_counts': counts}
    if not args.gaussian:
        models = np.array(models)
        output['scaled_model'] = mean_se(models[:, :, 0])
        output['paired_count_minus_model'] = mean_se(counts - models[:, :, 0])
        output['max_abs_mean_variance_minus_one'] = float(np.max(np.abs(models[:, :, 1] - 1)))
        output['max_abs_defect_identity_residual'] = float(np.max(np.abs(models[:, :, 2])))
        output['model_second_variance_moment'] = mean_se(models[:, :, 3])
        output['zero_heat_mean_roots_over_n'] = float(np.mean(zero_heat) / args.n)
        raw['model_rows'] = models
        raw['zero_heat_counts'] = np.array(zero_heat)
    else:
        q = np.arange(args.n + 1) - args.n // 2
        output['finite_gaussian_exact_scaled_density'] = [float(np.sqrt(h) * 2 / args.n * np.sqrt(np.sum(q ** 2 * np.exp(-2 * h * (q / args.n) ** 2)) / np.sum(np.exp(-2 * h * (q / args.n) ** 2)))) for h in heats]
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(output, indent=2) + '\n')
    np.savez_compressed(path.with_suffix('.npz'), **raw)
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
