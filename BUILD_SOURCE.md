# Build the single manuscript

This package contains one self-contained paper. All theorems, supporting proofs, numerical tables and references are in its PDF. There is one LaTeX entry point:

`Raymond_Critical_Chaos_CUE_25753049_v1.tex`

From the extracted package directory, run:

```sh
python scripts/build_paper.py
```

The script uses Tectonic, which performs the reference passes automatically. The delivered build uses Tectonic 0.17.0. A complete conventional LaTeX distribution can instead compile the entry point twice, with further passes only if its log requests them. No BibTeX run, second document, external auxiliary file or access to the author's workspace is needed.

The source requires `preamble.tex`, the files in `sections/`, and the figure in `figures/`. The remaining directories contain data, reproducibility scripts, metadata and review records. Mathematical references use the single bibliography in `sections/bibliography.tex`.

The build script fails if its final log contains unresolved references, duplicate labels or box-layout warnings. An independent source check also verifies labels, citation keys, inputs and the absence of external-document dependencies. The archive is extracted and rebuilt in a fresh directory before delivery.
