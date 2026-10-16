# Growth after the Procesi contraction

The complete derived contraction in [ward-procesi.md](ward-procesi.md) has polynomial growth in the exterior index $r$ for every fixed degree $d$. A projectivization packages all positive $r$ into one fixed compactly supported complex. This proves a radius-one coefficient majorant with exponent $2d-1$.

Its prefactor cannot be bounded exponentially in $d$: the total Frobenius multiplicity already exceeds $\sqrt{d!}$ at $r=d$. Thus this geometric package controls the $r$ dependence but cannot prove the target degree bound through an absolute cohomology or Frobenius norm. The normalized matching-cycle Euler character must be retained.

## Fixed complex

Keep the notation $H_d,B,P,S,\mathcal K_d$ of [ward-procesi.md](ward-procesi.md). Set

$$
U=quB,\qquad V=B,\qquad
\mathcal K_d=[U\xrightarrow{m_{xy}}V],\qquad
E_r=\mathbb L\Lambda^r\mathcal K_d.
$$

The left $S$ action on $P$ gives the Koszul complex

$$
Q_d=K^\bullet_S(x_1,y_1,\ldots,x_d,y_d;P),
\qquad F_d=Q_d\otimes P^*.
$$

It computes the output derived fiber before taking global sections, so

$$
\mathfrak C_{d,r}=R\Gamma(H_d,F_d\otimes E_r).
$$

The cohomology of $F_d$ is supported on the punctual Hilbert–Chow fiber $Z_d$. Indeed, away from that fiber some invariant polynomial with zero constant term is invertible, while the Koszul homology is killed by every coordinate and hence by that polynomial. The support is proper and has dimension $d-1$.

Let

$$
\pi:X_d=\mathbb P_{\mathrm{lines}}(U)\longrightarrow H_d
$$

parametrize lines in $U$, with tautological subbundle $\mathcal O(-1)\subset\pi^*U$. The map $U\to V$ defines a section

$$
s:\mathcal O(-1)\longrightarrow\pi^*V.
$$

Let $G_d=K^\bullet(s)$ be its ordinary finite Koszul complex. Its degree-$-k$ term is

$$
G_d^{-k}=\pi^*\Lambda^kV^*\otimes\mathcal O(-k),
\qquad 0\le k\le d.
$$

For every $r\ge1$, there is an exact identification

$$
\boxed{\quad E_r^*[r]\simeq R\pi_*G_d(r).\quad}
$$

To check it, the degree-$-k$ term on the left is $\Lambda^kV^*\otimes\operatorname{Sym}^{r-k}U^*$ when $r\ge k$. These are precisely the direct images of $G_d^{-k}(r)$. When $r<k\le d$, the twist $r-k$ belongs to $[1-d,-1]$, where all fiber cohomology on $\mathbb P^{d-1}$ vanishes. The differentials agree after dualizing the derived exterior complex. Dualization matters: before it, the differential differentiates the symmetric-power factor and is not multiplication in its symmetric algebra.

Define compact-support Serre duality on $H_d$ by

$$
\mathbb D_{H_d}(F_d)
=R\mathcal Hom(F_d,\omega_{H_d}[2d]),
\qquad
T_d=\pi^*\mathbb D_{H_d}(F_d)\otimes G_d.
$$

Projection and duality now give the promised single-complex description:

$$
\boxed{\quad
\mathfrak C_{d,r}^*[r]
\simeq R\Gamma(X_d,T_d\otimes\mathcal O(r)),
\qquad r\ge1.
\quad}
$$

The star on the left means ordinary vector-space duality. All group and torus actions are retained. The support of $T_d$ lies in $\pi^{-1}(Z_d)\cap Z(s)$, hence is projective and has dimension at most $2d-2$. The case $r=0$ is excluded from the projective identity because the $\mathcal O(-d)$ term then contributes top fiber cohomology. It is handled separately by $\mathfrak C_{d,0}=\mathbb C S_d$.

## Polynomial coefficient majorant

For a coherent sheaf on a projective scheme of dimension $D$, twisting by powers of any fixed line bundle gives $h^i=O(r^D)$. Ampleness of that line bundle is unnecessary; a family version is [Küronya, Proposition 5.11](https://arxiv.org/abs/math/0501491). Apply this to the finitely many cohomology sheaves of $T_d$ and then use the hypercohomology spectral sequence. The total Betti dimension, and therefore the unweighted Frobenius multiplicity $\mathcal B_{d,r}$, obeys

$$
\mathcal B_{d,r}\le K_d\binom{r+2d-2}{2d-2},
\qquad r\ge1,
$$

for a finite constant $K_d$ depending on $d$. Consequently

$$
\boxed{\quad
\sum_{r\ge0}\rho^r\mathcal B_{d,r}
\le p(d)+K_d\left((1-\rho)^{-(2d-1)}-1\right),
\qquad 0\le\rho<1.
\quad}
$$

Here $p(d)$ is the number of partitions of $d$, the multiplicity mass of the regular bimodule. This is an algebraic growth majorant, not a claim that the absolute Betti generating function is rational or meromorphic.

## Forced prefactor growth

The obstruction proved in [ward-procesi.md](ward-procesi.md) gives

$$
\mathcal B_{d,d}\ge I_d=\sum_{\lambda\vdash d}\dim V_\lambda
\ge\sqrt{d!}.
$$

Therefore any constant in the displayed binomial majorant satisfies

$$
K_d\ge\frac{\sqrt{d!}}{\binom{3d-2}{d}}
\ge\frac{\sqrt{d!}}{2^{3d-2}},
\qquad
\log K_d\ge\tfrac12d\log d-O(d).
$$

The distinction between normalizations matters. A coefficient in a bound $A_dr^{2d-2}$ need not satisfy this lower bound; converting that power to the binomial majorant may hide a factorial. The conclusion relevant to the target is independent of this normalization: for every fixed positive $\rho$, the absolute multiplicity sum is at least $\rho^d\sqrt{d!}$ and is superexponential in degree.

The projective construction identifies the exact finite geometry governing all $r$, but any further use must work with normalized matching-cycle characters before taking absolute values. Bounding the total cohomology of $T_d(r)$ cannot by itself close the required degree estimate.
