# Hall interpolation packet

Date: 2026-10-20. On the \(q=0\) axis, the complete interpolation-size group of the original node is exactly a complete Hall–Littlewood normal packet of the same length. Equivalently, it is a falling-factorial polynomial in the Hall zero-mode operator. This identifies the actual grouped source operator, including its multiplication–adjoint correlation. It does not give a source norm estimate. The derivation below awaits independent review.

## Convention

Let \(\mathsf C_D(\xi;q,u)\) be the complete size-\(D\) interpolation group from [the interpolation-degree note](ward-node-interpolation-degree.md). The ordinary source frame has

\[
\Phi_N=\mathsf B_NJ,
\qquad Jp_m=-p_m.
\]

Write \(P_\mu(X;u)\) and \(Q_\mu(X;u)\) for ordinary Hall–Littlewood functions with parameter \(u\). Multiplication by a symmetric function is denoted by \(M_f\), and \({}^\perp\) is the bilinear Hall adjoint, without conjugating parameter coefficients.

Define the complete normal packet

\[
\mathsf T_D(q,u)
=
\sum_{\ell(\mu)=D}
M_{Q_\mu(X;u)}
\left(
P_\mu\!\left[\frac{q-1}{1-u}X;u\right]
\right)^\perp,
\qquad
\mathsf T_0=\mathsf I.
\tag{1}
\]

The sum in (1) is finite on every fixed homogeneous input. In particular, \(\mathsf T_D|_{\Lambda_r}=0\) if \(D>r\). The substitution is plethystic:
\(p_m[(q-1)/(1-u)]=(q^m-1)/(1-u^m)\).

Put

\[
\mathsf D_u=(1-u)\mathsf B_1(0,u).
\tag{2}
\]

For generic nonzero \(u\), this operator is diagonal in the ordinary Hall–Littlewood basis \(P_\lambda(X;u^{-1})\), with eigenvalue \(u^{\ell(\lambda)}\). The Hall specialization established in [the interpolation-regularity note](ward-node-interpolation-regularity.md) is

\[
\mathsf C_D(\xi;0,u)
=
\frac{\prod_{j=0}^{D-1}(\mathsf D_u-u^j\mathsf I)}
{(u;u)_D}.
\tag{3}
\]

In particular, the complete axis group is independent of \(\xi\).

## Normal-packet identification

The exact identification is

\[
\boxed{
\mathsf C_D(\xi;0,u)
=\mathsf T_D(0,u)
=
\sum_{\ell(\mu)=D}
M_{Q_\mu(X;u)}
\left(
P_\mu\!\left[-\frac{X}{1-u};u\right]
\right)^\perp.
}
\tag{4}
\]

Thus the interpolation-size grading and the Hall–Littlewood packet-length grading coincide on this axis. They are not being identified at general independent \(q,u\).

To prove (4), use the normalized boundary operator

\[
\mathsf K_zP_\lambda(X;q^{-1},u)
=
\prod_{i\ge1}
\frac{1-zq^{\lambda_i}u^{i-1}}{1-zu^{i-1}}
P_\lambda(X;q^{-1},u).
\tag{5}
\]

