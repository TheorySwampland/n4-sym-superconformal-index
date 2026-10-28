# Connected source at a moving scalar phase

Date: 2026-10-28. Sixth analytic batch. Status: exact connected-coefficient degeneration and an obstruction to a rank-independent absolute cluster majorant, awaiting independent review. No positive physical pressure or new coefficient-entropy bound is claimed.

The first connected scalar moments have cancellations uniform in rank. Nevertheless, an unresummed source expansion encounters a genuine signed-coefficient obstruction on the physical moving arc \(\arg x=\pi/N\). This persists for the actual-\(p\) Macdonald reference even though its source activities have modulus below one at \(t=2/9\). The complete index on that same arc has zero quadratic upper pressure. Thus the obstruction concerns the proposed cluster expansion, not the physical confinement question.

The proof keeps the full graded source as independent mode markers. Every coefficient has finite symmetric-function degree. A common insertion marker with infinitely many modes is not interchanged with the rank limit.

## Exact source operator

Use the original variables \(x,u,v,p\), with \(q=xuv/p\), and fix \(\tau>0\). The [scalar occupation formula](extensive-trace.md) and [actual-parameter formula](scalar-uniform-projection.md) give two references.

For the scalar reference, write

\[
f_m=x^m+(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\tag{1}
\]

Its rank operator is diagonal on Hall–Littlewood polynomials:

\[
C_N^{\mathrm{HL}}(x)P_\lambda
=c_{N,\lambda}(x)P_\lambda,\qquad
c_{N,\lambda}(x)
=\prod_{j=N-\ell(\lambda)+1}^{N}(1-x^j),
\tag{2}
\]

with multiplier zero if \(\ell(\lambda)>N\).

For the actual-\(p\) reference, put

\[
a_m=\frac{1-x^m}{1-p^m},\qquad
b_m=\frac{x^m-p^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m}.
\tag{3}
\]

Then \(f_m=b_m+a_mH_m\), and

\[
C_N^{\mathrm{Mac}}(p,x)P_\lambda
=d_{N,\lambda}(p,x)P_\lambda,
\]
\[
d_{N,\lambda}(p,x)
=\prod_{(i,j)\in\lambda}
\frac{1-p^{j-1}x^{N-i+1}}
{1-p^jx^{N-i}},
\tag{4}
\]

again with multiplier zero on longer partitions. In (4), \(P_\lambda\) is the monic Macdonald polynomial with parameters \((p,x)\).

For either operator, introduce independent formal activities \(y_m\), graded by \(\deg y_m=m\), and define

\[
T_{\mathbf y}p_\nu=y_\nu p_\nu,\qquad
y_\nu=\prod_m y_m^{\nu_m},\qquad
\mathcal F_N(\mathbf y)=
\operatorname{Tr}^{\mathrm{comp}}(C_NT_{\mathbf y}).
\tag{5}
\]

Thus

\[
[y_\nu]\mathcal F_N
=[p_\nu](C_Np_\nu).
\tag{6}
\]

The right side is an ordinary matrix entry in degree \(|\nu|\). Equation (6) is basis invariant and does not assume a positive or nonsingular limiting Macdonald inner product.

For independent insertion markers \(w_m\), the exact normalized scalar index is

\[
D_N(x)I_N(\mathbf w)
=
\exp\!\left[-\sum_m
\frac{(1-x^m)h_mw_m}{m}\right]
\mathcal F_N^{\mathrm{HL}}(w_mh_m),
\tag{7}
\]

where \(D_N(x)=\prod_{j=2}^{N}(1-x^j)\). The actual-\(p\) expression is

\[
D_N(x)I_N^{\mathrm{Mac}}(\mathbf w)
=R_N(p,x)
\exp\!\left[-\sum_m\frac{a_mH_mw_m}{m}\right]
\mathcal F_N^{\mathrm{Mac}}(w_mH_m).
\tag{8}
\]

Here \(I_N^{\mathrm{Mac}}(\mathbf w)\) marks the residual source in (3), while \(I_N(\mathbf w)\) marks that in (1). Both recover the same original index when every marker is one. The reference factor \(R_N\) is independent of the markers. The \(SU(N)\) singlet exponent has been retained in both expressions.

## Complete coefficientwise degeneration

Take

\[
x_N=\exp(-\tau/N^2+i\gamma/N),
\qquad z=e^{i\gamma}.
\tag{9}
\]

Then \(x_N\to1\) and \(x_N^N\to z\). Fix a complex \(p\) with \(|p|<1\). For every fixed partition \(\lambda\), the multipliers in (2) and (4) converge to

\[
c_\lambda^0=(1-z)^{\ell(\lambda)},
\qquad
d_\lambda^0=
\prod_{i=1}^{\ell(\lambda)}
\frac{1-z}{1-p^{\lambda_i}z}.
\tag{10}
\]

The second identity follows by telescoping the factors in each row. No denominator in (10) vanishes.

The standard specialization

\[
P_\lambda(\,\cdot\,;p,1)=m_\lambda
\tag{11}
\]

holds coefficientwise in every fixed degree, including the Hall–Littlewood case \(p=0\). This specialization is stated in the primary account of [Haglund, Haiman, and Loehr, “Combinatorial theory of Macdonald polynomials I”](https://pmc.ncbi.nlm.nih.gov/articles/PMC549509/), following their definition of the original \(P_\lambda\). It is the only external specialization needed here.

In a fixed degree \(D\), all partitions have length at most \(N\) once \(N\ge D\). The change from the \(P_\lambda(p,x_N)\) basis to the monomial basis converges to the identity. Its inverse therefore also converges. Consequently the finite-dimensional rank operator converges entrywise to

\[
C^0m_\lambda=d_\lambda^0m_\lambda,
\tag{12}
\]

with the first multiplier of (10) in the scalar case.

To compute its power-sum diagonal, expand \(p_\nu\) by grouping equal variable labels. The term in which all \(\ell(\nu)\) labels are distinct is

\[
p_\nu=
\left(\prod_m\nu_m!\right)m_\nu
+\sum_{\ell(\lambda)<\ell(\nu)}A_{\nu\lambda}m_\lambda.
\tag{13}
\]

Every remaining term merges at least two parts. Möbius inversion on these groupings gives

\[
m_\lambda=
\frac{p_\lambda}{\prod_m m_m(\lambda)!}
+\sum_{\ell(\mu)<\ell(\lambda)}
B_{\lambda\mu}p_\mu.
\tag{14}
\]

Thus only the leading term of (13) can return to \(p_\nu\) after (12). Equations (6) and (10)–(14) prove

\[
\boxed{
\lim_N[y_\nu]\mathcal F_N^{\mathrm{HL}}
=(1-z)^{\ell(\nu)},\qquad
\lim_N[y_\nu]\mathcal F_N^{\mathrm{Mac}}
=
\prod_m
\left(\frac{1-z}{1-p^mz}\right)^{\nu_m}.}
\tag{15}
\]

This proves the whole formal source limit, in the original graded completion:

\[
\mathcal F_N^{\mathrm{HL}}
\longrightarrow
\prod_{m\ge1}(1-(1-z)y_m)^{-1},
\]
\[
\mathcal F_N^{\mathrm{Mac}}
\longrightarrow
\prod_{m\ge1}
\left(1-\frac{1-z}{1-p^mz}y_m\right)^{-1}.
\tag{16}
\]

Every coefficient of the formal logarithm depends on finitely many coefficients of \(\mathcal F_N\), whose constant term is one. Hence (16) also holds after taking formal logarithms:

\[
[y_m^r]\log\mathcal F_N^{\mathrm{HL}}
\longrightarrow\frac{(1-z)^r}{r},
\]
\[
\boxed{
[y_m^r]\log\mathcal F_N^{\mathrm{Mac}}
\longrightarrow
\frac1r\left(\frac{1-z}{1-p^mz}\right)^r.}
\tag{17}
\]

All mixed-mode connected coefficients tend to zero. The statement concerns each fixed coefficient; no uniformity as its degree grows with \(N\) is asserted.

## A physical positive limiting pole

Set \(\gamma=\pi\), so \(z=-1\), and choose the legal full physical torus point

\[
u=v=t,\qquad p=-t,\qquad q=-x_Nt,
\qquad 0<t<1.
\tag{18}
\]

For \(s=t^m\), the limiting scalar activities are

\[
h_m^0=
\begin{cases}
4s/(1+s)^2,&m\ \text{odd},\\
0,&m\ \text{even}.
\end{cases}
\tag{19}
\]

For the actual-\(p\) reference,

\[
H_m^0=
\begin{cases}
s(3-s)/(1+s),&m\ \text{odd},\\
s,&m\ \text{even}.
\end{cases}
\tag{20}
\]

The first-mode activities multiplying the geometric series in (16) are therefore

\[
A_{\mathrm{HL}}(t)=\frac{8t}{(1+t)^2},
\qquad
A_{\mathrm{Mac}}(t)=
\frac{2t(3-t)}{1-t^2}.
\tag{21}
\]

In the actual-\(p\) case, the first-mode connected coefficient of the exact marked source satisfies

\[
[w_1^r]\log
\frac{D_NI_N^{\mathrm{Mac}}(\mathbf w)}{R_N}
\longrightarrow
\frac{A_{\mathrm{Mac}}(t)^r}{r},
\qquad r\ge1.
\tag{22}
\]

All other independent markers are set to zero when extracting this coefficient. The singlet term in (8) is linear in \(w_1\), and its coefficient tends to zero because \(a_1\to0\); it does not change (22).

The exact useful values are

| Physical radius | \(A_{\mathrm{HL}}\) | \(A_{\mathrm{Mac}}\) | First-mode pole of the limiting Macdonald series |
| --- | --- | --- | --- |
| \(t=2/9\) | \(144/121\) | \(100/77\) | \(w_1=77/100\) |
| \(t=1/4\) | \(32/25\) | \(22/15\) | \(w_1=15/22\) |

In particular, a summable majorant independent of \(N\) cannot dominate the absolute connected mode coefficients all the way to the physical marker value one. If numbers \(M_r\) satisfied

\[
\sup_N\left|
[w_1^r]\log
\frac{D_NI_N^{\mathrm{Mac}}(\mathbf w)}{R_N}
\right|\le M_r,
\qquad \sum_{r\ge1}M_r<\infty,
\tag{23}
\]

then (22) would force \(M_r\ge A_{\mathrm{Mac}}(t)^r/r\), contradicting the table. Any absolute multimode cluster majorant includes this pure first-mode subsequence, so it has the same obstruction.

This conclusion is stronger than failure of a separate source-eigenvalue estimate: (22) is an actual coefficient of the signed connected trace after finite-rank scalar integration. It is narrower than a pressure obstruction. It does not exclude a rank-dependent majorant of subquadratic cost, an analytic continuation, or a resummation that retains the finite-rank cutoff.

## Negative limiting pole

A second legal choice,

\[
u=v=-t,\qquad p=t,\qquad q=x_Nt,
\tag{24}
\]

gives

\[
h_m^0=
\begin{cases}
-4t^m/(1-t^m)^2,&m\ \text{odd},\\
0,&m\ \text{even},
\end{cases}
\]
\[
H_m^0=
\begin{cases}
-t^m(3+t^m)/(1-t^m),&m\ \text{odd},\\
t^m,&m\ \text{even}.
\end{cases}
\tag{25}
\]

The first-mode geometric activities have magnitudes

\[
B_{\mathrm{HL}}(t)=\frac{8t}{(1-t)^2},
\qquad
B_{\mathrm{Mac}}(t)=
\frac{2t(3+t)}{1-t^2}.
\tag{26}
\]

At \(t=2/9\), these equal \(144/49\) and \(116/77\); the limiting poles are respectively \(-49/144\) and \(-77/116\). At \(t=1/4\), they equal \(32/9\) and \(26/15\), with poles \(-9/32\) and \(-15/26\).

Both examples retain the full balance relation and lie on the same original four-phase torus. Equation (24) also shows why a negative physical activity should be resummed rather than replaced by its modulus.

## Exact first two scalar cumulants

There are useful finite-rank identities behind the degeneration. Let \(\mathbb E_{N,x}^{\mathrm{sc}}\) be normalized integration against the complete scalar reference, defined analytically for \(|x|<1\), and let

\[
Y=(1-x)|\operatorname{Tr}U|^2.
\]

The finite Hall–Littlewood norm gives

\[
\boxed{
\mathbb E_{N,x}^{\mathrm{sc}}Y=1-x^N,\qquad
\operatorname{cum}_2(Y)
=(1-x^N)(1-x^{N-1}).}
\tag{27}
\]

For completeness, use \(p_1=P_{(1)}\) and

\[
p_1^2=P_{(2)}+(1+x)P_{(1,1)}.
\]

The corresponding normalized squared norms are

\[
\frac{1-x^N}{1-x},
\qquad
\frac{(1-x^N)(1-x^{N-1})}
{(1-x)(1-x^2)}.
\]

Consequently

\[
\frac12\mathbb E Y^2
=(1-x^N)
\left(1-\frac{1+x}{2}x^{N-1}\right).
\]

Subtracting \((\mathbb E Y)^2/2\) proves the second identity. Analytic continuation removes the apparent special denominator at \(x=-1\) when the normalized expressions are continued there.

The physical scalar \(SU(N)\) first-mode variable is \(Y-(1-x)\), so its mean is \(x-x^N\); every cumulant of order at least two is unchanged. Thus the first two connected coefficients are uniformly bounded for \(|x|\le1\). They do not imply an all-order convergent physical cluster expansion: (22) and (26) provide the contrary coefficientwise test.

## The complete pressure on this arc is zero

The whole original index, with every physical source mode restored, obeys the existing complete scalar-arc estimate. On either (18) or (24),

\[
|1-x_N|\le\frac{\pi}{N}+\frac{\tau}{N^2}.
\]

The bound in [extensive-trace.md](extensive-trace.md), before source truncation, gives

\[
|I_N|
\le
\frac{|1-x_N|}{(r_N;r_N)_N}
\exp\!\left[N^2 C(t)|1-x_N|\right],
\qquad
r_N=e^{-\tau/N^2},
\tag{28}
\]

where \(C(t)\) is finite and independent of rank. Since

\[
\log(r_N;r_N)_N^{-1}=O_\tau(N\log N),
\]

equation (28) implies

\[
\boxed{
\limsup_NN^{-2}\log(1+|I_N|)=0.}
\tag{29}
\]

The same estimate holds uniformly for each fixed bounded disk of a common insertion marker, and for any fixed finite collection of independently marked source modes. This establishes only subquadratic growth, not uniform boundedness in rank.

The poles in the table are poles of the coefficientwise limiting series. They are not poles of the original finite-\(N\) marked integral, which is entire in a finite set of source markers, and they do not prove the existence or location of finite-rank zeros. Equations (22) and (29) are compatible: rank and source summation cannot be exchanged across that limiting pole using a rank-independent summable Taylor bound.

## Scope for continuation

The proved result is a full graded coefficientwise degeneration, exact low connected moments, and a physical obstruction to one class of unresummed absolute connected expansions. No common-marker infinite-mode rank interchange is used. In particular, (16) is not asserted to be the pointwise large-rank value of the complete index at marker one.

An effective continuation must keep a finite-rank resummation, or use a rank-dependent estimate with logarithmic cost \(o(N^2)\). The actual-\(p\) product trace may still admit such an estimate. The present calculation neither proves that estimate nor rules it out.
