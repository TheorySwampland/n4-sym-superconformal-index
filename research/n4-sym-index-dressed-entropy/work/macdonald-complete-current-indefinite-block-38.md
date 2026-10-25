# An indefinite block of the complete highest current

Date: 2026-10-25. Batch 38. At every rank \(N\ge3\) and integer antipodal depth \(a\ge1\), the complete physical highest moment form has an explicit indefinite two-dimensional block in homogeneous polynomial degree \(aN(N-1)\). This lies in the quadratic degree range relevant to the occupation norm proposed in batch 37. The construction uses the exact forward parameter shift and the complete transported current; no separate polar family or separate filter multiplier is estimated.

The statement applies directly to both \(U(N)\) and the original \(SU(N)\) axis functional. It excludes a positive semidefinite interpretation of the complete moment form, including the proposed degree-sign version, on the degree range needed by that norm. It does **not** disprove the weaker claim that the individual power-sum occupation diagonals have alternating signs, and it does not by itself disprove a subquadratic bound for their absolute sum.

The [entry](../ENTRY.md) was reread in full at baseline 415391d; the original [index question](../input/81-n4-sym-index-dressed-entropy.md) and its chamber are unchanged. The style-markdown skill is used. Inputs are the [complete finite-shift identity](macdonald-cleared-shift-annihilator-35.md), its positive reference current, and the [occupation regrouping](macdonald-source-operator-regrouping-37.md). The indefinite block is a new exact deduction. The finite-degree numerical sign investigation below is exploratory and is distinguished from the proof.

## Complete shift identity

Let \(G=U(N)\) or \(SU(N)\), put \(r_U=N\), \(r_{SU}=N-1\), and define

\[
P_{N,a}^G(t;Z)
=(t;p)_a^{r_G}\prod_{i\ne j}(tZ_i/Z_j;p)_a.
\tag{1}
\]

For the original physical axis moment \(\mathcal M_N^G\), the exact shift is

\[
\mathcal M_N^G[F](p^at;p)
=\mathcal M_N^G[P_{N,a}^G(t;\cdot)F](t;p).
\tag{2}
\]

Equality first holds in an original inside domain and then continues with the complete physical period. Fix real \(0<p<1\), let

\[
t(h)=-p^{-a}(1-h)^{1/2},\qquad
s(h)=p^at(h)=-(1-h)^{1/2},\qquad
m=\lfloor N/2\rfloor,
\]

and set

\[
\begin{aligned}
L_N^G[F]&=\lim_{h\to0}h^m\mathcal M_N^G[F](t(h);p),\\
J_N^G[F]&=\lim_{h\to0}h^m\mathcal M_N^G[F](s(h);p),\\
P_0^G(Z)&=P_{N,a}^G(-p^{-a};Z).
\end{aligned}
\tag{3}
\]

The universal insertion theorem makes these limits well-defined for every finite Laurent polynomial. Equation (2) gives

\[
\boxed{L_N^G[P_0^GF]=J_N^G[F].}
\tag{4}
\]

The reference \(J_N^G\) is a nonzero positive measure on the unit gauge torus. In the unitary convention,

\[
J_{2m}^{U}[1]=\frac1{2^m m!},
\qquad
J_{2m+1}^{U}[1]=
\frac{\mathfrak c(-1;p)}{2^m m!},
\qquad
\mathfrak c(t;p)=\frac{(p;p)_\infty}{(t;p)_\infty}.
\tag{5}
\]

The \(SU(N)\) reference divides these values by the positive number \(\mathfrak c(-1;p)\). Also

\[
P_0^G(Z)=
\prod_{r=1}^a(1+p^{-r})^{r_G}
\prod_{i<j}\prod_{r=1}^a
|1+p^{-r}Z_i/Z_j|^2>0
\tag{6}
\]

on the unit torus. In contrast, the complete axis has only a simple pole at even rank and no pole at odd rank, so

\[
\boxed{L_N^G[1]=0\qquad(N\ge3).}
\tag{7}
\]

These are identities of completed currents. In particular (7) is not obtained by omitting the positive reference contribution from (4).

## A block in quadratic homogeneous degree

Set

\[
r=a(N-1),\qquad d=Nr=aN(N-1),\qquad
g(Z)=(\det Z)^r,\qquad f(Z)=(\det Z)^rP_0^G(Z).
\tag{8}
\]

Each variable exponent in \(P_0^G\) lies between \(-a(N-1)\) and \(a(N-1)\). Multiplication by \((\det Z)^r\) therefore makes \(f\) an ordinary symmetric polynomial. Every monomial has the same total degree \(Nr\), because every root factor in (1) has total degree zero. Both \(f\) and \(g\) belong to the same homogeneous symmetric-polynomial space of degree \(d\le aN^2\).

For a polynomial \(v(Z)=\sum_\nu c_\nu Z^\nu\), use the Laurent-polynomial involution \(v^*(Z)=\sum_\nu\overline{c_\nu}Z^{-\nu}\) and define the complete Hermitian moment form

\[
\mathcal H_N^G(v,w)=L_N^G[vw^*].
\tag{9}
\]

