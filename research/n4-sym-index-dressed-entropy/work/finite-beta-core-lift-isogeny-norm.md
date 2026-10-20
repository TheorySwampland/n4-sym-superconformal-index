# The exact core-lift norm

Continuation (2026-10-20): [the complete binary-core strip calculation](finite-beta-binary-core-strip-saddle.md) now evaluates the one-outlier strip and all polynomial core boxes with nonzero signed rate. The cap and remaining core integral are still open.

Date: 2026-10-20. The complete binary lift sum of a uniform folded core reduces exactly to finitely many theta factors. For fixed outlier number \(m\), the number of factors is at most \(3m\), independently of core size \(K\). In the dual coordinate their nome is \(Q^K\), so their rapid dependence can be extracted into a finite sum of exponential phases. This gives an explicit replacement for an unjustified slow-amplitude estimate in the core-lift sum. It does not yet determine the resulting saddles or integrate the full core.

The setup and physical interpretation are those of [the fixed-population insertion](finite-beta-many-outlier-local-insertion.md). All parameters retain the actual regulator \(\delta_N=\beta/N^2\), with \(K=N-m\). The new deductions await independent review.

## A finite elliptic function

Put \(\rho=p^{1/K}\), on the fixed branch \(\log p=L\), and use the folded midpoint core

$$
\widetilde w_j=\rho^{j+1/2},\qquad 0\le j<K.
\tag{1}
$$

Let the outliers be \(z_i=p^{u_i}\). Define

$$
B(z;\mathbf u)=\prod_{i=1}^mR_N(z_i/z),\qquad
f(z;\mathbf u)=1+B(z;\mathbf u).
\tag{2}
$$

The actual transport \(R_N(px)=R_N(x)\) makes \(f\) a meromorphic function on \(\mathbb C^*/p^{\mathbb Z}\). Its pole divisor has degree at most \(3m\). Before cancellations, its pole representatives are

$$
b_{i,1}=z_i/t,\qquad b_{i,2}=b_{i,3}=z_i/v.
\tag{3}
$$

Near coincident outliers, this degree is \(3m\). The zeros of \(1+B\), including multiplicities, are the only additional data needed below.

Choose zero representatives \(a_\ell\) and pole representatives \(b_\ell\), \(1\le\ell\le d\le3m\), balanced so that

$$
\prod_{\ell=1}^d a_\ell=\prod_{\ell=1}^d b_\ell.
\tag{4}
$$

The principal-divisor condition permits this by shifting representatives by integer powers of \(p\). Then

$$
f(z;\mathbf u)
=C(\mathbf u)
\prod_{\ell=1}^d
\frac{\theta(z/a_\ell;p)}{\theta(z/b_\ell;p)}.
\tag{5}
$$

For clarity, this factorization follows directly from the elliptic divisor: the quotient has no zero or pole and is periodic on the compact multiplicative torus, hence is constant. The balance in (4) makes the theta quotient periodic. Its constant can be fixed at any regular \(z_0\):

$$
C=f(z_0)\prod_\ell
\frac{\theta(z_0/b_\ell;p)}{\theta(z_0/a_\ell;p)}.
\tag{6}
$$

Zeros can be permuted, collide, or move across the chosen fundamental annulus. Formula (5) is independent of those choices after the compensating scalar is retained.

## The original-nome norm

The defining products give

$$
\prod_{j=0}^{K-1}\theta(X\rho^j;p)=\theta(X;\rho),
\qquad \rho^K=p.
\tag{7}
$$

Indeed, the exponents \(Kn+j\), \(n\ge0\), \(0\le j<K\), exhaust the nonnegative integers in the first theta factor; the exponents \(K(n+1)-j\) exhaust the positive integers in the second factor.

Applying (7) to (5) proves the exact finite norm

$$
\boxed{
\prod_{j=0}^{K-1}f(\widetilde w_j;\mathbf u)
=
C(\mathbf u)^K
\prod_{\ell=1}^d
\frac{\theta(\sqrt\rho/a_\ell;\rho)}
{\theta(\sqrt\rho/b_\ell;\rho)}.}
\tag{8}
$$

This identity is meromorphic, including cases where one of the sampled points is a zero. It does not introduce a division by \(1+B\), delete a zero, or deform any contour.

## Dual nome and finite exponential phase

The dual variables of [the exact affine pair form](finite-beta-affine-pair-normal-form.md) are

$$
\tau=L/(2\pi i),\qquad
Q=e^{-2\pi i/\tau},\qquad
a_I=e^{-2\pi i\Delta_I/\tau},\qquad
\prod_{I=1}^3a_I=Q.
\tag{9}
$$

Use \(w=e^{2\pi is}\) for \(z=p^s\), and \(w_i=e^{2\pi iu_i}\). The exact transport reads

$$
R_N(p^x)
=-e^{2\pi ix}
\prod_{I=1}^3
\frac{\theta_Q(a_Ie^{-2\pi ix})}
{\theta_Q(a_Ie^{2\pi ix})}.
\tag{10}
$$

Consequently

$$
B(w;\mathbf u)
=(-1)^m\left(\prod_iw_i\right)w^{-m}
\frac{\prod_{i,I}\theta_Q(a_Iw/w_i)}
{\prod_{i,I}\theta_Q(a_Iw_i/w)}.
\tag{11}
$$

This is a degree-\(3m\) elliptic function with nome \(Q\). Its pole representatives may be taken as

$$
\beta_{i,I}=a_Iw_i.
\tag{12}
$$

Write its zero representatives as \(\xi_\ell\). Allowing an integer monomial avoids forcing a particular annulus choice:

$$
1+B(w;\mathbf u)
=\widetilde C(\mathbf u)\,w^n
\prod_{\ell=1}^d
\frac{\theta_Q(w/\xi_\ell)}
{\theta_Q(w/\beta_\ell)},\qquad
Q^n\prod_\ell\xi_\ell=\prod_\ell\beta_\ell.
\tag{13}
$$

The midpoint dual grid satisfies \(w_j^K=-1\), and \(\prod_jw_j=(-1)^K\). Direct factorization of \(x^K+1\) gives a second multiplication identity:

$$
\prod_{j=0}^{K-1}\theta_Q(Xw_j)
=\theta_{Q^K}(-X^K).
\tag{14}
$$

Thus the same exact core norm is

$$
\boxed{
\prod_{j=0}^{K-1}f(\widetilde w_j;\mathbf u)
=
\widetilde C(\mathbf u)^K(-1)^{nK}
\prod_{\ell=1}^d
\frac{\theta_{Q^K}(-\xi_\ell^{-K})}
{\theta_{Q^K}(-\beta_\ell^{-K})}.}
\tag{15}
$$

Its only root data are the at most \(3m\) zeros of \(1+B\). In particular, it does not require the construction of a degree-\(K\) zero polynomial.

Suppose the representatives in a parameter neighborhood obey, for some fixed \(\eta>0\),

$$
|Q|e^\eta\le|\xi_\ell|,|\beta_\ell|
\le|Q|^{-1}e^{-\eta}.
\tag{16}
$$

Then the theta products themselves give

$$
\theta_{Q^K}(-\xi^{-K})
=(1+\xi^{-K})\,T_K(\xi),
\qquad T_K(\xi)=1+O(e^{-\eta K}).
\tag{17}
$$

This is a multiplicative analytic factorization, valid even when \(1+\xi^{-K}=0\). It follows by removing that first factor: every remaining product term is bounded by powers of \((|Q|/|\xi|)^K\) or \((|Q||\xi|)^K\).

For fixed \(m\), representatives can be chosen locally to satisfy (16) near any finite regular zero divisor; at a boundary representative one changes its elliptic lift. Root collisions can be treated with symmetric products or overlapping local charts. The physical poles (12) are strictly inside this broad annulus near \(\mathbf u=0\), uniformly for all sufficiently large \(N\).

Equation (15) therefore has the explicit phase extraction

$$
\boxed{
\prod_j f(\widetilde w_j;\mathbf u)
=
\widetilde C^K(-1)^{nK}
\frac{\displaystyle\prod_{\ell=1}^d(1+\xi_\ell^{-K})}
{\displaystyle\prod_{\ell=1}^d(1+\beta_\ell^{-K})}
\,[1+O_m(e^{-\eta K})].}
\tag{18}
$$

The denominator is nonzero near the physical coincident-outlier point, since \(|\beta_{i,I}|<1\) with a fixed margin. Expanding the numerator yields at most \(2^{3m}\) exponential terms,

$$
\prod_{\ell=1}^d(1+\xi_\ell^{-K})
=\sum_{S\subseteq\{1,\ldots,d\}}
\exp\left[-K\sum_{\ell\in S}\log\xi_\ell\right].
\tag{19}
$$

On charts with distinct roots, these are explicit analytic phase functions after a local logarithm is fixed. The total expression is single-valued and extends across collisions. This resolves the rapidly varying *representation* of the lift factor. It does not order the real parts of these phases, determine their critical points, or exclude their signed cancellation.

## The full source multiplying the norm

Let \(F_0\) denote the outlier source for the unlifted folded core. The gamma product has an equally direct multiplication identity,

$$
\prod_{j=0}^{K-1}\Gamma_e(X\rho^j;p,p)
=\Gamma_e(X;\rho,p).
\tag{20}
$$

It gives

$$
F_0(z)=
\frac{\displaystyle\prod_{a\in\{t,v,v\}}
\Gamma_e(azp^{-1}\sqrt\rho;\rho,p)
\Gamma_e(a\sqrt\rho/z;\rho,p)}
{\Gamma_e(zp^{-1}\sqrt\rho;\rho,p)
\Gamma_e(\sqrt\rho/z;\rho,p)}.
\tag{21}
$$

At the exact folded grid, every core-only Bethe factor equals one. Its pair weight \(\mathcal W_K(\widetilde{\mathbf w})\) therefore has the same value for every binary core lift. The complete binary-lift sum of the full density, with all outliers held fixed, is exactly

$$
\boxed{
\mathcal W_K(\widetilde{\mathbf w})
\prod_{i=1}^mF_0(z_i)
\prod_{i<j}W_N(z_i/z_j)
\prod_{j=0}^{K-1}f(\widetilde w_j;\mathbf u).}
\tag{22}
$$

Equations (8) or (15) evaluate the final product; (21) evaluates every preceding one-body factor. Thus (22) is a finite special-function expression for the complete source and every core binary lift, with no omitted high mode or unspecified source coefficient.

Relative to the triangular core used in the local Gaussian theorem, the additional factor is

$$
\mathcal B_{K,m}(\mathbf u)
=\frac{\prod_j f(\widetilde w_j;\mathbf u)}
{\prod_j B(\widetilde w_j;\mathbf u)^{\epsilon_j}}.
\tag{23}
$$

It is invariant under every integer outlier lift \(u_i\mapsto u_i+a_i\). Hence it multiplies the exact joint three-lift interaction from the local theorem without altering its algebraic odd/even cancellation. The norm formula extracts the extra phases that prevent treating (23) as a uniformly slow amplitude.

For a finite folded core box, the points are no longer exactly the cyclic grid, and the core-only Bethe factors also enter. Their exact insertion is given in (36)--(37) of the local theorem. The isogeny identities here concern the central cyclic grid. Extending them to a controlled full core integral requires a stable deformation or a uniform analysis of that perturbed product, as well as the signed asymptotic of the finite phases in (19).
