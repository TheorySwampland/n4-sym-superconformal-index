# Complete frequency stability for the three-minority cell

Date: 2026-10-25. Batch 42. Every one of the seven primitive \((n,k)=(3,5)\) stationary branches has an invertible physical Bloch matrix at every nonzero frequency throughout the open unit coupling disk. The exact certificate includes all eight physical directions and all seven relative color words. Together with the [stationary-cover theorem](finite-beta-three-minority-stationary-cover-41.md), it gives

\[
\boxed{
\det J_{\lambda,\alpha}(\theta)\ne0,
\qquad |\lambda|<1,\quad 0<\theta<1,\quad \alpha=1,\ldots,7.
}
\tag{1}
\]

At zero frequency the only kernel is common translation. On every compact coupling set inside this disk, the scaled inverse is uniformly bounded over all frequencies and all seven branches. The same conclusion holds for the actual doubled sixteen-site period. The exterior part of the complete physical coupling path near \(\lambda=1\) remains outside this theorem.

## Exact polynomial target

The [full coefficient polynomial](finite-beta-three-minority-bloch-polynomial-42.json) and its [construction program](finite-beta-three-minority-bloch-polynomial-42.py) give

\[
\det H_\theta=sP_H(s,\lambda),\qquad
s=\theta(1-\theta),\qquad
P_H=\sum_{j=0}^7p_j(\lambda)s^j,\qquad p_7=\det K.
\tag{2}
\]

The coefficients are retained in the complete seven-dimensional relative algebra, in the basis \(1,r,q,r^2,rq,q^2,q^3\). Exact division removes the previously identified Schur denominator and acoustic factor; exact frequency reflection gives the polynomial in \(s\). No physical direction or stationary branch is projected out. The physically normalized branch polynomial is

\[
P_\alpha=P_{H,\alpha}/\det K_\alpha.
\]

The [branch-norm degree theorem](finite-beta-bloch-branch-norm-degree-42.md) proves that

\[
\mathcal N(s,u)=\prod_{\alpha=1}^7P_\alpha(s,\lambda)
\in\mathbb Q[s,u],\qquad u=\lambda^2,
\qquad \deg\mathcal N=49,
\qquad [s^{49}]\mathcal N=1.
\tag{3}
\]

In particular, \(\deg_u[s^a]\mathcal N\le49-a\). This is a proved polynomial identity, not an assumed interpolation ansatz. Finite-coupling relative-collision bounds remove apparent coordinate poles, the growth at infinity bounds total degree, and inversion makes the complete norm even in \(\lambda\).

The [norm program](finite-beta-three-minority-whole-frequency-norm-42.py) reconstructs (3) from fifty exact coupling nodes. At each node it takes a seven-dimensional multiplication determinant and divides by the determinant of the leading coefficient, retaining the normalization in (2). The integer nodes are \(\lambda=10,\ldots,60\), with the coordinate-singular value \(15\) omitted. These are exact reconstruction nodes; no stability conclusion is inferred from their individual values.

The [norm artifact](finite-beta-three-minority-whole-frequency-norm-42.json) contains all 1,275 rational coefficients. Coefficientwise interpolation uses the proved degree \(49-a\); every reconstructed coefficient is checked against all fifty node values. Two further exact identities hold:

\[
\mathcal N(s,0)=\left[\prod_{j=1}^7\bigl(s+j(j+1)\bigr)\right]^7,
\qquad
\mathcal N(1/4,u)=R(u),
\tag{4}
\]

where \(R\) is the independently formed symbolic norm in the [half-frequency certificate](finite-beta-three-minority-half-frequency-42.md). The fifty node determinants required about 1.3 seconds; interpolation required less than 0.1 second. The norm artifact is approximately 161 KB.

## Whole-interval Hurwitz certificate

Set

\[
q_t(h)=(1+t)^{49}(1+h)^{49}
\mathcal N\left(\frac{t}{4(1+t)},\frac{1-h}{1+h}\right)
=\sum_{j=0}^{49}a_j(t)h^{49-j}.
\tag{5}
\]

Thus \(t>0\) parametrizes the complete interval \(0<s<1/4\). One common positive rational normalization makes every \(a_j\) an integer polynomial; a single overall sign makes the leading coefficient positive. The [fraction-free recurrence](finite-beta-fraction-free-hurwitz-bloch-certificate-42.md) computes the actual leading Hurwitz minors \(\Delta_i(t)\), not numerical samples of them. Every division is exact and is checked by multiplication back. The recurrence retains only two rows and three minors at each step.

