# Independent flavor completion and paired block pressure

Date: 2026-10-27. Batch 64, from `74733d0`. Restoring independent flavor does not give a coefficientwise extension of the finite charged coalgebra in its existing nome and normal topology. Already at rank two, the first physical flavor tangent is a convergent positive-nome insertion whose charged jet has an infinite contribution to its constant nome coefficient. Its natural Abel sum creates a normal pole from individually normal-holomorphic modes. Thus the finite-insertion statement that a charged jet adds no normal pole cannot be used after this source completion.

The restored defect also survives the exact Pfaffian cancellation inside a fully paired reciprocal block. Its highest normal coefficient has a positive quadratic coefficient rate for the literal unmarked diffuse filter, in both the unitary and special-unitary normalizations. Any cancellation of that contribution must involve other completed terms. These are precise obstructions to a termwise extension of the closed terminating-slice theorem; they do not prove noncancellation in the full index or an entropy mismatch.

The [entry](../ENTRY.md) was read in full afresh, and the style-markdown skill is used. The input is the [exact independent-flavor defect](macdonald-independent-flavor-chain-pressure-63.md), the [finite charged coalgebra](macdonald-charged-jet-convolution-62.md), and the [completed terminating-slice bound](macdonald-full-flag-quadratic-bound-63.md). One analytical child supplied the paired product calculation below. No numerical calculation, old rerun, independent review, report edit, or commit was used.

## Full source retained before specialization

Use the original physical coordinates \((t_{\rm orig},u,z,p)\), and put

\[
x=pt_{\rm orig},\qquad u=p^2v,\qquad q_0=xz,\qquad q=vq_0.
\tag{1}
\]

The difference of the full physical letters from the terminating value \(v=1\) is

\[
\Delta f_n(v)
=\frac{(1-t_{\rm orig}^n)(1-z^n)}{1-p^n}
\frac{(p^{2n}-q_0^n)(v^n-1)}
{(1-q_0^n)(1-q_0^nv^n)}.
\tag{2}
\]

With \(\chi_n^U=p_n(Z)p_{-n}(Z)\) and \(\chi_n^{SU}=\chi_n^U-1\), define

\[
\mathcal D_N^G(v;Z)
=\exp\!\left(\sum_{n\ge1}\frac{\Delta f_n(v)}n\chi_n^G(Z)\right).
\tag{3}
\]

Multiplication by (3) restores the entire physical integrand from its terminating slice, with the same original filter. The changed second nome \(q=vq_0\) is retained. Equivalently,

\[
\mathcal D_N^{SU}=\mathcal D_N^U/d,
\qquad
d=\exp\!\left(\sum_{n\ge1}\frac{\Delta f_n(v)}n\right),
\tag{4}
\]

so there is one full-rank abelian quotient. No blockwise quotient is introduced. Equations (2)--(4) are identities of the physical integrands and their analytic continuations; they do not by themselves authorize commuting an infinite source completion with every finite charged-jet operator.

The following calculations use the coefficient \(z^0\) and an actual independent-flavor tangent or coefficient of (3). They do not redefine the full source by holding its second nome fixed.

## First flavor tangent at rank two

At \(z=0\), differentiating (3) at \(v=1\) gives

\[
\left.\partial_v\mathcal D_N^G\right|_{v=1,z=0}
=\sum_{n\ge1}a_n(x,p)\chi_n^G,
\qquad
a_n(x,p)=\frac{p^{2n}-x^np^n}{1-p^n}.
\tag{5}
\]

This is a well-defined positive-nome series: the \(n\)-th term has nome valuation \(n\). It is not a finite Laurent insertion at this fixed flavor order.

For the rank-two ordered singleton cut, write

\[
\Psi(r;x,p)=\sum_{q\ge0}\psi_q(x,p)r^q
=\frac{(1-r)^2(1-r/p)(1-pr)}
{(1-xr)(1-r/x)(1-xr/p)(1-pr/x)}.
\tag{6}
\]

Every \(\psi_q\) has nome support in \([-q,q]\). Its lowest coefficient is

\[
[p^{-q}]\psi_q=(x-1)x^{q-1},\qquad q\ge1.
\tag{7}
\]

Indeed, this coefficient comes from \((1-r/p)/(1-xr/p)\); all other factors contribute their constant term. Since

\[
\chi_n^U=2+(Z_1/Z_2)^n+(Z_2/Z_1)^n,
\]

the exact finite jet satisfies

\[
\operatorname{Jet}_{1,1}\chi_n^U=2+\psi_n,
\qquad
\operatorname{Jet}_{1,1}\chi_n^{SU}=1+\psi_n.
\tag{8}
\]

