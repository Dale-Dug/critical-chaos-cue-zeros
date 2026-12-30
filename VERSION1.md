# A critical-chaos limit for heat-evolved CUE zeros

**Dale James Raymond** · Independent researcher, Melbourne, Australia · [ORCID](https://orcid.org/0009-0001-1682-8529)

**Version 1 · 29 December 2026** | [Zenodo paper and full reproducibility archive](https://doi.org/10.5281/zenodo.25753049) | [Paper (PDF)](Raymond_Critical_Chaos_CUE_25753049_v1.pdf)

## What the paper investigates

How many zeros of a random unitary matrix's heat-evolved characteristic polynomial remain on the unit circle? The preprint develops a deterministic survival curve and a critical multiplicative-chaos local limit, with the large-heat asymptotic `r(κ) ~ c_crit/√κ` in the sequential matrix-size-then-heat limit. It gives `1/√2 < c_crit < 1`; the explicit value `√π/2` is conjectural.

The application to heat-evolved Riemann xi zeros assumes RH and full GUE point-process convergence. No simultaneous growing-size/heat limit or certified decimal for the conjectural constant is claimed.

This is an AI-assisted, unrefereed preprint. Internal checks and numerical replays are not independent verification of the mathematical proofs.

## Read and reproduce

- [Manuscript source](Raymond_Critical_Chaos_CUE_25753049_v1.tex), [sections](sections/) and [figure](figures/large_heat_replay.pdf).
- [Proof ledger](PROOF_LEDGER.md) for the exact scope and dependencies of the claims.
- [Python scripts](scripts/), [saved experimental data](replay_logs/) and [dependencies](requirements.txt).
- [Build instructions](BUILD_SOURCE.md) and [replay notes](REPLAY_README.md).

Install the pinned Python dependencies in an isolated environment, then from this repository root:

```sh
python scripts/verify_conditional_covariance.py
python scripts/verify_radial_identities.py
python scripts/verify_full_variance_parity.py
python scripts/verify_gaussian_chaos.py
python scripts/build_replay_summary.py
```

The finite checks cover identities and indexing; the summary regenerates tables and figures from saved samples. These checks do not establish the limiting theorems. Build the manuscript with `python scripts/build_paper.py` (Tectonic) or a conventional LaTeX distribution. Run the full deposit-specific inventory checks from the Zenodo archive, not this curated mirror.

The archived PDF, LaTeX and numerical replay scripts here are unchanged from the public deposit. The full archive, including pre-deposit review and metadata records, is hosted on Zenodo rather than duplicated in Git.

## Full resampling

```sh
python scripts/replay_cue_chaos.py --n 256 --samples 1200 --seed 2026122901 --out replay_logs/cue_N256
python scripts/replay_cue_chaos.py --n 1024 --samples 500 --seed 2026122902 --out replay_logs/cue_N1024
python scripts/replay_cue_chaos.py --n 4096 --samples 260 --seed 2026122903 --out replay_logs/cue_N4096
python scripts/replay_cue_chaos.py --gaussian --n 256 --samples 1600 --seed 2026122904 --out replay_logs/gaussian_N256
python scripts/replay_pure_chaos.py --cutoff 65536 --samples 32 --grid-factor 8 --seed 2026122905 --precision extended --out replay_logs/pure_chaos_K65536_extended
python scripts/build_replay_summary.py
```

Full simulations take substantially longer than finite checks. The heat list is `25.6,51.2,102.4,204.8,409.6,819.2,1638.4,3276.8`; the Fourier-chaos width list is `5,10,20,40,80,160,320,640,1280`. Extended precision requires platform support for extended `longdouble`.

Original independent samples are preserved unchanged. Version 1 verifies the printed tables, reanalyses the saved chaos fields and rebuilds the paper; it does not claim new large Monte Carlo runs. The initial double-precision chaos run failed on cancellation producing a negative weighted variance. Its failure log is retained and all partial output excluded. Standard errors are across independent polynomials or fields, not interval certificates or estimates of asymptotic bias.

## Citation

Raymond, D. J. (2026). *A critical-chaos limit for heat-evolved CUE zeros* (Version 1). Zenodo. https://doi.org/10.5281/zenodo.25753049.

The public deposit is CC BY 4.0. See [Zenodo](https://doi.org/10.5281/zenodo.25753049) for the authoritative publication record and the package's rights information.
