# Metric source and connected stress bound

This route uses the connected generating functional rather than the norm of an entire thermal state. It gives a precise all-order smeared-source criterion and a growing-order Bell-polynomial estimate. Neither a uniform complex-source theorem nor its transfer to local operators is presently proved for the SYM sequence in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md).

## Uniform source criterion

Measure lengths in units of $\beta$. Let $f_{\mu\nu}$ be a smooth metric perturbation supported in a fixed thermal-size region, and let $\|f\|_{\mathcal B}$ be a specified source norm. At finite sphere radius and ultraviolet regulator define

\[
\mathcal Z_N(s;f)=\frac{Z_N[g+sf]}{Z_N[g]}.
\]

A useful sufficient hypothesis is the following, with constants independent of rank, sphere radius, regulator, and source direction within the fixed-support normed class:

* $\mathcal Z_N(s;f)$ is holomorphic and nonzero for $|s|<r/\|f\|_{\mathcal B}$.
* On that disk, $\log|\mathcal Z_N(s;f)|\leq A c_N$.
* The renormalized source functional and its derivatives have the required local flat limit in this same domain.

The support restriction matters: an extensive bound proportional to the full sphere volume is not the stated local estimate. A clustering or relative-functional argument would have to remove the unaffected exterior volume.

Nonvanishing fixes a holomorphic branch $W_N=\log\mathcal Z_N$ with $W_N(0)=0$. The Carathéodory coefficient estimate applied to $A c_N-W_N$ gives

\[
\boxed{
|\kappa_{k,N}(f)|:=|\partial_s^kW_N(0;f)|
\leq 2A c_N\,k!\left(\frac{\|f\|_{\mathcal B}}r\right)^k
\quad(k\geq1).
}
\tag{1}
\]

For completeness, if an analytic function $F$ has nonnegative real part in $|s|<R$, its $k$th Taylor coefficient is bounded by $2\operatorname{Re}F(0)R^{-k}$ for $k\geq1$. Express the coefficient through the Fourier coefficient of $\operatorname{Re}F$ on a smaller circle, use positivity, and take the circle radius to $R$. Thus (1) needs an upper bound on the real part of the logarithm, not an independently assumed absolute bound on $W_N$.

Mixed tensor-source derivatives follow by polarization. The polarization factor can be absorbed into the exponential constant, giving $c_Nk!K^k\prod_j\|f_j\|_{\mathcal B}$. This controls all smeared tensor components, rather than only a minimal-twist spin projection.

Equation (1) is an all-order version of planar connected counting. Its hypotheses are stronger than knowing each fixed derivative is $O(c_N)$ or that the real pressure is $O(c_N)$.

## Why the complex radius is additional information

A real extensive free-energy bound does not imply a uniform zero-free disk. Put

\[
\mathcal Z_c(s)=1-p_c+p_ce^{sE_c},
\qquad p_c=e^{-\sqrt c},\qquad E_c=c^{3/4}.
\]

For every fixed real interval $|s|\leq r$, $|\log\mathcal Z_c(s)|=O(c)$, and every fixed-order connected derivative at zero is exponentially small times a power of $c$. Nevertheless its zeros include

\[
s_c=\frac{\log[(1-p_c)/p_c]+i\pi}{E_c}
=c^{-1/4}+i\pi c^{-3/4}+o(c^{-3/4}),
\]

which approach zero. Multiplication by $e^{cF(s)}$, for a fixed analytic $F$, leaves the zeros unchanged while adding an ordinary leading extensive free energy and its fixed-order cumulants. This is a source-functional example, not an SYM construction. It shows why real pressure scaling and fixed-order factorization do not prove the first hypothesis of (1).

