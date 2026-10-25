# Obstruction to a common positive metric for the interpolation pair

Date: 2026-10-25. Batch 44. A common positive Hermitian metric for the integer-spectrum interpolation matrix \(X\) and the color matrix \(H\) does not exist throughout the real unit coupling interval, even for the adjacent balanced four-site cell. For that actual cell, such a metric exists exactly when \(|\lambda|<\sqrt3/2\). At the cutoff every common Hermitian metric is singular; beyond it every nonzero common Hermitian metric has inertia \((2,2)\).

The same four-site cell is already known to have a nonsingular full Bloch symbol throughout the closed complex unit coupling disk. Thus the result is an obstruction to this proposed proof mechanism, not a Bloch-instability example. It rules out a general argument that simultaneously turns \(X\) and its isospectral partner \(X+\lambda H\) into Hermitian matrices by one positive metric. It does not rule out a metric for the full Bloch pencil with a different compatibility condition.

The proof is an analytic development using the [integer-spectrum identities](finite-beta-bloch-integer-spectrum-factorization-41.md) and the explicit [stable grouped four-site cell](finite-beta-grouped-cell-all-coupling-bloch-38.md). It derives an exact coefficient-space criterion for the common metric and solves that criterion by four elementary inner products. No computation subprocess, frequency scan, or independent review was used.

## Common metric and coefficient orthogonality

Let \(A,B\) be a regular two-color cell of degrees \(n,k\), put \(l=n+k\), and let its distinct nonzero roots be \(w_1,\ldots,w_l\). Write

\[
H=\operatorname{diag}(h_i),
\qquad
h_i=
\begin{cases}
k,&w_i\text{ is an }A\text{-root},\\
-n,&w_i\text{ is a }B\text{-root}.
\end{cases}
\]

Let \(V\) evaluate polynomials of degree below \(l\) at these roots, and set

