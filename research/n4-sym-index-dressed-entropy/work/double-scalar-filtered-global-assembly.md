# Original filter and whole-correction assembly

Date: 2026-10-22. This note identifies the exact scalar filter, transverse extraction, charge basis, and comparison scale needed to use the bounded whole correction in the original coefficient problem. Holding the two period fugacities fixed shifts both scalar charges by the fixed third charge. Once this shift is retained, the original and period-coordinate filters give the same dressing gain. Their exterior kernels have modulus at most one, so an angular-complement estimate relative to the unshifted physical pressure incurs no adverse scalar-filter factor.

The contour being estimated remains the root-only whole correction. No new raw-current norm or global index asymptotic is proved here. The results below give its exact filtered interface and distinguish existing inward phase estimates from the exterior estimate still needed for that interface.

The original coefficient problem is [the specified question](../input/81-n4-sym-index-dressed-entropy.md). The whole-current transport is [bounded base scalar transport](double-scalar-bounded-base-scalar-transport.md), and the local estimate is [adaptive far current](double-scalar-adaptive-far-current.md). The earlier general filter comparison is [fixed exterior scalar radius](double-scalar-fixed-exterior-radius.md).

## Physical charge and transverse extraction

The independent physical index variables are

$$
(x_1,x_2,x_3,y)=(t,u,w,p),
\qquad q=\frac{tuw}{p}.
\tag{1}
$$

Their exponents are the specified quotient charges

$$
(a_1,a_2,a_3,a_4)
=(Q_1+J_2,Q_2+J_2,Q_3+J_2,J_1-J_2).
\tag{2}
$$

Fix integral transverse charges \((q_{3,N},q_{4,N})\), and set

$$
C_N(t,u)
=[w^{q_{3,N}}p^{q_{4,N}}]\,I_{SU(N)}(t,u,w,p).
\tag{3}
$$

The physical transverse coefficient cone is \(q_{3,N}\ge0\), \(q_{4,N}\ge-q_{3,N}\). The finite balancing formula and this cone are given in [double scalar pole](double-scalar-pole.md), equation (4). The abelian inverse is multiplied into the physical generating function before this extraction.

On the double-onset face, use positive period decays \(a,b\):

$$
|w|=e^{-(a+b)},\qquad |p|=e^{-a}.
\tag{4}
$$

The exact modulus of the transverse Cauchy weight is

$$
\boxed{
\exp\!\left[(a+b)q_{3,N}+a q_{4,N}\right].
}
\tag{5}
$$

If (4) is held fixed while \(t,u\) move to exterior radii, then
\(|q|=\exp[-b+\delta_t+\delta_u]\). The chosen exterior radius must remain inside the original strict remaining-fugacity source chamber.

On the diagonal geometric face \(a=b=\beta\), write the core data of [double-scalar geometry](double-scalar-geometry.md), equations (21)–(23), as

$$
\alpha_0=(B+C,B+C,B,0),\qquad
S_0=P_0+2\beta B,\qquad B,C>0.
\tag{6}
$$

The double-dressed target is

$$
\alpha=(B+C+A_1,B+C+A_2,B,0),
\qquad A_1,A_2>0.
\tag{7}
$$

Here \(A_1,A_2\) are fixed intensive dressing amounts. The diagonal scalar phase is \(\zeta=e^{2\pi i d_0}\), where the geometric parameterization gives \(0<d_0<1/3\), approaching \(1/3\) at high density. A finite root chosen on this family has order at least four.

## Period-coordinate charge shift

Local saddle calculations often use \((t,u,p,q)\), with \(w=pq/(tu)\). The exact monomial transformation is

$$
t^{a_1}u^{a_2}w^{a_3}p^{a_4}
=
t^{a_1-a_3}u^{a_2-a_3}
p^{a_3+a_4}q^{a_3}.
\tag{8}
$$

Thus the new integer charge basis is

$$
(a_1-a_3,\ a_2-a_3,\ a_3+a_4,\ a_3).
\tag{9}
$$