Simultaneous inversion identifies this eigenbasis with \(P_\lambda(X;q,u^{-1})\). The Nazarov–Sklyanin normal form, already recorded in [the boundary-operator note](ward-boundary-operator.md#one-metric-for-the-whole-boundary-family), is

\[
\boxed{
\mathsf K_z
=
\sum_{D\ge0}
\frac{(-z)^D u^{\binom D2}}{(z;u)_D}
\mathsf T_D(q,u).
}
\tag{6}
\]

The original formula contains \(q^{|\mu|}Q_\mu P_\mu^{*_{q^{-1},u}}\). Since the Macdonald adjoint sends
\[
p_m\longmapsto
m\frac{1-q^{-m}}{1-u^m}\partial_{p_m},
\]
homogeneity absorbs \(q^{|\mu|}\) into the differential variables and gives exactly (1). This explains the adjoint and parameter normalization in (6). The primary source is [Nazarov–Sklyanin, equations (25)–(26)](https://arxiv.org/html/1212.2960v3#S1.SS6).

At \(q=0\), if \(L=\ell(\lambda)\), the eigenvalue in (5) reduces to

\[
\mathsf K_zP_\lambda(X;u^{-1})
=\frac1{(z;u)_L}P_\lambda(X;u^{-1}).
\tag{7}
\]

For \(D\ge0\), define

\[
F_D(x;u)
=\frac{\prod_{j=0}^{D-1}(x-u^j)}{(u;u)_D}.
\]

The scalar finite Newton identity is

\[
\boxed{
\frac1{(z;u)_L}
=
\sum_{D=0}^L
\frac{(-z)^D u^{\binom D2}}{(z;u)_D}
F_D(u^L;u).
}
\tag{8}
\]

Indeed,

\[
F_D(u^L;u)
=(-1)^D u^{\binom D2}{L\brack D}_u.
\tag{9}
\]

Multiplying (8) by \((z;u)_L\) reduces it to

\[
1
=
\sum_{D=0}^L
{L\brack D}_u
z^D u^{D(D-1)}
(zu^D;u)_{L-D}.
\tag{10}
\]

For \(1\le k\le L\), the coefficient of \(z^k\) on the right of (10) is

\[
{L\brack k}_u u^{\binom k2}
\sum_{D=0}^k
{k\brack D}_u(-1)^{k-D}u^{\binom D2}
=0
\]

by the finite \(u\)-binomial theorem. Its constant coefficient is one. This proves (8).

On \(\Lambda_r\), both (6) and the operator version of (8) are finite sums with \(0\le D\le r\). For generic nonzero \(u\), the rational functions

\[
\frac{(-z)^D u^{\binom D2}}{(z;u)_D}
\]

are linearly independent: their Taylor series begin in distinct degrees \(D\), with nonzero leading coefficients. Comparing (6)–(8) on the ordinary Hall–Littlewood eigenbasis therefore gives

\[
\mathsf T_D(0,u)=F_D(\mathsf D_u;u).
\tag{11}
\]

Combining (11) with (3) proves (4). Every entry of the normal packet (1), restricted to \(\Lambda_r\), is holomorphic for \(|u|<1\). Consequently the identity extends through \(u=0\) by the complete operator limit.

## Consequence and scope

For \(D=1\), (4) reads

\[
\mathsf C_1(\xi;0,u)
=\frac{\mathsf D_u-\mathsf I}{1-u},
\]

which agrees with the complete length-one identity in [the packet-obstruction note](ward-node-length-packet-obstruction.md). For generic \(u\), the operator in (4) annihilates all ordinary Hall–Littlewood eigenvectors of length less than \(D\). It is a falling-factorial filter, not the \(D\)-th power of its first-degree group.

At the joint origin, let \(\mathsf T\) be the Bernstein zero mode in [the Frobenius-dressing note](ward-node-frobenius-dressing.md). Since \(\mathsf D_0=\mathsf T\), equation (11) gives, for every \(D\ge1\),

\[
\boxed{
\sum_{\ell(\mu)=D}
(-1)^{|\mu|}
M_{s_\mu}s_{\mu'}^\perp
=\mathsf T^D-\mathsf T^{D-1}.
}
\tag{12}
\]

The sum on the left is again evaluated degree by degree. Bernstein straightening makes each power \(\mathsf T^j\) a signed partial permutation, so (12) has Hall operator norm at most two. The same bound holds for its entrywise absolute Schur matrix at this joint origin.

The interpolation size \(D\) in (4) is distinct from the Frobenius-particle number in the thermal determinant expansion. The latter has a support condition involving \(D(N+D)\); no such condition is transferred to the interpolation packet by (4). In particular, the interpolation group can already act nontrivially on source degree \(r=D\).

No uniform norm estimate away from the joint origin is inferred from (4), from separate summands in (1), or from powers of \(\mathsf D_u\). The identity supplies an exact complete packet on the Hall axis. The general two-parameter interpolation group and its quantitative source correlations remain separate questions.
