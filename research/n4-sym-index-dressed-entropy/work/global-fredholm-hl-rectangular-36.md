# Rectangular identity contribution at proportional rank

Date: 2026-10-23. The exploration entry was reread in full. This note derives an explicit positive exponential lower bound for the **normalized algebraic \(p=0\) limit** of the first nonzero coefficient of a complete Fredholm sector. It does not evaluate a physical sector at \(p=0\): the physical specialization has \(q=x^3/p\), and the actual leading coefficient contains an additional factor \(p^{m^2}\). No conclusion about the fixed complex nome in batch 35 follows by continuity from the result below.

## Normalized coefficient

Let \(R=(N^m)\), \(n=mN\), and let \(\Psi_3\) be the symmetric-function operation

\[
\Psi_3 p_k=3p_k.
\]

Write

\[
A_{m,N}(p)=[P_R(X;p)]\,P_R[3X;p],
\tag{1}
\]

where the coefficient is in the Hall–Littlewood \(P\) basis, and \(3X\) means three copies of the alphabet \(X\). The exact leading coefficient reduction in [global-fredholm-hl-trace-36.md](global-fredholm-hl-trace-36.md) has the form

\[
[x^{mN}]G_N^{(m)}(x)
=\frac{p^{m^2}}{(p;p)_m}\,A_{m,N}(p).
\tag{2}
\]

This note concerns the algebraically well-defined specialization of (1) at \(p=0\), after the factor in (2) has been removed.

At \(p=0\), Hall–Littlewood polynomials become Schur functions. The Frobenius power-sum expansion and Schur orthogonality give

\[
\boxed{
A_{m,N}(0)
=\sum_{\nu\vdash n}\frac{3^{\ell(\nu)}}{z_\nu}\,
\chi_R(\nu)^2.
}
\tag{3}
\]

Here \(z_\nu=\prod_k k^{m_k(\nu)}m_k(\nu)!\), and \(\chi_R\) is the irreducible symmetric-group character indexed by \(R\). Specifically,

\[
s_R=\sum_{\nu\vdash n}\frac{\chi_R(\nu)}{z_\nu}p_\nu,
\qquad
\langle p_\nu,p_\eta\rangle=\delta_{\nu\eta}z_\nu,
\]

and \(\Psi_3p_\nu=3^{\ell(\nu)}p_\nu\). Thus (3) follows by taking \(\langle\Psi_3s_R,s_R\rangle\).

Every summand in (3) is nonnegative. Character orthogonality gives \(\sum_\nu\chi_R(\nu)^2/z_\nu=1\), and therefore

\[
3\le A_{m,N}(0)\le3^{mN}.
\tag{4}
\]

Transposing \(R\) multiplies each character value by the sign of its permutation, which disappears upon squaring. Hence the algebraic specialization has the exact rank–width symmetry

\[
A_{m,N}(0)=A_{N,m}(0).
\tag{5}
\]

## Identity contribution

Keeping only the identity conjugacy class \(\nu=(1^n)\) in (3) yields

\[
A_{m,N}(0)\ge\frac{3^n(f^R)^2}{n!},
\tag{6}
\]

where \(f^R=\chi_R(1^n)\). The standard hook-length formula gives

\[
f^R=
\frac{n!}{\displaystyle\prod_{i=1}^m\prod_{j=1}^N
(m+N-i-j+1)}.
\tag{7}
\]

