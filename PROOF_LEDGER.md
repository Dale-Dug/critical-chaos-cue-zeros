# Proof ledger

**Manuscript:** A critical-chaos limit for heat-evolved CUE zeros. Version 1, 29 December 2026, AEDT.

**Reserved DOI:** 10.5281/zenodo.25753049.

“PROVED” means a complete argument is supplied in this manuscript, with published inputs identified. It is not a claim of external peer review or a formal proof-assistant certificate. All large-heat matrix limits take `N` to infinity before `kappa`.

| Step | Status | Exact location and content |
|---|---|---|
| Fixed-heat survival curve | PROVED | `thm:cue-survival`; heat continuity, local count bounds and ergodicity give deterministic continuous nonincreasing `r(kappa)` and `L^2` convergence. |
| Shared actual-matrix local count bound | PROVED | `thm:cnt-polynomial`, `lem:heated-count-tails`; one early ratio/anchor/Jensen proof on radius `C sqrt(1+kappa)` supplies growing-window polynomial moments and bounded-heat fixed-disk exponential tails, including zero heat. |
| Finite matrix representation | PROVED using a cited exact input | `eq:actual-cue-representation`; NPS Section 7 and Killip–Nenciu give the joint coefficient law. |
| Gaussian suffix replacement | PROVED | `thm:driver-tv`; exact entropy and Pinsker give conditional total variation at most `1/(2 sqrt(K))`. This concerns the drivers. |
| Central conditional covariance | PROVED | `lem:cg-covariance`; finite recursion gives covariance and zero pseudocovariance throughout the interior range. |
| Conditional central Gaussian approximation | PROVED | `thm:cg-diffuse`; ordered chaoses, factorial tails, separated bands and a four-cycle cumulant estimate, uniform in prefix and packets. |
| Ordinary-point local diffuseness | PROVED | `thm:loc-gaussian-shape`, `lem:loc-adaptive`, `thm:loc-diffuseness`; covariance comparison, omitted-point tails and adaptive continuation. |
| Actual local covariance identification | PROVED | `thm:quad-concentration`, `prop:quad-radial-identification`, `thm:quad-local-measure`; finite quadratic concentration and radial smoothing identify the critical control measure. |
| Full heat packet and Gaussian-mixture junction | PROVED | `lem:heat-symbol`, `lem:heat-full-tail`, `lem:heat-junction-kernel`, `lem:heat-junction-diffuseness`, `thm:heat-full-clt`; explicit kernel envelopes, random-prefix packet diffuseness, joint normalised covariance limits and conditional-to-unconditional convergence, including full-packet own-second-moment normalisation. |
| Full-field logarithmic moments | PROVED | `thm:zero-rotation`, `cor:zero-full-log`; dimension-independent logarithmic control includes the complete Gaussian recursion and rank-changing value covariances. |
| Exceptional-prefix contribution | PROVED | `thm:cnt-polynomial`, `lem:cnt-marked-tv`, `lem:heat-mass-moment`; actual count moments and a bounded rotational comparison remove rare prefixes. |
| Compact-open analytic-field limit | PROVED | `thm:functional-limit`; conditional second moments, submean and Montel give tightness; finite-dimensional limits identify the field. |
| Joint complex and real zero processes | PROVED | `thm:zero-process-limit`; Rouche and simplicity of limiting real zeros give joint vague convergence. |
| Local first zero measures | PROVED | `thm:zero-process-limit`; potential comparison gives the upper bound; law convergence and truncation give the lower bound; smooth envelopes extend to continuous tests. |
| Mean complex-zero profile | PROVED | `cor:complex-profile`; distributional vertical profile, exact real-axis atom and off-axis absolute continuity. |
| Stationary Rice identity and rigidity | PROVED | `thm:stationary`; `E V = 1`, the exact density deficit and the exponential-density equality case. Scale invariance reduces equality to Lebesgue measure. |
| General heat-energy identity | PROVED | `prop:scale-exponent`; under its explicit hypotheses, `E V^2 = d`, with `d` the expected log-mass scaling exponent. |
| Exact critical second moment | PROVED | `thm:secondmoment`; verifies the general hypotheses with `d = 2`, giving `E V^2 = 2` and strict bounds on the constant. |
| Actual-matrix survival asymptotic | PROVED | `thm:main-cue`, `thm:heat-full`; rotation invariance and expected counts give the iterated survival limit. |
| Logarithmic-derivative expectation | PROVED | `cor:heat-phase`; exact phase coarea and expected-count convergence give the singular expectation and iterated uniform integrability. |
| Circular critical-chaos comparison | PROVED | `thm:circle`, `eq:iteratedchaos`; tangent tails and periodic Rice integrability give the same constant. This does not identify the finite circular-noise model with a finite CUE polynomial. |
| Certified decimal for `c_crit` | NOT PROVED | Sampling errors do not control cutoff and limiting bias. No quantitative asymptotic error bound or certified enclosure is supplied. |
| Explicit constant `c_crit = sqrt(pi)/2` | NOT PROVED: CONJECTURE | `conj:critical-constant`; a scalar conjecture motivated by the two exact moments and the exploratory saved-data trend. The fit has no asymptotic bias bound. |
| Exponential law for `V` | NOT PROVED | The stronger distributional hypothesis would imply the scalar conjecture, but the two proved moments do not determine a distribution. |
| Simultaneous `N,kappa` asymptotic | NOT PROVED | Covariance and diffuseness identification lack the rates needed for a growing joint regime. |
| Higher zero-correlation convergence | NOT PROVED | First moments and continuity-set count integrability do not supply product-count or higher factorial-moment control. |
| Multiplicity-safe xi function transfer | PROVED under RH + full GUE | `lem:zeta-product-limit`, `thm:zeta-fixed-heat`; the discrepancy envelope and explicit product tail give compact-open convergence in the real entire gauge, then heat continuity. No global simplicity hypothesis. |
| Heated xi local count moments | PROVED under RH | `lem:zeta-envelope`, `lem:zeta-anchored-growth`, `lem:zeta-count-moments`; Fujii bounded-shift moments, a nonreal anchor, inverse heat and Jensen give every fixed local count moment uniformly in height and bounded heat. |
| Xi survival curve and far end | PROVED under RH + full GUE | `thm:zeta-fixed-heat`, `cor:zeta-large-heat`; local expected counts and dyadic Fubini give the same `r(kappa)`; the height-first, heat-second asymptotic and local first-measure limits follow from the actual CUE result. |
| Zeta transfer from pair correlation alone | NOT PROVED | Pair correlation does not supply the full initial local point-process convergence required by `eq:zeta-GUE`. |
| Simultaneous growing height/heat or prescribed short-window xi law | NOT PROVED | The argument identifies fixed-heat dyadic-height limits and supplies no rates uniform in arbitrary `kappa(T)` or a shrinking height window. |

