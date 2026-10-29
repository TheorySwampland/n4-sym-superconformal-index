# Strict-regulator obstruction to a free Pfaffian fold

Date: 2026-10-28. Fifteenth analytic batch. Status: the quarter-root double-Pfaffian idea has an exact strict-regulator completion, but its interaction correction cannot be discarded or repaired by a source-independent quartet term. A rank-four scalar pole and a nonzero second-source response are evaluated explicitly. This is a coherent contact obstruction to that proposed free reference, not a physical pressure lower bound. No full signed saddle rate is proved. The new derivation awaits independent review.

The unit entry and fifteenth coordination record were read in full. The whole unfiltered, all-occupation contact saddle is the target. Its zero-pressure endpoint bridge, the one-rank Laguerre wall, and the previous total-variation barriers are inputs. No selected Poisson packet or large-singleton deletion is promoted to a zero-pressure equivalence.

## Exact physical conditional current

Keep the native strict scalar \(x=ir\), \(0<r<1\), and every regular physical mode. Before Gaussian averaging the balanced one-body source is

\[
w(z;Z)=
\exp\sum_{m\ge1}\sqrt{\frac{g_m}{m}}
\left(Z_mz^m+\overline Z_mz^{-m}\right),
\qquad
g_m=(1-x^m)h_m.
\tag{1}
\]

The physical \(h_m\), balance \(q=xuv/p\), and all source modes remain unchanged. A finite source cutoff can be imposed first and removed at fixed original rank by the established geometric Gaussian domination.

Write

\[
c=i(r^{-1}-r),\qquad
A(z_i,z_j)=\frac{z_i-z_j}{z_i+z_j},
\qquad
B_c(z_i,z_j)=
\frac{z_i^2-z_j^2}{z_i^2+z_j^2+c z_i z_j}.
\tag{2}
\]

The scalar pair factor has the exact strict-radius identity

\[
\boxed{
\frac{(1-z_i/z_j)(1-z_j/z_i)}
{(1-xz_i/z_j)(1-xz_j/z_i)}
=x^{-1}A(z_i,z_j)B_c(z_i,z_j).
}
\tag{3}
\]

On the unit circle, with \(d=\theta_i-\theta_j\),

\[
B_c(d)=\frac{i\sin d}{\cos d+i\sinh\delta},
\qquad \delta=-\log r.
\tag{4}
\]

Thus the strict scalar pair differs from its bare root expression by

\[
r^{-1}\frac{\cos d}{\cos d+i\sinh\delta}.
\tag{5}
\]

The ratio in (5), without \(r^{-1}\), has modulus at most one. It also cancels the root poles at \(\cos d=0\). It therefore cannot be bounded after those poles and their contact prescription have been discarded.

Define the complete conditional pair current

\[
V_N[w]=\frac1{N!}\int_{\mathbb T^N}
\prod_{i<j}A(z_i,z_j)B_c(z_i,z_j)
\prod_i w(z_i)\,\frac{dz_i}{2\pi iz_i}.
\tag{6}
\]

The product in (6) is the ordinary smooth strict-radius scalar integrand after its apparent antipodal factors are cancelled. The original index is exactly

\[
\boxed{
I_N=(1-x)^{1-N}e^{-G}x^{-N(N-1)/2}
\mathbb E_Z V_N[w(\,\cdot\,;Z)],
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
}
\tag{7}
\]

In particular the original \(SU(N)\) subtraction is retained. Canonical rank is fixed in (6) before the Gaussian expectation in (7).

## The bounded thermal kernel is not a Wick factorization

Use the principal-value convolution kernel

\[
A(d)=\operatorname{PV}\,i\tan(d/2).
\]

With Fourier convention \(e^{ind}\), its coefficients are

\[
a_n=-\operatorname{sgn}(n)(-1)^{|n|},\qquad a_0=0.
\tag{8}
\]

It is a bounded operator on \(L^2(\mathbb T)\), of norm one. At strict \(r<1\), (4) has the absolutely convergent Fourier expansion

\[
\boxed{
B_c(d)=
-\sum_{n\ge1}x^n(e^{ind}-e^{-ind}),
\qquad
b_n=-\operatorname{sgn}(n)x^{|n|},\quad b_0=0.
}
\tag{9}
\]

