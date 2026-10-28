# Scalar continuation of the normalized insertion family

Date: 2026-10-28. Status: analytic polynomial-degree and continuation theorem; the original entropy proposition remains unresolved. The entry was read in full. This note uses the recorded scalar harmonic-factorization input and the negative-real Hall–Littlewood contraction, with their stated evidence status; no independent review or numerical computation was performed.

## Result

For the exact inserted head integral \(\mathcal W_{N,M,\lambda}\) defined in [the signed remainder reduction](signed-remainder.md), scalar normalization removes every scalar pole at each fixed transverse coefficient. If \(H=b+c+d\) and \(L=|\lambda|\), then

\[
\boxed{
\deg_x\left[D_N(x)[u^bv^cp^d]
\mathcal W_{N,M,\lambda}(x,u,v,p;w)\right]
\le NH+\min(b,c)+(N-1)L,
}
\tag{1}
\]

where \(D_N(x)=\prod_{j=2}^N(1-x^j)\). This holds for any head cutoff \(M\), every insertion partition \(\lambda\), and an independent marker \(w\) attached once per head-source occurrence. The homogeneous transverse coefficient therefore has degree at most

\[
(N+1)H+(N-1)|\lambda|.
\tag{2}
\]

For \(|\lambda|\le L_0N^2\), the normalized inserted family consequently extends to an exterior scalar disk \(|x|\le e^{c/N}\), with a uniform bound \(\exp[(A+cL_0)N^2+O(N\log N)]\). Combining that exterior bound with the exact negative-real activity contraction proves uniform subquadratic pressure on scalar arcs of width \(o(1/N)\). Head-source order at least \(\varepsilon N^2\) is exponentially suppressed on a sufficiently small arc of width \(\delta_\varepsilon/N\), uniformly over the entire insertion family. No factorial loss in the insertion length is incurred.

## Inserted integral

Use \(n=N^2\), \(q=xuv/p\), and

\[
\chi_m(U)=\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1,
\quad
g_m=(1-x^m)h_m,
\]
\[
h_m=
\frac{u^m+v^m-u^mv^m-p^m-q^m+p^mq^m}
{(1-p^m)(1-q^m)}.
\]

For \(\lambda=(1^{\nu_1}2^{\nu_2}\cdots)\), define

\[
A_{N,\lambda}(U)
=\prod_m\left(\frac{\chi_m(U)}{n-1}\right)^{\nu_m},
\qquad
L=|\lambda|=\sum_m m\nu_m,
\]
\[
\mathcal W_{N,M,\lambda}(x,u,v,p;w)
=\int_{SU(N)}dU\,
\exp\left(\sum_{m\ge1}\frac{x^m}{m}\chi_m(U)\right)
\exp\left(w\sum_{m<M}\frac{g_m}{m}\chi_m(U)\right)
A_{N,\lambda}(U).
\tag{3}
\]

The full SU subtraction occurs both in the scalar reference and in every source or insertion character. The marker does not undergo an Adams substitution. The insertion is independent of all fugacities, and \(|A_{N,\lambda}|\le1\) on the original unitary integration cycle.

## Harmonic numerator degree

Let \(\mathfrak g=\mathfrak{sl}_N\), and let \(V\) be a finite-dimensional virtual representation whose irreducible constituents occur in \(\mathfrak g^{\otimes k}\). The scalar covariant identity is

\[
\int_{SU(N)}dU\,\operatorname{PE}[x\chi_{\mathfrak g}(U)]
\chi_V(U)
=\frac{B_V(x)}{D_N(x)},
\tag{4}
\]

where \(B_V\) is a polynomial and

\[
\deg B_V\le k(N-1).
\tag{5}
\]

This is the scalar-module factorization used in the pinned old unit, with the harmonic degree argument in [scalar-degree.md](../../n4-sym-index-dressed-entropy/work/scalar-degree.md). Its algebraic basis is separation of the adjoint polynomial ring into invariants and harmonics. The invariant degrees are \(2,\ldots,N\). For an irreducible constituent of highest weight \(\mu\), the harmonic multiplicity polynomial has degree at most \(\operatorname{ht}\mu\), as follows from the Hesselink/Kostant positive-root partition formula recorded there. A constituent of \(\mathfrak g^{\otimes k}\) has \(\mu\preceq k\theta\), with \(\theta\) the highest root, and \(\operatorname{ht}\theta=N-1\). This gives (5). Dualizing the representation does not change this height in type A.

The Adams character \(\chi_m(U)=\psi_m\chi_{\mathfrak g}(U)\) is a virtual constituent of \(\mathfrak g^{\otimes m}\). Indeed, the Frobenius identity

\[
p_m=\sum_{j=0}^{m-1}(-1)^j
s_{(m-j,1^j)}
\tag{6}
\]

expresses it as a signed sum of Schur functors of tensor degree \(m\). It follows that the insertion \(A_{N,\lambda}\), apart from its scalar normalization, has tensor degree at most \(L\).

Expand the head-source exponential in (3), and inspect a term contributing to the original transverse charge \((b,c,d)\). Temporarily keep \(p,q\) independent. Every monomial in \(g_m\) has the form

