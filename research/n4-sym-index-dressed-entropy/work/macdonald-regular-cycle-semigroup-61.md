# Regular-cycle semigroup and analytic contraction

Date: 2026-10-27. Batch 61, from commit e96fd06. The complete cycle multiplier has an exact complex angular semigroup with total variation bounded uniformly up to the wall. For an even cycle, its regular remainder is the semigroup difference quotient at the antipodal configuration. A partition into at most \(\ell\) Hardy cones gives an exact differential representation of every normal jet.

On a polyannulus of inverse-polynomial width, the full normalized product of regular-cycle operators through \(O(N)\) normal orders has operator cost \(\exp(O(N\log N))\), with no Fourier-degree or input-partition-size cutoff. The original bounded polynomial filter has a controlled extension to such an annulus. A separate bound for the complete signed input/source on that analytic domain is still required.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. This works directly with the cycle split retained in the [full-source row proof](macdonald-complete-row-full-source-bound-57.md) and the [fixed-deficit current](macdonald-fixed-deficit-polar-reduction-50.md). There is no numerical work, old rerun, independent review, report edit, or commit.

## Complete cycle multiplier

Consider an oriented cycle of length \(\ell\), with cyclic indices \(1,\ldots,\ell\). For a balanced Laurent monomial \(U^\beta\), put
\[
\sum_{i=1}^{\ell}\beta_i=0,\qquad
B_i=\sum_{j=1}^{i}\beta_j,\qquad
M=\max_{1\le i\le\ell}B_i,
\]
where \(B_\ell=0\). The minimal nonnegative flow and its size are
\[
c_i=M-B_i,\qquad
S_C(\beta)=\sum_i c_i
=\ell M-\sum_iB_i.
\tag{1}
\]
The complete cycle functional has multiplier
\[
\mathcal P_C(s)[U^\beta]
=\frac{(-1)^{S_C}s^{S_C}}{1-(-s)^\ell}.
\tag{2}
\]
Unbalanced monomials give zero.

For even \(\ell\), the phase \((-1)^{S_C}\) is alternating-cycle evaluation, followed by the center constant term. Denote that functional by \(\mathcal D_C\). The exact regular remainder is
\[
\mathcal P_C(s)
=\frac{\mathcal D_C}{1-s^\ell}+\mathcal H_C(s),
\qquad
\mathcal H_C(s)[U^\beta]
=(-1)^{S_C}\frac{s^{S_C}-1}{1-s^\ell}.
\tag{3}
\]
In particular,
\[
\mathcal H_C(1)[U^\beta]
=-(-1)^{S_C}\frac{S_C}{\ell}.
\tag{4}
\]
This multiplier is unbounded on unrestricted bounded torus functions.

## A uniformly bounded complex angular semigroup

Work on the quotient torus, or equivalently first average over the common center. Define \(\mathcal E_{\ell,s}\), \(0<s<1\), by the balanced Fourier multiplier
\[
\mathcal E_{\ell,s}(U^\beta)=s^{S_C(\beta)}U^\beta.
\]
It has the exact real-angle integral
\[
\boxed{
(\mathcal E_{\ell,s}F)(\phi)
=
(1-s^\ell)
\int_{\mathbb T^\ell}
F(\phi+\vartheta)
\prod_{i=1}^{\ell}
\frac1{1-se^{i(\vartheta_i-\vartheta_{i+1})}}
\,\frac{d\vartheta}{(2\pi)^\ell}.
}
\tag{5}
\]
The Fourier equations in this integral are precisely the cycle flow equations. Its kernel has mass one. On the balanced subspace,
\[
\mathcal E_{\ell,s}\mathcal E_{\ell,t}
=\mathcal E_{\ell,st}.
\tag{6}
\]
The parameter \(s=e^{-\tau}\) therefore gives an additive semigroup in \(\tau\).

