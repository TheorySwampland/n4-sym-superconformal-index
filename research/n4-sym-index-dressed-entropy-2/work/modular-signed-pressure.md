# Completed modular residual and deformed gauge cycle

Date: 2026-10-28. Seventh analytic batch. Status: exact modular residual rates, an evaluated complete family of deformed original cycles and signed contact sums, and a small-charge total-variation obstruction. The new derivations await independent review. No full scalar-phase pressure estimate or new coefficient-entropy bound is established.

The unit entry, fixed input problem, and current report were read in full. The Markdown style skill was applied. Two specialists developed the [modular kernel](modular-kernel-bound.md) and [original contour transfer](modular-contour-transfer.md); the binary-radius completion and the elementary total-variation witness below are new deductions in this parent note. No unchanged proof or certificate was rerun.

## Result and scope

The exact modular remainder cannot be discarded merely because its displayed nomes are small. On the physical slice

\[
x_N=e^{-\kappa/N^2},\qquad
u=v=it,\qquad p=t,\qquad q=-x_Nt,
\qquad t\in\{2/9,1/4\},
\tag{1}
\]

the complete original index has zero ordinary quadratic logarithmic rate. In one fixed Felder–Varchenko chart, changing the electric additive lifts by the integer pair \((\ell,-\ell)\) leaves every physical fugacity and every dual nome unchanged, but the completed transformed integral has signed and total-variation rates

\[
\boxed{
(16\ell^2-1)C(\beta),\qquad
C(\beta)=\frac{\pi^4}{4\beta(\beta^2+\pi^2)}>1,
\qquad \beta=-\log t.}
\tag{2}
\]

Thus the remainder decays at rate \(-C\) for \(\ell=0\) and grows at rate \(15C\) for \(\ell=1\). The exact anomaly cancels this rate in the physical index. A negative rate in (2) is an ordinary logarithmic rate, not an added-one pressure.

Keeping the remainder also permits a nontrivial cycle evaluation. Move \(k\) gauge circles to radius \(c=\sqrt t\), keeping the other \(N-k\) at radius one. For every fixed \(\kappa>0\), uniformly in \(0\le k\le N\) and all three transverse phases,

\[
\boxed{
\frac{I_N^{(k,c)}}{I_N^{\rm sc}(x_N)}
=x_N^{-k(N-k)}
\frac{{N\brack k}_{x_N}}{\binom Nk}
[1+O(N^{-1})]
=\exp\!\left[\frac{\kappa k(N-k)}{2N^2}\right]
{}+O(N^{-1}).}
\tag{3}
\]

The last error is additive and uniform. Here \(I_N^{(k,c)}\) is the full meromorphic original integrand on the specified deformed cycle, including every regular mode and the SU subtraction, and

\[
I_N^{\rm sc}(x)=\prod_{j=2}^N(1-x^j)^{-1},
\qquad
{N\brack k}_x=\frac{(x;x)_N}{(x;x)_k(x;x)_{N-k}}.
\tag{4}
\]

Consequently the complete inward oriented scalar-contact sum is

\[
\boxed{
I_N-I_N^{(k,c)}
=I_N^{\rm sc}(x_N)
\left\{
1-\exp\!\left[\frac{\kappa k(N-k)}{2N^2}\right]
+O(N^{-1})
\right\}.}
\tag{5}
\]

For \(k/N\to\lambda\in(0,1)\), its leading coefficient is the nonzero number \(1-e^{\kappa\lambda(1-\lambda)/2}\). This is an evaluated signed sum of the contact terms, not an assumption that the crossings vanish. Applying the exact modular identity evaluates both deformed residual cycles and their completed contact difference with the rates (2).

The scalar phase in (1) still approaches the positive unit root. Equations (2)–(5) do not control a fixed nonzero scalar phase, the entire phase supremum, or the four-charge local entropy.

## Exact modular normalization

