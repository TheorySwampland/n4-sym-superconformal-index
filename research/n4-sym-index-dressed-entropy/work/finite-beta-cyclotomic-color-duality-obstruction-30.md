# Cyclotomic color representation and a duality obstruction

Date: 2026-10-23. This note gives an exact five-color representation of the complete physical pair integral, then rules out two direct shortcuts: a finite theta-product replacement of its pair weight, and identification of the color weight with the standard chiral-Potts family. The latter includes the usual Fateev–Zamolodchikov specialization. The obstruction is local and algebraic; it does not exclude a more elaborate integrable representation or decide the coefficient-window proposition. These deductions await independent review.

## Physical weight

Write

$$
\zeta=e^{2\pi i/5},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
b=\zeta^2e^{\delta/2},\qquad
t=b^{-2},\qquad v=pb,
\tag{1}
$$

so that $tv^2=p^2$. The physical regulator is $\delta=\beta/N^2$. Let $\Gamma(z)=\Gamma(z;p,p)$ and $\theta(z)=\theta(z;p)$. The complete unordered-pair weight, including the vector denominator, is

$$
G_\delta(z)=
\frac{\Gamma(tz)\Gamma(t/z)\Gamma(vz)^2\Gamma(v/z)^2}
{\Gamma(z)\Gamma(1/z)}.
\tag{2}
$$