Let \(A_M^G=\sum_{n=1}^M a_n\chi_n^G\). The constant terms in (8) have no nome-degree-zero contribution after multiplication by \(a_n\). Only its leading term \(-x^np^n\) and (7) contribute. Therefore, for either group,

\[
\boxed{
[p^0]\operatorname{Jet}_{1,1}A_M^G
=-(x-1)\sum_{n=1}^M x^{2n-1}
=\frac{x(1-x^{2M})}{1+x}.
}
\tag{9}
\]

Every finite expression in (9) is a polynomial in \(x\), hence normal-holomorphic at \(x=-1\). Its value there is \(-2M\).

## Noncontinuity and a new normal pole

The sequence \(A_M^G\) converges in the positive-nome topology: each additional mode begins in a strictly higher power of \(p\). Its images under the finite jet are not Cauchy in that topology, because their constant nome coefficients keep changing by the nonzero quantity \(-(x-1)x^{2M-1}\). Thus this charged-jet operator has no continuous extension from finite insertions to this positive-nome completion with coefficients in \(\mathbb Q(x)\).

The failure also affects the normal filtration. An Abel weight \(\xi^n\) gives, in its convergent region,

\[
\boxed{
[p^0]\operatorname{Jet}_{1,1}
\sum_{n\ge1}\xi^na_n\chi_n^G
=-\frac{(x-1)x\xi}{1-\xi x^2}.
}
\tag{10}
\]

Taking \(\xi\to1\) with \(|x|<1\), then continuing the resulting function, yields

\[
\frac{x}{1+x}
=-\frac2h+O(1),
\qquad x=-\sqrt{1-h},\qquad h=1-x^2.
\tag{11}
\]

The new pole in (11) is generated by infinitely many normal-regular modes. More explicitly, the denominator in (10) is \(1-\xi+\xi h\); its pole approaches the normal wall as the source completion is removed.

This is a calculation on an allowed unchanged filter, \(f\equiv1\), sufficient to rule out a uniform extension on the full bounded-filter class. The same obstruction holds for the special-unitary tangent because the subtraction of one in \(\chi_n^{SU}\) has strictly positive nome degree here. The complete physical scalar remains external once; it does not repair the noncontinuity of the internal charged operator.

Equation (11) is an explicit Abel completion of the displayed operator coefficient, not a new prescription for the full inherited index. It establishes that analytic source completion must be specified and performed before using the old normal-pole filtration. It does not prove that a properly completed reciprocal/source assembly is impossible.

## Exact zero-source product

There is also a useful product form for the actual coefficient \(z^0\). With \(r_{ab}=Z_a/Z_b\), write \((a;p)_\infty=\prod_{j\ge0}(1-ap^j)\). At \(u=z=0\), the restoration factor is

\[
\boxed{
\mathcal D_0^U(Z)
=\prod_{a,b}\frac{(p^2r_{ab};p)_\infty}{(xpr_{ab};p)_\infty}.
}
\tag{12}
\]

Indeed, its logarithm is \(\sum_{n\ge1}((xp)^n-p^{2n})\chi_n^U/[n(1-p^n)]\). Restoring arbitrary independent \(u\), still at \(z^0\), gives the exact identity

\[
\mathcal D^U(u;Z)
=\mathcal D_0^U(Z)
\prod_{a,b}\frac{(xu r_{ab}/p;p)_\infty}{(u r_{ab};p)_\infty}.
\tag{13}
\]

These formulas resum the positive-nome base rather than treating it as a finite insertion. At \(u=0\), its individual coefficient of any fixed positive nome degree is a finite Laurent polynomial. Thus its insertion into a single reciprocal block with only positive-nome input is locally finite, even though the cross-flag operation in (9) is not.

## Paired block retains the defect

Let \(N=2m\) and restrict to the antipodal alphabet

\[
Z=(Y_1,-Y_1,\ldots,Y_m,-Y_m),
\qquad w_{ij}=(Y_i/Y_j)^2.
\]

The four sign combinations in each pair give

\[
\mathcal D_0^U\big|_{\rm pair}
=\prod_{i,j}
\left[\frac{(p^4w_{ij};p^2)_\infty}
{(x^2p^2w_{ij};p^2)_\infty}\right]^2.
\tag{14}
\]

At \(h=0\), this telescopes, and (13) gives

\[
\boxed{
\mathcal D^U(u)\big|_{{\rm pair},h=0}
=\prod_{i,j}
\left[\frac{1-u^2w_{ij}/p^2}{1-p^2w_{ij}}\right]^2.
}
\tag{15}
\]

The reciprocal block kernel \(\mathcal K^+=D_p/D_{p/x}\) restricts to