Use the additive gamma and residual of [Felder–Varchenko, arXiv:math/9907061v2, Theorem 4.1](https://arxiv.org/pdf/math/9907061v2):

\[
\Gamma(z;\tau,\sigma)
=e^{-\pi iQ(z;\tau,\sigma)}\mathcal R(z;\tau,\sigma),
\qquad
\mathcal R(z;\tau,\sigma)=
\frac{\Gamma(z/\sigma;\tau/\sigma,-1/\sigma)}
{\Gamma((z-\sigma)/\tau;-1/\tau,-\sigma/\tau)}.
\tag{6}
\]

The polynomial \(Q\), continuation convention, and exact Cartan factor are displayed in [the kernel proof](modular-kernel-bound.md). Choose electric additive lifts satisfying

\[
\Delta_1+\Delta_2+\Delta_3=\tau+\sigma-1,\qquad
\mathcal K=\frac{\Delta_1\Delta_2\Delta_3}{\tau\sigma}.
\tag{7}
\]

The full numerator/vector polynomial cancellation is

\[
\sum_{a=1}^3
\{Q(\Delta_a+w)+Q(\Delta_a-w)\}
-Q(w)-Q(-w)=2\mathcal K,
\tag{8}
\]

for every complex gauge difference \(w\). This follows by canceling the quadratic coefficient with (7) and applying Newton's identities to the cubic constant term. No gauge configuration is selected.

Absorb \(e^{-\pi i(N-1)Q(0)}\) into the transformed Cartan prefactor, as in the kernel note. The complete exact identity on the original gauge cycle is then

\[
\boxed{
I_N=e^{-\pi i(N^2-1)\mathcal K}\mathfrak J_N.}
\tag{9}
\]

The contour companion uses an alternative convention that leaves this \(Q(0)\) factor in the anomaly. If its residual is denoted \(\widetilde{\mathfrak J}_N\), the relation is

\[
\mathfrak J_N=e^{-\pi i(N-1)Q(0)}
\widetilde{\mathfrak J}_N.
\tag{10}
\]

Both conventions retain the same SU Cartan and Weyl factors. Their distinction is only \(O(N)\) in the logarithm on the fixed regular charts used here, but (9) fixes it exactly.

On (1), put \(a=\beta/(2\pi)\), \(\epsilon_N=\kappa/(2\pi N^2)\), and take

\[
\tau=ia,\qquad
\sigma=\frac12+i(a+\epsilon_N),\qquad
\Delta_1=-1+i\epsilon_N,\qquad
\Delta_2=\frac14+ia+\ell,\qquad
\Delta_3=\frac14+ia-\ell.
\tag{11}
\]

These lifts satisfy (7). Direct division gives

\[
\lim_N\operatorname{Re}(-\pi i\mathcal K)
=(1-16\ell^2)C(\beta).
\tag{12}
\]

The four nome magnitudes in (6) are independent of \(\ell\). At \(\epsilon_N=0\), after the indicated meromorphic continuation, their magnitudes are

\[
\exp\!\left[-\frac{\pi a}{a^2+1/4}\right],\quad
\exp\!\left[-\frac{2\pi a}{a^2+1/4}\right],\quad
e^{-2\pi/a},\quad e^{-\pi/a}.
\tag{13}
\]

They are all strictly below one. Nevertheless, argument shifts and their exact transition factors produce (12) and hence the remainder rates (2). For example, the ratio of the complete residuals at lift \(\ell\) and lift zero has logarithmic rate \(16\ell^2C(\beta)\). Its change cannot be estimated using (13) alone.

The kernel note also proves a restricted but sharp nome limitation. At \(p=q=e^{-\beta}\), optimize the standard three-term S relation over the integer lifts \(\tau=m+ia,\sigma=n+ia\), with any necessary reflection to put a nome inside the disk. The smallest possible largest dual-nome magnitude is

\[
r_*=\exp\!\left[-\frac{2\pi a}{1+a^2}\right]>e^{-2\pi a}=t.
\tag{14}
\]

Equal lifts leave a ratio nome of modulus one; unequal lifts force at least one inverse-period nome to be at least \(r_*\), and lifts \((0,1)\) attain it. This is not a theorem about arbitrary longer \(SL(3,\mathbb Z)\) factorizations.

## Complete binary-radius cycle

The proof of (3) uses the original integrand after the exact scalar factor has been separated. Define

\[
P_x(w)=
\frac{(1-w)(1-w^{-1})}{(1-xw)(1-xw^{-1})},
\qquad
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m(x).
\tag{15}
\]

The physical bound

\[
|h_m(x)|\le H_m(t):=\frac{6t^m}{(1-t^m)^2}
\tag{16}
\]

holds uniformly over the full transverse phase torus. On the deformed gauge circles define \(p_m(z)=\sum_i z_i^m\), including negative \(m\), and

\[
\mathcal A_N(z)=
\sum_{m\ge1}\frac{g_m}{m}
\{p_m(z)p_{-m}(z)-1\}.
\tag{17}
\]

The dependent fugacity remains \(q=xuv/p\). The last minus one is the original SU subtraction.

It is convenient to use an \(N\)-circle lift of the gauge quotient:

\[
I_N^{(k,c)}
=\frac{(1-x)^{-(N-1)}}{N!}
\int_{\mathcal C_{k,c}}
\left(\prod_{i<j}P_x(z_i/z_j)\right)
e^{\mathcal A_N(z)}
\prod_i\frac{dz_i}{2\pi iz_i}.
\tag{18}
\]

The first \(k\) circles have radius \(c\), the rest radius one. All pair functions are invariant under a common gauge rotation, so its integral is one. This computes the SU observable with a redundant circle, not a theory with an additional U(1). A common rescaling gives the corresponding determinant-one complex cycle without changing any ratio. The scalar pair in (18) is retained meromorphically; its original power series need not converge on the separated circles. The regular-source series (17) does converge there, since \(t/c<1\).

For \(x=e^{-\kappa/N^2}\) and fixed \(c=\sqrt t\), eventually \(c<x<1\). The pure flat scalar integral at rank \(s\) is exactly

\[
\mathcal Z_s(x)=
\int_{\mathbb T^s}\prod_{i<j}P_x(z_i/z_j)\,d\mu
=\frac{s!(1-x)^s}{(x;x)_s},
\qquad \mathcal Z_0=1.
\tag{19}
\]

For a cross pair choose \(w=z_{\rm low}/z_{\rm high}\), so \(|w|=c\). Then

\[
P_x(w)=x^{-1}
\frac{(1-w)^2}{(1-xw)(1-w/x)}.
\tag{20}
\]

The fraction has a convergent power series containing only nonnegative powers of \(w\) and has constant term one. All within-block factors are invariant under a common rotation of the low block. Averaging that rotation kills every term of positive total cross degree. Thus

\[
\boxed{
\int_{\mathcal C_{k,c}}\prod_{i<j}P_x(z_i/z_j)\,d\mu
=x^{-k(N-k)}\mathcal Z_k(x)\mathcal Z_{N-k}(x).}
\tag{21}
\]

This is a completed constant-term identity. No cross pair or scalar tail has been discarded.

For the full source, let \(\delta=\kappa/N^2\) and

\[
S_{t,c}=\sum_{m\ge1}H_m(t)c^{-m}<\infty.
\]

Since \(1-x^m\le m\delta\), flat product-angle expectation gives

\[
\sup_{\mathcal C_{k,c}}|\mathcal A_N|
\le\delta(N^2+1)S_{t,c},
\qquad
\mathbb E_{\rm flat}|\mathcal A_N|
\le\delta(N+1)S_{t,c}.
\tag{22}
\]

For the second inequality,

\[
\mathbb E|p_m|^2=kc^{2m}+N-k,\qquad
\mathbb E|p_{-m}|^2=kc^{-2m}+N-k,
\]

and Cauchy–Schwarz gives
\(\mathbb E|p_mp_{-m}|\le Nc^{-m}\). These bounds sum every physical mode.

For a within-block pair, \(|P_x(w)|\le x^{-1}\) on \(|w|=1\). For a cross pair, analytic logarithms in (20) give, uniformly on \(|w|=c\),

\[
\log P_x(w)=\delta+O_c(\delta^2).
\]

The two first-order nonconstant terms cancel. Consequently,

\[
\sup_{\mathcal C_{k,c}}
\left|\prod_{i<j}P_x(z_i/z_j)\right|
\le
\exp\!\left[\frac{\kappa}{2}+O_{c,\kappa}(N^{-2})\right],
\tag{23}
\]

uniformly in \(k\). Combining (22)–(23) with
\(|e^a-1|\le e^{|a|}|a|\) proves that insertion of the complete regular source changes the flat scalar integral by \(O_{t,c,\kappa}(N^{-1})\).

The pure integral in (21) is at least one: each factor \(j(1-x)/(1-x^j)\) in (19) is at least one and \(x^{-k(N-k)}\ge1\). Thus the error is relative \(O(N^{-1})\), uniformly in \(k\) and every transverse phase. Substitution in (18) gives the first equality in (3).

Finally, uniformly for \(1\le j\le N\),

\[
\log\frac{1-e^{-\delta j}}{\delta j}
=-\frac{\delta j}{2}+O_\kappa(\delta^2j^2).
\]

Summing the three factorial sections yields

\[
\log\!\left(
x^{-k(N-k)}
\frac{{N\brack k}_x}{\binom Nk}
\right)
=\frac{\kappa k(N-k)}{2N^2}
+O_\kappa(N^{-1}).
\tag{24}
\]

This proves (3) through every integer rank. Taking \(k=0\) also supplies a direct positive-scalar relative estimate \(I_N/I_N^{\rm sc}=1+O(N^{-1})\); the earlier [complex amplitude theorem](small-source-signed-saddle.md) additionally controls complex scalar layers and the first correction.

## Contact completion and transformed cycle

The finite annular deformation between the two cycles in (18) stays away from the essential origin. Its only original pair poles in the relevant radial annuli come from the scalar factor; derivative and other electric poles are separated by the fixed \(t<c\) gap. When more than one circle is moved, both scalar orientations can occur, depending on which circles have already moved. The completed oriented residue current includes all such terms.

With inward orientation, its signed integral is \(I_N-I_N^{(k,c)}\), proving (5). The [contour companion](modular-contour-transfer.md) gives the individual first-step residue, its conormal convention, and an absolute integrated \(O(N^{-1})\) relative bound. Equation (5) extends this to an explicitly evaluated signed sum when a macroscopic fraction of the circles is moved. It does not assert a bound on the sum of the absolute values of every separately expanded higher contact term.

For \(k/N\to\lambda\in(0,1)\), (5) and \(\log I_N^{\rm sc}=O(N\log N)\) give zero ordinary quadratic rate for this nonzero completed contact sum. On each represented binary-radius cycle, total variation also has zero rate: (22)–(23) give the upper bound and (3) gives a matching nonzero signed lower bound.

The polynomial identity (8) holds on these complex cycles as well. Therefore (9) applies to \(I_N^{(k,c)}\) and to the completed contact difference, with the same anomaly. On the physical slice (1), all these complete transformed signed objects have the rate (2); both represented cycle integrals also have that total-variation rate. This evaluates the full transformed action and its contact change in the stated domain, rather than replacing the physical cycle by a dual unit torus.

Indeed, an original additive gauge segment \(w\in[-1/2,1/2]\) maps jointly to \(e^{2\pi iw/\sigma}\) and \(e^{2\pi iw/\tau}\). These correlated paths are generally open spirals or radial segments. Their endpoints differ by inverse dual nomes. Exact transition factors close the original cycle; the two factors in (6) are not independently integrated over standard unit circles.

## Small-charge gauge-modulus obstruction

There is also an elementary obstruction for any method that ultimately bounds the undeformed original gauge integrand by its absolute value. Let

\[
x_N=r_N\frac{3+4i}{5},\qquad
u=v=it,\qquad p=t,\qquad q=-x_Nt,
\qquad r_N\longrightarrow1,\quad r_N<1,
\tag{25}
\]

and define the original total variation

\[
\mathcal V_N=
\int_{SU(N)}dU\,
\exp\!\left[
\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}
\{|\operatorname{Tr}U^m|^2-1\}
\right].
\]

