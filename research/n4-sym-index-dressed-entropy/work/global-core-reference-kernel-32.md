# Exact core-partition kernel for the signed reference

Date: 2026-10-23. The entry was reread in full. The normalized pure-vector reference has an exact Haar Hilbert-space kernel given by the generating function of \(N\)-core partitions. This sharpens the rank-uniform bound on the complex reference to an explicit product and gives exponentially accurate truncation of the reference character sum at Casimir energy \(O(N^2)\).

The result concerns the complete signed reference, before taking any modulus. It does not bound the full three-scalar source operator, prove a full-index zero density, or select a contributing saddle. The complementary [actual zero-free region](global-zero-free-region-32.md) is the full-index conclusion established in this batch.

## Reference density and clock character

For \(|p|<1\), write the pure-vector density relative to normalized \(SU(N)\) Haar measure as

\[
\mu_{N,p}(U)=\exp\left[-\sum_{m\geq1}
\frac{p^m}{m(1-p^m)}\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right].
\tag{1}
\]

Its Haar integral is exactly one. The [Coxeter heat identity](ward-native-coxeter-heat-source-30.md) gives, for every dominant integral signature \(\lambda\) with \(\sum_i\lambda_i=0\),

\[
\int\mu_{N,p}(U)\chi_\lambda(U)\,dU
=\chi_\lambda(C_N)p^{E_\lambda},
\qquad
E_\lambda=\frac{\|\lambda+\rho\|^2-\|\rho\|^2}{2N},
\tag{2}
\]

where \(\rho_i=(N+1)/2-i\) and \(C_N\) is the determinant-one clock. Every nonzero clock character is \(+1\) or \(-1\). Its support is

\[
\lambda+\rho=\sigma\rho+Nk,
\qquad k\in\mathbb Z^N,\quad\sum_i k_i=0,
\tag{3}
\]

with the appropriate permutation \(\sigma\). The density is center invariant, so the root-lattice signatures in (2) exhaust its nonzero Fourier characters.

For completeness, (1) has a Haar \(L^2\) norm bounded uniformly in rank without using any character formula. Put \(f_m^{(0)}=-p^m/(1-p^m)\). Then \(2\Re f_m^{(0)}<1\) for every \(m\), and these coefficients decay exponentially. The exact Haar moment bound therefore controls

\[
\int|\mu_{N,p}|^2dU
=e^{-2\Re\sum_m f_m^{(0)}/m}
\mathbb E\exp\sum_m\frac{2\Re f_m^{(0)}}m|\operatorname{Tr}U^m|^2
\]

by a finite rank-independent product. Thus Parseval can be applied to the full reference density.

## Clock energy is core size

There is a bijection between the selected dominant signatures in (3) and arbitrary vectors \(k\in\mathbb Z^N\) of sum zero. Start with the distinct numbers \(\rho_i+Nk_i\), sort them in decreasing order, and subtract \(\rho\). The result is an integral dominant zero-sum signature. Conversely, each selected signature has one number of each residue class modulo \(N\), so sorting can be undone uniquely. Its energy is

\[
E=\frac N2\sum_i k_i^2+\sum_i\rho_i k_i
=\frac N2\sum_{i=0}^{N-1}c_i^2+\sum_{i=0}^{N-1}i c_i,
\qquad c_i=-k_i,
\tag{4}
\]

where the last indexing starts at zero.

Equation (4) is the abacus size formula for an \(N\)-core partition. The core/quotient bijection decomposes an arbitrary partition into one \(N\)-core and \(N\) ordinary quotient partitions, with total size equal to the core size plus \(N\) times the sum of quotient sizes. Therefore, writing \(a_N(d)\) for the number of \(N\)-cores of size \(d\),

\[
\mathcal C_N(t):=\sum_{d\geq0}a_N(d)t^d
=\frac{(t^N;t^N)_\infty^N}{(t;t)_\infty}.
\tag{5}
\]

