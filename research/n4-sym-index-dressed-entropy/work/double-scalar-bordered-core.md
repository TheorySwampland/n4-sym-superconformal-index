# Double scalar bordered core

Date: 2026-10-18. The two Cauchy–Vandermonde determinants admit an exact augmented-moment representation before any overlap expansion. Its finite border exposes only complementary core minors of deficit at most the external count. This note records that identity and its available fixed-FI norm input; it does not establish the holomorphic external source needed for a full mixed-current estimate.

Use the period assignment and node lists $B=(B^+,B^-)$, $C=(C^+,C^-)$ of [double-scalar-mixed-node.md, equations (5)–(7)](double-scalar-mixed-node.md). There are $p$ positive and $q$ negative external roots, $h=p+q\le n$, and $r=n-h$. Put $z=e^{2\pi bx}$, $w=e^{2\pi x/b}$, and $\Delta_h(B)=\prod_{e<f}(B_f-B_e)$.

## Exact moment identity

Let $W_{\mathrm{sh}}$ contain every shifted outgoing light factor, any retained third flavor, and no second bare-gamma contact. Let $V$ contain the remaining analytic one-body factors. Decouple the original rank-$n$ quadratic source first, retaining its original Gaussian variables and diagonal scalar. At fixed auxiliary field write its linear source as $g(z)+k(w)$, with the norms $F,G$ and $X=F+G$ of [squashed-geronimus.md](squashed-geronimus.md).

For the actual interval $\mathcal S$, define

$$
\begin{aligned}
f(x)&=\bigl((z-B_1)^{-1},\ldots,(z-B_h)^{-1},1,z,\ldots,z^{r-1}\bigr),\\
g_{\mathrm{bas}}(x)&=\bigl((w-C_1)^{-1},\ldots,(w-C_h)^{-1},1,w,\ldots,w^{r-1}\bigr),\\
d\mu_L(x)&=e^{-\pi iMx^2-\pi iLx}
(zw)^{p-(n-1)/2}W_{\mathrm{sh}}(x)V(x)e^{g(z)+k(w)}\,dx,\\
\mathsf M_L&=\left[\int_{\mathcal S} f_a(x)g_{\mathrm{bas},b}(x)\,d\mu_L(x)\right]_{a,b=1}^{n}.
\end{aligned}
\tag{1}
$$

The polynomial lists are empty when $r=0$. Measures and half-monomials use the transported orientation and explicit exponentials of the physical convention. If $U_L$ denotes the original rank-$n$ core product integral, including $1/n!$, its physical vector and the unshifted outgoing lights, then

$$
\boxed{\quad
U_L=
\left(\prod_{f=1}^{q}B_f^-C_f^-\right)^n
\frac{\det\mathsf M_L}{\Delta_h(B)\Delta_h(C)}.
\quad}
\tag{2}
$$

Indeed the clearing multiplier is exactly mixed-node (7). Each rectangular Cauchy–Vandermonde identity replaces $\Delta_n(z)/\prod_{i,e}(z_i-B_e)$ by $(-1)^{h(h-1)/2}\det[f_a(x_i)]/\Delta_h(B)$; the two signs cancel. Andréief then cancels the original $n!$. Formula (2) neither divides by a core determinant nor constructs a fresh smaller-rank source.

The quotient has its canonical confluent meaning. Apply Newton divided differences to the first $h$ rows and columns of $\mathsf M_L$, leaving their common parameter-dependent measure fixed. Their kernels become

$$
\prod_{e=1}^{j}(z-B_e)^{-1},\qquad
\prod_{e=1}^{j}(w-C_e)^{-1},\qquad 1\le j\le h.
\tag{3}
$$

Their determinant is precisely the quotient in (2). Thus node coincidences are removable whenever a common integration contour has clearance; at complete confluence the kernels are $(z-B)^{-j}$ and $(w-C)^{-j}$. This assertion concerns node coincidences, not pole crossings of the integration contour.

The original affine trace projection is unchanged:

