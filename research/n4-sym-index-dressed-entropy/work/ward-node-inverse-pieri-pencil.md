# Inverse-Pieri pencil at the original node

Date: 2026-10-20. The coupled inverse-Pieri conjugation has an exact common difference-operator denominator with parameter \(s=qu\), although the ordinary Macdonald basis of the original node has parameter \(t=u^{-1}\). The complete node eigenvalue can remain attached to this pencil throughout the conjugation. The normalized inverse is not a nonnegative shift kernel on the actual partition lattice, either before or after the explicit Lassalle–Schlosser gauge. No full Schur-source bound follows from these identities.

## Convention

Fix \(L=n+1\ge2\), a partition \(\lambda=(\lambda_1,\ldots,\lambda_L)\), and generic parameters \(q,u\). Put

\[
t=u^{-1},\qquad s=q/t=qu,\qquad
v_i=q^{\lambda_i-\lambda_L}t^{n-i},
\qquad
b=t^{-1}\prod_{i=1}^n v_i.
\tag{1}
\]

For a transfer vector \(\kappa\), define

\[
\lambda(\kappa)
=(\lambda_1+\kappa_1,\ldots,\lambda_n+\kappa_n,
\lambda_L-|\kappa|),
\]

\[
y_i(\kappa)=q^{\kappa_i}v_i\quad(i\le n),
\qquad
y_L(\kappa)=t^{-1}q^{-|\kappa|}.
\tag{2}
\]

Their product is \(b\). On a finite transfer region, only vectors for which the required partitions and products are defined are used. Rational identities are first obtained at generic parameters; they do not assert that separate inverse-Pieri terms are analytic on the whole bidisk.

The source operator is the original \(\mathsf B_N\), with complete eigenvalue \(a_{N,\mu}(q,u)\), and \(\Phi_N=\mathsf B_NJ\). The complete grand eigenvalue is denoted by
\(\mathcal A_\mu(\xi)=\sum_N\xi^N a_{N,\mu}\), as in [the boundary-product note](ward-node-boundary-eigenvalue.md).

## Product recurrence

