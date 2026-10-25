# Affine reconstruction from the terminating current

Date: 2026-10-25. Batch 42, starting from baseline \(\texttt{7e217b7}\). The [complete highest-current theorem](macdonald-terminating-highest-current-42.md) and its [all-source coefficient bound](macdonald-terminating-complete-source-bound-42.md) do not give a bounded reconstruction of a fixed quadratic physical coefficient window. There are two precise reasons.

First, every matched terminating slice lies on \(tu+p=0\). Even all such slices together have an exact kernel that changes the missing normal jets. Second, if genuine off-slice data were supplied in a nearby affine coordinate, returning a degree-\(D\) polynomial to the original coefficient norm has exact amplification \((2/r)^D\) on a relative disk of radius \(r<2\). For \(D\asymp N^2\), a fixed small disk has quadratic pressure, while finitely many nearby integer slices lie at distance \(O(N^{-1})\) on the positive entropy nome radius and can incur \(e^{D\log N+O(D)}\).

These are obstructions to the proposed reconstruction using only the proved slice data. They are not lower bounds for the physical index coefficients, and they do not rule out additional model equations that relate transverse derivatives. The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The argument is finite polynomial algebra and requires no numerical computation.

## Exact kernel of all matched highest data

At depth \(a\), the matched terminating point is

\[
t_a=-p^{-a},\qquad u_a=p^{a+1}.
\]

All depths satisfy the same relation

\[
g(t,u,p):=tu+p=0.
\tag{1}
\]

Let \(\mathcal J_N(t,u,z;p)\) be any admissible continued current with antipodal pole order at most \(m=\lfloor N/2\rfloor\). Multiplication by the finite external polynomial \(g^r\) preserves that ceiling and the original coefficient chamber. It also preserves the gauge insertion and its filter; only an external scalar factor has been introduced for this reconstruction test.

At a fixed depth and fixed \(u=u_a\), put \(t=-p^{-a}s\), \(h=1-s^2\). Then

\[
\boxed{
g=p(1-s)=\frac{ph}{1+s},
\qquad
g^r=\frac{p^rh^r}{(1+s)^r}.
}
\tag{2}
\]

If \(P_N(h)=h^m\mathcal J_N\), the exact jet identity is

\[
\boxed{
[h^r]\left(h^m g^r\mathcal J_N\right)
=\left(\frac p2\right)^r P_N(0).
}
\tag{3}
\]

For every \(r\ge1\), the highest datum of \(g^r\mathcal J_N\) vanishes at **every** matched integer depth, while (3) is nonzero whenever the known highest datum \(P_N(0)\) is nonzero. The contact theorem supplies such an actual unfiltered current.

Thus no inverse map, bounded or otherwise, recovers the first missing normal jet from all matched highest data on this class of currents. For \(m\ge2\), taking \(r=m-1\) also changes the scalar-residue contraction: the factor \(g^{m-1}\) makes every lower jet vanish, leaving exactly the nonzero coefficient in (3) at the order used by the residue.

This multiplier has total scalar degree \(2r=O(N)\). Its two basic monomials \(tu\) and \(p\) shift the original charge coordinates by fixed amounts. A quadratic coefficient window therefore does not remove the kernel on degree grounds. Multiplication by an additional monomial can place the finite witness in any admissible window with sufficient interior room; the vanishing on (1) persists.

The companion [normal-jet note](macdonald-terminating-normal-jet-gap-42.md) records the same obstruction and an actual lower source coefficient of the original index. The construction here is a linear reconstruction test, not a claim that the physical index can be replaced by an arbitrary modified current.

## What varying the terminating integer supplies

Varying \(a\) while keeping the match \(u=p^{a+1}\) only moves along the hypersurface (1). It provides no transverse derivative of that hypersurface, even if infinitely many integer depths are used.

Alternatively, hold the scalar wall \(t=-p^{-a}s\) fixed and choose \(u=p^{b+1}\). The finite face kernel is

\[
K_{a,b,s}(r)
=\prod_{k=0}^{b}
\frac{1-p^kr}{1+sp^{k-a}r}.
\tag{4}
\]

The denominator colors in the directed-flow proof are \(a-k\).

* If \(b<a\), every color is strictly positive. No directed cycle can have zero total color at \(s=1\), so the corresponding finite constant-term continuation has no pole there.
* If \(b=a\), the zero-color graph is the Hall–Littlewood permutation graph, giving the proved matching theorem.
* If \(b>a\), both positive and negative colors occur. Additional zero-total-color cycles, such as the pair of colors \(1,-1\), become possible. The one-sign denominator argument no longer reduces the current to permutation transpositions.

