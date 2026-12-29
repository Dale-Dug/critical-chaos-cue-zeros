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

## Citation

Raymond, D. J. (2026). *A critical-chaos limit for heat-evolved CUE zeros* (Version 1). Zenodo. https://doi.org/10.5281/zenodo.25753049.

The public deposit is CC BY 4.0. See [Zenodo](https://doi.org/10.5281/zenodo.25753049) for the authoritative publication record and the package's rights information.