These two abacus bijections and their generating identities are stated in [Garvan–Kim–Stanton, §2, equations (2.1)–(2.3)](https://qseries.org/fgarvan/papers/tcore.pdf). Here they identify the exact clock-character spectrum of the gauge-theory reference.

## Exact Hilbert-space kernel

Character orthogonality, (2), and (4)–(5) give, for \(|p|,|q|<1\),

\[
\boxed{
\int\mu_{N,p}(U)\overline{\mu_{N,q}(U)}\,dU
=\mathcal C_N(p\overline q)
=\frac{((p\overline q)^N;(p\overline q)^N)_\infty^N}
{(p\overline q;p\overline q)_\infty}.
}
\tag{6}
\]

In particular, with \(r=|p|\),

\[
\boxed{
\|\mu_{N,p}\|_{L^2(\mathrm{Haar})}^2
=\frac{(r^{2N};r^{2N})_\infty^N}{(r^2;r^2)_\infty}
\leq\frac1{(r^2;r^2)_\infty}.
}
\tag{7}
\]

The norm depends only on the modulus of the nome, even though the density itself is complex. This is an exact finite-rank statement, not a bound on the modulus taken inside the original index integral.

For \(0<t<1\), the elementary product estimate \(1-\prod_j(1-u_j)\leq\sum_j u_j\) gives the explicit rank defect

\[
0\leq\frac1{(t;t)_\infty}-\mathcal C_N(t)
\leq\frac1{(t;t)_\infty}\frac{N t^N}{1-t^N}.
\tag{8}
\]

Thus the reference norm approaches its stable limit exponentially in rank, with a known prefactor. The kernel also gives the exact distance between two reference vectors:

\[
\|\mu_{N,p}-\mu_{N,q}\|_2^2
=\mathcal C_N(|p|^2)+\mathcal C_N(|q|^2)
-2\Re\mathcal C_N(p\overline q).
\tag{9}
\]

This controls a change of nome in the signed reference, but is an absolute norm estimate; it is not automatically relative control of an exponentially canceled full index.

## A rank-sized coherent truncation

Let \(\mu_{N,p}^{[D]}\) retain precisely the clock-selected characters with \(E_\lambda\leq D\). For \(r<\rho<1\), Parseval and nonnegative core counts give

\[
\boxed{
\|\mu_{N,p}-\mu_{N,p}^{[D]}\|_2
\leq\frac{(r/\rho)^{D+1}}{\sqrt{(\rho^2;\rho^2)_\infty}}.
}
\tag{10}
\]

Every retained term has its original sign \(\chi_\lambda(C_N)\) and complex phase \(p^{E_\lambda}\). This is a truncation of a coherent reference sum, rather than a replacement by its absolute character sum.

Since \(N\)-cores are a subset of all partitions, the number of retained characters is at most \(\sum_{d\leq D}\mathrm p(d)\), where \(\mathrm p(d)\) is the ordinary partition number. The elementary Euler-product bound gives

\[
\mathrm p(d)\leq e^{\pi\sqrt{2d/3}},\qquad
\#\{\text{retained characters}\}\leq(D+1)e^{\pi\sqrt{2D/3}}.
\tag{11}
\]

For example, expand \(-\log(1-e^{-tj})\), use \((e^{tm}-1)^{-1}\leq(tm)^{-1}\), and optimize \(td+\pi^2/(6t)\). Hence a cutoff \(D=O(N^2)\) uses only \(\exp(O(N))\) reference labels. They can be generated successively by core or abacus enumeration; storing the whole list is unnecessary.

For the scalar disk, factor the complete index exactly as

\[
g_N(w)=\int\mu_{N,p}(U)F_N(w,U)\,dU,
\]

where

\[
F_N(w,U)=\exp\sum_{m\geq1}\frac{t_m(w)}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr),\qquad
t_m(w)=f_m(w)+\frac{p^m}{1-p^m}.
\tag{12}
\]

On \(|w|\leq a<1\), let

\[
B_a=\sum_{m\geq1}\frac{\sup_{|w|\leq a}|t_m(w)|}{m}<\infty.
\]

Then \(\|F_N(w,\cdot)\|_2\leq e^{(N^2-1)B_a}\), and (10) gives

\[
\left|g_N(w)-\int\mu_{N,p}^{[D]}F_N(w,\cdot)\,dU\right|
\leq\frac{e^{(N^2-1)B_a}(r/\rho)^{D+1}}
{\sqrt{(\rho^2;\rho^2)_\infty}}.
\tag{13}
\]

For every prescribed \(A>0\), choosing

\[
D\geq\frac{B_a+A}{\log(\rho/r)}N^2
\tag{14}
\]

makes the discarded contribution at most \(e^{-AN^2+O(1)}\), uniformly on the scalar disk of radius \(a\). This estimate bounds the discarded signed sum in absolute value and is valid even when the retained sum suffers severe cancellation.

The remaining source-character contractions in (13) still have to be evaluated. Equations (10)–(14) do not make their phases positive and do not prove a small norm of the finite-variable Whittaker operator \(D_N\).

## Exact winding implementation

The coherent truncation combines with a genuinely finite coefficient construction. One may choose rational complex parameters, for example

\[
R_1=R_2=R_3=2/7,
\qquad p=999/1000-17i/10000,
\tag{15}
\]

which satisfy the same strict spin-wedge inequalities. For the common-scalar disk, every Taylor coefficient of \(g_N(w)\) is then in \(\mathbb Q(i)\): after the pure-vector reference is factored, the coefficient of \(w^K\) uses only finitely many source modes, produces a finite charge-zero Laurent character sum, and each character is evaluated exactly by (2). No infinite angular-nome series has to be numerically truncated to obtain that coefficient.

A certifiable winding procedure is therefore:

1. Compute the Taylor polynomial on the chosen scalar disk through degree \(K\), by the finite source expansion and clock-character evaluation. Energy truncation (14) is optional when an exponentially small absolute approximation is sufficient.
2. Use the rank-uniform reference norm (7) and the source bound (12) on a larger radius to bound the Taylor tail. A degree \(K=O(N^2)\), with a radius-dependent constant, makes this tail exponentially small at any fixed smaller radius.
3. On a rational contour radius, count the polynomial's zeros and certify a strictly larger minimum modulus than the tail. Both questions reduce to finite rational polynomial problems after the circle substitution \(w=a(1+it)/(1-it)\); root isolation or a Schur–Cohn procedure supplies an exact answer.
4. Apply Rouché's theorem to transfer the winding count to the full exact index.

This replaces an uncontrolled oscillatory gauge quadrature by a finite algebraic certificate. The number of reference labels in the energy truncation is controlled by (11), but computing the full source-character contractions can still be expensive; no polynomial-time complexity or completed large-rank winding certificate is claimed. A uniform positive zero density remains an additional theorem, not a consequence of one certified rank.

## Certificate and limitation

The [integer certificate](global_core_kernel_certificate_32.py) compares the root-lattice clock-energy sum with the core product through degree fifteen for \(N=2,\ldots,6\). Its truncation of the lattice is justified by an exact quadratic energy bound. Run it with

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_core_kernel_certificate_32.py
```

The all-rank argument is the bijection and Parseval proof above; these finite checks are normalization checks only. The new exact norm and tail estimates isolate the signed reference as a uniformly controlled object. The unbounded-source coupling, the outer zero region, and the universal microcanonical equality remain unresolved.
