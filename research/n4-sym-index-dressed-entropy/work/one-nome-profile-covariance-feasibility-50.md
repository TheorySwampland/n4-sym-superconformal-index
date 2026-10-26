# Coarse covariance feasibility on the actual center profile

Date: 2026-10-27. Batch 50 continues from the clean pushed batch-49 state. The entry was reread in full. This batch makes a bounded assessment of the unresolved center region rather than extending another small interval.

The discovery is favorable through the phase blend and the middle radii, but it exposes a genuine gap in the current method near $r=0.9$: the finite covariance bounds become positive while every tested positive density still has negative action. No positive-shape obstruction was found, and no larger rigorous radial cover is claimed.

All numbers below are **finite diagnostics** unless an older certified result is explicitly identified. In particular, a positive covariance upper estimate is not evidence of positive physical pressure or of a positive full-shape example.

## The actual profile and finite problem

All cases use the same admissible $\psi_{47}$ cycle:

* $\psi=\arctan(2/3)$ through $r=0.36$.
* The exact smooth blend to $\psi_{45}$ on $[0.36,0.37]$.
* The original global $\psi_{45}$ thereafter.

At each of twelve specified radii, the complete physical finite coefficient block through moment 24 was evaluated in 256-bit Arb arithmetic. The $p$ vector family uses 220 factors, while the chiral and $q$ remainder uses 100 source modes in its convergent expansion. The recorded physical-source operator remainder for each finite block is below $7.8\times10^{-7}$. This controls the physical coefficients of that block; it does **not** control the omitted moment space.

The subsequent floating SDP minimizes the covariance rate of batch 48 with a Gram matrix on modes $1,\ldots,24$ and a requested finite Gaussian gap of $0.1$. Its output is used only for discovery. No infinite determinant, full-operator gap, complete source resolvent, or radial interval is certified by these solves.

The [coarse script](one-nome-profile-covariance-discovery-50.py) and [output](one-nome-profile-covariance-discovery-50.json) retain every finite matrix, source vector, Gram candidate, solver status, and input truncation. There was no adaptive radial scan.

## The coarse result

| Radius | Actual circle height | Largest finite $H$ eigenvalue | Finite covariance rate, gap $0.1$ | Gram rank above $10^{-5}$ |
| --- | ---: | ---: | ---: | ---: |
| $0.05$ | $0.055609$ | $0.232505$ | $-0.013093$ | $0$ |
| $0.10$ | $0.112061$ | $0.263513$ | $-0.051635$ | $0$ |
| $0.20$ | $0.231125$ | $0.333904$ | $-0.194140$ | $0$ |
| $0.30$ | $0.365736$ | $0.416835$ | $-0.378241$ | $0$ |
| $0.36$ | $0.458851$ | $0.506690$ | $-0.444421$ | $7$ |
| $0.365$ | $0.432226$ | $0.487364$ | $-0.454491$ | $6$ |
| $0.37$ | $0.398667$ | $0.461392$ | $-0.459166$ | $4$ |
| $0.40$ | $0.412089$ | $0.563258$ | $-0.486827$ | $6$ |
| $0.50$ | $0.445242$ | $1.063809$ | $-0.556474$ | $1$ |
| $0.60$ | $0.465764$ | $1.706034$ | $-0.441858$ | $1$ |
| $0.80$ | $0.485409$ | $2.983052$ | $-0.017932$ | $1$ |
| $0.90$ | $0.488978$ | $3.407173$ | $+0.049533$ | $2$ |

All twelve main solves reported optimal termination. The rank column describes a numerical candidate, not a rank theorem.

The higher-rank Gram candidates around the blend are optional improvements, not evidence of a difficult operator instability. Taking $G=0$ already gives the following finite rates:

| Radius | Finite rate with $G=0$ |
| --- | ---: |
| $0.36$ | $-0.427597$ |
| $0.365$ | $-0.447256$ |
| $0.37$ | $-0.458102$ |
| $0.40$ | $-0.479424$ |

Thus the sampled blend is not the numerical bottleneck. Its complete interval still needs a full-operator witness.

At each outer sample $r=0.5,0.6,0.8,0.9$, exactly one eigenvalue of the finite $H$ block exceeds one. The second-largest eigenvalues are respectively $0.465317$, $0.477507$, $0.487547$, and $0.486966$. This is substantial finite evidence for concentrating on one unstable complex moment. It is not yet a statement about the spectrum of the complete operator.

## The outer diagnostic

Two further solves used the already saved finite blocks and lowered the requested Gaussian gap from $0.1$ to $0.001$:

| Radius | Rate at gap $0.1$ | Rate at gap $0.001$ |
| --- | ---: | ---: |
| $0.8$ | $-0.017932$ | $-0.061102$ |
| $0.9$ | $+0.049533$ | $+0.004023$ |

Both reported optimal termination; the $r=0.9$ candidate still had two significant Gram eigenvalues. The [gap diagnostic](one-nome-outer-covariance-gap-diagnostic-50.py) and [data](one-nome-outer-covariance-gap-diagnostic-50.json) are separate artifacts. No physical coefficient block was recalculated for this comparison.

The result shows that the imposed gap costs appreciably near the boundary, but reducing that gap alone did not produce a negative finite bound at $r=0.9$. Further reduction was not pursued.

## A transported affine-constraint diagnostic

The exact [hyperbolic transport](one-nome-hyperbolic-covariance-transport-50.md) provides a more suitable frame. At the actual $r=0.9$ point,