Use the \(U(N)\) eigenvalue lift and independent angle density
\(\rho(\theta)=1+\cos\theta\), relative to \(d\theta/(2\pi)\). Its only nonzero positive Fourier moment is \(\rho_1=1/2\). Jensen's inequality, including the entire Vandermonde and the entropy of this trial density, gives

\[
\log\mathcal V_N
\ge
\frac{N(N-1)}4\operatorname{Re}(f_1-1)
+(N-1)\operatorname{Re}\sum_{m\ge1}\frac{f_m}{m}
-N\int\rho\log\rho\,\frac{d\theta}{2\pi}
-\log N!.
\tag{26}
\]

To see the full-mode content, the exact expectations are
\(\mathbb E|p_m|^2=N+N(N-1)|\rho_m|^2\) and
\(\mathbb E\log|\Delta|^2=-N(N-1)/4\). Every source mode is retained in the second term of (26). It is \(O(N)\) on (25): the scalar sum is \(-\log(1-x_N)\), uniformly bounded since the limiting scalar phase is nonzero, and the regular-source sum converges uniformly. The other costs are \(O(N\log N)\).

For \(x=a+ib\) on the unit circle and the transverse choices in (25), direct rational algebra gives

\[
\operatorname{Re}(f_1-1)=
\frac{1+t}{1+2ta+t^2}
\left[
\frac{2tb}{1-t}-(1-t)(1-a)
\right].
\tag{27}
\]

