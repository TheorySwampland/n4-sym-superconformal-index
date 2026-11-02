# Boundary profiles in fractional local-purity norms

A direct high-precision diagnostic tests the missing range condition for the **actual** harmonic collar profiles. It evaluates their norms after applying a fractional inverse power of the local reference purity gap, preserving the small Williamson mixing margins. In the tested fixed geometry, small fractional powers remain moderate through refinement, while the quarter-power cost grows rapidly. These are numerical findings, not a proof of a continuum range threshold.

The script is [local-purity-profile.py](local-purity-profile.py) and the full numerical output is [local-purity-profile.json](local-purity-profile.json). Only the finite Dirichlet reference covariance is required, so this calculation does not repeat the infinite-line Fourier integrations in [harmonic-region-spectrum.md](harmonic-region-spectrum.md).

## Tested operator and actual profiles

Use the same geometry as that preceding diagnostic:

\[
m=R=1,\qquad\beta=4,\qquad\delta=\frac14,
\qquad a=\frac14,\frac18,\frac1{16},\frac1{32}.
\tag{1}
\]

The inner sites satisfy $|ja|\leq R$. The outermost retained site is at $R+\delta$, so the actual Dirichlet walls are at

\[
L_a=R+\delta+a.
\]

Thus every lattice has at least the fixed physical collar $\delta$ and approaches that geometry as $a\downarrow0$.

Let $V_\sigma=\operatorname{diag}(X_\sigma,P_\sigma)$ in the canonical lattice coordinates of [harmonic-region-spectrum.md](harmonic-region-spectrum.md). Its normalized polarizer and local quantum mixing gap are

\[
d_\sigma=\frac i2V_\sigma^{-1/2}\Omega V_\sigma^{-1/2},
\qquad G_\sigma=I-d_\sigma^2.
\tag{2}
\]

For the Williamson decomposition

\[
V_\sigma=S\operatorname{diag}(\nu,\nu)S^{\mathsf T},
\qquad S=\operatorname{diag}(A,A^{-\mathsf T}),
\]

the covariance-normalized coordinate change is orthogonal and diagonalizes $G_\sigma$ with eigenvalues

\[
g_j=1-\frac1{4\nu_j^2}.
\tag{3}
\]

The calculation uses these eigenvalues directly, with no clipping to a machine-precision floor. The four reference covariances are evaluated at $80,90,140,240$ decimal digits, respectively.

At Matsubara index $n\geq0$, put

\[
\omega_n=\frac{2\pi n}{\beta},\qquad
\kappa_n=\sqrt{m^2+\omega_n^2},\qquad
E_{a,n}=\frac2a\operatorname{arsinh}\frac{a\kappa_n}{2}.
\tag{4}
\]

The **actual lattice** profiles from the exact resolvent decomposition are

\[
f_{n,e}(j)=\cosh(E_{a,n}ja),\qquad
f_{n,o}(j)=\sinh(E_{a,n}ja),
\]

with positive coefficients

\[
c_{n,e/o}=
\frac{a}{\sinh(aE_{a,n})}
\frac1{e^{2L_aE_{a,n}}\pm1}.
\tag{5}
\]

The physical canonical scaling is $Q_j=\sqrt a\,q_j$, $\Pi_j=p_j/\sqrt a$. After normalizing the covariance metric and applying the orthogonal Williamson coordinates, the position and momentum profiles are represented by

\[
z_{n,v}^{x}=\operatorname{diag}(\nu^{-1/2})A^{-1}f_{n,v},
\qquad
z_{n,v}^{p}=a\operatorname{diag}(\nu^{-1/2})A^{\mathsf T}f_{n,v}.
\tag{6}
\]

The factor $a$ in the second expression is required by that physical scaling. The fractional norms tested are exactly

\[
\|G_\sigma^{-\alpha}z_{n,v}^{x/p}\|^2
=\sum_jg_j^{-2\alpha}|(z_{n,v}^{x/p})_j|^2.
\tag{7}
\]

## Positive weighted trace partial sum