$$
d=i\,0.23139804356876373\ldots,\qquad
a=0.8892418106142917\ldots.
$$

The scalar, source, and full operator are evaluated at the pure-imaginary center $d$, while centering becomes $v_a^*z=a$. One finite diagnostic used 64 moments and a Gram matrix of order 24. The retained constraint vector has omitted norm approximately $0.00207172$, so this calculation is not a complete constraint certificate.

Two formulations were assessed from the same saved base coefficient block:

* With the exact-on-constraint quadratic augmentation $10v_av_a^*$ and a full finite gap of $0.1$, the candidate rate was $+0.181822$. The solver reported optimal termination.
* Direct projection to the finite affine plane $v_a^*z=a$, imposing gap $0.1$ only on its tangent space, gave candidate rate $+0.085316$. The solver reported **optimal_inaccurate**. This number is therefore only a candidate diagnostic, not a certified optimum.

The first formulation can be more restrictive because its fixed augmentation must also provide a full-space gap. The projected formulation removes that particular restriction; it still did not yield a negative candidate in this bounded assessment.

The transported uniform-shape scalar agrees with the original finite scalar to $1.6\times10^{-8}$, consistent with the small finite truncation. That check supports the implemented orientation and source formula; it is not an infinite-mode proof.

The artifacts are [base coefficient and augmented solve](one-nome-base-affine-covariance-discovery-50.py), [its data](one-nome-base-affine-covariance-discovery-50.json), [projected solve](one-nome-base-projected-covariance-discovery-50.py), and [projected output](one-nome-base-projected-covariance-discovery-50.json). No further base SDP was run.

## The transported Gram direction

For the outer leading Gram direction, the numerical transport used $U_a^*=U_{-a}$, as prescribed by the exact unitary identity. The $r=0.7$ entry uses the saved batch-48 rational Gram; the other entries use the new finite candidates.

| Radius | Leading-direction energy in first 8 base modes | Energy in first base mode |
| --- | ---: | ---: |
| $0.5$ | $98.53\%$ | $5.98\%$ |
| $0.6$ | $99.96\%$ | $37.27\%$ |
| $0.7$ | $99.62\%$ | $59.87\%$ |
| $0.8$ | $97.85\%$ | $70.05\%$ |
| $0.9$ | $89.99\%$ | $75.86\%$ |

The normalized leading-direction alignments are about $0.9625$ between $0.6$ and $0.7$, $0.9766$ between $0.7$ and $0.8$, and $0.9598$ between $0.8$ and $0.9$. The alignment between $0.5$ and $0.9$ is only $0.3402$. These comparisons suggest a useful low-dimensional family after transport, but do not justify one fixed rank-one Gram for the whole interval. The candidate directions and full comparison matrix are saved in the projected-output artifact.

## Search for an actual positive-shape obstruction

The independent [positive-density search](one-nome-positive-fejer-obstruction-search-50.md) used full-circle Fejér mixtures and both real centering constraints, allowing asymmetric complex moments. Its best degree-24 candidate actions on the actual profile were:

| Radius | Best tested action |
| --- | ---: |
| $0.365$ | $-0.457035$ |
| $0.8$ | $-0.456160$ |
| $0.9$ | $-0.552026$ |

A single [degree-48 follow-up at $r=0.9$](one-nome-positive-fejer-high-degree-50.md) gave $-0.543053264$. All six fixed starts converged to essentially that value, with small reported centering residuals. No positive candidate was found, so there was no explicit positive measure to send to a rigorous obstruction certificate.

These are lower test values of the variational maximum. Their negativity does not prove a negative maximum, rule out another density family, or validate the positive covariance estimates as obstructions. The gap between the tested densities and the covariance relaxations remains unresolved.

## Consequence and next step

The completed assessment supports two distinct priorities:

* The origin-to-middle region and the phase blend have substantial negative finite margins. A complete operator bound and broad transported patches are still needed there, but the sampled sign is favorable.
* Near $r=0.9$, the present covariance multiplier class has not supplied a robust negative bound. This is a positivity/variational issue in addition to interval width. Neither a full-shape obstruction nor a global negative estimate has been established.

The one-unstable-direction observation suggests a focused alternative to another large SDP grid. Exact unitary transport makes the full operator spectrum depend only on the reference height, so a possible first target is an outward spectral-index bound on the small purely imaginary reference interval. The centered finite blocks above do not prove that full index bound. Conditionally on a complete decomposition

$$
H-I=-A+\lambda uu^*,\qquad A\ge0,\quad \lambda>0,
$$

the exact identity

$$
\lambda|u^*y|^2
=\sup_{\zeta\in\mathbb C}
\left(2\sqrt{\lambda}\operatorname{Re}(\overline\zeta\,u^*y)-|\zeta|^2\right)
$$

reduces the remaining nonconcavity to one complex variable. For fixed $\zeta$, the shape functional is concave and can retain the full positive-moment constraints. In a finite polynomial model the outer variable is bounded by the elementary moment bounds. A full spectral-index certificate and complete tails would be required before using this as a rigorous all-shape bound. This route was not computed in batch 50.

No new radial region is certified here. The established cover remains the origin interval $[0,1/20]$, the batch-46 shell near $\sqrt{13}/12$, the batch-49 band $[0.6999,0.7001]$, and the previous outer boundary annulus. Every intervening compact gap remains explicit.

All workers exited. No report edit, commit, full-cover sweep, or further solve was made after the bounded assessment.