\[
x^{\delta m}u^ev^fp^rq^s,
\qquad
\delta\in\{0,1\},\quad e,f,r,s\ge0,
\quad e+f+r+s\ge m.
\tag{7}
\]

For the source modes in this term, let \(T\) be their total Adams index and \(S\) their total \(q\)-exponent. After imposing \(q=xuv/p\),

\[
T\le H=b+c+d,
\qquad S\le\min(b,c),
\]

and the intrinsic scalar degree is at most \(T+S\). The virtual representation carried by the source and the insertion has tensor degree at most \(T+L\). Equations (4)–(5) therefore bound its scalar numerator degree by

\[
T+S+(N-1)(T+L)
\le NH+\min(b,c)+(N-1)L.
\]

At fixed transverse charge there are finitely many such terms. The factors \(w^r/r!\), signs, and normalization of \(A_{N,\lambda}\) do not change degree. Summing gives (1), including polynomiality. Since \(b,c\le H\) on the physical transverse support, (2) follows.

The cutoff \(M\) removes some source terms but does not alter any part of this degree argument. In particular, (1) is not restricted to a full Adams-complete physical source.

## Uniform negative-real bound

Fix a compact transverse polydisk \(\Omega\) as in [the negative-real activity domain](extensive-trace.md), with constants \(T<1\), a summable sequence \(a_m\), and \(w_0>1\) such that

\[
|u|,|v|,|p|,|uv/p|\le T,
\qquad
|h_m(x,u,v,p)|\le a_m
\quad(-1<x<0),
\]
\[
w_0\sup_m a_m<1.
\tag{8}
\]

There is a constant \(B\), depending only on this domain and \(w_0\), for which

\[
\boxed{
|D_N(x)\mathcal W_{N,M,\lambda}(x,u,v,p;w)|
\le B
\quad(-1<x<0,\ |w|\le w_0),
}
\tag{9}
\]

uniformly in \(N,M,\lambda\).

Here is a direct deduction from the established contraction. The scalar measure in (3) is positive for real \(-1<x<0\). Write \(Y_m=|\operatorname{Tr}U^m|^2\), and put \(b_m=|w h_m|\mathbf1_{m<M}\). Since \(1-x^m>0\),

\[
\left|e^{w\sum_{m<M}g_m\chi_m/m}A_{N,\lambda}\right|
\le\exp\left(\sum_m\frac{(1-x^m)b_m}{m}(Y_m+1)\right).
\tag{10}
\]

The positive-activity integral with source \((1-x^m)b_m\chi_m\) is represented by the Hall–Littlewood trace. The bound \(0\le C_N(x)\le2I\) from the negative-real theorem gives

\[
D_N(x)\int dU\,e^{S_N}
e^{\sum_m(1-x^m)b_m\chi_m/m}
\le2e^{-G_b}\prod_m(1-b_m)^{-1},
\]

where \(G_b=\sum_m(1-x^m)b_m/m\). The extra \(+1\) in (10), compared with \(\chi_m=Y_m-1\), multiplies this by \(e^{2G_b}\). Thus one may take

\[
B=2\exp\left(2w_0\sum_m\frac{a_m}{m}\right)
\prod_m(1-w_0a_m)^{-1}<\infty.
\tag{11}
\]

This special activity-domain estimate is uniform for bounded insertions because it uses the exact positive scalar reference and the finite-rank activity contraction. It does not assert a similar comparison on a general complex scalar phase or the entire transverse torus.

## Exterior continuation

Put

\[
s_0=T^{-1/2},\qquad T_1=\sqrt T,\qquad
c=\tfrac14\log(1/T),\qquad
\rho_N=e^{-1/n},\qquad R_N=e^{c/N},
\]
\[
A=12w_0\sum_{m\ge1}
\frac{T_1^m}{m(1-T_1^m)^2}<\infty.
\tag{12}
\]

Let \(P_{N,M,\lambda}=D_N\mathcal W_{N,M,\lambda}\), and let \([P]_H\) be the coefficient of \(s^H\) after scaling \((u,v,p)\mapsto(su,sv,sp)\). This also scales \(q\) by \(s\).

On \(|x|=\rho_N\), \(|s|=s_0\), the scalar reference and the full regular-source majorant give

\[
|P_{N,M,\lambda}(x,su,sv,sp;w)|
\le(4n)^N e^{An}
\qquad(|w|\le w_0).
\tag{13}
\]

The bound is uniform in the insertion, because \(|A_{N,\lambda}|\le1\) on the integration cycle. It is used only as a coarse outer bound. Cauchy's formula in \(s\) gives

\[
\sup_{|x|=\rho_N}|[P]_H(x)|
\le(4n)^N e^{An}s_0^{-H}.
\]

Polynomial growth from radius \(\rho_N\) to \(R_N\), using (2), yields

\[
\sup_{|x|\le R_N}|[P]_H(x)|
\le(4n)^N e^{An}
(R_N/\rho_N)^{(N-1)L}
\left[\frac{(R_N/\rho_N)^{N+1}}{s_0}\right]^H.
\tag{14}
\]