\[
\mathcal K^+\big|_{\rm pair}
=\prod_{i,j}
\left[\frac{1-p^2w_{ij}}{1-p^2w_{ij}/x^2}\right]^2,
\qquad
\mathcal K^+\big|_{{\rm pair},h=0}=1.
\tag{16}
\]

Thus the determinant cancellation used on the terminating slice does not remove (15). For \(W\) the multiset containing two copies of every \(w_{ij}\), its even flavor coefficients are exactly

\[
[u^{2s}]\mathcal D^U\big|_{{\rm pair},h=0}
=(-1)^sp^{-2s}e_s(W)
\prod_{i,j}(1-p^2w_{ij})^{-2},
\tag{17}
\]

and the odd coefficients vanish. The numerator \(e_s(W)\) has nonnegative gauge coefficients. In particular the \(u^0z^0\) coefficient is a dense positive denominator, rather than a positive normal-order defect.

## Actual reciprocal-block coefficient rate

The exact maximal-pair projector for the continued one-boson block gives

\[
\boxed{
[h^{-m}]\mathcal H_{2m,x^{-1}}
\left[f(X_N)\mathcal D_0^U\mathcal K^+\right]
=\frac{(-1)^m f(0)}{2^m m!}
\operatorname{CT}_{Y}\prod_{i,j}(1-p^2w_{ij})^{-2}.
}
\tag{18}
\]

This coefficient extraction is legitimate in the single block: the positive-nome expansion is locally finite there. The filter has been retained before projection, which evaluates it at \(X_N=0\). The original unmarked diffuse filter has \(f(0)=1\); a central filter with \(f(0)=0\) removes this particular highest coefficient.

Put \(E=m(m-1)/2\). Choose any \(r\) unordered pairs of distinct centers. In one of the two copies of each corresponding directed denominator, select exponent one in both directions, and select exponent zero elsewhere. Every such selection contributes \(p^{4r}\) and has balanced gauge charge. Positivity therefore proves

\[
\boxed{
[p^{4r}]\operatorname{CT}_{Y}
\prod_{i,j}(1-p^2w_{ij})^{-2}
\ge\binom Er,\qquad 0\le r\le E.
}
\tag{19}
\]

For \(r=\lfloor\beta E\rfloor\), \(0<\beta<1\), this has logarithmic lower rate \(H(\beta)/8\) per \(N^2\), where \(H(\beta)=-\beta\log\beta-(1-\beta)\log(1-\beta)>0\). The factor \(2^m m!\) has only \(O(N\log N)\) logarithmic cost. Multiplication by the original unitary scalar and reciprocal factor shifts the physical nome degree to \(N^2+4r\), with no change to this rate. For every fixed window constant \(L>1\), sufficiently small fixed \(\beta>0\) places that degree in \([0,LN^2]\).

For \(SU\), retain the full quotient (4) once. At \(u=z=0,h=0\), its additional inverse scalar is

\[
d_0^{-1}=\frac{(-p;p)_\infty}{(p^2;p)_\infty}.
\tag{20}
\]

Every coefficient of (20) is nonnegative and its constant coefficient is one. The original terminating-slice special-unitary scalar has wall value

\[
2p^{N^2-1}\frac{1+p}{1-p}.
\tag{21}
\]

Consequently the same lower rate survives in the actual full-rank reciprocal \(SU\) block, at physical nome degree \(N^2-1+4r\), with the same literal diffuse filter. No abelian factor has been assigned to an individual pair or center.

## Consequence for a restored assembly

The source identity (3) remains exact with all physical variables and the original filter. What fails is the shortcut of applying the finite charged coproduct coefficientwise in the restored flavor while retaining its old normal-pole and finite-band conclusions. Equations (9)--(11) give the failure at the first flavor tangent; equations (18)--(21) show that the within-block determinant cancellation is also insufficient for a subquadratic restored estimate.

The complementary [same-rank Ward calculation](macdonald-independent-flavor-ward-obstruction-64.md) identifies a new bulk term when the independent-flavor density is shifted. The present calculation identifies a source-completion issue in the charged-jet representation. These are complementary obstructions; an identity equating their correction operators has not been proved. A viable restored assembly must specify its analytic completion and retain the resulting normal poles and bulk contribution before estimating the signed sum.

No assertion is made that the positive reciprocal-block coefficient survives that signed sum. The exact Macdonald-face aggregate already demonstrates that large captured contributions can cancel. The new finite endpoint is the explicit obstruction to transporting the terminating-slice normal filtration, together with a positive-rate coefficient in a single fully paired reciprocal block after the genuine flavor and \(SU\) restoration. Controlling their cancellation in the complete independent-source current remains open.
