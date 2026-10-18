# Scalar moving pole and transport scale

Date: 2026-10-18. The normalized half-index has an exactly computable exterior boundary layer of width \(1/N\). Its growth remains subexponential at scale \(N^2\) until exponentially close to the first pole. This provides a sharp interpretation of the general exterior domain proved in [scalar-exterior-bound.md](scalar-exterior-bound.md): that domain controls scalar degrees of order \(N^3\), but its Cauchy decay alone does not separate coefficient windows a distance of order \(N^2\) apart. The statements below are deductions from the exact half-index product, not a dressed-phase coefficient theorem.

## Exact scaled product

Use \(t=x_1\) and set \(x_2=x_3=0\), so the remaining single-letter index is \((t-p)/(1-p)\). With \((a;p)_\infty=\prod_{j\ge0}(1-ap^j)\), the exact products recorded in [scalar-degree.md](scalar-degree.md) give

\[
I_N^U(t,p)=\frac{(p;p)_\infty}{(t;t)_N(t^Np;p)_\infty},
\qquad
P_N^U(t,p):=(t;t)_NI_N^U(t,p)
=\frac{(p;p)_\infty}{(t^Np;p)_\infty}.
\tag{1}
\]

For \(SU(N)\), the corresponding scalar numerator is

\[
P_N^{SU}(t,p)=\frac{(tp;p)_\infty}{(t^Np;p)_\infty}.
\tag{2}
\]

Fix \(0<p<1\), write \(a=-\log p\), and put \(t=e^{\eta/N}\). Then

\[
\boxed{
P_N^U(e^{\eta/N},p)
=F_p(\eta):=\frac{(p;p)_\infty}{(pe^\eta;p)_\infty},
\qquad \operatorname{Re}\eta<a.
}
\tag{3}
\]

The right side is independent of \(N\). The \(SU(N)\) expression has the same limit, uniformly on compact subsets of this half-plane, because its additional factor \((pe^{\eta/N};p)_\infty/(p;p)_\infty\) tends to one.

The scalar expansion is also exact:

\[
P_N^U(t,p)
=\sum_{m\ge0}p^m(p^{m+1};p)_\infty\,t^{Nm}.
\tag{4}
\]

These coefficients are nonnegative after fixing the real number \(p\in(0,1)\). Consequently, for every real \(\eta<a\),

\[
\max_{|t|=e^{\eta/N}}|P_N^U(t,p)|=F_p(\eta).
\tag{5}
\]

This positivity is only a fact about the one-variable specialization in (4). No positivity of the original multivariable signed index is used or inferred.

## Pole and growth

The first poles lie at

\[
t_j=p^{-1/N}e^{2\pi i j/N},\qquad 0\le j<N,
\tag{6}
\]

and are simple. At each of them,

\[
\lim_{t\to t_j}(1-pt^N)P_N^U(t,p)=1.
\tag{7}
\]

For \(N>1\), the numerator in (2) does not cancel these first poles, so the same obstruction to a fixed exterior annulus holds for \(SU(N)\). Their distance from the unit circle is

\[
p^{-1/N}-1=\frac aN+O(N^{-2}).
\tag{8}
\]

More precisely, set \(\delta=a-\eta>0\). Separating the first denominator factor in (3) gives

\[
F_p(a-\delta)
=\frac1{1-e^{-\delta}}
\prod_{j\ge1}\frac{1-p^j}{1-e^{-\delta}p^j}
=\frac{1+O_p(\delta)}{\delta}.
\tag{9}
\]

Thus a sequence \(\delta_N\downarrow0\) satisfies

\[
\log\max_{|t|=\exp((a-\delta_N)/N)}|P_N^U(t,p)|
=\log(1/\delta_N)+O_p(1).
\tag{10}
\]

In particular, every choice with \(\log(1/\delta_N)=o(N^2)\), including any power of \(N^{-1}\), has zero \(N^2\) growth rate. A positive rate \(c\) appears if \(\delta_N=e^{-cN^2+o(N^2)}\). This is a statement about distance to the already moving pole; it is not uniform boundedness on a rank-independent exterior neighborhood.

Equation (4) makes the associated coefficient scale explicit. If \(m/N\to\kappa>0\), then

\[
\log [t^{Nm}]P_N^U(t,p)
=-am+o(1)=-a\kappa N+o(N).
\tag{11}
\]

The first moving pole therefore produces scalar tails at an \(N\) exponent when the scalar degree is of order \(N^2\). It has no positive entropy at scale \(N^2\) in this specialization.