\[
\Delta=\operatorname{diag}\bigl(w_i(AB)'(w_i)\bigr),
\qquad
\mathscr R=\Delta^{-1}V,
\qquad
D=\operatorname{diag}(0,1,\ldots,l-1).
\]

The interpolation matrix is \(X=\mathscr R D\mathscr R^{-1}\). Consider a positive Hermitian matrix \(G\) with

\[
GX=X^*G,
\qquad
GH=HG.
\tag{1}
\]

Thus both \(X\) and \(H\) would be self-adjoint for the inner product \(u^*Gv\).

The first equation in (1) is equivalent to

\[
\mathscr R^*G\mathscr R\,D
=D\,\mathscr R^*G\mathscr R.
\]

Since the diagonal entries of \(D\) are distinct, it forces

\[
\mathscr R^*G\mathscr R
=\operatorname{diag}(d_0,\ldots,d_{l-1}),
\qquad d_j>0.
\tag{2}
\]

Conversely, every positive choice in (2) gives a positive Hermitian metric making \(X\) self-adjoint:

\[
G=\mathscr R^{-*}\operatorname{diag}(d_j)\mathscr R^{-1}.
\tag{3}
\]

The color condition is the additional constraint. Because \(\Delta\) commutes with \(H\),

\[
T:=\mathscr R^{-1}H\mathscr R=V^{-1}HV.
\]

Its two eigenspaces in the polynomial coefficient space are

\[
\mathcal E_A=B\,\mathbb C[z]_{<n},
\qquad
\mathcal E_B=A\,\mathbb C[z]_{<k},
\tag{4}
\]

with eigenvalues \(k\) and \(-n\), respectively. Indeed, evaluation of a polynomial in the first space vanishes at every \(B\)-root, and evaluation of a polynomial in the second space vanishes at every \(A\)-root. Coprimality gives their direct-sum decomposition of \(\mathbb C[z]_{<l}\).

Define the diagonal coefficient inner product by

\[
\langle f,g\rangle_d
=\sum_{j=0}^{l-1}d_j\,\overline{f_j}\,g_j,
\qquad
f(z)=\sum f_jz^j,\quad g(z)=\sum g_jz^j.
\tag{5}
\]

Since \(T\) has two distinct real eigenvalues, it is self-adjoint for (5) if and only if its two eigenspaces are orthogonal. This proves the exact equivalence

\[
\boxed{
\begin{aligned}
&\exists\,G=G^*>0:\ GX=X^*G,\ GH=HG\\
&\quad\Longleftrightarrow\
\exists\,d_0,\ldots,d_{l-1}>0:
\langle z^aB,z^bA\rangle_d=0\\
&\hspace{49mm}
(0\le a<n,\ 0\le b<k).
\end{aligned}
}
\tag{6}
\]

Equivalently, the positive weights must solve the finite linear system

\[
\sum_{j=0}^{l-1}
d_j\,\overline{B_{j-a}}\,A_{j-b}=0,
\qquad
0\le a<n,\quad0\le b<k,
\tag{7}
\]

with out-of-range coefficients set to zero. This condition retains all coefficient directions. No optical projection or acoustic deletion is involved.

The same derivation without the inequalities \(d_j>0\) describes every Hermitian common metric, including singular and indefinite ones. This will locate the obstruction exactly.

## Why the isospectral pair suggests this route

The established identities are

\[
X+X^T=lI-\mathbf1\mathbf1^T-\lambda H,
\qquad
X^T\mathbf1=0,
\qquad
X\mathbf1=-\lambda h.
\tag{8}
\]

Both \(X\) and \(X+\lambda H\) have spectrum \(\{0,1,\ldots,l-1\}\). For real \(\lambda\ne0\), making these two matrices self-adjoint in the same positive metric is equivalent to (1): subtracting their two self-adjointness equations gives \(GH=HG\).

There is a useful necessary condition. If (1) held and \(\lambda>0\), conjugating by \(G^{1/2}\) would give a Hermitian matrix \(\widehat X\) such that

\[
\widehat X+\lambda lP_A
\quad\text{has eigenvalues}\quad
j+\lambda n,\qquad 0\le j<l,
\]

where \(H=lP_A-nI\) and \(P_A\) is an orthogonal projection of rank \(n\). Rank-\(n\) Hermitian interlacing gives

\[
j+\lambda n\le j+n,
\qquad 0\le j<k,
\]

and hence \(\lambda\le1\). Exchanging colors gives \(-\lambda\le1\) when \(\lambda<0\). Thus \(|\lambda|\le1\) is a necessary condition compatible with the desired disk.

It is not sufficient. The following regular adjacent cell loses the common positive metric strictly before this interlacing boundary.

## The actual adjacent four-site cell

Take \(n=k=2\). For real \(-1<\lambda<1\), define

\[
R=\frac{3+2\lambda}{3-2\lambda}>0.
\tag{9}
\]

The explicit grouped branch can be placed, by common root scaling, in the real-coefficient form

\[
A(z)=z^2-az+1,
\qquad
B(z)=z^2+Raz+R^2,
\tag{10}
\]

where

\[
a>0,
\qquad
a^2=2-\frac{(R-1)^2}{2R}.
\tag{11}
\]

To obtain this normalization from the four-site source, start with roots \((v,1,-Rv,-R)\), where \(|v|=1\) and
\(\Re v=-(R-1)^2/(4R)\). Dividing all roots by a compatible square root of \(v\) gives (10), with \(a=\sqrt v+1/\sqrt v>0\). Common scaling does not change \(X\), since its entries depend on root ratios, and it leaves \(H\) unchanged.

At \(\lambda=0\), this is the uniform four-site lattice with adjacent word \(AABB\), up to rotation. The cited four-site theorem proves that its selected continuation is regular throughout \(|\lambda|\le1\) and that the full physical Bloch matrix is nonsingular for every \(0<\theta<1\) there. In particular, all real couplings used below belong to an already stable physical branch.

For (10), the two spaces in (4) have bases \((B,zB)\) and \((A,zA)\). Their four orthogonality equations are

\[
\begin{aligned}
\langle B,A\rangle_d
&=R^2d_0-Ra^2d_1+d_2=0,\\
\langle B,zA\rangle_d
&=a(Rd_1-d_2)=0,\\
\langle zB,A\rangle_d
&=Ra(-Rd_1+d_2)=0,\\
\langle zB,zA\rangle_d
&=R^2d_1-Ra^2d_2+d_3=0.
\end{aligned}
\tag{12}
\]

All coefficients in (10) are real, so the complex conjugation in (5) introduces no additional term. Since \(a,R>0\), these equations force

\[
\boxed{
(d_0,d_1,d_2,d_3)
=d_1
\left(
\frac{a^2-1}{R},\
1,\
R,\
R^2(a^2-1)
\right).
}
\tag{13}
\]

Conversely, (13) satisfies every equation in (12). Thus this is the complete one-dimensional space of Hermitian common metrics in coefficient coordinates, not merely one unsuccessful choice of weights.

Substitution of (9) into (11) gives

\[
\boxed{
a^2-1=
\frac{3(3-4\lambda^2)}{9-4\lambda^2}.
}
\tag{14}
\]

The denominator is positive for \(|\lambda|<1\). Therefore the classification is exact:

* If \(|\lambda|<\sqrt3/2\), choosing \(d_1>0\) makes all four weights positive. Equation (3) constructs the common positive Hermitian metric.
* If \(|\lambda|=\sqrt3/2\), every nonzero solution has \(d_0=d_3=0\) and rank two. No nonsingular common Hermitian metric exists.
* If \(\sqrt3/2<|\lambda|<1\), the first and fourth weights have the opposite sign from the second and third. Every nonzero common Hermitian metric has inertia \((2,2)\).

Congruence by the invertible \(\mathscr R^{-1}\) preserves rank and inertia, so this classification applies to the original root-coordinate metric \(G\). In particular,

\[
\boxed{
\exists\,G>0\text{ satisfying (1)}
\quad\Longleftrightarrow\quad
|\lambda|<\frac{\sqrt3}{2}
}
\tag{15}
\]

for this actual adjacent four-site family.

## Consequence for a general spectral mechanism

The degeneration at \(|\lambda|=\sqrt3/2\) is a failure of the common metric, while the stationary cell and its full Bloch symbol remain regular. It cannot be interpreted as a physical optical or nonzero-frequency zero. The [kernel-aligned optical Schur factor](finite-beta-kernel-aligned-bloch-schur-42.md) remains an exact identity there; its ordinary transpose structure is not converted into positive Hermitian geometry by a metric satisfying (1).

Consequently, a universal all-fraction disk proof cannot require a positive Hermitian metric simultaneously making \(X\) and \(H\), or equivalently the real-coupling isospectral pair \(X,X+\lambda H\), self-adjoint throughout the real diameter. A proposed analytic disk construction with that real-diameter consequence is ruled out by (15).

The obstruction does not exclude a positive estimate applied directly to the full frequency-dependent Bloch matrix, a metric that does not make the color operator self-adjoint, a frequency-dependent contraction, or a different analytic zero-exclusion mechanism. Equation (6) provides an exact test for the particular common-metric route and identifies precisely where it is stronger than physical Bloch stability.