Real \(p\), real \(t(h)\), and continuation from the original real inside integral ensure the Hermitian symmetry of (9). The polynomial \(P_0^G\) is invariant under the star operation. Thus, with

\[
B_N^G=J_N^G[1]>0,\qquad
A_N^G=J_N^G[P_0^G]>0,
\tag{10}
\]

equations (4) and (7) give the exact block

\[
\boxed{
\begin{pmatrix}
\mathcal H_N^G(f,f)&\mathcal H_N^G(f,g)\\
\mathcal H_N^G(g,f)&\mathcal H_N^G(g,g)
\end{pmatrix}
=
\begin{pmatrix}
A_N^G&B_N^G\\
B_N^G&0
\end{pmatrix}.
}
\tag{11}
\]

Indeed \(ff^*=(P_0^G)^2\), \(fg^*=P_0^G\), and \(gg^*=1\). The determinant of (11) is

\[
-(B_N^G)^2<0.
\tag{12}
\]

There is an explicit positive and negative vector:

\[
\mathcal H_N^G(f,f)=A_N^G>0,\qquad
\mathcal H_N^G\!\left(f-\frac{A_N^G}{B_N^G}g,
f-\frac{A_N^G}{B_N^G}g\right)=-A_N^G<0.
\tag{13}
\]

Consequently the complete highest moment form is indefinite in homogeneous degree \(aN(N-1)\). That degree is even, so multiplying the degree-\(d\) form by \((-1)^d\) does not change the conclusion. More generally, no nonzero scalar sign change can turn an indefinite form into a positive semidefinite one.

The obstruction already occurs at \(h=0\). A proposed positive semidefinite current on the complete normal disk would restrict to a positive semidefinite form there, so that stronger interpretation is also excluded. Equations (11)–(13) do not estimate the size of higher normal coefficients.

## The original filter remains inside

For either unchanged real polynomial filter \(F_N^\sigma\), define

\[
L_N^{G,\sigma}[A]=L_N^G[F_N^\sigma A],
\qquad
\mathcal H_N^{G,\sigma}(v,w)=L_N^G[F_N^\sigma vw^*].
\tag{14}
\]

The same two test polynomials give

\[
\begin{pmatrix}
J_N^G[F_N^\sigma P_0^G]&J_N^G[F_N^\sigma]\\
J_N^G[F_N^\sigma]&L_N^G[F_N^\sigma]
\end{pmatrix}.
\tag{15}
\]

Formula (15) follows directly from (4), keeping the filter inside every complete functional. It does not apply a separate normal-ordered filter operator.

For the complementary central and diffuse filters, \(F_N^c+F_N^d=1\). Their two matrices (15) sum to the indefinite matrix (11). Therefore both filtered forms cannot be positive semidefinite on this common two-dimensional subspace. This conclusion does not determine which filtered form fails, or the size of either filtered occupation norm. No threshold or prescribed filter degree is changed.

## What this says about the occupation norm

In the power-sum basis the complete occupation diagonal is

\[
k_{N,\lambda}
=\frac{L_N^U[p_\lambda p_{-\lambda}]}{z_\lambda\chi_\lambda},
\qquad
\chi_n=\frac{1-p^n}{1-(-p^{-a})^n}.
\tag{16}
\]

For real \(p\), \(\chi_n\) is positive for odd \(n\) and negative for even \(n\). Hence

\[
(-1)^{\ell(\lambda)}k_{N,\lambda}\ge0
\quad\Longleftrightarrow\quad
(-1)^{|\lambda|}L_N^U[p_\lambda p_{-\lambda}]\ge0.
\tag{17}
\]

The indefinite block does not contradict (17): a Hermitian matrix can have nonnegative diagonal entries in a particular basis while being indefinite. It rules out proving (17) from positive semidefiniteness of the entire degree-\(|\lambda|\) moment form in every relevant degree.

Likewise, the batch-37 quantity

\[
\mathfrak A_{N,L}
=\sup_{|h|\le c/(N+1)^2}
\sum_{d\le LN^2}\rho^{(a+1)d}
\sum_{\lambda\vdash d}
\|k_{N,\lambda}(h;p)\|_{p,\rho}
\tag{18}
\]

is an absolute **diagonal** norm. Indefiniteness alone gives neither an exponential lower bound nor a subquadratic upper bound for (18). The proof closes a possible positivity shortcut for the actual complete current; it does not settle that norm.

## Exact rank-two virtual-source check

At \(N=2,a=1\), the complete current has the established formula

\[
\mathcal T_2^U[B]
=\frac c2\{\Omega[-C_0B]+\Omega[-C_1B]\},
\qquad
c=\frac{p^4}{(1-p^2)^2},
\tag{19}
\]

\[
C_0=\{p^{-1},p^{-1},-p^{-1},-p^{-1}\},
\qquad
C_1=\{p^{-2},p^{-1},-p^{-1},-1\}.
\tag{20}
\]

The negative sign in \(-u\) below denotes a virtual alphabet: \(p_n[-u]=-u^n\) for every \(n\). Expanding (19) gives