## Cauchy consequence

Let \(Q_N(t)=\sum_{k\ge0}q_{N,k}t^k\) take values in any coefficient Banach space, for example a finite transverse-window norm or a transverse Wiener norm. Suppose it is holomorphic up to a circle \(R_N=e^{\varepsilon_N}>1\) and bounded there by \(M_N\). Cauchy's inequality gives, for every finite scalar window \(W_N\subseteq[K_N,\infty)\),

\[
\sum_{k\in W_N}\|q_{N,k}\|
\le |W_N|M_NR_N^{-K_N}.
\tag{12}
\]

If \(K_N/N^2\to\kappa\), \(\log |W_N|=o(N^2)\), and \(\varepsilon_N=c/N+O(N^{-2})\), the decay in (12) is only

\[
K_N\log R_N=c\kappa N+o(N).
\tag{13}
\]

Hence, if \(\log M_N\le N^2B+o(N^2)\), this argument gives an upper entropy \(B\), with no strict improvement from the scalar displacement. In particular it does not yield the strict bridge-defect gap required by [scalar-transport.md](scalar-transport.md). If one could separately prove \(\log M_N=o(N^2)\) for the relevant transverse projection of the defect, that stronger estimate would suffice against a positive source entropy; exterior holomorphy itself supplies no such estimate.

The scale changes at \(K_N\asymp N^3\): then the same radial gain is of order \(N^2\). This matches the actual cubic maximal scalar degree in transverse sectors of degree \(O(N^2)\), rather than the desired transport between two finite intensive scalar charges.

## What the analytic data do not force

A simple family shows why the missing relative estimate is substantial. This example concerns implications of analytic bounds and same-rank principal parts; it is not another index or a family satisfying every rank recursion.

Fix positive \(S,\kappa,\nu\), put \(A_N=\lfloor e^{SN^2}\rfloor\), \(k_N=\lfloor\kappa N^2\rfloor\), \(d_N=\lfloor\nu N^2\rfloor\), and define

\[
\widetilde I_N(t,p)=I_N^U(t,p)+A_Nt^{k_N}p^{d_N}.
\tag{14}
\]

Its normalized numerator is

\[
\widetilde P_N=P_N^U+(t;t)_N A_Nt^{k_N}p^{d_N}.
\tag{15}
\]

The added term is entire. It leaves every principal part of \(I_N^U\), and every value of \(P_N^U\) at a scalar root whose order is at most \(N\), unchanged at that rank. On \(|t|=e^{c/N}\), \(|p|\le p_0<e^{-c}\), it obeys

\[
|(t;t)_N A_Nt^{k_N}p^{d_N}|
\le \exp\!\left[N^2(S+\nu\log p_0)+O_{c,\kappa}(N)\right],
\tag{16}
\]

because \(\prod_{j=1}^N(1+e^{cj/N})\le(1+e^c)^N\). Thus the same shrinking analytic domain, the same moving poles, and ordinary \(e^{O(N^2)}\) boundary growth permit a large isolated source contribution.

The original product (1) has at most \(e^{O(N)}\) absolute coefficient mass in every box \(0\le k,d\le C N^2\). Indeed, its coefficient majorant is

\[
\frac1{(t;t)_N}
\prod_{j\ge1}(1+p^j)
\prod_{j\ge1}(1-t^Np^j)^{-1}.
\tag{17}
\]

An occupation in the last product is bounded in number by the partition count of its \(p\)-degree; the first product contributes at most the partition count of its \(t\)-degree. Summing the two \(p\)-degrees and the scalar degree over a polynomial box costs a polynomial factor. The usual partition bound \(p(m)\le e^{O(\sqrt m)}\) proves the claim. Therefore (14) has local coefficient rate \(S\) at \((\kappa,\nu)\), while a fixed later scalar window with the same transverse center has rate at most zero.

For \(b_N=(1-t^N)\widetilde I_N\), the added source produces the two exact defect terms

\[
A_Nt^{k_N}p^{d_N}-A_Nt^{k_N+N}p^{d_N}.
\tag{18}
\]

Their combined scalar sum vanishes, but each coefficient has entropy \(S\). This is exactly the obstruction retained by the signed transport alternative: an analytically harmless finite correction can carry the full source entropy in the defect corridor. Excluding it for the actual index requires information about its signed coefficients or a stronger relative bound, beyond the exterior analytic domain and its \(e^{O(N^2)}\) growth.