It is an invertible integer transformation. In particular,

$$
\boxed{
\widetilde C_N(t,u)
:=[p^{q_{3,N}+q_{4,N}}q^{q_{3,N}}]\,
I_{SU(N)}\!\left(t,u,\frac{pq}{tu},p\right)
=(tu)^{-q_{3,N}}C_N(t,u).
}
\tag{10}
$$

At fixed \(|p|=e^{-a}\), \(|q|=e^{-b}\), its transverse Cauchy weight is still exactly (5). The third chiral radius is now \(e^{-a-b-\delta_t-\delta_u}\). The remaining source chamber and any contour moves must be read in this chosen coordinate convention.

The diagonal core scalar charges in this basis are \((C,C)\), and the dressed scalar targets are \((C+A_1,C+A_2)\). A calculation which holds \(p,q\) fixed but uses outward slope \(B+C\) has mixed the two charge bases.

## Compact scalar filter

Put \(n=N^2\). For a fixed prescribed window of radius \(\varepsilon\), choose integers \(K_i,M_i\ge0\), \(i=1,2\), such that

$$
[K_i,K_i+M_i]
\subset
\{L\in\mathbb Z:|L/n-\alpha_i|<\varepsilon\},
\tag{11}
$$

strictly inside that interval, with

$$
M_i/n=\omega_i+o(1),\qquad
\omega_i>0,\qquad \omega_i=O(\varepsilon).
\tag{12}
$$

The transverse charges in (3) are also chosen inside the corresponding window. Write \(\Lambda_i=K_i+M_i/2\), and center the support so that
\(\Lambda_i/n\to\alpha_i\).

For phases \(|\zeta_i|=1\), the exact filter is

$$
\mathcal L_N(c)
=
\sum_{j_1=0}^{M_1}\sum_{j_2=0}^{M_2}
2^{-M_1-M_2}
\binom{M_1}{j_1}\binom{M_2}{j_2}
\zeta_1^{K_1+j_1}\zeta_2^{K_2+j_2}
c_N(K_1+j_1,K_2+j_2,q_{3,N},q_{4,N}).
\tag{13}
$$

Its absolute weights sum to one. Therefore its modulus is bounded by the largest absolute signed coefficient in the original four-charge window. No positivity of an index coefficient is required.

In the original variables, (13) pairs \(C_N\) with

$$
\Phi_i(z)
=\zeta_i^{K_i}z^{-K_i}
\left(\frac{1+\zeta_i/z}{2}\right)^{M_i},
\qquad \frac{dz}{2\pi iz}.
\tag{14}
$$

In period coordinates set

$$
\widetilde K_i=K_i-q_{3,N},\qquad
\widetilde\Lambda_i=\Lambda_i-q_{3,N}.
\tag{15}
$$

Equations (10) and (14) show that the same pairing uses \(\widetilde C_N\), the filter with \(K_i\) replaced by \(\widetilde K_i\), and the single overall phase \((\zeta_1\zeta_2)^{q_{3,N}}\). That phase has modulus one and must not be confused with a changed coefficient weight.

For the targets (7), \(\widetilde K_i\ge0\) for all sufficiently small fixed windows and large \(N\), since \(C+A_i>0\). If the transverse charge is centered at a retained rank instead of \(N\), (15) remains exact; its midpoint can then differ from \((C+A_i)N^2\) by \(O(N)\).

## Exact radial and angular weight

For \(z=\zeta_i e^{\delta+i\theta}\), the modulus of (14) is

$$
|\Phi_i(z)|
=
e^{-\Lambda_i\delta}
\left[
\cosh^2(\delta/2)-\sin^2(\theta/2)
\right]^{M_i/2}.
\tag{16}
$$

Equivalently,

$$
|\Phi_i(z)|
=
e^{-\Lambda_i\delta}
\cosh(\delta/2)^{M_i}
\exp\!\left[
\frac{M_i}{2}
\log\!\left(
1-\frac{\sin^2(\theta/2)}{\cosh^2(\delta/2)}
\right)
\right].
\tag{17}
$$

