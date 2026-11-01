# Research status

Status as of 2026-11-01 UTC: **active; proposition unresolved**. The entry and full authoritative problem have been read, and two exploration batches have been recorded. There is no claimed proof or SYM counterexample.

Start with the [report](output/report.md). The research objective and resource boundary remain in [ENTRY.md](ENTRY.md); the input authority is recorded in [input/README.md](input/README.md).

## Result map

| Note | Purpose |
| --- | --- |
| [Riesz bound](work/riesz-bound.md) | Exact sufficient bound using smoothed dimension cutoffs; preserves near-degenerate cancellation |
| [Transport bound](work/transport-bound.md) | Exact endpoint and Riesz criteria in terms of paired signed OPE weight |
| [Spectral obstruction](work/spectral-obstruction.md) | Positive KMS spectral models with superpolynomial continuation; explicitly not SYM counterexamples |
| [Negative mass bound](work/negative-mass-bound.md) | An alternative exact sufficient estimate and the limitation of cutoff-only arguments |
| [SYM control](work/sym-control.md) | Free benchmark, duality obstruction, protection scope, and projected-norm limitation |
| [Bounce scaling](work/bounce-scaling.md) | Integer-dimension resonance, conditional cutoff estimate, and heuristic string scale |
| [Nonperturbative sector](work/nonperturbative-sector.md) | Controlled instanton coefficient benchmark and the missing thermal prefactor estimate |
| [Positive contour](work/positive-contour.md) | Inverse-density and relative-state costs of a direct positivity route |
| [Resonant block](work/resonant-block.md) | Actual low-dimensional vacuum mixing data and conditional bounded block cost despite growing sharp partial sums |
| [Heavy-string OPE](work/heavy-string-ope.md) | Favorable exponential balance from planar/model formulas, with resonance and uniformity limits |
| [String reflection](work/string-reflection.md) | Derived correlated Penrose oscillator equation and the missing complex matching prescription |
| [Phase-space bound](work/phase-space-bound.md) | Local CFT trace-cost example, energy-bound limitation, and vacuum-factor reduction |

## Resume

* Re-read the entry in full when resuming after an interruption, as it requests.
* Prioritize a theory-specific estimate of a fixed-order Riesz norm or the direct transport cost. The current work proves implications, not their SYM hypotheses.
* The dimension-eight block now has concrete vacuum matrix data and a conditional cancellation estimate. The next task is uniform control of growing multistress blocks and their thermal directions, not another fixed-block toy calculation.
* The heavy-string and Penrose notes give formulas worth developing, but neither an isolated heavy coefficient nor a freely chosen singular string matching prescription determines the exact local correlator.
* Retain exact dimension grouping and the specified continuation path. The integer-dimension resonance makes sharp sector splits and noninteger monodromy shortcuts unreliable.
* Preserve the spectral construction as an obstruction to generic arguments, not as a counterexample to the selected gauge theory.
* Do not repeat independent baseline review without a new concrete issue. The input source claims are used within the authority specified by the problem.
* No numerical solver, reconstruction, or long-running calculation is active. The source's low-dimensional residues were evaluated symbolically with `uv run --no-project --with sympy python`; the persistent record contains their exact rational values and derivation.

The research target remains open in this unit. The next advance requires new dynamical control rather than another restatement of finite-rank finiteness.