Thus \(B_c\) is trace class as a convolution operator, with operator norm \(r\). Its limit is a prescribed boundary distribution. It is not obtained by substituting only the pointwise principal value \(i\tan d\): the thermal boundary also retains the contact part.

At the bare root \(c=0\), Schur's identity gives, for even \(N\),

\[
\prod_{i<j}A(z_i,z_j)=\operatorname{Pf}[A(z_i,z_j)],
\qquad
\prod_{i<j}B_0(z_i,z_j)=\operatorname{Pf}[B_0(z_i,z_j)].
\tag{10}
\]

The second identity applies the same formula to \(z_i^2\). For a primary statement of Schur's formula and its elliptic generalization, see [Okada, An elliptic generalization of Schur's Pfaffian identity](https://arxiv.org/abs/math/0412038). At odd rank, both formulas use the usual bordered Pfaffian, with final column \(1\), final row \(-1\), and final diagonal entry zero.

The second product identity in (10) fails at every generic strict regulator. For four variables put

\[
q_{ij}=z_i^2+z_j^2+c z_i z_j,\qquad
\Delta(z)=\prod_{i<j}(z_i-z_j),
\]

and let \(e_j\) be their elementary symmetric polynomials. Direct polynomial factorization gives the exact Wick defect

\[
\boxed{
\operatorname{Pf}[B_c(z_i,z_j)]
-\prod_{i<j}B_c(z_i,z_j)
=
-\frac{c(c-2)\Delta(z)
\{e_3^2+e_4[e_1^2+(c-2)e_2]\}}
{\prod_{i<j}q_{ij}}.
}
\tag{11}
\]

Clearing the six denominators reduces (11) to a polynomial identity; a small exact symbolic factorization was used for this new calculation. No numerical scan was performed.

The factor \(c\) in (11) does not by itself make the integrated correction negligible. The same denominator contains the approaching thermal contacts. Moreover, the separate free reference \(\operatorname{Pf}A\,\operatorname{Pf}B_c\) introduces antipodal principal-value poles that are absent from the full product in (6). Their cancellation belongs to the Wick defect.

## Complete strict reference and correction

For even rank define

\[
\mathsf P_N[w]
=\frac1{N!}\operatorname{PV}\int_{\mathbb T^N}
\operatorname{Pf}A\,
\operatorname{Pf}B_c\,
\prod_iw(z_i)\,\frac{dz_i}{2\pi iz_i},
\]
\[
\mathsf R_N[w]
=\frac1{N!}\operatorname{PV}\int_{\mathbb T^N}
\operatorname{Pf}A\,
\left(\prod_{i<j}B_c-\operatorname{Pf}B_c\right)
\prod_iw(z_i)\,\frac{dz_i}{2\pi iz_i}.
\tag{12}
\]

Use the bordered Pfaffians at odd rank. The principal-value prescription in both pieces is the same one defined by (8). Each term of \(\operatorname{Pf}A\) contains disjoint variable pairs, so its principal values are tensor products of ordinary Hilbert-transform distributions. The other factor is smooth at strict \(r<1\).

Multiplication by the complete product \(\prod B_c\) cancels every antipodal denominator in every Pfaffian term. Hence

\[
\boxed{V_N[w]=\mathsf P_N[w]+\mathsf R_N[w]}
\tag{13}
\]

is an exact strict-regulator identity through all integer ranks. It retains all introduced principal-value contacts with their compensating terms. It is not a replacement of the original contour by a bare-root principal value.

The full conditional physical source (1) may be inserted in (13) before Gaussian averaging. At each fixed rank, the principal-value operators act continuously on the analytic source, and the Gaussian exponential envelope is integrable. Thus (7) and (13) give an exact full-source decomposition. No unrestricted rank series is averaged termwise.

For even rank the free part has a trace-class Fredholm representation. Let \(W\) be multiplication by \(w\), and regard \(A,B_c\) as the convolution operators above. Then

\[
\boxed{
\sum_{n\ge0}s^{2n}\mathsf P_{2n}[w]
=\det(I-s^2 A W B_c W)^{1/2},
}
\tag{14}
\]

with the branch equal to one at \(s=0\). This is a fixed-field identity. It follows first from the finite Fourier Pfaffian minor sum and then from trace-class convergence, since \(A\) is bounded and \(B_c\) is trace class. The canonical coefficient in (14) is taken before any Gaussian integration.

Equation (14) does not estimate \(\mathsf R_N\). It specifies exactly which bounded free reference is being tested.

## Evaluated scalar mismatch

At \(w=1\), the Fourier multipliers of \(A B_c\) are \((-x)^{|n|}\) for \(n\ne0\), with a zero multiplier at \(n=0\). Therefore

\[
\sum_{n\ge0}s^{2n}\mathsf P_{2n}[1]
=\prod_{j\ge1}(1-s^2(-x)^j),
\]
\[
\boxed{
\mathsf P_{2n}[1]
=\frac{(-1)^n(-x)^{n(n+1)/2}}
{(-x;-x)_n}.
}
\tag{15}
\]

The actual scalar Cauchy determinant instead gives

\[
\boxed{
V_N[1]=
\frac{(1-x)^N x^{N(N-1)/2}}{(x;x)_N}.
}
\tag{16}
\]

These are complete canonical scalar values, not isolated residues. At rank four,

\[
\mathsf P_4[1]
=-\frac{x^3}{(1+x)(1-x^2)},
\qquad
V_4[1]
=\frac{x^6(1-x)^4}{(x;x)_4}.
\tag{17}
\]

Along the strict native regulator \(x=ir\), \(r\uparrow1\),

\[
\boxed{
(1-r^4)V_4[1]\longrightarrow1,
\qquad
\mathsf P_4[1]\longrightarrow\frac{1+i}{4}.
}
\tag{18}
\]

Thus the complete correction \(\mathsf R_4[1]\) carries the missing quartet pole. Boundedness of the two convolution kernels does not recover that canonical contact.

## Exact marked-source calculation

To distinguish a scalar normalization error from a physical source error, use the independent linear source

\[
w_{m;a,b}(z)=e^{a z^m+b z^{-m}}.
\tag{19}
\]

It is an allowed conditional test of (1). In the physical \(m\)th field, \(ab=(g_m/m)|Z_m|^2\). All other modes remain in the general identity (13); setting the other conditional fields to zero tests that identity without asserting a truncated physical-index theorem.

The actual coefficient has a simple exact canonical derivation. Put

\[
Z_j(x)=\frac{x^{j(j-1)/2}}{(x;x)_j},
\qquad Z_0=1.
\]

For the scalar Hardy determinant, the grand first-current identity is

\[
[ab]\det(I+\kappa D_xT(w_{m;a,b}))
=
\frac{\det(I+\kappa D_x)}{1-x^m}
\sum_{j=0}^{m-1}\frac{\kappa x^j}{1+\kappa x^j}.
\tag{20}
\]

For a direct proof, its logarithmic derivative is
\(\sum_{n\ge0}\rho_n(1-\rho_{n+m})\), where \(\rho_n=\kappa x^n/(1+\kappa x^n)\). The identity \((1-x^m)\rho_n(1-\rho_{n+m})=\rho_n-\rho_{n+m}\) telescopes to the finite sum in (20). Extracting the fixed rank before any field average gives

\[
\boxed{
[ab]V_N[w_{m;a,b}]
=
\frac{(1-x)^N}{1-x^m}
\sum_{l=1}^N(-1)^{l-1}Z_{N-l}(x)
\sum_{j=0}^{m-1}x^{jl}.
}
\tag{21}
\]

For the free Pfaffian reference, set \(T=A W B_c W\). The rank-four coefficient of (14) is

\[
\mathsf P_4[w]
=\frac18(\operatorname{Tr}T)^2
-\frac14\operatorname{Tr}T^2.
\tag{22}
\]

At \(a=b=0\),

\[
\operatorname{Tr}T=-\frac{2x}{1+x},
\qquad
\operatorname{Tr}T^2=\frac{2x^2}{1-x^2}.
\]

Using the shifts \(z^{\pm m}\) in the two multiplication slots gives

\[
\begin{array}{c|c|c}
m&[ab]\operatorname{Tr}T&[ab]\operatorname{Tr}T^2\\ \hline
1&-2x&4x^2\\[1mm]
2&\dfrac{-4x+2x^2-2x^3}{1+x}&
\dfrac{4(2x^2+5x^4+x^6)}{1-x^2}.
\end{array}
\tag{23}
\]

Each entry is a convergent geometric Fourier sum at strict radius. Substitution in (21)–(23) gives the following exact responses:

\[
\begin{array}{c|c|c}
m&[ab]V_4[w_{m;a,b}]&[ab]\mathsf P_4[w_{m;a,b}]\\ \hline
1&
\dfrac{x^6}{(1+x)(1+x+x^2)}&
-\dfrac{x^3}{1+x}\\[3mm]
2&
\dfrac{x^6(x^4-x^3+2)}
{(1+x)^2(1+x+x^2)}&
\dfrac{x^3(x^4+x^3+6x^2+3x+5)}
{(x-1)(1+x)^2}.
\end{array}
\tag{24}
\]

The scalar-normalized first-mode responses already differ:

\[
\frac{[ab]V_4[w_{1;a,b}]}{V_4[1]}
=\frac{1-x^4}{1-x}\longrightarrow0,
\]
\[
\frac{[ab]\mathsf P_4[w_{1;a,b}]}{\mathsf P_4[1]}
=1-x^2\longrightarrow2.
\tag{25}
\]

Therefore a multiplicative source-independent normalization of the free Pfaffian reference cannot produce the actual conditional scalar current.

## Why an additive pure-quartet repair is also insufficient

The unnormalized first-mode correction is smaller than (25) might suggest:

\[
\boxed{
[ab]\mathsf R_4[w_{1;a,b}]
=\frac{x^3(1+x^2)}{1+x+x^2}
=O(\delta).
}
\tag{26}
\]

This is consistent with a complete quartet having no nonresonant first moment. It leaves open an additive, source-independent correction carrying the scalar pole (18).

The complete higher source rules out that repair by itself. The second line of (24) gives

\[
[ab]V_4[w_{2;a,b}]
\longrightarrow\frac{3+i}{2},
\qquad
[ab]\mathsf P_4[w_{2;a,b}]
\longrightarrow\frac{-1+i}{2},
\]
\[
\boxed{
[ab]\mathsf R_4[w_{2;a,b}]
=2+O(\delta).
}
\tag{27}
\]

The native physical \(g_2\) is nonzero. This is a conditional physical higher-mode response, not a mode that vanishes at the quarter root.

In particular, subtracting the entire source-independent scalar correction still leaves

\[
\mathsf R_4[w_{2;a,b}]-\mathsf R_4[1]
\]

with a nonvanishing \(ab\) coefficient. It cannot be \(o(1)\) uniformly on any fixed complex bidisc around \(a=b=0\). Cauchy's coefficient estimate gives, for a bidisc of radius \(\rho>0\),

\[
\sup_{|a|,|b|\le\rho}
\left|\mathsf R_4[w_{2;a,b}]-\mathsf R_4[1]\right|
\ge\rho^2\,|2+O(\delta)|.
\tag{28}
\]

This is a quantitative coherent correction at fixed original rank and strict regulator. It does not assert a large-\(N\) physical lower pressure.

## Exploratory all-rank continuation

The exact correction (12) remains a possible starting point for a source-dependent interacting Pfaffian model. It includes the true thermal denominators, the introduced antipodal principal values with their compensators, every physical one-body field, and the original canonical coefficient. Odd ranks are retained by the bordered convention.

The calculation proves that neither the bounded free-Pfaffian model nor its additive source-independent quartet repair is the original conditional current. A useful replacement would have to resum the source-dependent Wick corrections coherently through all ranks. The nonzero four-point defect (11) does not imply that higher connected vertices close on a finite set, and no such closure or complete pressure estimate is proved here.

The decomposition may be averaged with the full original Gaussian measure only after its fixed-rank construction. The individual fixed-field Fredholm reference is not substituted for the physical one-rank Laguerre wall, and no bound on a signed fourth-power reference is used as a one-rank norm bound.

No new cutoff, easiest phase patch, or gauge-modulus improvement is claimed. The evaluated result is the strict-regulator coherent obstruction (18), (25), and (27)–(28). The whole unfiltered all-occupation saddle, its complete outside phase current, and the original four-charge entropy rate remain unresolved.