$$
J^T=\frac{\sqrt n}{2\zeta}\int_{\mathbb R}
e^{\pi i\zeta^{-1}\ell T}U_{\zeta^{-1}\ell}\,d\ell,
\qquad T\in\zeta\mathbb R.
\tag{4}
$$

The projection factor has modulus one. Keep the monomial in (1) rather than shifting the FI line. The original HS expectation, including its diagonal scalar, is taken on this same expression; any exchange with the FI integral requires the corresponding domination estimate.

## Finite border bound

Partition the moment matrix as $\mathsf M_L=\begin{pmatrix}A&B_0\\ C_0&D\end{pmatrix}$, with $A$ of size $h$ and $D$ of size $r$. Laplace expansion on the border, followed by complementary minors, gives the inverse-free estimate

$$
\boxed{
|\det\mathsf M_L|
\le\sum_{j=0}^{\min(h,r)}\binom hj
\|A\|^{h-j}\|\wedge^jB_0\|\|\wedge^jC_0\|
\|\wedge^{r-j}D\|.
}
\tag{5}
$$

This is valid even when $D$ is singular. Only complementary core degrees $r-j$ with $j\le h$ occur.

Relative to the centered rank-$r$ polynomial moment matrix, $D$ has the additional entire factor

$$
(zw)^{p-(n-1)/2+(r-1)/2}=(zw)^{(p-q)/2}.
\tag{6}
$$

Its logarithmic upper bound on the fixed saddle box, actual interval and endpoint rectangles is $Ch(1+R_{\max})$. The additional analytic numerator interface of Geronimus therefore charges at most $CNh/\beta$ in the physical scaling. No complex FI shift is needed.

Geronimus (22) supplies the normalized exterior-power estimate for the pole-cleared analytic matrix, including arbitrary source fields. Recovering the full $D$ retains its $O(f)$ boundary rows, where $f=O(h)$ is the light count. Selecting those rows in $\wedge^{r-j}D$ adds $CNf+C(f+j)X$ by the same finite-row expansion, with $j\le h$; it does not create an $NX$ source term. Gaussian balancing and the full-rank pure reference remain those of Geronimus (23)–(24). These are the low-FI core inputs to (5), not a bound obtained from $1/\det D$.

On the physical moment contour, suppose the two Cauchy families have balanced gaps at least $\varepsilon$. The blocks $A,B_0,C_0$ carry respectively at most $\varepsilon^{-2},\varepsilon^{-1},\varepsilon^{-1}$ per entry. Equivalently, multiply each of the first $h$ rows and each of the first $h$ columns by $\varepsilon$. Every summand in (5) then has the same total gap factor

$$
\varepsilon^{-2(h-j)}\varepsilon^{-j}\varepsilon^{-j}
=\varepsilon^{-2h}.
\tag{7}
$$

For exterior regulators $\delta\asymp N^{-2}$ and $\varepsilon\asymp\delta/\beta$, this particular loss is $O(h\log(N/\beta))$. It bounds the unnormalized bordered determinant. It does not by itself bound its external Vandermonde quotient or the full external functional. No fixed contour shift across raw Cauchy poles, or completed high-FI estimate for (4), is asserted here.

## External source interface

The remaining task is to keep the complete external rank-$h$ scalar interaction together with (2), and prove that the resulting source has a suitable holomorphic tube and norm. Algebraic row and column antisymmetry supplies the exact node zeros before any external norm is taken, but does not prove this analytic statement.

For example, applying (3) using only a common-contour clearance $\rho$ can cost $\rho^{-h(h+1)}$. A clearance or equivalent continued-source tube polynomial in $\beta$ would give the acceptable $O(h^2\log(1/\beta))$ cost; substituting the physical $N^{-2}$ clearance instead would give a quadratic-rank logarithm in $N$. The distinction cannot be suppressed.

A sufficient analytic interface is a common inherited integration current over the external parameter tube, with controlled continued moments, no unresolved pinch, and all endpoint or residue corrections included. Interior Cauchy jumps require the chosen residue continuation; compact endpoint contacts can produce genuine logarithmic branches. The complete current must resolve these before a wider holomorphic source norm is claimed. Formulae (1)–(7) leave that interface explicit and do not establish a full mixed sparse theorem.
