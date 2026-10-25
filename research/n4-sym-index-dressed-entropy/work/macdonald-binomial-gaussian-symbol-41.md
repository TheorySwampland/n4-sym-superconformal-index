# A Gaussian symbol for the unchanged binomial filter

Date: 2026-10-25. Batch 41, starting from baseline \(\texttt{05dc3aa}\). The full original central and diffuse binomial filters admit an exact Gaussian–Laguerre representation with their threshold and rank normalization unchanged. At the variance parameter \(\lambda=2K\), the central symbol has exponentially small Gaussian total variation when \(K-J\) is proportional to \(K\), while the complementary pair has asymptotically the minimum possible total variation. The same statement holds with an additional weight \(e^{\theta|z|^2}\) for every fixed \(0\le\theta<1/2\).

This is an exact statement about the **grouped filter symbols**. The Gaussian compensation \(e^{-\lambda PQ/N^2}\) remains inside the coherent current. A bound for that completed current, including its normal derivatives and coefficient chamber, is a separate input. The representation does not turn the filter into a harmless scalar multiplier of an uncompensated operator trace.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The original filter convention is the one in [the batch-37 note](macdonald-filter-normal-order-obstruction-37.md#exact-binomial-coefficient-and-sign). Every deduction below is analytic; no numerical worker or rank scan is used. The results await independent review.

## Original filter and Gaussian parameter

Retain the prescribed integer \(J\), with \(0\le J<K\), and define
\[
L=K-J,\qquad
C_K(Q)=\sum_{j=0}^J\binom KjQ^j(1-Q)^{K-j},
\qquad
D_K(Q)=1-C_K(Q).
\tag{1}
\]
In particular, if the original rule is \(J=\lfloor\tau K\rfloor\), that rule is unchanged. Write
\[
F_C(x)=C_K(1-x),\qquad F_D(x)=1-F_C(x).
\]
The exact coefficient identity is
\[
F_C(x)
=\sum_{s=L}^K
(-1)^{s-L}\binom Ks\binom{s-1}{L-1}x^s.
\tag{2}
\]

Let \(P,Q\) be commuting complex variables, and put
\[
x=\frac{PQ}{N^2},
\qquad
a=\frac{\sqrt\lambda}{N},
\qquad
d\gamma(z)=\frac1\pi e^{-|z|^2}\,d^2z,
\qquad \lambda>0.
\tag{3}
\]
The symbol \(Q\) in (3) is the second commuting variable, not the filter argument in (1). For the gauge application, \(P=p_1(Z)\) and \(Q=p_1(Z^{-1})\).

The compensated coherent kernel is
\[
\boxed{
\mathscr K_\lambda(z;P,Q)
=\exp\!\left[
a(zP+\bar zQ)-a^2PQ
\right].
}
\tag{4}
\]
The relation \(\lambda=a^2N^2\) retains the original \(N^{-2}\) normalization in the filter.

## Exact grouped Laguerre symbol

Use the ordinary Laguerre polynomial
\[
\mathcal L_s(r)=
\sum_{j=0}^s(-1)^j\binom sj\frac{r^j}{j!}.
\]
Its generating function and the elementary complex Gaussian integral give
\[
\boxed{
\int_{\mathbb C}\mathcal L_s(|z|^2)
e^{a(zP+\bar zQ)}\,d\gamma(z)
=
e^{a^2PQ}\frac{(-a^2PQ)^s}{s!}.
}
\tag{5}
\]
For example, summing the left side against \(q^s\) replaces its Gaussian density by
\((1-q)^{-1}\exp[-|z|^2/(1-q)]\). Its integral is
\(\exp[a^2(1-q)PQ]\), whose \(q^s\) coefficient is the right side of (5).

Define positive coefficients
\[
\gamma_s(K,L,\lambda)
=(K)_s\binom{s-1}{L-1}\lambda^{-s},
\qquad
(K)_s=\frac{K!}{(K-s)!},
\tag{6}
\]
and the full symbols
\[
\boxed{
\begin{aligned}
\sigma_C(r)
&=(-1)^L\sum_{s=L}^K\gamma_s\mathcal L_s(r),\\
\sigma_D(r)&=1-\sigma_C(r).
\end{aligned}
}
\tag{7}
\]
Substitution of (2) into (5) proves
\[
\boxed{
\begin{aligned}
F_C(PQ/N^2)
&=\int_{\mathbb C}
\sigma_C(|z|^2)\mathscr K_\lambda(z;P,Q)\,d\gamma(z),\\
F_D(PQ/N^2)
&=\int_{\mathbb C}
\sigma_D(|z|^2)\mathscr K_\lambda(z;P,Q)\,d\gamma(z).
\end{aligned}
}
\tag{8}
\]
The finite coefficient sum in (7) is the symbol being estimated. No threshold is replaced, no original binomial term is omitted, and the complement identity holds pointwise:
\[
\sigma_C+\sigma_D=1.
\tag{9}
\]

The formulas are entire identities in the commuting variables \(P,Q\). Every Gaussian integral is absolutely convergent at fixed \(P,Q\), since the symbol is a finite polynomial and the remaining dependence on \(z\) is linear in the exponent.

## Exact Hilbert norm and weighted variation

For \(0\le\theta<1/2\), define
\[
\mathfrak V_\theta(\sigma)
=\int_{\mathbb C}
e^{\theta|z|^2}|\sigma(|z|^2)|\,d\gamma(z)
=\int_0^\infty e^{-(1-\theta)r}|\sigma(r)|\,dr.
\tag{10}
\]
The case \(\theta=0\) is the total variation of the Gaussian signed measure.

Laguerre orthogonality gives
\[
\int_0^\infty e^{-r}\mathcal L_s(r)\mathcal L_j(r)\,dr
=\delta_{sj}.
\]
This can be obtained directly by integrating the product of the two generating functions: the resulting series is \((1-vw)^{-1}\). Consequently the full grouped symbols have exact norms
\[
\boxed{
\begin{aligned}
\|\sigma_C\|_{L^2(e^{-r}dr)}^2&=\sum_{s=L}^K\gamma_s^2,\\
\|\sigma_D\|_{L^2(e^{-r}dr)}^2&=1+\sum_{s=L}^K\gamma_s^2.
\end{aligned}
}
\tag{11}
\]
The second identity uses \(L\ge1\), so the central symbol is orthogonal to the constant polynomial.

Set
\[
A_K(\lambda)=\sum_{s=L}^K\gamma_s.
\]
Cauchy–Schwarz yields
\[
\begin{aligned}
\mathfrak V_\theta(\sigma)
&\le
\left(\int_0^\infty e^{-(1-2\theta)r}\,dr\right)^{1/2}
\left(\int_0^\infty e^{-r}|\sigma(r)|^2\,dr\right)^{1/2}.
\end{aligned}
\]
Thus
\[
\boxed{
\begin{aligned}
\mathfrak V_\theta(\sigma_C)
&\le\frac{\sqrt{\sum_s\gamma_s^2}}{\sqrt{1-2\theta}}
\le\frac{A_K(\lambda)}{\sqrt{1-2\theta}},\\
\mathfrak V_\theta(\sigma_D)
&\le\frac{\sqrt{1+\sum_s\gamma_s^2}}{\sqrt{1-2\theta}}.
\end{aligned}
}
\tag{12}
\]
These are estimates of the completed Laguerre polynomial in (7). They do not insert an occupation-number norm or discard the filter's reciprocal normal-order factors.

For \(\lambda>K\), the elementary bound \((K)_s\le K^s\) and the negative-binomial generating function give
\[
\boxed{
A_K(\lambda)
\le
\sum_{s=L}^\infty
\binom{s-1}{L-1}\left(\frac K\lambda\right)^s
=
\left(\frac K{\lambda-K}\right)^L.
}
\tag{13}
\]
In particular \(\lambda=2K\) makes \(\mathfrak V_\theta(\sigma_C)\) uniformly bounded without changing the filter.

## Asymptotically minimal variation at \(\lambda=2K\)

The falling factorial supplies a stronger bound:
\[
\frac{(K)_s}{K^s}
=\prod_{j=0}^{s-1}\left(1-\frac jK\right)
\le
\exp\!\left[-\frac{s(s-1)}{2K}\right].
\tag{14}
\]
For \(s\ge L\), apply (14) inside the same negative-binomial sum as in (13). This gives
\[
\boxed{
A_K(2K)
\le
\exp\!\left[-\frac{L(L-1)}{2K}\right].
}
\tag{15}
\]
Therefore
\[
\boxed{
\mathfrak V_\theta(\sigma_C)
\le
\frac1{\sqrt{1-2\theta}}
\exp\!\left[-\frac{L(L-1)}{2K}\right].
}
\tag{16}
\]

The complementary pair has a universal lower bound from (9):
\[
\mathfrak V_\theta(\sigma_C)+\mathfrak V_\theta(\sigma_D)
\ge
\int_0^\infty e^{-(1-\theta)r}\,dr
=\frac1{1-\theta}.
\]
The triangle inequality with \(\sigma_D=1-\sigma_C\) gives the matching upper bound
\[
\boxed{
\frac1{1-\theta}
\le
\mathfrak V_\theta(\sigma_C)+\mathfrak V_\theta(\sigma_D)
\le
\frac1{1-\theta}
+\frac{2}{\sqrt{1-2\theta}}
\exp\!\left[-\frac{L(L-1)}{2K}\right],
\qquad \lambda=2K.
}
\tag{17}
\]
Thus if \(L/K\to\ell\in(0,1)\), the total weighted variation tends exponentially quickly to the smallest value permitted by the exact complement identity. Both original filters have subquadratic symbol cost when \(K\asymp N^2\). The required coherent variance is
\[
\boxed{a^2=\frac{2K}{N^2}.}
\tag{18}
\]
It is of order one in that regime.

## Sharp variance threshold

The grouped Laguerre sum cannot improve its exponential size beyond a polynomial factor by additional cancellation. The exact Laplace transform is
\[
\int_0^\infty e^{-(1+i\omega)r}\mathcal L_s(r)\,dr
=\frac{(i\omega)^s}{(1+i\omega)^{s+1}}.
\]
Since the Fourier test \(e^{-i\omega r}\) has modulus one,
\[
\mathfrak V_0(\sigma_C)
\ge
\frac1{|1+i\omega|}
\left|
\sum_{s=L}^K\gamma_s
\left(\frac{i\omega}{1+i\omega}\right)^s
\right|.
\tag{19}
\]
Choose \(\omega=2K\). All terms have arguments in an interval of length at most \(1/2\), and
\[
\left|\frac{i\omega}{1+i\omega}\right|^s
\ge e^{-1/(8K)}\ge e^{-1/8}
\qquad(s\le K).
\]
Thus, with the absolute constant
\[
c_0=\frac{e^{-1/8}\cos(1/2)}{\sqrt5}>0,
\]
\[
\boxed{
\frac{c_0}{K}A_K(\lambda)
\le
\mathfrak V_0(\sigma_C)
\le
\mathfrak V_\theta(\sigma_C)
\le
\frac1{\sqrt{1-2\theta}}A_K(\lambda).
}
\tag{20}
\]
This lower bound is taken after the full original filter has become the single polynomial \(\sigma_C\).

Now suppose
\[
\frac LK\to\ell\in(0,1),
\qquad
\frac\lambda K\to c>0.
\]
For \(s/K\to\rho\in[\ell,1]\), elementary Stirling estimates in (6) give
\[
\frac1K\log\gamma_s\to
\Phi_c(\rho)
=
-\rho-(1-\rho)\log(1-\rho)-\rho\log c
+\rho H(\ell/\rho),
\tag{21}
\]
where \(H(q)=-q\log q-(1-q)\log(1-q)\). There are only \(K+1\) summands, so (20) proves the exact exponential rate
\[
\boxed{
\lim_{K\to\infty}\frac1K
\log\mathfrak V_\theta(\sigma_C)
=
\max_{\ell\le\rho\le1}\Phi_c(\rho),
\qquad 0\le\theta<1/2.
}
\tag{22}
\]
The derivative is
\[
\Phi_c'(\rho)
=\log\frac{\rho(1-\rho)}{c(\rho-\ell)},
\]
and it is strictly decreasing on \((\ell,1)\). The unique maximizer is
\[
\boxed{
\rho_*=
\frac{1-c+\sqrt{(c-1)^2+4c\ell}}2.
}
\tag{23}
\]
At this point the rate simplifies to
\[
\Phi_c(\rho_*)
=-\rho_*-\log(1-\rho_*)
+\ell\log\frac{\rho_*-\ell}{\ell}.
\tag{24}
\]

The maximum is strictly decreasing in \(c\), tends to \(+\infty\) as \(c\downarrow0\), and tends to \(-\infty\) as \(c\to\infty\). Hence there is a unique critical variance constant \(c_*(\ell)\), with \(0<c_*(\ell)<2\), at which (22) is zero. Equations (23)–(24) specify it exactly. The original complementary pair has rate
\[
\boxed{
\lim_{K\to\infty}\frac1K
\log\!\left(
1+\mathfrak V_\theta(\sigma_C)+\mathfrak V_\theta(\sigma_D)
\right)
=
\bigl[\Phi_c(\rho_*)\bigr]_+.
}
\tag{25}
\]
Indeed \(|\mathfrak V_\theta(\sigma_D)-(1-\theta)^{-1}|
\le\mathfrak V_\theta(\sigma_C)\), while the sum is bounded below by \((1-\theta)^{-1}\).

For smaller variance \(\lambda=o(K)\), the term \(s=K\), (20), and the bound of the full sum by its largest possible geometric power give
\[
\boxed{
\log\mathfrak V_\theta(\sigma_C)
=
K\log\frac K\lambda+O(K),
\qquad
\log\mathfrak V_\theta(\sigma_D)
=
K\log\frac K\lambda+O(K).
}
\tag{26}
\]
Thus a coherent variance \(a^2=\lambda/N^2\to0\) cannot give subquadratic total variation when \(K/N^2\to\kappa>0\). A variance of order one is essential for this representation. This obstruction concerns the fully grouped Gaussian symbol, rather than the separate occupation multiplier ruled out in batch 37.

## Uniqueness of the finite coherent measure

Within the exact coherent representation (8), the finite complex measure is fixed. Let \(d\mu(z)=\sigma(|z|^2)d\gamma(z)\). Removing the compensation from (8) gives
\[
\int e^{a(zP+\bar zQ)}\,d\mu(z)
=e^{a^2PQ}F(PQ/N^2).
\tag{27}
\]
Taking the linear exponent on the left to be \(i(\xi_1\operatorname{Re}z+\xi_2\operatorname{Im}z)\) yields
\[
\boxed{
\widehat\mu(\xi)
=
e^{-|\xi|^2/4}
F\!\left(-\frac{|\xi|^2}{4\lambda}\right).
}
\tag{28}
\]
A finite complex Borel measure is determined by its Fourier transform. Therefore any finite measure satisfying this same entire coherent identity, including its Fourier test arguments, equals the Gaussian–Laguerre measure constructed above. A nonradial signed symbol cannot reduce its total variation while preserving (27) at the same \(\lambda\). The uniqueness assertion is for this fixed coherent representation; it does not exclude a different kernel or a representation that estimates the filter together with further signed current cancellations.

## Interface with the completed current

The compensation in (4) is essential. Without it, the integral in (8) equals \(e^{\lambda PQ/N^2}F(PQ/N^2)\). At \(\lambda=2K\asymp N^2\), removing or separately estimating that exponential can have a quadratic-rank cost.

For a linear complete physical functional \(\mathscr T_N\), define the compensated coherent current formally by
\[
\mathscr J_{N,\lambda}(z)
=
\mathscr T_N\!\left[
\exp\!\left(
\frac{\sqrt\lambda}{N}(zP+\bar zQ)
-\frac{\lambda}{N^2}PQ
\right)
\right].
\tag{29}
\]
In the original inside chamber, finite-rank Gaussian and gauge integration can be interchanged: \(P,Q\) are bounded on the compact gauge torus and a Gaussian dominates every fixed linear exponential. Equation (8) then gives the exact filtered current
\[
\mathscr T_N[F_C]
=\int\sigma_C(|z|^2)\mathscr J_{N,\lambda}(z)\,d\gamma(z),
\]
and similarly for \(F_D\). Meromorphic continuation determines the same physical functional. A norm-valued Gaussian integral after continuation requires its own domination argument; it is not justified solely by the finite-rank inside identity.

For example, a completed-current estimate
\[
\|\mathscr J_{N,2K}(z)\|
\le B_N e^{\theta|z|^2},
\qquad
0\le\theta<1/2,
\qquad
\log B_N=o(N^2),
\tag{30}
\]
in the required coefficient and normal-derivative norm would combine with (17) to control both unchanged filters at subquadratic cost. This is a sufficient condition, not a bound proved here. The companion [damped coherent current note](macdonald-damped-coherent-current-41.md) studies the exact completed-current side of this interface.

The variables \(P,Q\) commute in (4). After finite Macdonald compression, their products must retain the actual normal ordering. In particular the compensation cannot be replaced by \(e^{-a^2\mathsf A_N\mathsf M}\): the compressed powers of \(PQ\) are \(\mathsf A_N^s\mathsf M^s\), as established in [the second-mark bridge](macdonald-second-marked-bridge-40.md#original-filter-inside-the-normal-ordering). This distinction is already nonzero at the second mark.

## Original group and source chamber

The filter uses \(PQ=p_1(Z)p_1(Z^{-1})\) for both \(U(N)\) and \(SU(N)\). Identity (8) applies pointwise to the unchanged original filter in either group. It is first inserted into the original index chamber
\[
|x_i|,\ |p|,\ |x_1x_2x_3/p|<1,
\]
or its positive physical grading, before any scalar continuation.

If the compensation is absorbed into the independent first-mode source of the auxiliary \(U(N)\) trace, it shifts \(B_1\) by \(-a^2\chi_1\). For the \(SU(N)\) source, which multiplies \(PQ-1\), the same operation retains the scalar factor \(e^{-a^2}\):
\[
e^{-a^2PQ}=e^{-a^2}e^{-a^2(PQ-1)}.
\]
It is not a change of the prescribed binomial threshold or a division of an isolated exterior \(U(N)\) component. The full abelian factor and the inherited coefficient chamber remain part of any transfer to the original \(SU(N)\) coefficient observable.

The result removes a symbol-size obstruction for the full filter at a fixed nonzero coherent variance. It does not prove the completed-current bound (30), control the macroscopic higher-mode source, or settle the entropy proposition.

## Haar benchmark for the sufficient current criterion

The completed-current Hilbert criterion is only sufficient, even for a positive Haar functional. This can be shown without asymptotics for the Plancherel limit shape.

For Haar \(U(N)\), set
\[
M_{N,n}=\mathbb E_{U(N)}|\operatorname{Tr}U|^{2n}.
\]
The expansion \(p_1^n=\sum_{\lambda\vdash n}f^\lambda s_\lambda\) and finite-variable Schur orthogonality give
\[
M_{N,n}
=\sum_{\substack{\lambda\vdash n\\\ell(\lambda)\le N}}(f^\lambda)^2
=n!\,\mathbb P_{\mathrm{Pl},n}\{\ell(\lambda)\le N\}.
\tag{31}
\]
Under the Robinson–Schensted correspondence, \(\ell(\lambda)\) is the length of the longest decreasing subsequence of a uniform permutation of \(n\) symbols. For \(m=N+1\), any fixed choice of \(m\) positions has decreasing relative order with probability \(1/m!\). The union bound therefore gives
\[
\mathbb P_{\mathrm{Pl},n}\{\ell(\lambda)>N\}
\le\frac{\binom nm}{m!}
\le\left(\frac{e^2n}{m^2}\right)^m.
\tag{32}
\]
If \(n=\lfloor\delta N^2\rfloor\) and \(0<\delta<e^{-2}\), the last expression is exponentially small in \(N\). Consequently
\[
\frac{M_{N,n}}{n!}=1-O(e^{-c_\delta N}).
\tag{33}
\]

The finite Gaussian current has Hilbert norm
\[
\mathfrak H_{N,K}^{\mathrm{Haar}}(\alpha)
=
\left(
\sum_{n=0}^K
\frac{\alpha^{4n}}{(n!)^2}M_{N,n}^2
\right)^{1/2}.
\tag{34}
\]
For \(K/N^2\to\kappa>0\), choose \(0<\delta<\min\{\kappa,e^{-2}\}\). Its single \(n=\lfloor\delta N^2\rfloor\) term and (33) imply, whenever \(\alpha_N^2\to A>1\),
\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\mathfrak H_{N,K}^{\mathrm{Haar}}(\alpha_N)
\ge\delta\log A>0.
}
\tag{35}
\]
In particular the default choice \(\alpha_N^2=2K/N^2\) fails the subquadratic Hilbert criterion when \(\kappa>1/2\). In that case \(\delta\) can increase to \(e^{-2}\), giving the lower bound \(e^{-2}\log(2\kappa)\).

Nevertheless \(x=|\operatorname{Tr}U|^2/N^2\) lies in \([0,1]\), and both unchanged binomial filters \(F_C(x),F_D(x)\) lie in \([0,1]\). Their actual Haar expectations are at most one. Thus the failure in (35) is a loss caused by the sufficient Hilbert estimate, not growth of the filtered quantities themselves.

This qualification concerns the chosen variance. It is not an obstruction to every variance: from \(M_{N,n}\le n!\),
\[
\alpha^2\le1
\quad\Longrightarrow\quad
\mathfrak H_{N,K}^{\mathrm{Haar}}(\alpha)\le\sqrt{K+1}.
\tag{36}
\]
Combining (36) with the sharp symbol threshold above allows both separate factors to be subquadratic at a constant limiting variance when \(\kappa c_*(\ell)\le1\). If \(\kappa c_*(\ell)>1\), no constant limiting variance makes both the grouped filter Hilbert norm and the Haar current Hilbert norm separately subquadratic: below the symbol threshold the former has positive rate, while at or above it (35) applies to the latter. The exact filtered pairing can still remain bounded, as the Haar example shows.