## Numerical scope and review status

Exact rational and symbolic checks verify finite covariance, transfer, parity and indexing identities. Monte Carlo replays reproduce a finite-size deficit and a drifting chaos-model coefficient. Neither supplies a missing analytic limit. The original simulations are preserved unchanged. The version-1 release also replays the constant extrapolations and whole-field bootstrap from the saved data. Source checks, table extraction, PDF builds and package integrity checks do not certify analytic proofs.

The new junction and conditional xi sections received separate focused internal mathematical reviews. Neither found a substantive obstruction within its stated scope. These are automated reviews, not external journal referee reports. Their detailed technical scope is recorded under `review/`.

## One-paper release

All current proof locations above are inside the same PDF. The early fixed-heat count proof is shared with the large-heat matrix argument. The conditional xi application supplies its own number-theoretic discrepancy and count bounds. Fixed-heat convergence of all local count moments is not promoted to higher-moment convergence in the subsequent large-heat limit.

Version 1 is the first public-deposit manuscript. Earlier numbers through 5 denote private working revisions and remain only in archival provenance. The paper and metadata keep proved unconditional results, conditional results, numerical evidence and the explicit conjecture separate.

## Final pre-deposit pass

The final central-Gaussian and expectation-transition reviews are recorded in `review/FINAL_CENTRAL_GAUSSIAN_REVIEW.md` and `review/FINAL_EXPECTATION_REVIEW.md`. The general real-zero transfer statement now explicitly requires reality on the real axis, as used by its sign-mesh proof and already satisfied in its matrix application. DOI integration and final source refinements are recorded in `review/FINAL_DOI_INTEGRATION.md`.