Putting \(a=3/5,b=4/5\) in (26)–(27) proves

\[
\boxed{
\liminf_N\frac1{N^2}\log\mathcal V_N
\ge
\begin{cases}
253/7462>1/30,&t=2/9,\\
35/654>1/20,&t=1/4.
\end{cases}}
\tag{28}
\]

These exceed the sufficient signed-pressure ceilings \(191/62500\) and \(27/1000\). The statement holds for every \(r_N\to1\), so choosing a slower inward approach does not remove this particular modulus obstruction. Equation (28) is not a lower bound for \(|I_N|\) or its coefficients. A deformation retaining signed gauge cancellation can evade it. The independent [small-charge contour route](small-charge-contour.md) develops a stronger obstruction after a completed angular period; neither statement excludes genuinely joint electric/gauge cancellation.

## Source and remaining estimate

The modular formulas are taken from the exact [Felder–Varchenko identity](https://arxiv.org/pdf/math/9907061v2), with conventions cross-checked against [Brünner–Regalado–Spiridonov, arXiv:1611.03831v2](https://arxiv.org/abs/1611.03831v2). Only the exact transformation is imported; no Cardy limit is substituted for the fixed-radius problem.

A known residue expression does not supply a missing fixed-radius closure automatically. [Goldstein et al., arXiv:2011.06605v4, Section 2.2](https://arxiv.org/html/2011.06605v4#S2.SS2) leaves the parameter-dependent primed pole domain and mixed-sign pole classes to be completed. [Van Leuven–Mathieson–Roy, arXiv:2511.10732v2, Section 3.3](https://arxiv.org/html/2511.10732v2#S3.SS3) controls a first integration in a stated symmetric scaling, and leaves the subsequent full-index integrations as a conjectural extension. Its rigorous low-rank residue sums are not an all-rank estimate on the torus (1). General modular block factorization also remains conjectural in the needed scope; the proved examples in [arXiv:2210.17551v3](https://arxiv.org/abs/2210.17551v3) do not settle this fixed SU(N) family.

The evaluated binary-radius cycles and contact sum provide a complete original-cycle calculation near the positive scalar root. The missing step is a fixed nontrivial scalar-phase or full-phase estimate of the retained modular residual, including its correlated paths and all contacts. The explicit lift family shows why neither a cubic anomaly nor small transformed nomes can replace that estimate. No new equality region, complete benchmark bound, or interior entropy counterexample follows from this batch's modular route.