The framework of [Kontsevich and Segal, arXiv:2105.10161v1](https://arxiv.org/abs/2105.10161) proposes holomorphic dependence on an allowable complex-metric domain. It does not assert nonvanishing of the full partition function or the uniform logarithmic bound above. A small real Einstein-metric deformation likewise does not establish zero-freeness of the exact finite-rank gauge-theory partition function.

## Connected-to-full source estimate

Let $c=c_N$ and abbreviate $K=\|f\|_{\mathcal B}/r$. More generally suppose

\[
|\kappa_{k,N}|\leq Cc\,k!K^k\quad(k\geq2),
\qquad |\kappa_{1,N}|/c\leq M,\qquad M>0.
\tag{2}
\]

Define normalized source moments by

\[
m_{n,N}=\left.\partial_t^n\mathcal Z_N(t/c;f)\right|_{t=0}.
\]

For a linear stress source these are integrated time-ordered moments of $T(f)/c$. For a genuine nonlinear metric source they include its contact terms. The algebraic partition formula is valid in either case.

Write a partition by the numbers $b_k$ of blocks of size $k$. After separating singleton blocks, its combinatorial weight contains $n!/(n-\sum_{k\geq2}kb_k)!$. Bound this falling factorial by $n^{\sum kb_k}$ and remove the constraint on the $b_k$. This gives

\[
\begin{aligned}
|m_{n,N}|
&\leq M^n\exp\left[\sum_{k\geq2}
\frac{n^k|\kappa_{k,N}|}{k!(Mc)^k}\right]\\
&\leq M^n\exp\left[Cc\frac{x^2}{1-x}\right],
\qquad x=\frac{Kn}{Mc}<1,
\end{aligned}
\tag{3}
\]

or

\[
\boxed{
|m_{n,N}|
\leq M^n\exp\left[
\frac{CK^2}{M^2}\frac{n^2/c}{1-Kn/(Mc)}\right].
}
\tag{4}
\]

If the actual normalized mean $\mu_N=\kappa_{1,N}/c$ is bounded away from zero, take $M=|\mu_N|$. Omitting the all-singleton partition gives the corresponding bound on $|m_{n,N}-\mu_N^n|$, with the exponential in (4) replaced by that exponential minus one. For a zero-mean component, (4) is an absolute envelope with a positive $M$, not a relative-factorization statement.

At fixed smearing and fixed constants, the enhancement is bounded for $n=O(\sqrt c)$ and at most polynomial for $n=O(\sqrt{c\log c})$. It tends to one for $n=o(\sqrt c)$ when the mean condition applies. This growing-order conclusion requires the **uniform all-order** connected estimate. It is a polynomial correction to the factorized $M^n$ envelope, not a polynomial bound in rank on the raw moments: $M^n$ can itself grow exponentially with $n$.

For a unit-vacuum-normalized stress tensor $\widehat T\propto T/\sqrt c$, the moment envelope is $(M\sqrt c)^n$ times the same enhancement. Turning this into a bound on normalized local multistress primaries also requires their growing-order Gram matrix and mixing. The leading Gaussian factor $1/\sqrt{n!}$ cannot be presumed exact uniformly in $n$.

## An actual hydrostatic functional

A restricted physical source expression realizes this structure. For a static lapse $g_{\tau\tau}=e^{2\sigma(\mathbf x)}$, the zeroth-derivative equilibrium functional of [Banerjee et al., arXiv:1203.3544v2, Eq. (1.5)](https://arxiv.org/html/1203.3544v2#S1.SS1) is

\[
W_0[\sigma]
=\mathfrak p_N\beta^{-3}\int d^3x\sqrt g\,e^{-3\sigma(\mathbf x)}
\]

for a four-dimensional CFT with pressure $P_N(T)=\mathfrak p_NT^4$. Thus, for $\sigma=sf$,

\[
\partial_s^kW_0(0)
=(-3)^k\mathfrak p_N\beta^{-3}\int d^3x\sqrt g\,f^k.
\tag{5}
\]

At fixed support and bounded $f$, an estimate $\mathfrak p_N=O(c_N)$ gives an all-$k$ bound stronger than (1) in this retained functional. The leading strong-coupling plasma has this pressure scaling; the exact sequence and higher-gradient remainder are not bounded by (5).

This expression is all-order in static source **amplitude**, at zeroth order in gradients. It does not cover general spacetime-dependent sources or local coincidence products. [Jensen et al., arXiv:1203.3556v2](https://arxiv.org/html/1203.3556v2), equations (3)–(6), likewise describe a generator of truncated zero-frequency correlators under a finite-static-correlation-length assumption. Neither source proves a convergent all-gradient expansion at the thermal length scale.

Small real static deformations of nondegenerate Einstein fillings are constructed in [Anderson–Chruściel–Delay, gr-qc/0401081v2, Theorems 1.2 and 2.1](https://arxiv.org/html/gr-qc/0401081v2#S2.SS1). They motivate a single-saddle source calculation but supply no exact SYM remainder, uniform flat-volume neighborhood, or exclusion of partition-function zeros. The source criterion remains an additional theorem.

## Metric derivative and contact term

Repeated variations of $W[g]$ include variations of the stress tensor, measure, and counterterms. At separated points they encode ordinary connected stress insertions; at coincidence the additional terms matter. This distinction is explicit in [Bzowski–McFadden–Skenderis, arXiv:1711.09105v3, §2.6 and Appendix A.3](https://arxiv.org/abs/1711.09105v3).

A homogeneous example displays it directly. Put $A=\mathfrak p_NV\beta^{-3}$ and perturb $g_{\tau\tau}=1+h$. The proper inverse temperature is $\beta\sqrt{1+h}$, giving

\[
W(h)=A(1+h)^{-3/2},\qquad W''(0)=\frac{15}{4}A.
\]

By contrast, the source linear in dimensionless energy satisfies

\[
\log\langle e^{s\beta E}\rangle
=A[(1-s)^{-3}-1],\qquad \kappa_2(\beta E)=12A.
\]

Multiplying this second cumulant by the square of the first metric-to-temperature variation gives $3A$, not $15A/4$. The extra $3A/4$ comes from the second source variation. It cannot be dropped merely because both expressions differentiate a free energy.

For the OPE, the coincidence subtraction and primary decomposition are more involved. A smooth-background functional renormalizes distributions integrated against sources. It does not automatically bound the finite parts of every dimension-$4n$ coincident composite, nor its mixing with matter and other multitraces. Complete exact dimension packets are invariant data; a local product in a chosen source scheme need not coincide with them.

## Source support and growing order

It is not intrinsically necessary to shrink a smearing region with $n$. A coincidence limit is, however, required even for each fixed local product. Fixed support as $n$ grows controls a different, smeared observable. A family approximating local products needs a uniform estimate for that limiting operation.

For example, in dimensionless four-dimensional coordinates take

\[
f_\ell(x)=\ell^{-4}f(x/\ell),\qquad \int f=1.
\]

For a thermal-unit $C^m$ source norm,

\[
\|f_\ell\|_{\mathcal B}=O(\ell^{-4-m}),
\qquad K_\ell=O(\ell^{-4-m}).
\tag{6}
\]

Homogeneity keeps the one-point mean of this normalized smearing of order $c_N$, so its $M$ need not grow with $\ell^{-1}$. The enhancement in (4) now involves $n^2K_\ell^2/c_N$. A sufficient polynomial-enhancement window is

\[
\boxed{n\,\ell_n^{-(4+m)}
=O(\sqrt{c_N\log c_N}),}
\tag{7}
\]

together with the denominator condition in (4). If $\ell_n=n^{-\sigma}$, this becomes $n^{1+\sigma(4+m)}=O(\sqrt{c_N\log c_N})$. No particular $\ell_n$ is required by the problem; (7) quantifies a chosen approximation, not a necessary or optimal window.

The ultraviolet loss is not merely a poor norm choice. The vacuum stress two-point distribution has dimension eight, so normalized shrinking smearing has variance of order $c_N\ell^{-8}$, with the appropriate contact/anomaly qualifications. A renormalized coincident composite subtracts singular pieces. An absolute source estimate does not bound the finite remainder after those cancellations.

The fixed-smearing window in (4) extends well beyond the candidate dimensions in the string-scale notes, which makes a smeared cluster estimate worth pursuing. It does not control the local OPE tail: it supplies no suppression above that window, and the passage to normalized exact packets is not uniform.

## Remaining transfer

The logarithm avoids paying an unrestricted $e^{O(c_N)}$ norm at each order. Equations (1) and (4) show exactly how that advantage survives at growing order. The original proposition still needs:

* A rank-, volume-, and regulator-uniform zero-free complex source neighborhood with the logarithmic bound for the full SYM functional.
* Contact-term and coincidence estimates identifying complete renormalized stress-containing packets, including all spins and mixing, with source tensors of controlled norms.
* The vacuum coupling of the actual cubic probe to these packets and a bound on the complementary OPE tail after the specified continuation. Stress-only thermodynamic derivatives do not determine this mixed probe data.

Joint analyticity in an unconstrained real cubic source cannot be used automatically for the last item: that source is unstable along a commuting scalar direction, as shown in [midpoint-bound.md](midpoint-bound.md). Fixed two-probe insertions with metric dependence remain a possible alternative but need an independent estimate.

No full-packet or endpoint bound has been established here. The new usable criterion is the connected-source bound and its explicit Bell-polynomial window; its transfer to local, probe-dependent spectral packets and the full tail remains open.