This separates the exact angular suppression from the radial maximum. On every exterior circle,

$$
\boxed{
\max_\theta|\Phi_i|
=e^{-K_i\delta}
\left(\frac{1+e^{-\delta}}2\right)^{M_i}
\le1
\qquad(\delta>0).
}
\tag{18}
$$

The same inequality holds in period coordinates when \(\widetilde K_i\ge0\). Thus a scalar angular-complement estimate already bounded by the physical baseline \(P_0\), with a strictly negative \(N^2\)-scale gap, needs no adverse scalar-filter allowance. The fixed transverse factor (5) is still present.

For the sharp local comparison it is useful to retain instead

$$
\log\max_\theta|\Phi_i|
\le-\Lambda_i\delta+\frac{M_i\delta^2}{8}.
\tag{19}
$$

Suppose the local physical outward baseline, in the same charge coordinates as the filter, is

$$
P_0+\alpha_{0,1}\delta_t
+\alpha_{0,2}\delta_u
+C_\beta(\delta_t^2+\delta_u^2).
\tag{20}
$$

Combining (19) with (20) leaves

$$
-A_1\delta_t-A_2\delta_u
+C_\beta(\delta_t^2+\delta_u^2)
+\frac18\sum_i\omega_i\delta_i^2.
\tag{21}
$$

In period coordinates both \(\alpha_i\) and \(\alpha_{0,i}\) decrease by \(B\), so their difference is still \(A_i\). This is the basis-independent dressing gain.

At one sufficiently small fixed \(\delta_t=\delta_u=\delta_*>0\), (21) is strictly negative. It gives an \(N^2\)-scale filtered gain and beats any fixed \(e^{-cN}\) rank loss. The coefficient of the linear outward action in (20) is essential: an unspecified \(C_\beta\delta N^2\) allowance need not leave a positive dressing gain.

## Whole-correction integral

Let \(\widehat{\mathcal R}_{N,D}\) denote the bounded root-only whole correction after its actual original-root pairing, with all physical normalizations retained. These include the original Weyl and auxiliary factorials, scalar prefactors, abelian removal, full source, and any original collective insertion. This is the correction

$$
\left\langle
\frac{B^D-(b+\rho)^D}{D!},\,\Omega_D
\right\rangle
\tag{22}
$$

with its original outer operation. It is not the whole physical index or an arbitrary fixed-deficit Young term.

The global scalar contribution to be estimated is the actual four-variable pairing

$$
\boxed{
\begin{aligned}
\mathfrak E_{N,D}(\delta_*)
={}&
\int_{|t|=|u|=e^{\delta_*}}
\Phi_1(t)\Phi_2(u)\,
[w^{q_{3,N}}p^{q_{4,N}}]
\widehat{\mathcal R}_{N,D}(t,u;w,p)\\
&\hspace{28mm}\times
\frac{dt}{2\pi it}\frac{du}{2\pi iu}.
\end{aligned}
}
\tag{23}
$$

One may use the equivalent period-coordinate extraction (10), with precisely the shifted indices (15). The transverse torus is integrated as well; a pointwise scalar-slice estimate is not itself (23).

Bounded base scalar transport proves that the whole exterior scalar-torus pairing of (22) can be moved from its initial small positive radius to \(\delta_*\), within its stated cone and source chamber. It preserves the fixed original-root pairing and Fourier operation. The actual-far decomposition is then used locally at \(\delta_*\). This order does not require a separate scalar transport for each far degree.

A sufficient global estimate for (23) has two parts. On both dominant chemical charts, use the sharp baseline (20) and the supplied local whole-correction norm. On the angular complement, a bound of the form

$$
\left|
\widehat{\mathcal R}_{N,D}
\right|
\le
\exp\!\left[(N^2-1)P_0-\gamma N^2+o(N^2)\right]
\tag{24}
$$

