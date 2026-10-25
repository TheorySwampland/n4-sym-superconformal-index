# Paired color dressing and sparse normal defect

Date: 2026-10-25. Batch 47, starting from `6ef4c95`. After an actual antipodal cycle evaluation, the extra depth-one theta ratio has a normal-jet presentation with at most \(R\) active zero-source denominator factors at normal order \(R\), counted with multiplicity. The number of original pair interactions is \(O(N^2)\), but they cancel at the wall. Through source degree \(D=O(N^2)\) and normal order \(R=O(N)\), the finite Laurent coefficients of the resulting rational presentation have total norm \(e^{O(N\log N)}\).

This is an exact collapsed-dressing identity and a bound on its sparse rational presentation. It does not bound the remaining continued carrier functional. In particular, the lower-rank colored weight and the unbounded regular-cycle flow multipliers remain in the actual problem.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. The current conventions are those of the [terminating scalar slice](macdonald-terminating-source-slice-41.md). The cycle operator is the explicit one in the [zero-depth carrier proof](macdonald-zero-depth-carrier-bound-46.md), rather than an inferred replacement of the ambient measure using the [stratified quotient theorem](macdonald-terminating-stratified-polar-current-45.md). No numerical computation, old calculation, independent review, or scan is used.

## Extra theta ratio

At terminating depth one, put

\[
\tau=pt=-s,\qquad q=\tau z,\qquad
v=s^2=1-h,\qquad Q=q^2=vz^2.
\tag{1}
\]

The full depth-one matrix weight is the depth-zero Schur weight at \((\tau,z)\), multiplied by

\[
\mathcal V_N(h,p,z;Z)
=\prod_{i,k=1}^{N}
\frac{\theta(pZ_i/Z_k;q)}
{\theta(\tau p^{-1}Z_i/Z_k;q)}.
\tag{2}
\]

Here \(\theta(x;q)=(x;q)_\infty(q/x;q)_\infty\), and both diagonal and off-diagonal factors are retained.

Fix \(j\) antipodal pairs and \(n=N-2j\) remaining coordinates:

\[
Z=(y_1,-y_1,\ldots,y_j,-y_j,W_1,\ldots,W_n).
\tag{3}
\]

Pair centers may coincide. This includes a longer alternating even cycle, which consists of several pairs with the same center. Define

\[
M=2j(N-j)=\frac{N^2-n^2}{2}.
\tag{4}
\]

Let \(\mathcal A\) be the multiset of \(M\) unit-modulus Laurent monomials on the compact alphabet, containing

* \(1\) twice for each pair;
* \((y_c/W_i)^2\) and \((W_i/y_c)^2\), once each, for every pair and remaining coordinate;
* \((y_c/y_d)^2\) and \((y_d/y_c)^2\), twice each, for every two different pairs.

The multiplicity count is \(2j+2jn+4\binom j2=M\).

## Exact collapsed identity

The elementary theta identities

\[
\theta(x;q)\theta(-x;q)=\theta(x^2;q^2),
\qquad
\theta(x^{-1};q)=-x^{-1}\theta(x;q)
\tag{5}
\]

give

\[
\boxed{
\frac{\mathcal V_N(h,p,z;y_1,-y_1,\ldots,y_j,-y_j,W)}
{\mathcal V_n(h,p,z;W)}
=p^{2M}
\prod_{\alpha\in\mathcal A}
\frac{\theta(p^{-2}\alpha;vz^2)}
{\theta(vp^{-2}\alpha;vz^2)}.
}
\tag{6}
\]

To check the constant and diagonal contribution, one pair gives

\[
\left[\frac{\theta(p^2;Q)}{\theta(vp^{-2};Q)}\right]^2
=p^4\left[\frac{\theta(p^{-2};Q)}{\theta(vp^{-2};Q)}\right]^2.
\tag{7}
\]

The interaction of a pair with one remaining coordinate, with ratio \(r=y/W\), is

\[
\frac{\theta(p^2r^2;Q)\theta(p^2/r^2;Q)}
{\theta(vp^{-2}r^2;Q)\theta(vp^{-2}/r^2;Q)}
=p^4
\prod_{\alpha=r^{\pm2}}
\frac{\theta(p^{-2}\alpha;Q)}{\theta(vp^{-2}\alpha;Q)}.
\tag{8}
\]

The interaction of two pairs is the square of (8). Multiplication proves (6).