The standard $SU(N)$ integral with precisely this adjoint pair structure appears in [Spiridonov–Vartanov, equation (44)](https://arxiv.org/html/1005.4196v2#S6). An integral of a function of eigenvalue ratios has the same normalized torus average for $SU(N)$ and $U(N)$. Therefore, with

$$
\kappa_\delta=(p;p)_\infty^2\Gamma(t)\Gamma(v)^2,
$$

the exact $SU(N)$ index on this slice is

$$
\mathcal I_N=\frac{\kappa_\delta^{N-1}}{N!}
\int_{\mathbb T^N}\prod_{i<j}G_\delta(z_i/z_j)
\prod_i\frac{dz_i}{2\pi i z_i}.
\tag{3}
$$

At positive regulator the original compact contour is used. Identities below involving $\delta=0$ are meromorphic identities in pair variables; they do not prescribe an integral through the scalar pole divisors.

## Exact color and flow representation

Let $w_i=e^{i\phi_i/5}$, $0\le\phi_i<2\pi$, and define

$$
W_{\delta,k}(z)=G_\delta(\zeta^kz),\qquad k\in\mathbb Z/5\mathbb Z.
\tag{4}
$$

Splitting every eigenvalue circle into five arcs gives the exact identity

$$
\mathcal I_N=
\frac{\kappa_\delta^{N-1}}{N!}
\int_{[0,2\pi)^N}\mathcal Z_{N,\delta}(w)
\prod_i\frac{d\phi_i}{2\pi},
$$
$$
\mathcal Z_{N,\delta}(w)
=\frac1{5^N}\sum_{c_1,\ldots,c_N\in\mathbb Z/5\mathbb Z}
\prod_{i<j}W_{\delta,c_i-c_j}(w_i/w_j).
\tag{5}
$$

This is a five-state spin sum on the complete graph, with one continuous variable remaining at every vertex. It retains all physical gamma factors. The common color shift contributes a redundant factor five, but does not reduce the edge count.

Its Fourier-dual form is also exact. Set

$$
\widehat W_{\delta,s}(z)
=\frac15\sum_{k=0}^4\zeta^{-sk}W_{\delta,k}(z).
\tag{6}
$$

Orient every edge from its smaller to larger label. Orthogonality of characters in (5) gives

$$
\mathcal Z_{N,\delta}(w)
=\sum_{\substack{s\in(\mathbb Z/5\mathbb Z)^{E(K_N)}\\
\operatorname{div}s=0}}
\prod_{i<j}\widehat W_{\delta,s_{ij}}(w_i/w_j),
\tag{7}
$$

where $\operatorname{div}s_i=\sum_{j>i}s_{ij}-\sum_{j<i}s_{ji}$. Thus color cancellation can equivalently be expressed as a finite-group conserved-flow constraint. There are $|E(K_N)|-N+1$ independent flow coordinates. Formula (7) alone does not reduce the complexity from order $N^2$.

## Cyclotomic product

The elementary multiplication identity

$$
\prod_{k=0}^4\Gamma(\zeta^kz;p,p)
=\Gamma(z^5;p^5,p^5)
\tag{8}
$$

follows directly from the defining product. Applying it to every factor in (2) gives

$$
\prod_{k=0}^4W_{\delta,k}(z)
=\frac{
\Gamma(Tz^5;P,P)\Gamma(T/z^5;P,P)
\Gamma(Vz^5;P,P)^2\Gamma(V/z^5;P,P)^2}
{\Gamma(z^5;P,P)\Gamma(1/z^5;P,P)},
\tag{9}
$$

where $P=p^5$, $T=e^{-5\delta}$ and $V=p^5e^{5\delta/2}$. At $\delta=0$, $T=1$ and $V=P$, so reflection gives

$$
\boxed{\prod_{k=0}^4W_{0,k}(z)=1.}
\tag{10}
$$

This product identity is compatible with the already established [five-string quotient](finite-beta-five-string-quotient.md). It is not an evaluation of the color **sum** in (5). In particular, geometric mean one does not imply a bound for a sum of complex complete-graph weights.

## Finite theta-product obstruction

Reflection $\Gamma(z)\Gamma(p^2/z)=1$ and the shift relation $\Gamma(pz)=\theta(z)\Gamma(z)$ give the exact decomposition

$$
\boxed{
G_\delta(z)=b^2
\left[\frac{\theta(z)\theta(bz)}
{\theta(b^2z)\theta(b^{-1}z)}\right]^2
\frac{\Gamma(b^{-2}z)\Gamma(bz)^2}
{\Gamma(b^2z)\Gamma(b^{-1}z)^2}.}
\tag{11}
$$

For $\delta=\beta/N^2$ and $N\ge2$, the four arguments $b^{-2},b^{-1},b,b^2$ lie in distinct multiplicative $p^{\mathbb Z}$ orbits. Indeed, an equality $b^d=p^m$ with $0<|d|\le4$ implies by absolute values

$$
m=-\frac{d}{2N^2},
\tag{12}
$$

which cannot be an integer. The same separation holds at $\delta=0$, because the four fifth roots are distinct while $|p|<1$.

For equal nomes, $\Gamma(cz;p,p)$ has a pole of order $n+1$ at $z=c^{-1}p^{-n}$, $n\ge0$. Consequently, the remaining gamma quotient in (11) has unbounded divisor multiplicities along four distinct $p$ ladders. A finite product of theta factors $\theta(c_jz^{r_j};p^{a_j})^{e_j}$, with fixed nonzero integers $r_j,a_j,e_j$, has bounded multiplicity at every nonzero point. Multiplication by a rational function or monomial does not change this distinction.

Hence $G_\delta$ is not a finite theta/rational product, including at the unregulated fifth root. This rules out replacing the full pair weight directly by the finite theta quotient used in the ordinary Frobenius elliptic Cauchy determinant. It does not rule out determinants with additional fields, integral kernels, or a retained many-body source.

## Chiral-Potts obstruction

The standard chiral-Potts weights have consecutive ratios that are fractional linear functions of the spin phase:

$$
\frac{W(k+1)}{W(k)}
=\frac{A-B\zeta^{k+1}}{C-D\zeta^{k+1}}.
\tag{13}
$$

This necessary condition follows from the original product weights, reproduced in [Horibe–Shigemoto, equation (2)](https://arxiv.org/html/cond-mat/0112381v1#S2.SS1). It holds for both edge orientations and their standard character or common normalization changes.

The physical sequence (4) fails this condition. At $\delta=0$, put $h=z-1$. The orders of its five entries are

$$
\bigl(\operatorname{ord}_{z=1}W_{0,k}\bigr)_{k=0}^4
=(2,-1,0,0,-1).
\tag{14}
$$

The order two at $k=0$ comes from the two vector denominator poles. At $k=1,4$, one scalar gamma factor has a simple pole. All other factors are finite and nonzero: in particular $\Gamma(p;p,p)=1$, so the repeated flavor produces no extra divisor here.

Let $r_k=W_{0,k+1}/W_{0,k}$, with cyclic subscripts. Equation (14) gives

$$
\bigl(\operatorname{ord}_{z=1}r_k\bigr)_{k=0}^4
=(-3,1,0,-1,3).
\tag{15}
$$

If (13) held, invariance of cross ratio under a fractional linear map would require

$$
\frac{(r_0-r_3)(r_1-r_4)}{(r_0-r_4)(r_1-r_3)}
=\frac{(1-\zeta^3)(\zeta-\zeta^4)}
{(1-\zeta^4)(\zeta-\zeta^3)}\ne0.
\tag{16}
$$

The left side is $O(h^2)$ by (15), and tends to zero. This contradiction excludes the chiral-Potts identification as a meromorphic family in the remaining continuous variable.

The conclusion survives every invertible relabeling of the five colors. Steps $\pm1$ have (15); steps $\pm2$ give ratio orders $(-2,-1,0,1,2)$. In both cases two ratios tend to zero, two tend to infinity, and one remains finite and nonzero. A degenerating fractional linear map on five distinct input points cannot have that pattern. A spin character multiplies all consecutive ratios by a nonzero constant and leaves the obstruction unchanged.

Choose one generic $z$ sufficiently close to one at which (16) fails. The weight values are analytic in $\delta$ there, so failure persists for sufficiently small positive $\delta$. It therefore also excludes this direct identification along the physical regulator for all sufficiently large $N$.

This does not classify all possible discrete star–triangle solutions. It only rules out the familiar chiral-Potts family and its standard specialization as the missing color-summation identity.

## Source comparison and remaining gap

The [Bazhanov–Sergeev master solution](https://arxiv.org/html/1006.0651v2#S1) has both sum and difference dependence on adjacent spins and a nontrivial one-spin measure. Its discrete-spin limit takes an **elliptic nome** to a root of unity. Here $|p|=e^{-\pi/\sqrt{15}}$ stays fixed, while a flavor becomes torsion. Thus its root limit cannot be imported by identifying that flavor with the nome. The explicit obstruction above shows that even the simplest resulting cyclic weight family is not recovered.

The [Ren–Huang elliptic Macdonald representation](https://arxiv.org/html/2604.00924v2#S1) does retain the full finite-rank source, but its elliptic kernel coefficients and norms are not known in closed form. This limitation was already recorded in [the literature note](literature.md). The $SU(N)$ product evaluation in [Spiridonov–Vartanov, equations (45)–(46)](https://arxiv.org/html/1005.4196v2#S6) is a degeneration with an elliptic nome and another flavor set to zero, and does not evaluate (3).

The exact new finite-color formulation (5)–(7) exposes a possible global cancellation target. No star–triangle identity or signed flow estimate has been obtained for its actual weights. The cyclotomic product condition (10), finite theta obstruction, and chiral-Potts obstruction explain why three familiar shortcuts do not provide that estimate. No upper or lower $N^2$ rate for the original coefficient windows follows from this note.