for the actual retained operation is enough, uniformly on the transverse phases in that complement. Equation (18) and (5) give the same negative gap after filtering. An integrated version of (24) is sufficient as well; no pointwise supremum is logically required.

Put

$$
\mathcal E_N=(N^2-1)P_0
+(a+b)q_{3,N}+a q_{4,N}.
\tag{25}
$$

Under these local and complementary estimates, (23) is bounded by
\(\exp[\mathcal E_N-cN^2+o(N^2)]\).
For a family of deficits, the exact coefficient-weighted sum must satisfy the corresponding estimate. Summing polynomially many already normalized terms changes no \(N^2\)-rate, but unaccounted factorials, contour weights, or a dense-deficit remainder cannot be omitted.

## Original root chart and gauge filter

The compact original-root chart at rank \(r=N-D\) is

$$
v_i=e^{2\pi i(c+\xi_i)},\qquad
\xi_i\in[-L,L],\qquad
\sum_{i=1}^r\xi_i=0,\qquad c\in\mathbb R/\mathbb Z.
\tag{26}
$$

Its mean is taken before any auxiliary is exposed. The normalized common-rotation integral is one, and the coarea measure is

$$
d^ry
=\sqrt r\,dc\,dH_{r-1}(\xi)
=r\,dc\,\delta\!\left(\sum_i\xi_i\right)d^r\xi.
\tag{27}
$$

After exposing \(j\) original marks, \(n=r-j\) unexposed roots have affine trace
\(\sum_{i=1}^n\xi_i+\sum_{\ell=1}^j a_\ell=0\)
and measure \(r\,dc\,d^ja\,dH_{n-1}/\sqrt n\). These identities are in [common original-root mean](double-scalar-common-mean.md). The real Fourier character implements this original trace. Auxiliary offsets do not enter it, and clearing or recentering the analytic core does not assign them new marks.

The gauge localization insertion is a different filter from (13). It is the polynomial \(C_{K_{\rm g}}(Q_N)\), with

$$
Q_N=1-\frac{p_1p_{-1}}{N^2},\qquad
K_{\rm g}=\left\lceil\Lambda_{\rm g}N^2/\beta^2\right\rceil,
\tag{28}
$$

from [analytic localization](double-scalar-analytic-localization.md). Its complementary polynomial satisfies \(C_{K_{\rm g}}+D_{K_{\rm g}}=1\) exactly, including on complex auxiliary alphabets. The full \(N\)-slot statistic, original source fields, and original Fourier trace remain in every current. The gauge parameter \(\Lambda_{\rm g}\) may be chosen large for that localization theorem; it is unrelated to the charge-window widths \(\omega_i=O(\varepsilon)\) in (12).

A hard indicator of (26) is not the same object as the analytic gauge filter. The former can multiply a pointwise current identity, but its complement remains to be controlled. The whole-index signed-functional theorem cannot be applied to that hard restriction merely because it is called a central chart.

## Existing global phase estimate

There is an actual global theorem on the inward scalar side. For \(|t|=r<1\), \(|u|=s<1\), [signed two-scalar functional](double-scalar-functional.md), equations (30) and (32)–(34), proves

$$
\begin{aligned}
\log|I_N^{SU}|
\le{}&(N^2-1)P(\beta\mathbf t)
-cN^2/\beta^2\\
&+N\log\frac{1-rs}{(1-r)(1-s)}
+\log\frac4{1-rs}+C/\beta^2
\end{aligned}
\tag{29}
$$

outside two fixed dominant chemical neighborhoods. Analytic localization gives the analogous statement for its central and diffuse polynomial insertions. The two neighborhoods are conjugate: in the high-density limit the chiral phases approach \(1/3\) or \(2/3\), with the matching period-angle signs. Other limiting angular-root configurations have a strict smaller regular-source action.