In (7)--(8), inversion is applied to the **numerator** theta factors. The denominators retain the original positive-color orientation \(vp^{-2}\alpha\). This matters for the continued constant term. Inverting the denominator and then expanding in a new positive-power \(p\) chamber would not by itself preserve that current.

At the wall every theta quotient in (6) is one. Thus the exact full-source wall identity is

\[
\boxed{
\mathcal V_N(0,p,z;Z_{\rm paired})
=p^{N^2-n^2}\mathcal V_n(0,p,z;W).
}
\tag{9}
\]

It holds at arbitrary formal source degree, not only at \(z=0\).

## Normal defect product

For one \(\alpha\), put \(x=p^{-2}\alpha\). The normalized factor in (6) has the exact product

\[
\frac{\theta(x;vz^2)}{\theta(vx;vz^2)}
=
\prod_{b\ge0}
\frac{1-xv^bz^{2b}}{1-xv^{b+1}z^{2b}}
\prod_{b\ge0}
\frac{1-x^{-1}v^{b+1}z^{2b+2}}
{1-x^{-1}v^bz^{2b+2}}.
\tag{10}
\]

Each elementary ratio equals one at \(h=0\). Explicitly,

\[
\frac{1-xv^bz^{2b}}{1-xv^{b+1}z^{2b}}
=1-h\sum_{\ell\ge1}
x^\ell v^{(b+1)\ell-1}z^{2b\ell},
\tag{11}
\]

and

\[
\frac{1-x^{-1}v^{b+1}z^{2b+2}}
{1-x^{-1}v^bz^{2b+2}}
=1+h\sum_{\ell\ge1}
x^{-\ell}v^{b\ell}z^{(2b+2)\ell}.
\tag{12}
\]

For (11) at \(b=0\), keep its exact rational form rather than the source expansion. Define

\[
u_\alpha=\frac{p^{-2}\alpha}{1-p^{-2}\alpha}.
\]

The complete zero-source factor is

\[
\mathcal Z_M(h)
=\prod_{\alpha\in\mathcal A}
\frac{1-p^{-2}\alpha}{1-(1-h)p^{-2}\alpha}
=\prod_{\alpha\in\mathcal A}(1+hu_\alpha)^{-1}.
\tag{13}
\]

Let \(\mathcal B_M(h,z)\) be the product of (11) with \(b\ge1\) and (12) with \(b\ge0\), over the multiset \(\mathcal A\). Then

\[
\boxed{
\mathcal V_N\big|_{\rm paired}
=p^{2M}\mathcal V_n\,
\mathcal Z_M(h)\mathcal B_M(h,z),
\qquad
\mathcal B_M(0,z)=1.
}
\tag{14}
\]

If \(H_r\) denotes the complete homogeneous polynomial of degree \(r\), including the multiplicities of \(\mathcal A\), then

\[
\boxed{
[h^r]\mathcal Z_M=(-1)^r H_r((u_\alpha)_{\alpha\in\mathcal A}).
}
\tag{15}
\]

Each summand in (15) has total denominator multiplicity exactly \(r\), of the form

\[
\prod_{\alpha}
\left(\frac{p^{-2}\alpha}{1-p^{-2}\alpha}\right)^{c_\alpha},
\qquad \sum_\alpha c_\alpha=r.
\tag{16}
\]

Thus a normal derivative of order \(R\) cannot activate more than \(R\) such factors. This is stronger than keeping all \(M=O(N^2)\) denominators and estimating their derivatives separately.

## Finite source cost

Take the ordinary absolute Laurent coefficient norm in \(p,y,W\). For every \(r,D\ge0\),

\[
\boxed{
\sum_{d=0}^{D}
\bigl\|[h^rz^d]\mathcal B_M\bigr\|_{\ell^1}
\le
(r+1)\bigl[2(M+1)(D+1)^2\bigr]^r.
}
\tag{17}
\]

Every displayed coefficient is a finite Laurent polynomial. Its \(p\)-exponents lie in \([-D,D]\), and its total absolute gauge-coordinate exponent is at most \(2D\).

For a direct proof, each nonconstant elementary factor in (11)--(12) supplies one factor of \(h\), so a term contributing to \(h^r\) selects at most \(r\) of them. Through source degree \(D\), there are at most \(2M(D+1)\) eligible positive-source elementary factors. Every selected summand has positive source degree \(d_\nu\ge2\ell_\nu\) and a power \(v^{b_\nu}\) with

\[
0\le b_\nu\le d_\nu.
\]