\[
k_{2,\lambda}
=\frac c2\frac{(-1)^{\ell(\lambda)}}{z_\lambda}
\{p_\lambda[C_0]+p_\lambda[C_1]\}.
\tag{21}
\]

All power sums of \(C_0\) and \(C_1\) are nonnegative for \(0<p<1\). In particular the odd power sums of \(C_1\) are \(p^{-2n}-1>0\), and its even power sums are positive. Therefore the complete absolute occupation series is exactly

\[
\boxed{
\sum_\lambda |k_{2,\lambda}|u^{|\lambda|}
=\mathcal T_2^U[-u]
=\frac c2\left[
\frac1{(1-u^2/p^2)^2}
+
\frac1{(1-u/p^2)(1-u^2/p^2)(1+u)}
\right].
}
\tag{22}
\]

Its first positive pole is \(u=p^2\), with positive nonzero residue in the geometric-series convention. Thus the untruncated absolute occupation sum diverges at the adapted thermal radius \(u=p^2\) in this rank-two example. This is a precise fixed-rank statement. Since (18) truncates the degree and its target is \(N\to\infty\), (22) does not disprove (18).

## Finite-degree sign diagnostic

The [high-precision probe](macdonald-occupation-sign-probe-38.py) constructs the monomial/power-sum conversion by exact rational arithmetic, orthogonalizes at a generic \(t\), retains the full finite Macdonald norm and row cutoff, and only then approaches the wall. It evaluates

\[
k_{N,\lambda}
=\lim_{h\to0}h^{m-1}H_N^{\rm res}
\left[\mathsf P_N|_{\Lambda_{|\lambda|}}\right]_{\lambda\lambda},
\tag{23}
\]

where \(H_N^{\rm res}=\lim_{h\to0}hH_N\) at even rank. Thus the probe includes the nonzero nilpotent part; it is not a limit of diagonal eigenvalues.

At depth one and \(p=1/2\), the stable high-degree runs use 400 decimal digits and the two normal values \(h=10^{-12},10^{-13}\), with linear extrapolation. For rank-six entries below the older high-run classification threshold at degrees eight and nine, the stable 140-digit run at \(h=10^{-25},10^{-26}\) records their positive values. Using the stable ranges of these runs, every tested alternating occupation entry is positive in the following ranges:

| Rank | Degree range with positive entries | Ordinary trace band | Consequence |
| --- | --- | --- | --- |
| \(4\) | \(4\le d\le14\) | \(4\le d\le12\) | The last two tested degrees are nilpotent blocks. |
| \(6\) | \(8\le d\le14\) | \(12\le d\le24\) | The first four tested degrees are nilpotent blocks. |

The [rank-four high-precision data](macdonald-occupation-sign-probe-rank-four-high-38.json), [rank-six high-precision data](macdonald-occupation-sign-probe-rank-six-high-38.json), and stable low-degree portion of the [rank-six finer-approach data](macdonald-occupation-sign-probe-rank-six-38.json) record the tested entries and the change between the two approaches. Representative sums are

| Rank | Degree | \(\sum_{\lambda\vdash d}(-1)^{\ell(\lambda)}k_{N,\lambda}\) |
| --- | --- | --- |
| \(4\) | \(12\) | \(178996558.07975553\ldots\) |
| \(4\) | \(13\) | \(2854753703.46933927\ldots\) |
| \(4\) | \(14\) | \(45767133063.70856099\ldots\) |
| \(6\) | \(8\) | \(0.001145588299647062\ldots\) |
| \(6\) | \(13\) | \(1025029.08558478305\ldots\) |
| \(6\) | \(14\) | \(68707622.00679094959\ldots\) |

These are numerical diagnostics, not exact rational values or a positivity theorem. Earlier 140-digit runs at more extreme normal distances became ill-conditioned at degree 12 and above; those entries are explicitly flagged as supplying no sign or wall-limit evidence. The stable reruns replace them for the displayed conclusions.

The data suggest that the virtual negative source is a useful test of the diagonal norm, but they do not justify an all-rank sign assertion, a positive-entropy lower bound, or a formula for the complete virtual trace at rank greater than two. The companion [first-marked trace note](macdonald-first-marked-trace-38.md) instead keeps the signed occupation contraction and proves a rational-current regrouping before taking norms.

## Original \(SU(N)\) chamber and scope

The exact \(SU(N)\) argument uses (1)–(4) with \(r_G=N-1\) directly. Its inside-domain origin is the specified physical chamber with \(u=z=0\), \(|t|,|p|<1\), followed by the unique scalar meromorphic continuation. The positive reference is obtained from \(s(h)\in(-1,0)\). No isolated exterior \(U(N)\) component is divided by an abelian factor.

On the special-unitary torus, \(\det Z=1\); the determinant factor in (8) only supplies homogeneous polynomial representatives of the same functions. Thus the identical Gram block (11) is valid for \(SU(N)\), and its test polynomials still have common ambient degree \(aN(N-1)\). Alternatively, the axis abelian relation is positive for real \(p\) and is first established in the original chamber, giving the same conclusion.

This is an obstruction for a proposed complete-current positivity mechanism. It is not a contradiction to the signed coefficient-entropy statement in the original question.
