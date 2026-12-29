# Reproducibility record

The scripts, pinned runtime dependencies, original seeds, per-sample arrays, JSON summaries and run logs belong to the one manuscript in this package. Its numerical section follows the analytic proofs.

The original independent Monte Carlo samples are preserved. Version 1 changes the document organisation and verifies the tables; it does not resample. Run the finite checks in `README.md`, or regenerate the tables and figure with:

```sh
python scripts/build_replay_summary.py
```

Full resampling commands and seeds are in `README.md`. Extended-precision Fourier-chaos computation requires a platform with extended long double precision.

The initial double-precision chaos run failed on a negative variance caused by cancellation. Its failure record is retained, and no partial output contributes to the reported estimates. Standard errors are across independent matrices or fields. Heats and spatial grid points within a sample are correlated. These errors do not enclose the limiting constant or control asymptotic bias.

Earlier finite-identity and audit records retain their original dates and scope. Final unified source and clean-build checks are in `review/`. All mathematical arguments and references are in the one paper.