Let $\mathcal R=V_\sigma^{-1/2}(V_\rho-V_\sigma)V_\sigma^{-1/2}$ be the actual signed relative correction. Its position block is positive and its momentum block is negative. The exact rank-two decomposition in [harmonic-boundary-resolvent.md](harmonic-boundary-resolvent.md) therefore gives a positive expansion of $|\mathcal R|$.

For a fixed Matsubara cutoff $N$, define

\[
W_{\alpha,N}(a)=\frac1\beta\sum_{n=0}^N\zeta_n
\sum_{v=e,o}c_{n,v}
\left[
\|G_\sigma^{-\alpha}z_{n,v}^{x}\|^2
+\omega_n^2\|G_\sigma^{-\alpha}z_{n,v}^{p}\|^2
\right],
\qquad
\zeta_0=1,\quad\zeta_{n>0}=2.
\tag{8}
\]

This is a positive partial sum for

\[
\operatorname{Tr}\left(G_\sigma^{-\alpha}|\mathcal R|
G_\sigma^{-\alpha}\right).
\]

The reported computation fixes $N=4$ and changes only the lattice spacing. It tests actual profile alignment, rather than singular values of $\mathcal R$ alone.

| Inner modes | $W_{0,4}$ | $W_{0.05,4}$ | $W_{0.10,4}$ | $W_{0.15,4}$ | $W_{0.20,4}$ | $W_{0.25,4}$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 0.393418 | 0.509985 | 0.688078 | 1.035080 | 2.107830 | 7.887714 |
| 17 | 0.532923 | 0.679406 | 0.912201 | 1.368854 | 3.510390 | 80.372569 |
| 33 | 0.627426 | 0.793072 | 1.065659 | 1.592298 | 4.187833 | 7353.380234 |
| 65 | 0.683250 | 0.859819 | 1.158008 | 1.749391 | 3.982702 | $5.0945650\times10^7$ |

The zero-Matsubara profile already distinguishes the two larger powers:

| Inner modes | $n=0$ contribution at $\alpha=0.20$ | $n=0$ contribution at $\alpha=0.25$ |
| ---: | ---: | ---: |
| 9 | 1.149627 | 3.834799 |
| 17 | 1.709457 | 30.390099 |
| 33 | 1.948988 | 2404.427681 |
| 65 | 1.903208 | $1.5719618\times10^7$ |

At 65 modes, the five individual frequency contributions at $\alpha=0.10$ are approximately $0.622083$, $0.399339$, $0.098597$, $0.028723$, and $0.009265$. The frequency dependence is recorded to distinguish the ultraviolet alignment problem from an assumed complete Matsubara-tail bound.

## Interpretation and limit

The values support seeking a **small** positive fractional range, rather than a fixed large power chosen without checking the local mixing gap. The quarter-power growth is already present in the actual lowest-frequency boundary profile; it cannot be blamed on summing infinitely many Matsubara frequencies. This remains numerical evidence and does not prove a critical continuum exponent or divergence theorem.

Conversely, bounded-looking values for $\alpha\leq0.20$ through 65 modes do not establish a uniform continuum bound. Equation (8) is a lower partial sum, not an upper bound on all frequencies, and the lattice sequence contains only four points. The calculation supplies a concrete target for a quantitative cross-boundary approximation theorem: it must control both the cutoff limit of (7) and its growth in $\kappa_n$ strongly enough for the full positive sum to converge.

The thermofield-purification argument in [thermal-crossmap-range-obstruction.md](thermal-crossmap-range-obstruction.md) excludes the half-power range of the **full local thermal purity gap** for every nonzero actual boundary profile. That exact endpoint theorem does not exclude all smaller fractional ranges, nor does it prove the quarter-power divergence suggested by this diagnostic. The parent synthesis [local-purity-boundary-range.md](local-purity-boundary-range.md) states the remaining analytic estimate and the relation to the Gaussian Rényi criterion.

These computations are arbitrary-precision numerical diagnostics without interval certification. They use the full local reference covariance, retain all inner modes, and make no interacting SYM claim.