The [checking program](finite-beta-three-minority-whole-frequency-hurwitz-42.py) completed all forty-nine minors. The [compact certificate](finite-beta-three-minority-whole-frequency-hurwitz-42.json) records their degrees, valuations, coefficient sign counts, and coefficient sizes. Its exact outcome is

| Polynomial | Degree in \(t\) | Coefficient sign |
| --- | ---: | --- |
| \(a_0\) | 49 | All 50 coefficients positive |
| \(\Delta_i\), \(1\le i\le48\) | \(49i\) | All \(49i+1\) coefficients positive |
| \(\Delta_{49}\) | 2401 | Constant coefficient zero; all 2401 remaining coefficients positive |

There are 60,123 positive coefficients in these fifty polynomials and no negative coefficient. In particular,

\[
\Delta_{49}(t)=tQ(t),
\qquad Q\in\mathbb Z[t],\quad \deg Q=2400,
\]

with every coefficient of \(Q\) positive. The final identity \(\Delta_{49}=a_{49}\Delta_{48}\) is checked as an exact polynomial identity with the common normalization retained. The largest coefficient has 25,245 bits. The recurrence used about 214 seconds of arithmetic in bounded stages, with no coupling, frequency, or rank scan.

For every \(t>0\), the leading coefficient and all leading Hurwitz minors are therefore strictly positive. The Hurwitz criterion places every root of \(q_t\) in \(\operatorname{Re}h<0\). The Cayley map then gives

\[
\boxed{
\mathcal N(s,u)\ne0,
\qquad 0<s\le\tfrac14,\quad |u|\le1.
}
\tag{6}
\]

The leading coefficient excludes a lost root at \(u=-1\). The endpoint \(s=1/4\) follows both from the existing exact half-frequency certificate and from the strictly positive highest coefficients of all the minor polynomials. At \(s=0\), the final minor vanishes at the boundary value \(u=1\); stationary nondegeneracy on the open coupling disk is supplied by batch 41. No claim of regular physical cells at \(\lambda=\pm1\) follows from (6).

## Frozen inverse and doubled period

A zero of any branch factor would be a zero of the complete norm. Combining (6) with stationary regularity proves (1). The [compact-path inverse note](finite-beta-three-minority-compact-path-inverse-42.md) gives the physical normalization and details of the following consequence: for every compact \(K\subset\{|\lambda|<1\}\), there is a finite \(C_K\) such that

\[
\sup_{\alpha,\lambda\in K,\ 0<\theta<1}
\theta(1-\theta)\|J_{\lambda,\alpha}(\theta)^{-1}\|
\le C_K.
\tag{7}
\]

All root coordinates and logarithmic gauges are bounded on the chosen compact branches. The normalized nonacoustic determinant has a positive minimum in absolute value on \(K\times[0,1/4]\). The adjugate formula then gives (7), while stationary nondegeneracy gives the finite optical inverse at zero frequency.

The unitary two-cell Fourier decomposition of the actual doubled period is

\[
J_{16}(\Theta)\simeq
J_8(\Theta/2)\oplus J_8((\Theta+1)/2).
\tag{8}
\]

Both blocks are retained. Equation (7) implies

\[
\Theta(1-\Theta)\|J_{16}(\Theta)^{-1}\|\le2C_K,
\qquad 0<\Theta<1.
\tag{9}
\]

At \(\Theta=0\), the first block has its one translation mode and the second is invertible. The full matrix has rank fifteen and universal acoustic slope \(-4\pi^2/16\).

## Reproduction and scope

From the repository root, the permanent programs can reconstruct the norm and verify every polynomial sign:

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-three-minority-whole-frequency-norm-42.py
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-three-minority-whole-frequency-hurwitz-42.py
```

The second command starts the Hurwitz calculation afresh by default. Optional `--resume`, `--through <minor>`, and `--stage-seconds <seconds>` support bounded restarts. Its large recurrence cache remains in the unit's `tmp/`; it is unnecessary for the permanent certificate. The small norm artifact and exact checking program are sufficient to reconstruct the decisive polynomial signs. No further research computation or independent review was added after the certificate passed.

This settles the whole-frequency unit-disk problem for the first required primitive odd minority count beyond one, including the actual doubled period. The actual complete-source coarse coupling leaves the unit disk near \(\lambda=1\), so its exterior portion is not certified here. Other unresolved primitive stage fractions are also unchanged. Applying an available varying-cell inverse theorem still requires its exact-path spectral hypothesis; the present result supplies that hypothesis on compact paths inside the coupling disk.