Use the product matrix before the final diagonal transfer in Lassalle–Schlosser, [“Inversion of the Pieri formula for Macdonald polynomials,” Theorem 3.4 and Corollary 3.7](https://arxiv.org/html/math/0402127#S3):

\[
g^0_{\kappa l}
=
\prod_{i=1}^n
\frac{
\displaystyle\prod_{a=l_i+1}^{\kappa_i}
p_\kappa(q^a v_i/t)}
{
\displaystyle\prod_{a=l_i}^{\kappa_i-1}
p_\kappa(q^a v_i)},
\qquad
p_\kappa(z)=\prod_{j=1}^{L}(z-y_j(\kappa)).
\tag{3}
\]

It is triangular, with \(g^0_{\kappa\kappa}=1\). Formula (3) immediately gives the exact adjacent-column recurrence

\[
\boxed{
p_\kappa(c_i(l))\,g^0_{\kappa l}
=p_\kappa(s\,c_i(l))\,g^0_{\kappa,l+e_i},
\qquad c_i(l)=q^{l_i}v_i.
}
\tag{4}
\]

The endpoint is consistent: when \(l_i=\kappa_i\), the factor \(p_\kappa(c_i(l))\) vanishes, and the entry beyond the triangular support is zero.

We regard a row of this matrix as a function of its column index \(l\). Thus

\[
E_i f(l)=f(l+e_i),\qquad C_i f(l)=c_i(l)f(l),
\qquad E_iC_i=qC_iE_i.
\tag{5}
\]

Operators belonging to different indices commute. In particular, every determinant below uses multiplication of its entries in increasing row order; this convention is unambiguous because entries from different rows commute.

## Common pencil

Write \(e_j=e_j(y_1,\ldots,y_L)\), with \(e_0=1\) and \(e_L=b\). Expanding (4) gives

\[
\sum_{j=1}^{n}(-1)^{j+1}e_j
V_{ij}\,g^0_\kappa
=W_i\,g^0_\kappa,
\tag{6}
\]

where

\[
V_{ij}=C_i^{L-j}(1-s^{L-j}E_i),
\qquad
W_i=C_i^L(1-s^LE_i)+(-1)^Lb(1-E_i).
\tag{7}
\]

Let

\[
\mathcal V=\det(V_{ij}),\qquad
\mathcal U_j=\sum_{i=1}^n
(-1)^{i+j}\det(V^{(i,j)})W_i.
\tag{8}
\]

The coefficient of the identity shift in \(\mathcal V\) is
\((\prod_i c_i)\Delta(c)\), where
\(\Delta(c)=\prod_{i<j}(c_i-c_j)\). Thus \(\mathcal V^{-1}\) exists as a formal forward-shift series at generic lattice points. Cramer's rule, using the row commutation just specified, gives

\[
\mathcal E_j=(-1)^{j+1}\mathcal V^{-1}\mathcal U_j,
\qquad
\mathcal E_jg^0_\kappa=e_j(y(\kappa))g^0_\kappa.
\tag{9}
\]

Set \(\mathcal E_0=1\) and \(\mathcal E_L=b\). These operators commute on the triangular spectral representation. No absolute-value estimate of an individual matrix entry is used.

The common denominator factors exactly:

\[
\boxed{
\mathcal V
=\left(\prod_{i=1}^nC_i\right)\Delta(C)\,
D_n(-s;q,s),
}
\tag{10}
\]

\[
D_n(-s;q,s)
=\frac1{\Delta(C)}
\det_{1\le i,j\le n}
\left[C_i^{n-j}(1-s^{n-j+1}E_i)\right].
\tag{11}
\]

Here multiplication by \((\prod_i c_i)\Delta(c)\) is on the left. Equation (11) is the ordinary Macdonald difference operator with deformation parameters \((q,s)\). The identity follows by factoring \(C_i\) from each row of (7). In particular, the parameter in this denominator is \(s=qu\), rather than the original basis parameter \(u^{-1}\).

This distinction identifies the polynomial spectral degree independently of transfer distance. The ordinates \(y_i\) include the coupled bottom coordinate \(t^{-1}q^{-|\kappa|}\); they are not independent row increments. A long transfer can therefore arise from a single degree-one spectral insertion. The raw transfer distance cannot be identified with the order of the Gaussian row packet.

## Complete eigenvalue attachment

Let

\[
x_i(\kappa)=q^{\lambda_i(\kappa)}u^{i-1},
\qquad
\alpha=q^{\lambda_L}u^{L-2}.
\]

Then \(x_i(\kappa)=\alpha y_i(\kappa)\) for every \(i\), including \(i=L\). Directly rewriting the complete cell product gives

\[
\boxed{
\mathcal A_{\lambda(\kappa)}(\xi)
=K_L(\xi)
\prod_{i=1}^L
\frac{(\xi s x_i(\kappa);q)_\infty}
{(\xi x_i(\kappa);q)_\infty},
\qquad
K_L(\xi)=
\frac1{(\xi u^{L+1};u)_\infty(\xi u^L;q)_\infty}.
}
\tag{12}
\]

For example, the factors independent of the row lengths simplify by

\[
G(\xi;q,u)
\prod_{i=1}^{L}
\frac{(\xi u^{i-1};q)_\infty}
{(\xi q u^i;q)_\infty}
=K_L(\xi).
\]

Thus (12) retains the complete grand scalar.

Define the polynomial operator pencil

\[
\mathcal P(z)
=\sum_{j=0}^L(-z)^j\mathcal E_j
=\mathcal V^{-1}\mathcal R(z),
\]

\[
\mathcal R(z)
=\bigl(1+(-z)^Lb\bigr)\mathcal V
-\sum_{j=1}^n z^j\mathcal U_j.
\tag{13}
\]

Its eigenvalue on \(g^0_\kappa\) is
\(\prod_i(1-z y_i(\kappa))\). Therefore the exact complete spectral multiplier in this row convention is

\[
\boxed{
\begin{aligned}
\mathfrak A(\xi)
&=K_L(\xi)
\prod_{a\ge0}
\mathcal P(\alpha\xi s q^a)
\mathcal P(\alpha\xi q^a)^{-1}\\
&=K_L(\xi)\mathcal V^{-1}
\left[
\prod_{a\ge0}
\mathcal R(\alpha\xi s q^a)
\mathcal R(\alpha\xi q^a)^{-1}
\right]\mathcal V.
\end{aligned}
}
\tag{14}
\]

The product is interpreted coefficientwise in \(\xi\), with the usual convergent \(q\)-products for \(|q|<1\). The second line follows from exact cancellation of the internal \(\mathcal V\) and \(\mathcal V^{-1}\) factors. It does not estimate them separately. The resulting operator has eigenvalue \(\mathcal A_{\lambda(\kappa)}\), so its \(\xi^N\) coefficient retains the original finite-rank eigenvalue.

## Ordinary Pieri gauge

To return to the ordinary Pieri matrix, retain the diagonal transfer

\[
\delta_l
=q^{-|l|}t^{\sum_{j=1}^n j l_j}
\prod_{i<j}
\frac1{q^{l_i}v_i-q^{l_j}v_j}
\frac{(tv_i/v_j;q)_{l_i-l_j}}
{(v_i/v_j;q)_{l_i-l_j}}.
\tag{15}
\]

The integer \(q\)-Pochhammer convention applies when \(l_i-l_j<0\). The ordinary Pieri matrix is

\[
G_{\kappa l}
=\frac{\delta_\kappa}{\delta_l}g^0_{\kappa l}
=d_{\kappa-l}
\bigl(q^{l_i+|l|}v_i;\,1\le i\le n\bigr),
\tag{16}
\]

with \(d\) the coefficient in the ordinary Macdonald Pieri rule. Consequently, in the row-function convention, (14) becomes
\(\delta^{-1}\mathfrak A(\xi)\delta\). Equivalently, in the usual column convention for the product basis, the conjugation is \(F\operatorname{diag}(\mathcal A)G\), where \(F=G^{-1}\). Transposition accounts for the change of convention.

The associated products are
\[
Q_{(\lambda_1+l_1,\ldots,\lambda_n+l_n)}
Q_{(\lambda_L-|l|)}.
\]
Thus this is an actual ordinary inverse-Pieri layer of the completed node, not a conjugation in a replacement metric. Its outer gauge and the remaining nested Pieri layers have not been discarded.

## Failure of the positive-kernel shortcut

For \(n=2\), write \(r=c_1/c_2\). The normalized denominator is

\[
D_2(-s;q,s)
=1-sA_1E_1-sA_2E_2+s^3E_1E_2,
\qquad
A_1=\frac{sr-1}{r-1}.
\tag{17}
\]

Its formal inverse has coefficient \(sA_1\) at \(E_1\). On an actual equal-top-row lattice, \(r=t=u^{-1}\), hence
\[
A_1=-\frac{u(1-q)}{1-u}<0
\qquad(0<q,u<1).
\]
Raising row \(1\) is admissible, so the raw inverse is not a nonnegative shift kernel on the relevant chamber.

The explicit gauge (15) can change this sign, but does not make the kernel nonnegative everywhere. If the current top-row gap is \(g\ge0\), then \(r=q^g/u\), and

\[
\frac{\delta_{l+e_1}}{\delta_l}
=\frac tq\frac{tr-1}{qr-1}.
\]

Therefore the coefficient of \(E_1\) in
\(\delta^{-1}D_2(-s;q,s)^{-1}\delta\) is

\[
\boxed{
\frac{(q^{g+1}-1)(q^g-u^2)}
{(q^g-u)(q^{g+1}-u)}.
}
\tag{18}
\]

At \(q=1/2\), \(u=3/5\), and \(g=1\), this equals \(-3\). Such a point is realized, for example, at the initial transfer point for \(\lambda=(5,4,2)\); raising its first row is valid. All denominators in (18) are nonzero.

This excludes the proposed nonnegative-kernel interpretation of this particular normalized inverse and its explicit LS gauge. It does not exclude cancellation inside the full paired expression (14), a different grouped kernel, or a bound on \(\Phi_N\).

## Remaining reconstruction

Equations (4), (10), and (14) give an all-row algebraic regrouping: the complete eigenvalue remains coupled to one common inverse-Pieri pencil, and its effective degree is spectral degree rather than transfer distance. The mixed Gaussian packets from [the boundary-product note](ward-node-boundary-eigenvalue.md) have not yet been extracted from the full product (14).

The unresolved step is to control the grouped ratio together with its outer gauge through the nested ordinary Pieri layers, and then reconstruct the original Schur coefficient matrix of \(\Phi_N=\mathsf B_NJ\). In particular, no estimate of the required form \((r+1)^{cD}\) in packet degree \(D\), no joint coefficient-majorant source norm, and no unrestricted thermal contraction bound are proved here.