For \(\ell\ge2\), its total variation satisfies
\[
\boxed{
\|\mathcal E_{\ell,s}\|_{C^0\to C^0}
\le \|\mu_{\ell,s}\|_{\mathrm{TV}}
\le (C\ell)^\ell,
\qquad 0<s<1.
}
\tag{7}
\]
To prove this, let
\[
g_s(\vartheta)=|1-se^{i\vartheta}|^{-1}.
\]
The absolute integral in (5) is
\[
(1-s^\ell)(g_s^{*\ell})(0).
\]
With \(q=\ell/(\ell-1)\), Young's convolution inequality gives
\[
(g_s^{*\ell})(0)\le \|g_s\|_q^\ell.
\]
For \(s\ge1/2\), comparison with
\(((1-s)^2+c\vartheta^2)^{-1/2}\) gives
\[
\|g_s\|_q^q
\le C\ell(1-s)^{-1/(\ell-1)}.
\]
Thus \(\|g_s\|_q^\ell\le(C\ell)^{\ell-1}/(1-s)\), and
\(1-s^\ell\le\ell(1-s)\). For \(s\le1/2\), the bound is immediate.

This semigroup is generally complex, not positive. For
\(\beta=(1,0,\ldots,0,-1)\),
\[
S_C(\beta)=1,\qquad S_C(-\beta)=\ell-1.
\tag{8}
\]
When \(\ell>2\), its Fourier multipliers fail the conjugate symmetry required of a real positive measure. In contrast, they have modulus at most one, so \(\mathcal E_{\ell,s}\) is an \(L^2\) contraction on the balanced torus.

For even cycles, (3) is exactly the difference quotient
\[
\mathcal H_C(s)F
=
\frac{(\mathcal E_{\ell,s}F)(\phi_{\rm alt})
      -F(\phi_{\rm alt})}{1-s^\ell},
\tag{9}
\]
with the center average understood. Equation (7) controls the semigroup, but the difference quotient in (9) still requires regularity of the insertion.

## Two-cycle Poisson formula and the bounded-filter obstruction

At \(\ell=2\), the quotient has one angular variable and \(S_C(n)=|n|\). The kernel in (5) is the ordinary Poisson kernel:
\[
P_s(\vartheta)
=\frac{1-s^2}{1-2s\cos\vartheta+s^2}.
\]
For the balanced function \(g\),
\[
\boxed{
\mathcal H_2(s)g
=\int_{-\pi}^{\pi}
\frac{g(\pi+\vartheta)-g(\pi)}
{1-2s\cos\vartheta+s^2}\,
\frac{d\vartheta}{2\pi}.
}
\tag{10}
\]
Its wall value is the principal-value expression
\[
\mathcal H_2(1)g
=\operatorname{PV}\int
\frac{g(\pi+\vartheta)-g(\pi)}
{4\sin^2(\vartheta/2)}\,\frac{d\vartheta}{2\pi}
=-\frac12|D|g(\pi).
\tag{11}
\]
For smooth \(g\), replacing the numerator by
\(\{g(\pi+\vartheta)+g(\pi-\vartheta)-2g(\pi)\}/2\)
makes the cancellation explicit.

The original polynomial-filter class already detects the unboundedness on \(C^0\). At rank two,
\[
X_2=2+2\cos\vartheta,\qquad
f_K(X)=T_K((X-2)/2).
\]
Then \(\sup_{0\le X\le4}|f_K(X)|\le1\), while
\[
\boxed{
\mathcal H_2(1)[f_K(X_2)]
=-\frac12(-1)^K K.
}
\tag{12}
\]
Consequently, no finite real-torus measure of degree-independent total variation represents the wall remainder on all bounded original filters. This does not obstruct polynomial dependence on their prescribed degree, or a bound using an analytic norm.

## Exact Hardy-cone decomposition

The maximum in (1) has a simple finite resolution. Choose the first index \(k\) where \(B_k=M\). On its half-open cone,
\[
c_k=0,\qquad
c_i\ge1\ (i<k),\qquad
c_i\ge0\ (i>k).
\tag{13}
\]
These \(\ell\) cones partition the balanced Fourier lattice.

Use the independent edge ratios
\[
z_i=U_{i+1}/U_i,\qquad i\ne k,
\]
with \(U_{k+1}\) as the center. On this cone,
\[
U^\beta=\prod_{i\ne k}z_i^{c_i},
\qquad S_C=\sum_{i\ne k}c_i.
\]
Let \(G_k(z)\) be the center average of \(F\) in these coordinates, and let \(G_k^+\) be its product Hardy projection onto the inequalities (13). Each coordinate projection keeps exponents at least zero or at least one, as indicated.