The bracket tends to \(e^{-c}<1\), and for all sufficiently large ranks it is at most \(e^{-c/2}\). The complete transverse expansion consequently converges normally on \(|x|\le R_N\). It agrees with the original integral where \(|x|<1\), and proves

\[
\boxed{
\log\sup_{\substack{|x|\le e^{c/N},\ |w|\le w_0\\
(u,v,p)\in\Omega}}
|P_{N,M,\lambda}|
\le An+(c+N^{-1})|\lambda|+O_{T,w_0}(N\log N).
}
\tag{15}
\]

In particular, for \(|\lambda|\le L_0n\), the right side is \((A+cL_0)n+O_{T,w_0,L_0}(N\log N)\), uniformly over every allowed insertion and every head cutoff. Only the scalar-normalized function is continued across the unit circle. No unnormalized gauge contour is pushed through scalar poles.

## Shrinking arc theorem

Apply the slit-disk argument from [nonreal-trace.md](nonreal-trace.md) to \(P_{N,M,\lambda}\), using the constant bound (9) on the real slit and (15) on the outer circle. Explicitly, set

\[
d_N=\frac c{2N},\qquad z=\frac{x+1}{d_N}.
\]

The disk \(|x+1|<d_N\) lies in the exterior analytic domain. Its slit \([-1,-1+d_N)\) is controlled by (9), including the endpoint by continuity. The harmonic measure \(\omega(z)\) of the circular boundary satisfies

\[
\omega(z)\le2\sqrt{|z|}\qquad(|z|\le1/4).
\]

The two-constants principle therefore gives

\[
\log|P_{N,M,\lambda}(x;w)|
\le\log B+omega(z)
\left[(A+cL_0)n+O(N\log N)\right]
\tag{16}
\]

uniformly for \(|\lambda|\le L_0n\). Return to

\[
x=-e^{-\tau/n+i\theta},\qquad |\theta|\le\delta/N,
\qquad0<\delta<c/8.
\]

Then \(|z|\le2\delta/c+o(1)\), and

\[
\boxed{
\limsup_N\frac1n\log
\sup_{\substack{|\theta|\le\delta/N,\ |w|\le w_0\\
(u,v,p)\in\Omega,\ |\lambda|\le L_0n,\ M\ge1}}
|\mathcal W_{N,M,\lambda}(x;w)|
\le2(A+cL_0)\sqrt{2\delta/c}.
}
\tag{17}
\]

Removing \(D_N\) costs only \(\exp[O_\tau(N\log N)]\), since

\[
|D_N(x)|^{-1}
\le\prod_{j=2}^{N}(1-e^{-\tau j/n})^{-1}.
\]

For any scalar arc width \(\delta_N=o(1/N)\), (16) instead implies

\[
\sup_{\substack{|\theta|\le\delta_N\\
(u,v,p)\in\Omega,\ |\lambda|\le L_0n,\ M\ge1}}
\frac1n\log\left(1+
|\mathcal W_{N,M,\lambda}(-e^{-\tau/n+i\theta};1)|\right)
\longrightarrow0.
\tag{18}
\]

This includes all partitions required by the exact quadratic-prefix reduction, independent of their shape or length.

Finally, let \(\mathcal W^{\ge R}\) be the sum of complete head-marker coefficients of order at least \(R=\lceil\varepsilon n\rceil\), evaluated at \(w=1\). Cauchy's formula on \(|w|=w_0\) and geometric summation add the factor \(w_0^{-R}/(1-w_0^{-1})\) to (17). Hence

\[
\boxed{
\limsup_N\frac1n\log
\sup_{\substack{|\theta|\le\delta/N\\
(u,v,p)\in\Omega,\ |\lambda|\le L_0n,\ M\ge1}}
|\mathcal W_{N,M,\lambda}^{\ge\lceil\varepsilon n\rceil}(x;1)|
\le2(A+cL_0)\sqrt{2\delta/c}
-\varepsilon\log w_0.
}
\tag{19}
\]

For example, a strictly positive \(\delta_\varepsilon\) bounded by

\[
\min\left\{\frac c{16},
\frac{c\varepsilon^2(\log w_0)^2}
{32(A+cL_0)^2}\right\}
\]

makes the right side at most \(-\varepsilon\log w_0/2\).

## Scope

The added scalar-degree cost of an insertion is linear in its total Adams size, \((N-1)|\lambda|\). It produces only the explicit finite quadratic outer-bound constant \(cL_0\), which the slit harmonic measure reduces on a shrinking arc. This closes the polynomial-degree and analytic-continuation requirement for the complete normalized insertion family in the signed remainder reduction.

The transverse domain remains the independent complex polydisk \(\Omega\), rather than the complete original Cauchy torus. The scalar arc shrinks with rank. Its rate must still be combined with the actual four-charge Cauchy or Gaussian weight before any phase deletion is claimed. The theorem therefore gives a usable signed bound for the inserted objects, but not a new full-window equality region or an entropy counterexample.