The total \(v\)-exponent is therefore at most \(D\). Its Taylor coefficient of any remaining normal order \(c\) is bounded by \(\binom Dc\le(D+1)^c\). Overcount the selected elementary factors and their integers \(\ell_\nu\) by \([2M(D+1)]^q(D+1)^q\), for \(q\le r\), and sum over \(q\). This gives (17). The support claim follows from \(\sum\ell_\nu\le D/2\), since \(x_\alpha^{\pm\ell}=p^{\mp2\ell}\alpha^{\pm\ell}\), and a nonconstant \(\alpha\) is a squared coordinate ratio.

Combining (15) and (17), the complete normalized collapsed jet has the finite presentation

\[
\boxed{
[h^R]\bigl(p^{-2M}\mathcal V_n^{-1}
\mathcal V_N\big|_{\rm paired}\bigr)
=\sum_{r=0}^{R}(-1)^r
H_r((u_\alpha))\,[h^{R-r}]\mathcal B_M.
}
\tag{18}
\]

Through source degree \(D\), the sum of the absolute coefficients in this rational presentation is bounded, for example, by

\[
\boxed{
(R+1)^2\bigl[4(M+R+1)(D+1)^2\bigr]^R.
}
\tag{19}
\]

Here each monomial (16) is treated as one rational basis term; its denominator is not assigned coefficient norm one. The number of such terms at degree \(r\) is \(\binom{M+r-1}{r}\le(M+r)^r\), which, together with (17), proves (19). For \(M=O(N^2)\), \(D=O(N^2)\), and \(R=O(N)\), the logarithm of (19) is \(O(N\log N)\).

After the common factor \(p^{2M}\) is removed, the finite Laurent numerator in each term of (18), including that of (16), has \(p\)-bandwidth at most \(D+2R\). The remaining zero-source graph has at most \(R\) edge occurrences, including loops and repeated edges. There can still be nontrivial continued constant terms of those rational factors.

## Placement in the actual cycle expansion

The quotient theorem alone does not authorize replacing the ambient colored weight by (14). There is, however, a direct place where (14) occurs in the actual Cauchy expansion.

In the defining convergence chamber, first expand the Schur kernel and apply the exact even-cycle identity

\[
\mathcal P_C(s)
=\frac{\mathcal D_C}{1-s^{|C|}}+\mathcal H_C(s)
\tag{20}
\]

from the zero-depth proof to the complete insertion, including \(\mathcal V_N\). At any fixed source coefficient, the extra color denominators have an absolutely convergent Fourier expansion for sufficiently small \(|s|/|p|\). Consequently (20) applies termwise there. Each \(\mathcal D_C\) is an actual alternating-cycle evaluation followed by a center constant term, not an abstract quotient map. Before the center constant term is taken, the evaluated factor \(\mathcal V_N\) is exactly (14), allowing coincident pair centers for a longer even cycle.

The resulting identities can then be meromorphically continued from that chamber. Equations (10)--(16) keep the original color denominator orientation, so this procedure does not replace its continuation by a compact-contour expansion at \(h=0\). Source-positive factors become finite Laurent insertions after a finite source extraction, while the zero-source factors in (16) retain their continued-flow interpretation.

This placement establishes an exact algebraic component of the cycle expansion. It does not make the whole cycle remainder a bounded compact functional. In particular:

* The factor \(\mathcal V_n(h,p,z;W)\) in (14) remains present with all its normal dependence. At small polar order, \(n\) can still be of order \(N\).
* The regular Schur-cycle operator \(\mathcal H_C\) has Fourier multiplier proportional to \((s^{\kappa_C}-1)/(1-s^{|C|})\). The positive-color weight has infinitely many Fourier modes, so the finite insertion bound \(\kappa_C\le Nk\) from the zero-depth proof cannot be used without a new argument.
* A finite \(p\)-window is not automatically a cutoff on the original negative-color flows. Meromorphic continuation can turn an infinite negative-power geometric series into a positive-power rational expansion. Its completion must be kept before assigning a window norm.

Accordingly, (19) bounds the finite coefficients of the sparse rational presentation, not the completed constant terms of (16) coupled to \(\mathcal V_n\) and the regular-cycle multipliers. A uniform finite-window bound for those coupled flows is the precise missing step toward an actual positive-depth carrier estimate. The present result reduces the newly differentiated pair dressing to \(O(N)\) active color factors, but leaves that functional estimate open.