Equation (29) is a bound for the actual whole signed gauge integral at inward radii. It is not (24) for the exterior correction (22), and not an estimate for a hard original-root chart. Inside the two boxes, the global regular-source argument only supplies the central pressure with an \(O(N^2/\beta)\) allowance; that allowance is not a sharp local pressure theorem.

The scalar filter also suppresses the conjugate phase when it is centered at one selected \(\zeta_i\). At zero radius displacement its rate is
\(-M_i\log|\cos(\theta_i/2)|\).
For a fixed separated phase this is \(O(\varepsilon N^2)\), and for an edge at angular distance \(O(\beta)\) it is only \(O(\varepsilon\beta^2N^2)\). Thus the charge-window filter cannot absorb an arbitrary fixed positive pressure error as the prescribed window shrinks. A genuine complementary gap such as (24), or a sharp weighted envelope, is the required input. For the correction estimate, both dominant charts can instead be treated by the same radial dressing gain (21).

## Selected signal and deficit scope

At a selected common scalar root \(\zeta\) of exact order \(d\ge4\), the largest interaction rank contributing one pole in each scalar is

$$
r_*=N-2d.
\tag{30}
$$

The exact double-residue coefficient identified in double scalar pole, equations (13)–(14), is

$$
\zeta^{-L_1-L_2}
\frac{\overline{\mathcal F}_{N-2d;\,q_{3,N},q_{4,N}}(\zeta,\zeta)}{d^4}.
\tag{31}
$$

The bar includes abelian removal before the displayed transverse extraction. The coefficient filter preserves the displayed scalar frequency. Formula (31) is an algebraic summand, not an already established nonzero macroscopic endpoint theorem.

If its required endpoint lower bound has size

$$
N^{-C}
\exp\!\left[
((N-2d)^2-1)P_0
+(a+b)q_{3,N}+a q_{4,N}
\right],
\tag{32}
$$

then its loss relative to (25) is

$$
\boxed{4dP_0N+O(1).}
\tag{33}
$$

A correction bounded merely by \(e^{-cN}\) relative to the full-rank baseline is therefore not automatically smaller. The constant must beat (33), or an \(N^2\)-scale gain such as (21) must be used.

The local far reduction proves \(f\ge1\) and \(K\le C f\) for its nonzero blocks. It does not prove \(f\ge cD\): the common unmarked central population can remain large. Hence its \(e^{-cNf}\) estimate is not by itself an \(e^{-\gamma ND}\) deficit tail. The exact sector-support theorem has a separate \(D/3\) far count for its own completed attached-current representation, and the bounded-deficit common-circle theorem gives its own fixed exterior domain. Neither statement supplies the missing norm of an unrestricted large-deficit tail. A tail used in a filtered finite-deficit argument must belong to the same exact decomposition and retain all its current terms.

## Algebraic cancellation scope

At fixed transverse charge, the full \(U(N)\) index has only separate scalar-axis root divisors, with the shared rank budget described in double scalar pole. The abelian inverse appears to introduce \(1/(1-tu)\). This mixed factor cancels in the complete \(SU(N)\) coefficient: at generic \(tu=1\), the Ward specialization gives \(\mathcal F=1\), while the node vacuum logarithm is zero, so \(I_N^U(t,t^{-1})=0\) for \(N\ge1\). After clearing the separate scalar denominators, its polynomial numerator is therefore divisible by \(1-tu\). Multiplication by the remaining abelian exponential preserves that zero coefficientwise.

This argument concerns the complete rank and transverse sum. It does not license deletion of the mixed factor from an isolated \(\overline{\mathcal F}_0\) term, and the \(U(N)\) joint pole-order budget is not automatically unchanged at an inverse-root pair \(tu=1\). At the selected root in (30), \(\zeta^2\ne1\), so the abelian inverse is regular and the rank comparison (30)–(33) is unaffected.

Likewise, cancellation of apparent nome poles in the bounded whole correction applies to that whole current, with its original source and faces. It is not a cancellation theorem for each old inward layer, each far coefficient, the complete index remainder, or an independently chosen dense-deficit tail.
