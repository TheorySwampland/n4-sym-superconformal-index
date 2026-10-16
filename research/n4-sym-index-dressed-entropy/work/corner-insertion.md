# Corner estimate and absolute convergence near a facet

The rooted expansion in [macdonald-cycle.md](macdonald-cycle.md) gives a stronger estimate when the source or target partition is fixed. A degree-\(m\) insertion can move rows only near the corners of that partition. This replaces the rank factor in the power-sum multiplication estimate by a quantity of order the square root of the partition degree.

Ordering several power-sum insertions by increasing mode then preserves their plethystic multiplicity factors. The consequence is a rank-independent bound on the complete four-fugacity absolute coefficient norm in an explicit open neighborhood of every support facet. This strengthens the earlier bound of the form \(\exp[N^2\Phi(R)]\). It remains an upper bound and does not establish a positive interior coefficient rate.

## Rooted estimate used

Fix \(0<T,V<1\). Use the extended Pieri operator, polymer operators \(W_\gamma\), polymer degree \(r_\gamma=|A_\gamma|\), and scalar norm majorant \(w_\gamma\) from [the all-mode proof](macdonald-cycle.md#all-mode-operator-theorem). Let \(z_0>0\) and \(0<\sigma\leq1\) be any parameters for which its rooted activity estimate and pyramid estimate hold:

\[
\sum_{\gamma:\ i\in V_\gamma}
z_0^{r_\gamma}w_\gamma e^{\sigma|V_\gamma|}
\leq\frac12
\qquad(1\leq i\leq N).
\tag{1}
\]

The heap identity expresses \(wE_*'(w)E_*(w)^{-1}\) as a signed sum over pyramids, each with one minimal polymer \(\gamma_0\) and weight \(r_{\gamma_0}\). The proof there supplies the following estimate for pyramids with prescribed minimal polymer:

\[
\sum_{\min H=\gamma}
\prod_{\eta\in H}z_0^{r_\eta}w_\eta
\leq z_0^{r_\gamma}w_\gamma e^{\sigma|V_\gamma|}.
\tag{2}
\]

The original activity radius uses \(\sigma=1\). The sharper radius in [normalized-pieri.md](normalized-pieri.md) uses \(\sigma=c\) and proves a site bound \(c/2\), which implies (1). Either choice is admissible below.

Every polymer operator shifts a nonempty subset of rows upward by one. Consequently a heap of total degree \(m\) shifts a basis vector \(e_\nu\) to a scalar multiple of \(e_{\nu+h}\), where \(h_i\geq0\) and \(\sum_i h_i=m\). This remains true for the full-lattice extension, regardless of whether its intermediate states are partitions. On the invariant partition chamber the degree-\(m\) coefficient of the logarithmic derivative is \((-1)^{m-1}M_{p_m}\).

## Corner localization

A constant block of a partition is a maximal consecutive set of rows with the same length. Include the zero block when it is present among the \(N\) rows. Write \(c_+(\nu)\) for the number of such blocks and \(c_-(\kappa)\) for the number of positive constant blocks of \(\kappa\). The first number counts possible addable rows within rank \(N\); the second counts removable rows. In particular,

\[
c_+(\nu)\leq\sqrt{2|\nu|}+1,
\qquad
c_-(\kappa)\leq\sqrt{2|\kappa|}.
\tag{3}
\]

Indeed, \(k\) distinct positive part sizes have total size at least \(1+\cdots+k\), even before their multiplicities are counted.

Suppose \(\kappa=\nu+h\) is a partition and \(h_j>0\). If \(j\) belongs to the constant block \([a,b]\) of \(\nu\), then every row \(a,\ldots,j\) also gains at least one box: otherwise the final row lengths would fail to decrease. Hence \(j-a+1\leq m\). Every shifted row therefore lies among the first \(m\) rows of some source block. Call this set \(S_m^+(\nu)\). It has size at most \(\min(N,mc_+(\nu))\).

The analogous fixed-target statement uses the last \(m\) rows of each positive block of \(\kappa\). If \(j\) is shifted and \([a,b]\) is its target block, then \(\nu_j<\kappa_j\) and the partition inequality forces \(\nu_r<\kappa_r\) for every \(j\leq r\leq b\). Thus \(b-j+1\leq m\). Denote the resulting set by \(S_m^-(\kappa)\); its size is at most \(\min(N,mc_-(\kappa))\).

Every active row of the minimal polymer is shifted in the full heap. For a fixed source \(\nu\), a heap that survives restriction to a partition target therefore has

\[
A_{\gamma_0}\subset S_m^+(\nu).
\]

Marking one active row of \(\gamma_0\) accounts exactly for the factor \(r_{\gamma_0}\). Equations (1) and (2), followed by restriction to total degree \(m\), consequently give

\[
\sum_\kappa
\big\|[P_\kappa](p_mP_\nu)\big\|_{T,V}
\leq\frac{|S_m^+(\nu)|}{2z_0^m}.
\tag{4}
\]

The norm on the left takes absolute power-series coefficients in \(t,v\). The same argument with a fixed target yields

\[
\sum_\nu
\big\|[P_\kappa](p_mP_\nu)\big\|_{T,V}
\leq\frac{|S_m^-(\kappa)|}{2z_0^m}.
\tag{5}
\]

For precision, these estimates do not require intermediate heaps to stay in the partition chamber. Nonnegative total shifts and the partition condition at the two endpoints suffice. Discarding endpoints outside that chamber can only reduce the absolute majorant. The fixed-source and fixed-target estimates therefore apply to the exact multiplication matrix.

## Estimate on a homogeneous degree block

Let \(\mathsf A_m^{(d)}\) be the nonnegative matrix from partitions of size \(d\) to partitions of size \(d+m\), with entries

\[
(\mathsf A_m^{(d)})_{\kappa\nu}
=\big\|[P_\kappa](p_mP_\nu)\big\|_{T,V}.
\]

Both sides retain the rank cutoff \(\ell\leq N\). Set \(C_0=z_0^{-1}\) and \(K=2C_0\). Equations (3)–(5) and the Schur test imply

\[
\begin{aligned}
\|\mathsf A_m^{(d)}\|_{2\to2}^2
&\leq\frac{m^2C_0^{2m}}4
\big(\sqrt{2d}+1\big)\sqrt{2(d+m)}\\
&\leq m^2C_0^{2m}(d+m+1)\\
&\leq K^{2m}(d+m+1).
\end{aligned}
\tag{6}
\]

The last inequality uses \(m^2\leq4^m\). All constants depend only on the two fixed Macdonald radii, with no rank or degree dependence. In particular the bound is

\[
\boxed{\qquad
\|\mathsf A_m^{(d)}\|_{2\to2}
\leq K^m\sqrt{d+m+1}.
\qquad}
\tag{7}
\]

## Increasing mode order

Let \(\lambda=(1^{n_1}2^{n_2}\cdots)\), \(h=|\lambda|\), and \(\ell=\ell(\lambda)\). List its parts in increasing order,

\[
1\leq m_1\leq\cdots\leq m_\ell,
\qquad h_j=m_1+\cdots+m_j.
\]

Power-sum multiplication commutes, so this order can be selected before applying coefficientwise absolute majorization. The product of the degree-block matrices bounds the coefficient norms of \(p_\lambda P_\nu\). For a source of size \(d\), (7) gives

\[
\sum_\kappa
\|a_{\lambda,\nu}^{\kappa}\|_{T,V}^2
\leq K^{2h}\prod_{j=1}^{\ell}(d+h_j+1).
\]

Increasing order implies \(h_j\leq jm_j\). Since \(m_j\geq1\),

\[
d+h_j+1\leq m_j(d+j+1).
\]

Writing \((d+2)_\ell=(d+2)(d+3)\cdots(d+\ell+1)\) for the rising factorial, one obtains the cycle-sensitive bound

\[
\boxed{\qquad
\sum_\kappa
\|a_{\lambda,\nu}^{\kappa}\|_{T,V}^2
\leq
K^{2h}\left(\prod_{m\geq1}m^{n_m}\right)(d+2)_\ell.
\qquad}
\tag{8}
\]

The factor \(\prod m^{n_m}\) is exactly the mode part of the plethystic denominator \(z_\lambda=\prod m^{n_m}n_m!\). No estimate by \(h!\) is used.

## Thermal sum

Use \(H=H(T,V)\), \(\mathcal R=\mathcal R(T,V)\), and \(B=B(T,V)\) for the existing uniform bounds on \(H_N\), \(R_{N,\kappa}\), and the one-box hook ratio in [slab.md](slab.md). The different symbol \(\mathcal R\) distinguishes the finite-norm constant from the transverse fugacity radius used below. The exact Macdonald insertion formula and (8) imply

\[
\|\mathcal L_{N,\lambda}\|_{T,U,V}
\leq H\mathcal R\,(BK^2)^h
\left(\prod_m m^{n_m}\right)
\sum_{d\geq0}p(d)U^d(d+2)_\ell,
\tag{9}
\]

where \(p(d)\) is the unrestricted partition number. The replacement of the rank-cutoff partition count by \(p(d)\) is made after taking the coefficient norm and the positive majorant.

Put \(L=TU/V\), and let \(0<R<\min(1,L^{-1})\) be the transverse radius \(|z|\). The complete Laurent coefficient norm of the \(m\)-th Adams perturbation satisfies

\[
\widetilde\eta_m(R)
=\frac{R^m(1+T^m)(1+U^m)(1+L^m)}
{(1-V^m)(1-(LR)^m)}.
\tag{10}
\]

Define

\[
Q=BK^2,
\qquad
A(R)=\sum_{m\geq1}Q^m\widetilde\eta_m(R).
\tag{11}
\]

The series converges for sufficiently small \(R>0\), and \(A(R)=O_{T,U,V}(R)\). In particular the condition

\[
\boxed{\qquad A(R)<1-U\qquad}
\tag{12}
\]

holds on a nonempty open interval of transverse radii at every fixed \(0<T,U,V<1\).

Expanding the transverse plethystic exponential and using (9) cancels the factors \(m^{n_m}\). For each background degree \(d\), the remaining sum is

\[
\begin{aligned}
\sum_{(n_m)}(d+2)_{\sum_mn_m}
\prod_{m\geq1}
\frac{(Q^m\widetilde\eta_m(R))^{n_m}}{n_m!}
&=\sum_{\ell\geq0}
\frac{(d+2)_\ell}{\ell!}A(R)^\ell\\
&=(1-A(R))^{-d-2}.
\end{aligned}
\tag{13}
\]

All summands in this majorant are nonnegative. The identity can first be used for finite truncations and then extended by monotone convergence. Summing the background partitions gives the explicit U(N) bound

\[
\boxed{\qquad
\sup_{N\geq1}
\sum_{k\geq0}R^k
\|[z^k]\mathcal I_N^{U}\|_{T,U,V}
\leq
\frac{H\mathcal R}{(1-A(R))^2}
Z\left(\frac{U}{1-A(R)}\right)<\infty,
\qquad}
\tag{14}
\]

where \(Z(s)=\prod_{j\geq1}(1-s^j)^{-1}\). The strict inequality in (12) is precisely what makes its argument less than one. The inverse abelian factor has finite four-variable coefficient norm at these radii, so multiplying the right-hand side by that rank-independent norm gives the corresponding SU(N) bound.

This is the full absolute coefficient norm. In particular no charge direction is summed before taking its absolute value, and no positivity of the complex Macdonald scalar product is assumed.

## Global hook refinement

The [global hook estimate](subexponential-hook.md) improves the exponential insertion constant in (9). Fix \(U<U'<1\), \(\eta=\log(U'/U)\), and \(\xi>0\), and let \(\mathcal A(T,V)\) be the finite constant defined there. For partitions of sizes \(d\) and \(d+h\), it gives

\[
\left\|\frac{b_\nu}{b_\kappa}\right\|_{T,V}
\leq
\exp\!\left[\frac{\mathcal A^2}{\eta}
+\frac{\mathcal A^2}{4\xi}\right]
e^{\eta d+\xi h}.
\]

Thus (9) holds with \(U'\) in the background sum, with \(BK^2\) replaced by \(Q_\xi=e^\xi K^2\), and with prefactor

\[
M_0=H\mathcal R\exp\!\left[
\frac{\mathcal A^2}{\eta}+\frac{\mathcal A^2}{4\xi}\right].
\]

Define

\[
A_\xi(R)=\sum_{m\geq1}Q_\xi^m\widetilde\eta_m(R),
\qquad Q_\xi=e^\xi K^2.
\tag{15}
\]

The perturbation majorant \(\widetilde\eta_m\) still uses the original fugacity radius \(U\); only the background partition weight is enlarged. The refined sufficient tube condition and U(N) norm bound are

\[
\boxed{\qquad
A_\xi(R)<1-U',
\qquad
\sup_N\|\mathcal I_N^U\|_{T,U,R,V}
\leq
\frac{M_0}{(1-A_\xi(R))^2}
Z\left(\frac{U'}{1-A_\xi(R)}\right).
\qquad}
\tag{16}
\]

This removes the one-box hook constant from the exponential radius. The price is a rank-independent prefactor, an arbitrarily small thermal-radius enlargement, and an arbitrarily prescribed insertion exponent \(\xi\). The SU(N) bound again includes the finite abelian-factor norm.

## Cycle multiplicity bound

The degree-sensitive insertion estimate also implies the cycle-preserving bound that was missing in [slab.md](slab.md#remaining-loss). Choose \(0<s_0<1-U'\) and put

\[
G(s)=(1-s)^{-2}Z\left(\frac{U'}{1-s}\right).
\tag{17}
\]

Its nonnegative Taylor coefficients satisfy

\[
\sum_{d\geq0}p(d)(U')^d(d+2)_\ell
=\ell![s^\ell]G(s)
\leq\ell!G(s_0)s_0^{-\ell}.
\]

For a nonempty partition \(\lambda\) of size \(h\) and length \(\ell\), the integer \(\ell!/\prod_mn_m!\) counts the distinct orderings of its parts. These are among the compositions of \(h\) into \(\ell\) positive parts, so

\[
\frac{\ell!}{\prod_mn_m!}
\leq\binom{h-1}{\ell-1}\leq2^h.
\]

Combining this estimate with (8) and the global hook refinement gives

\[
\boxed{\qquad
\|\mathcal L_{N,\lambda}\|_{T,U,V}
\leq M D^{|\lambda|}z_\lambda,
\qquad
M=M_0G(s_0),\quad D=\frac{2e^\xi K^2}{s_0}.
\qquad}
\tag{18}
\]

The empty insertion also obeys this bound because \(G(s_0)\geq Z(U')\). All constants are independent of rank and inserted partition. The estimate retains absolute coefficients in both independent Macdonald parameters and in the thermal variable; it does not use a real-parameter specialization. It cancels the complete \(z_\lambda\) denominator in the plethystic expansion. The direct thermal condition (16) is usually sharper than the radius obtained from (18), since the composition estimate deliberately loses information about mode multiplicities.

## Consequence for the local envelope

Write \(\beta=(-\log T,-\log U,-\log R,-\log V)\). The imposed inequalities \(T,U,V,R,LR<1\) place these radii in the analytic fugacity chamber. Either (14) or the refined condition (16) implies zero rank-normalized canonical absolute pressure there. Consequently the exact local coefficient envelope obeys

\[
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
L_{N,\epsilon}(\alpha)
\leq \beta\cdot\alpha.
\tag{19}
\]

For the bounded facet window with \(0\leq a_1,a_2\leq L_0N^2\), \(0\leq a_3\leq\epsilon N^2\), and \(-\epsilon N^2\leq a_4\leq L_0N^2\), choose \(T=U=V=\rho<1\). Its upper rate is then at most

\[
3L_0\log\rho^{-1}+\epsilon\log R^{-1},
\tag{20}
\]

for every transverse radius obeying (12) or (16). There is no additional \(N^2\Phi(R)\) contribution. The explicit quality of the boundary modulus is determined by the dependence of \(K\) and the hook comparison on \(\rho\); sharper activity constants can be substituted directly into (11) or (15).

A rank-independent convergence region yields an interior upper bound at its admissible canonical costs. It does not show that those costs lie below the comparison entropy at any interior charge, and it does not supply the lower estimate required by the original proposition.

## Uniform convergence to the stable index

The strict tube condition also gives convergence to the exact stable index, with an exponential error in rank. Fix radii \(r=(T,U,R,V)\) satisfying (12) or (16). The explicit activity and hook bounds vary continuously on compact subsets of the parameter chamber, and the corresponding series in (11) or (15) converges locally uniformly wherever its strict convergence conditions hold. Hence for some \(\delta>0\), the enlarged radii

\[
r'=(e^{2\delta}T,e^{2\delta}U,e^{2\delta}R,e^{3\delta}V)
\]

still satisfy the tube condition and remain in the analytic chamber. In particular there is a finite \(M_{r'}\), independent of rank, with \(\|\mathcal I_N^{SU}\|_{r'}\leq M_{r'}\).

The physical grading is \(j(a)=2(a_1+a_2+a_3)+3a_4\). It is a positive integer on every nonzero support-cone lattice point, and the ratio of the two monomial weights is \((r')^a/r^a=e^{\delta j(a)}\), including terms with negative fourth exponent. Exact coefficient stability through grading \(2N+1\), proved in [coefficient.md](coefficient.md#character-expansion-and-stable-range), means that \(\mathcal I_N^{SU}-\mathcal I_\infty^{SU}\) is supported in grading at least \(2N+2\).

Coefficientwise stability and the rank-uniform norm bound imply \(\|\mathcal I_\infty^{SU}\|_{r'}\leq M_{r'}\): apply the bound first to any finite set of stable coefficients, and then increase that set. Therefore

\[
\boxed{\qquad
\|\mathcal I_N^{SU}-\mathcal I_\infty^{SU}\|_r
\leq 2M_{r'}e^{-(2N+2)\delta}.
\qquad}
\tag{21}
\]

The stable expression is

\[
\mathcal I_\infty^{SU}
=\operatorname{PE}[-f]
\prod_{m\geq1}
\frac{(1-v^m)(1-(tuz/v)^m)}
{(1-t^m)(1-u^m)(1-z^m)}.
\tag{22}
\]

Every factor is analytic and nonzero in the strict chamber; the products and the plethystic exponent converge there. Equation (21) implies uniform convergence on the fugacity torus and on compact subsets of the tube. In particular, on each fixed such torus the exact index is nonzero for all sufficiently large ranks and

\[
\sup_\theta\left|N^{-2}\log
|\mathcal I_N^{SU}(r e^{i\theta})|\right|\longrightarrow0.
\tag{23}
\]

The absolute coefficient norm has the same zero canonical pressure, since its constant coefficient is one and its upper bound is rank independent. The U(N) version follows by the same argument or multiplication by the fixed abelian factor. Exponential convergence at fixed radii does not imply uniformity when extracting charges of order \(N^2\); the allowed coefficient cost remains (19).

## Status

The corner localization, homogeneous-degree estimate, increasing-mode inequality, thermal summation, and stable-index convergence above follow from the rooted heap bounds and exact Macdonald identities cited at their point of use. These new derivations have not undergone a separate independent review. No conclusion about the universal interior equality is claimed.