A primary proof of the general hook-length identity is available in [Novelli–Pak–Stoyanovskii, “A direct bijective proof of the hook-length formula”](https://dmtcs.episciences.org/en/articles/239). The specialization and limit calculation below are carried out directly here.

Let \(m=m_N\) be any integer sequence such that \(m_N/N\to\kappa\in(0,\infty)\). After reversing both indices in the hook product, define

\[
H_{m,N}=\sum_{i=0}^{m-1}\sum_{j=0}^{N-1}\log(i+j+1).
\]

The logarithmic Riemann sum gives

\[
H_{m,N}=mN\log N+N^2 I(m/N)+O(N\log N),
\tag{8}
\]

uniformly when \(m/N\) remains in a compact subset of \((0,\infty)\), where

\[
I(\kappa)=\int_0^\kappa\int_0^1\log(x+y)\,dy\,dx.
\tag{9}
\]

For completeness, the only singular cell is adjacent to \((0,0)\), and its integral is finite. On each remaining cell indexed by \(i+j=k\ge1\), the oscillation of \(\log(x+y)\) is at most \(\log((k+2)/k)\le2/k\). There are at most \(k+1\) cells on that diagonal. Summing these errors over \(O(N)\) diagonals proves an error no larger than the one in (8); the singular cell contributes only a bounded unnormalized error.

The integral has the elementary closed form

\[
\boxed{
I(\kappa)
=\frac12\bigl[(\kappa+1)^2\log(\kappa+1)-\kappa^2\log\kappa\bigr]
-\frac32\kappa.
}
\tag{10}
\]

One way to evaluate it is to take
\(F(u)=\tfrac12u^2\log u-\tfrac34u^2\), with \(F(0)=0\). Since \(F''(u)=\log u\), equation (9) equals \(F(\kappa+1)-F(\kappa)-F(1)+F(0)\), giving (10).

Using Stirling's formula and (7)–(10), the logarithm of the right-hand side of (6), divided by \(N^2\), tends to

\[
\begin{aligned}
F_3(\kappa)
&=\kappa(\log3+\log\kappa-1)-2I(\kappa)\\
&=\boxed{\kappa\log3+\kappa(\kappa+1)\log\kappa+2\kappa
-(\kappa+1)^2\log(\kappa+1)}.
\end{aligned}
\tag{11}
\]

Combining with (4) proves the all-sequence bound

\[
\boxed{
\max\{0,F_3(\kappa)\}
\le\liminf_{N\to\infty}\frac{\log A_{m_N,N}(0)}{N^2}
\le\limsup_{N\to\infty}\frac{\log A_{m_N,N}(0)}{N^2}
\le\kappa\log3.
}
\tag{12}
\]

No existence of the limiting normalized rate is asserted.

## Positive aspect interval

Define the lower rate per box

\[
f_3(\kappa)=\frac{F_3(\kappa)}\kappa
=\log3+2+(\kappa+1)\log\kappa
-\frac{(\kappa+1)^2}{\kappa}\log(\kappa+1).
\tag{13}
\]

It obeys \(f_3(\kappa)=f_3(1/\kappa)\). Its derivative is

\[
f_3'(\kappa)=\log\kappa-(1-\kappa^{-2})\log(1+\kappa),
\]

or equivalently

\[
\kappa^2 f_3'(\kappa)
=\log(1+\kappa)-\kappa^2\log(1+1/\kappa).
\tag{14}
\]

The function \(x\mapsto\log(1+x)/x\) is strictly decreasing on \((0,\infty)\). Equation (14) is therefore positive for \(0<\kappa<1\), zero at one, and negative for \(\kappa>1\). Furthermore

\[
f_3(1/3)=2+5\log3-\frac{32}{3}\log2>0.
\tag{15}
\]

The strict inequality can be checked without decimal approximations: exponentiating three times the expression reduces it to \(e^6 3^{15}>2^{32}\), which follows from \(e>8/3\) and \(3^9>2^{14}\). Consequently

\[
\boxed{F_3(\kappa)>0\quad\text{for every }1/3\le\kappa\le3.}
\tag{16}
\]

At equal rank and width,

\[
F_3(1)=\log3+2-4\log2=0.3260235664\ldots,
\]

so (12) gives a strictly positive lower area exponent already from the identity conjugacy class.

## Scope

This is a statement about an actual rectangular coefficient appearing in the exact leading-sector formula, rather than a generic coefficient model. It shows that the normalized three-alphabet multiplicity can grow exponentially in \(N^2\) when \(m\) is proportional to \(N\); a bound treating that factor as uniformly subexponential would fail in this algebraic specialization.

The result neither bounds nor gives a nonvanishing statement for \(A_{m,N}(p)\) at the fixed complex nome \(p=9/10-i/4\). In particular, positivity in (3) is specific to the Schur specialization, and the physical relation \(q=x^3/p\) forbids interpreting its \(p=0\) value as a direct physical limit at nonzero \(x\). The prefactor \(p^{m^2}\), complex Hall–Littlewood cancellation, higher physical degrees in each sector, and the complete macroscopic-sector tail all remain to be controlled for the original research question.