The complete cycle identities are
\[
\boxed{
\mathcal P_C(s)F
=\frac{\sum_{k=1}^{\ell}G_k^+(-s,\ldots,-s)}
{1-(-s)^\ell},
}
\tag{14}
\]
and, for even \(\ell\),
\[
\boxed{
\mathcal H_C(s)F
=\frac{\sum_{k=1}^{\ell}
\{G_k^+(-s,\ldots,-s)-G_k^+(-1,\ldots,-1)\}}
{1-s^\ell}.
}
\tag{15}
\]
All cuts give the same alternating configuration at the boundary when \(\ell\) is even. For an odd cycle the boundary configurations depend on the cut; (14) retains them.

With \(s=e^{-\tau}\), let
\[
\mathscr D_k=\sum_{i\ne k}z_i\partial_{z_i}.
\]
The regular remainder is equivalently
\[
-\frac{\tau}{1-e^{-\ell\tau}}
\sum_{k=1}^{\ell}
\left[
\mathscr D_k
\int_0^1e^{-v\tau\mathscr D_k}G_k^+\,dv
\right]_{z_i=-1}.
\tag{16}
\]
This is the requested finite sum of cone projections and first-order operators. Each coefficient \([h^j]\), with \(h=1-s^2\), is a polynomial of degree at most \(j+1\) in \(\mathscr D_k\). For example, its monomial multipliers start as
\[
-\frac{S_C}{\ell}
+h\,\frac{S_C(S_C-\ell)}{4\ell}+O(h^2),
\tag{17}
\]
followed by the alternating phase. No degree cutoff enters (14)–(17).

## Analytic operator bound without a size cutoff

Let
\[
\mathbb A_\delta^N
=\{U:e^{-\delta}<|U_i|<e^\delta\},
\qquad 0<\delta\le1,
\]
and let \(F\) be holomorphic and bounded there. In the cut-\(k\) coordinates, choose each Cauchy integration circle at radius
\[
e^\varepsilon,\qquad \varepsilon=\frac{\delta}{8\ell}.
\]
Reconstructing the \(U_i\) from the edge ratios moves each original radius by less than \(\delta/4\). Thus the original analytic supremum controls every center and Hardy integral.

For one coordinate, the Hardy projection has kernel
\[
\frac{(z/\zeta)^\epsilon}{1-z/\zeta},
\qquad \epsilon\in\{0,1\}.
\]
When \(|z|\le e^{\varepsilon/4}\), its angular \(L^1\) norm is at most
\[
C\log(2+\ell/\delta).
\]
The product projection therefore costs that quantity to the power \(\ell-1\). Cauchy's estimate in the common radial variable bounds one derivative by an additional \(C/\varepsilon\). Division by \(1-s^\ell\) in (15) cancels the small radial displacement and supplies \(1/\ell\).

There are absolute constants \(c,C>0\) such that the regular even-cycle operator is analytic on \(|h|\le c\delta/\ell\), with
\[
\boxed{
\|\mathcal H_C(h)F\|
\le
\frac{C\ell}{\delta}
\bigl[C\log(2+\ell/\delta)\bigr]^{\ell-1}
\|F\|_{\mathbb A_\delta^N}.
}
\tag{18}
\]
For an odd cycle, its complete regular operator \(\mathcal P_C(h)\) obeys the same bound without \(\delta^{-1}\). The factor \(\ell\) counts the cuts. These inequalities also provide finite complex-measure representations on the indicated displaced angular contours.

Now take disjoint cycles covering at most \(N\) letters. Let \(e\) be the number of regular even-cycle remainders, and let \(\mathcal R_\sigma(h)\) be their product with the complete odd-cycle operators. Choose
\[
\rho=\frac{c\delta}{N+1}.
\]
For an insertion analytic also in \(|h|\le\rho\), simultaneous application of the contour formulas gives
\[
\boxed{
\begin{aligned}
\sum_{j=0}^{J}
\|[h^j]\mathcal R_\sigma(h)F(h)\|
\le{}&(J+1)\rho^{-J}
\left(\frac C\delta\right)^e\\
&\times
\bigl[C\log(2+N/\delta)\bigr]^N
\|F\|_{\mathbb A_\delta^N,\ |h|\le\rho}.
\end{aligned}
}
\tag{19}
\]
The product of cycle lengths is at most exponential in \(N\), and has been absorbed into \(C^N\).