Thus the already proved nearby terminating values at the same wall supply zeros and one nontrivial value. The potentially informative values beyond that range require a new contact theorem. They are not covered by substituting another integer into the matched-depth formula.

## Exact norm of inverse affine translation

The conditioning issue persists even if off-slice Taylor data are added. Fix \(A=a+1\), take \(0<\rho<1\), and use the matched original source radius

\[
U=\rho^A.
\]

Introduce the relative coordinate

\[
\xi=\frac{u}{p^A}-1.
\tag{5}
\]

Consider a polynomial of degree at most \(D\) in \(\xi\),
\(G(p,\xi)=\sum_{j=0}^D a_j(p)\xi^j\), whose coefficients have a Laurent coefficient norm at \(p\)-radius \(\rho\). Give it the norm

\[
\|G\|_{\rho,r}
=\sum_{j=0}^D\|a_j\|_\rho r^j.
\]

Inverse translation is the linear map

\[
(\mathcal R_A G)(p,u)
=G(p,u/p^A-1).
\tag{6}
\]

Since

\[
\left\|p^{-Aj}(u-p^A)^j\right\|_{\rho,U}=2^j,
\]

the triangle inequality gives

\[
\|\mathcal R_A G\|_{\rho,U}
\le
\max\{1,(2/r)^D\}\,\|G\|_{\rho,r}.
\tag{7}
\]

The bound is exact. For \(r<2\), take

\[
G_D(p,\xi)=p^{AD}\xi^D.
\]

Its inverse image is the ordinary polynomial

\[
F_D(p,u)=(u-p^A)^D.
\]

All \(D+1\) original monomials have distinct exponent pairs, so

\[
\|G_D\|_{\rho,r}=\rho^{AD}r^D,
\qquad
\|F_D\|_{\rho,U}
=\sum_{j=0}^D\binom Dj
\rho^{A(D-j)}U^j
=(2\rho^A)^D.
\]

For \(r\ge2\), the constant polynomial attains norm ratio one. Therefore

\[
\boxed{
\|\mathcal R_A\|_{\deg_\xi\le D}
=\max\{1,(2/r)^D\}.
}
\tag{8}
\]

The witness has nonnegative \(p,u\) exponents and degree range \(0\le\deg_u\le D\), \(0\le\deg_p\le AD\). For \(D=O(N^2)\), it lies inside a fixed quadratic rectangle. Monomial shifts preserve the ratio in (8), so its placement in a coefficient window does not remedy the conditioning.

## Quadratic-window cost

Take \(D_N/N^2\to d>0\). For any fixed \(0<r<2\),

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\|\mathcal R_A\|
=d\log\frac2r>0.
}
\tag{9}
\]

This loss must be compared with the actual central-filter pressure allowance \(\kappa\ell^2/2\), or its sharper symbol rate. It cannot be absorbed into an unspecified subquadratic prefactor.

The available integer slices are even closer at the positive entropy nome radius. Let

\[
p_N=e^{-\beta/(N+1)}.
\]

For a fixed integer offset \(b-a\),

\[
\xi_b=p_N^{b-a}-1
=-\frac{\beta(b-a)}{N+1}+O(N^{-2}).
\tag{10}
\]

All offsets \(|b-a|\le B\), with \(B\) independent of \(N\), lie in a relative disk \(r_N=O(N^{-1})\). Even granting the much stronger input of the full Taylor-coefficient norm on that disk, (8) would cost

\[
\boxed{
\log\|\mathcal R_A\|
=D_N\log N+O(D_N).
}
\tag{11}
\]

A finite set of point values cannot determine an arbitrary degree-\(D_N\) polynomial at all unless enough independent data are added. Equation (11) describes the instability of a stronger hypothetical local-data model, so it is not caused merely by choosing too few sample points.

## The normal Cauchy factor is not the main loss

If the full cleared current were bounded on a genuine normal disk
\(|h|\le c/(N+1)^2\), then extracting any of its first \(m=O(N)\) normal coefficients would cost at most

\[
\left(\frac{(N+1)^2}{c}\right)^{m-1}
=\exp[O(N\log N)].
\tag{12}
\]

That is subquadratic. The highest-current theorem supplies only the value at \(h=0\) on (1), however, and (2)–(3) show that no normal-disk bound follows from those values alone.

The missing continuation mechanism is therefore concrete: it must provide off-\(tu=-p\) information, or equations that determine the transverse jets, in a norm strong enough to avoid (9)–(11). More matched highest slices do not provide that information. All currently proved terminating-current estimates remain valid; this note identifies exactly what they cannot reconstruct without additional structure.
