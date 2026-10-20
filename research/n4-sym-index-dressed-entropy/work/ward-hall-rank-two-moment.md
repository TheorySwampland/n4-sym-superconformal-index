# Rank-two Hall source through finite Laurent moments

At finite rank two, every Laurent moment in the completed thermal source is an explicit finite product. This gives an all-source-degree formula containing only the cycle expansion and finitely many products of the form \((u-h^j)/(1-uh^j)\). The scalar bath and every signed cycle factor remain intact. The formula extends the constructive source description beyond rank one, but no uniform joint coefficient bound in the source degree is proved here. The deductions await review.

## Finite moment

Use the normalized finite Macdonald expectation from [the thermal-source note](ward-hall-thermal-source.md), with parameters \((h,u)\) and two eigenvalues. Put \(x=z_1/z_2\), and write

$$
\Delta_2(x;h,u)
=\frac{(x;h)_\infty(x^{-1};h)_\infty}
{(ux;h)_\infty(u/x;h)_\infty},
\qquad
M_k(h,u)=
\frac{\operatorname{CT}_x x^k\Delta_2}
{\operatorname{CT}_x\Delta_2}.
\tag{1}
$$

Then \(M_0=1\), \(M_{-k}=M_k\), and, for every integer \(k\ge1\),

$$
\boxed{
M_k(h,u)
=-\frac{(1-u)(1+h^k)}{2(1-uh^k)}
\prod_{j=1}^{k-1}\frac{u-h^j}{1-uh^j}.
}
\tag{2}
$$

Equivalently, with

$$
R_0=1,
\qquad
R_k(h,u)=\prod_{j=1}^k\frac{u-h^j}{1-uh^j},
$$

the moment is the exact difference

$$
\boxed{M_k=\tfrac12(R_k-R_{k-1}),\qquad k\ge1.}
\tag{3}
$$

All denominators in these finite products are nonzero on the strict bidisk.

## Product derivation

Factor the density as \(\Delta_2=(1-x^{-1})F(x)\), where

$$
F(x)=\frac{(x;h)_\infty(h/x;h)_\infty}
{(ux;h)_\infty(u/x;h)_\infty}.
$$

Directly shifting the products gives

$$
(hx-u)F(hx)=h(ux-1)F(x).
\tag{4}
$$

First work in \(0<|u|<|h|<1\), where a common annulus permits the Laurent expansion \(F(x)=\sum_{n\in\mathbb Z}c_nx^n\) and its shifted version. Coefficient comparison in (4) gives

$$
\frac{c_n}{c_{n-1}}
=\frac{u-h^{n-1}}{1-uh^{n-1}}.
\tag{5}
$$

For \(n=1\), this says \(c_1=-c_0\). Iterating backwards gives

$$
\frac{c_{-k}}{c_0}
=\prod_{j=1}^k\frac{u-h^j}{1-uh^j}=R_k.
$$

Since

$$
\operatorname{CT}\Delta_2=c_0-c_1=2c_0,
\qquad
\operatorname{CT}x^k\Delta_2=c_{-k}-c_{1-k},
$$

equation (3) follows. Taking the last factor of \(R_k\) proves (2). The normalized finite Macdonald expectation is holomorphic on the strict parameter bidisk, and its constant-term normalization is nonzero there. Thus the identity extends from the initial annulus by analytic continuation, including the zero-parameter limits. This derivation uses the defining infinite products and their shift relation, rather than a separate spectral expansion.

## Complete Schur contraction

For \(\eta\vdash r\), retain the completed rank-two insertion

$$
\mathcal C_{2,\eta}(h,u)
=W_2(h,u)
\left\langle
s_\eta\!\left[
\frac{(u-1)ZZ^{-1}}{(1-h)^2}
\right]
\right\rangle_{2;h,u},
$$
$$
W_2(h,u)
=\frac1{(1-u)(1-u^2)(u^2h;h)_\infty}.
\tag{6}
$$

For a cycle type \(\nu\vdash r\), define the symmetric Laurent polynomial

$$
L_\nu(x)
=\prod_{m\in\nu}(2+x^m+x^{-m})
=\sum_{k=-r}^{r}a_{\nu,k}x^k.
\tag{7}
$$

Its coefficients are nonnegative integers, \(a_{\nu,-k}=a_{\nu,k}\), and their sum is \(4^{\ell(\nu)}\). Put \(a_{\nu,r+1}=0\). Equations (1)–(3) give the exact finite expectation

$$
\begin{aligned}
\mathcal M_\nu(h,u)
&=\langle L_\nu\rangle_{2;h,u}\\
&=a_{\nu,0}+2\sum_{k=1}^r a_{\nu,k}M_k\\
&=a_{\nu,0}-a_{\nu,1}
+\sum_{k=1}^r(a_{\nu,k}-a_{\nu,k+1})R_k.
\end{aligned}
\tag{8}
$$

Consequently the completed source is

$$
\boxed{
\mathcal C_{2,\eta}(h,u)
=W_2(h,u)
\sum_{\nu\vdash r}\frac{\chi^\eta(\nu)}{z_\nu}
\left[\prod_{m\in\nu}
\frac{u^m-1}{(1-h^m)^2}\right]
\mathcal M_\nu(h,u).
}
\tag{9}
$$

Only products with \(k\le r\) occur. In particular, every non-bath factor is a finite rational function. The common scalar \(W_2\), each cycle numerator \(u^m-1\), and the finite differences in (8) have not been replaced by separate absolute estimates.

The rank-two term in the complete Ward source is obtained by multiplying (9) by \((\xi;u)_\infty\xi^2\). Thus (9) has not substituted a rank coefficient for the full normalized operator or dropped its grand prefactor.

## Specialization and remaining estimate

The formula has transparent endpoint reductions:

$$
\begin{aligned}
h=0:&\quad M_k=-\tfrac12(1-u)u^{k-1},\\
u=0:&\quad M_k=\tfrac12(-1)^k(1+h^k)h^{k(k-1)/2},\\
h=u:&\quad M_1=-\tfrac12,\qquad M_k=0\quad(k\ge2).
\end{aligned}
\tag{10}
$$

The last line is the ordinary rank-two Haar measure. For real \(-1<u<1\) and complex \(|h|<1\), each factor \((u-h^j)/(1-uh^j)\) has modulus at most one; for real \(-1<h<1\), the analogous statement holds as a function of complex \(u\). These pointwise facts do not provide the independent joint \((h,u)\) coefficient norm.

Equation (9) isolates a concrete next step: combine the finite products \(R_k\) with the two-particle bath \(W_2\) and the cycle numerators before summing their coefficient norms. The rank-one shift mechanism does not automatically control these additional products. No source-degree norm bound at nonzero Hall parameter is inferred from (9) alone.