The normalized signed permutation sum carries \(1/N!\), so its \(N!\) terms introduce no additional factorial cost. The scalar \((-s)^{-N(N-1)/2}\) is bounded by \(\exp(CN\delta)\) on this normal circle and is likewise absorbed. Hence (19) applies, at the same stated order, to the full regular Cauchy-cycle operator.

In particular, for \(\delta^{-1}\le(N+2)^A\) and \(J\le LN\),
\[
\boxed{
\log\|\text{regular-cycle jet operator}\|
\le C_{A,L}N\log(N+2).
}
\tag{20}
\]
This is an operator estimate on an analytic class, before estimating the complete insertion. It permits infinite Fourier support and does not reintroduce a finite input-size cutoff.

## The original filter on the analytic domain

The filter extension can be controlled from its original interval bound. Suppose
\[
\deg f\le K,\qquad
\sup_{0\le X\le N^2}|f(X)|\le1.
\]
For \(U_i=e^{t_i+i\phi_i}\), \(|t_i|\le\delta\), put
\(E=\operatorname{diag}(e^{t_i})\) and \(z_i=e^{i\phi_i}\). Then
\[
X_N(U)=z^*E^{-1}\mathbf1\mathbf1^T Ez.
\]
The rank-one matrix \(E^{-1}\mathbf1\mathbf1^TE\) has eigenvalues \(N,0,\ldots,0\), and its nonzero singular value is
\[
\|E^{-1}\mathbf1\|\,\|E\mathbf1\|
\le N\cosh(2\delta).
\]
The last inequality follows by bounding the sum of the two mean squares by \(2\cosh(2\delta)\).

A two-dimensional rank-one numerical-range calculation therefore places \(X_N/N^2\) in the ellipse with foci \(0,1\), major semiaxis \(\cosh(2\delta)/2\), and minor semiaxis \(\sinh(2\delta)/2\). Applying the Joukowski map to the polynomial \(f(N^2t)\), the maximum principle gives
\[
\boxed{
\|f(X_N)\|_{\mathbb A_\delta^N}
\le e^{2K\delta}.
}
\tag{21}
\]
Indeed, after mapping the interval to \([-1,1]\), the function
\(w^{-K}g((w+w^{-1})/2)\) is analytic outside the unit disk, including infinity, and has boundary modulus at most one.

Taking \(\delta=c/(K+1)\) keeps (21) bounded by an absolute constant. If \(K=O(N^2)\), this is an inverse-polynomial annulus, so (20) applies to the literal original filter through all prescribed normal jets. No replacement by a fixed-degree filter or a Fourier truncation is involved.

## Full signed insertion and remaining norm

The formulas above act on the complete insertion. They do not require expanding the signed input-length polynomial or the physical source into separate absolute monomials. In particular, one may retain
\[
F(h,U)=f(X_N(U))\,
\mathcal L_{N,\le R}(U;x/p,x^{-1})\,
\mathcal S^G(U),
\]
or the corresponding complete signed input, wherever this function is holomorphic on the stated domain. The original \(z\)-source degree, physical \(SU\) scalar, and scalar-residue weights are unchanged.

Equation (20) shows that the regular-cycle operator itself adds only \(\exp(O(N\log N))\) on an inverse-polynomial analytic neighborhood. Equation (21) controls the original filter there. A bound for the complete signed input/source in the remaining analytic supremum is not proved by either statement. Its physical gauge poles and its required nome/source coefficient radii must still be retained when choosing that neighborhood.

The real semigroup bound (7) and the exact cone formula provide two concrete ways to keep the signed insertion together. The obstruction (12) shows why a derivative-free, degree-independent \(C^0\) estimate of the wall remainder cannot substitute for this missing analytic control.
