# Completed strength-band cancellation

Date: 2026-10-28. Eleventh analytic batch. Status: a nonnegative band inside the exact analytic-filter complement has an evaluated signed original four-charge rate. It cancels the stronger filtered contribution to exponential relative accuracy, through every rank, leaving the smaller evaluated rate of a weaker filter. Finite ladders and the complete marked-strength identities are retained. The remaining weak-strength complement is not estimated, and no full-index entropy conclusion is claimed.

The unit entry, tenth continuation, and [completed gauge-period theorem](gauge-completed-period.md) were read. The Markdown style skill is used. The [full strong-filter amplitude](complex-gauge-neighborhood.md) is used at its recorded scope without rerunning its proof. No numerical search, additional agent, report edit, or commit is used.

## Result and exact complement

Fix one of the two targets

\[
\alpha=(1,B,B,0),\qquad
B\in\{1035/21296,\ 544/3375\}.
\tag{1}
\]

First fix a sufficiently large \(M\), its positive analytic even density \(\rho_M\), its real moments \(z_m\), and \(\mathfrak q=e^{-1/(20M)}\), as in the completed gauge-period theorem. Write \(n=N^2\) and define the entire moment distance

\[
\mathscr D_N(U,\varphi)=
\sum_{m\ge1}\frac{\mathfrak q^m}{m}
\{p_m(U)-Nz_me^{im\varphi}\}
\{p_{-m}(U)-Nz_me^{-im\varphi}\}.
\tag{2}
\]

On the unitary cycle this is real and nonnegative. For strength \(s\ge0\), put

\[
\Phi_{N,s}(U)=
\int_0^{2\pi}e^{-s\mathscr D_N(U,\varphi)}
\frac{d\varphi}{2\pi}.
\tag{3}
\]

Keep the exact physical source, with \(q=xuv/p\),

\[
F_N(U;X)=
\exp\left[
\sum_{m\ge1}\frac{f_m(X)}m
\{p_m(U)p_{-m}(U)-1\}\right].
\tag{4}
\]

Define

\[
I_N(s;X)=\int_{SU(N)}\Phi_{N,s}(U)F_N(U;X)\,dU,
\qquad
c_N^s(a)=[X^a]I_N(s;X).
\tag{5}
\]

Thus \(I_N(0)=I_N\) and \(c_N^0=c_N\) are the original index and its original four-charge coefficients.

For two strengths \(0<s<t\), the band filter is

\[
\Psi_N^{[s,t]}=\Phi_{N,s}-\Phi_{N,t}.
\]

It satisfies the pointwise bounds

\[
\boxed{
0\le\Psi_N^{[s,t]}\le1-\Phi_{N,t}.}
\tag{6}
\]

Its complete signed current and coefficients are exactly

\[
J_N^{[s,t]}=I_N(s)-I_N(t),\qquad
j_N^{[s,t]}(a)=c_N^s(a)-c_N^t(a).
\tag{7}
\]

In particular, this is an actual nonnegative subfilter of the requested complement, not a selected saddle or an artificially assigned residue. The exact original decomposition is

\[
\boxed{
I_N=I_N(t)+J_N^{[s,t]}+I_N^{\,1-\Phi_s},
\qquad
c_N=c_N^t+j_N^{[s,t]}+c_N^{\,1-\Phi_s}.}
\tag{8}
\]

Every term retains all source modes, the original SU subtraction, and the completed gauge and four-fugacity integrations.

For every sufficiently large fixed \(s\), take \(t=2s\). Let \(\mathfrak A_s\) denote the evaluated filtered coefficient-window rate from the preceding batch. Then

\[
\boxed{
s_-^{[s,2s]}(\alpha)=s_+^{[s,2s]}(\alpha)
=\mathfrak A_{2s}
>\widehat s_{\rm dress}(\alpha)+B/40.}
\tag{9}
\]

Nevertheless the exact coherent sum in the first two terms of (8) has the strictly smaller rate \(\mathfrak A_s\). The decrease is

\[
\boxed{
\Delta_s:=\mathfrak A_{2s}-\mathfrak A_s
=\frac{\kappa_M}{2s}+O_M(s^{-2})
\ge\frac{\kappa_M}{4s}>0,}
\tag{10}
\]
\[
\kappa_M=\frac{5152}{3315}B+O(M^{-1})>0.
\]

This evaluates exponential cancellation inside the complement of the stronger filter. It does not bound the final term in (8).

## Monotonicity of the completed stationary value

The known strong-filter amplitude uses

\[
\mathcal P_s(X)=
\sum_{m\ge1}
\frac{s\mathfrak q^m z_m^2 F_m(X)}
{m(s\mathfrak q^m-F_m(X))},
\qquad F_m=f_m-1.
\tag{11}
\]

The four retuned physical critical points satisfy

\[
D\mathcal P_s(X_s^+)=\alpha,\qquad
X_s^-=\overline{X_s^+},
\]
\[
\mathfrak A_s=
\operatorname{Re}\{\mathcal P_s(X_s^+)
-\alpha\cdot\log X_s^+\}.
\tag{12}
\]

All four charge equations are used here. The real part of the logarithm gives the original four Cauchy costs.

Let \(X_M^+\) be the limiting completed-period point and set

\[
\mathcal Q(X)=
\sum_{m\ge1}
\frac{z_m^2F_m(X)^2}{m\mathfrak q^m},
\qquad
\kappa_M=-\operatorname{Re}\mathcal Q(X_M^+).
\tag{13}
\]

The preceding amplitude theorem gives the positive value of \(\kappa_M\) in (10). Direct differentiation of the normally convergent exact series gives

\[
\partial_s\mathcal P_s(X)=
-\sum_{m\ge1}
\frac{\mathfrak q^m z_m^2F_m(X)^2}
{m(s\mathfrak q^m-F_m(X))^2}
=-\frac{\mathcal Q(X)}{s^2}+O_M(s^{-3}).
\tag{14}
\]

The error, including the needed physical derivatives, is summable. For example, its bound uses
\(\sum z_m^2/(m\mathfrak q^{2m})<\infty\), together with the strict source bounds and
\(\operatorname{Re}(s\mathfrak q^m-F_m)\ge1+s\mathfrak q^m/2\).
No uniform expansion in \(F_m/(s\mathfrak q^m)\) at every high mode is assumed.

The nondegenerate four-charge equation gives
\(X_s^+=X_M^++O_M(s^{-1})\) and
\(\partial_sX_s^+=O_M(s^{-2})\).
Stationarity in (12) cancels the derivative of the moving point. Hence

\[
\boxed{
\mathfrak A_s'
=\operatorname{Re}\partial_s\mathcal P_s(X_s^+)
=\frac{\kappa_M}{s^2}+O_M(s^{-3}).}
\tag{15}
\]

Choose a fixed lower strength \(s_0\) large enough that the established amplitude, coefficient theorem, above-gravity margin, and

\[
\frac{\kappa_M}{2s^2}\le\mathfrak A_s'
\le\frac{3\kappa_M}{2s^2}
\qquad(s\ge s_0)
\tag{16}
\]

all hold. For any fixed \(s_0\le s<t\),

\[
\boxed{
\frac{\kappa_M}{2}\left(\frac1s-\frac1t\right)
\le\mathfrak A_t-\mathfrak A_s
\le
\frac{3\kappa_M}{2}\left(\frac1s-\frac1t\right).}
\tag{17}
\]

Taking \(t=2s\) proves the safe bound in (10).

This derivative argument concerns the explicit stationary action. It does not differentiate an unspecified error term in a real-axis finite-rank asymptotic. It also does not presume holomorphy at \(1/s=0\): high-mode denominators have poles approaching that point from the negative-strength direction. The summable direct estimate (14) is what is needed.

## Completed gauge amplitude of the band

The full gauge amplitude can also be evaluated before the external coefficient extraction. There are fixed small holomorphic neighborhoods of \(X_M^\pm\) on which \(-\operatorname{Re}\mathcal Q(X)\ge\kappa_M/2\). Equation (14), after increasing the lower strength once, gives

\[
\operatorname{Re}\{\mathcal P_t(X)-\mathcal P_s(X)\}
\ge\frac{\kappa_M}{4}\left(\frac1s-\frac1t\right)
=:\delta_{s,t}^{\rm gauge}>0.
\tag{17a}
\]

The established prefactors \(G_s\) and \(G_t\) are holomorphic and nonzero. Using the complete gauge amplitudes at the two fixed strengths in the exact difference (7) therefore proves

\[
\boxed{
\frac{J_N^{[s,t]}(X)}{I_N(t;X)}
=-1+O_{s,t}(e^{-\delta_{s,t}^{\rm gauge}N^2}),}
\]
\[
\boxed{
J_N^{[s,t]}(X)=
-G_t(X)e^{N^2\mathcal P_t(X)}
\left[1+O_{s,t}(e^{-cN})\right].}
\tag{17b}
\]

These are uniform amplitudes of the entire signed gauge integral of the band. In particular that actual part of the complement is eventually nonzero, and its leading phase is opposite to the stronger filtered contribution. No gauge configuration, scalar contact, or auxiliary-field region is omitted. The following coefficient argument completes the external periods as well; it does not extend the local dominance condition (17a) to the rest of the fugacity torus.

## All-rank original coefficient cancellation

Let

\[
a_N=(N^2,\operatorname{round}(BN^2),
\operatorname{round}(BN^2),0),
\]
\[
\mathbf c_N^u=
\bigl(c_N^u(a_N),c_N^u(a_N+e_x)\bigr),
\qquad u\in\{s,t\}.
\tag{18}
\]

For each fixed strong strength, the complete gauge and four-phase theorem supplies constants \(c_u,C_u>0\) such that

\[
\|\mathbf c_N^u\|_2\ge
c_u n^{-2}e^{n\mathfrak A_u},
\qquad
\|\mathbf c_N^u\|_2\le
C_u e^{n\mathfrak A_u}
\tag{19}
\]

for all sufficiently large integer ranks. Bounded rounding factors are absorbed in the constants. The lower bound uses both conjugate amplitudes and their adjacent original scalar coefficients; it is not a claim that each individual coefficient is large.

Put \(\Delta_{s,t}=\mathfrak A_t-\mathfrak A_s>0\). Equations (7), (18), and (19) give the full packet estimate

\[
\boxed{
\frac{\|\mathbf j_N^{[s,t]}+\mathbf c_N^t\|_2}
{\|\mathbf c_N^t\|_2}
=
\frac{\|\mathbf c_N^s\|_2}
{\|\mathbf c_N^t\|_2}
\le C_{s,t}n^2e^{-n\Delta_{s,t}}.}
\tag{20}
\]

Thus the whole band packet is exponentially close to the negative of the stronger filtered packet.

There is also an individual original coefficient statement through every rank. Choose
\(\epsilon_N\in\{0,1\}\) so that
\(|c_N^t(a_N+\epsilon_Ne_x)|\) is the larger of the two values, breaking ties by zero. It is nonzero for large \(N\), and

\[
\boxed{
\frac{
j_N^{[s,t]}(a_N+\epsilon_Ne_x)}
{c_N^t(a_N+\epsilon_Ne_x)}
=-1+O_{s,t}\!\left(n^2e^{-n\Delta_{s,t}}\right).}
\tag{21}
\]

For \(t=2s\), the error is in particular
\(O_M(e^{-\kappa_MN^2/(8s)})\) after increasing the rank threshold. The selected coefficient differs from the target by at most one original scalar charge.

It would be incorrect to assert (21) for both neighboring coefficients individually without qualification: one can be exponentially small or vanish because of its conjugate cosine. The packet bound (20) is uniform, and (21) selects a valid individual coefficient at each rank.

The two endpoint coefficients may be evaluated on their own retuned Cauchy tori. They are still the same original coefficient functionals, since those tori remain homologous in the same strict physical chamber. No phase convention or contour residue is changed by using their separate evaluated asymptotics in (20).

## Exact local rate of the band

For a signed array \(d_N(a)\), use the original four-charge window order

\[
s_\pm^d(\alpha)=
\lim_{\varepsilon\downarrow0}\liminf/\limsup_{N\to\infty}
\frac1{2N^2}\log\left(
1+\sum_{|a/N^2-\alpha|_2<\varepsilon}|d_N(a)|^2
\right).
\tag{22}
\]

The two bounded offsets in (18) lie in every such window for all sufficiently large \(N\). Equation (20) and the lower bound in (19) therefore give

\[
s_-^{[s,t]}(\alpha)\ge\mathfrak A_t.
\]

For the upper bound, use the exact difference (7). The two complete Cauchy estimates on their fixed endpoint tori bound all coefficients in the \(\varepsilon\)-window by

\[
\exp\{n(\mathfrak A_s+O_s(\varepsilon))+O_s(1)\},
\qquad
\exp\{n(\mathfrak A_t+O_t(\varepsilon))+O_t(1)\}.
\]

There are only polynomially many lattice points in the four-dimensional window. Sending the rank to infinity first and then \(\varepsilon\downarrow0\) yields

\[
\boxed{
s_-^{[s,t]}(\alpha)=s_+^{[s,t]}(\alpha)=\mathfrak A_t.}
\tag{23}
\]

The exact coherent sum \(j_N^{[s,t]}+c_N^t=c_N^s\) instead has the already evaluated rate \(\mathfrak A_s\). This proves (9) through every rank, with the original four charges localized. No gauge modulus is taken in these coefficient arrays.

## Finite ladder

Choose a fixed integer \(K\ge1\) and strengths

\[
s_j=2^js_0,\qquad 0\le j\le K.
\]

The complete current has the exact finite decomposition

\[
\boxed{
I_N=
I_N(s_K)
+\sum_{j=0}^{K-1}J_N^{[s_j,s_{j+1}]}
+I_N^{\,1-\Phi_{s_0}}.}
\tag{24}
\]

Each band filter is nonnegative on the original gauge cycle. Its full signed coefficient rate is \(\mathfrak A_{s_{j+1}}\). For every \(0\le j<K\),

\[
I_N(s_K)+
\sum_{\ell=j}^{K-1}J_N^{[s_\ell,s_{\ell+1}]}
=I_N(s_j)
\tag{25}
\]

before or after all four original coefficient extractions. Thus the terminal contribution and its largest band first cancel to the next evaluated strength; the subsequent completed bands continue the exact cancellation down the ladder.

The entire positive annular filter
\(\Phi_{s_0}-\Phi_{s_K}\) has rate \(\mathfrak A_{s_K}\), while adding the terminal filter leaves rate \(\mathfrak A_{s_0}\). Their total gap is

\[
\mathfrak A_{s_K}-\mathfrak A_{s_0}
=
\frac{\kappa_M}{s_0}(1-2^{-K})
+O_M(s_0^{-2}),
\]
\[
\boxed{
\mathfrak A_{s_K}-\mathfrak A_{s_0}
\ge
\frac{\kappa_M}{2s_0}(1-2^{-K})>0.}
\tag{26}
\]

The packet and selected-coefficient ratio statements (20)–(21) apply to this entire annulus as well. The ladder length and every strength are fixed before the rank limit. No growing-strength or infinite-ladder interchange is asserted.

## Complete marked-strength current

The band also has an exact insertion representation that retains every strength slice. On the unitary cycle,

\[
0\le\mathscr D_N(U,\varphi)
\le4N^2\sum_{m\ge1}\frac{\mathfrak q^m}{m}.
\tag{27}
\]

Consequently \(I_N(s;X)\) is entire in the strength \(s\) for each finite rank, and all the following identities converge normally on compact strength and strict fugacity sets. Define

\[
\mathcal M_N(s;X)=
\int_{SU(N)}F_N(U;X)
\int_0^{2\pi}
\mathscr D_N(U,\varphi)e^{-s\mathscr D_N(U,\varphi)}
\frac{d\varphi}{2\pi}\,dU.
\tag{28}
\]

Then

\[
\boxed{
-\partial_s I_N(s;X)=\mathcal M_N(s;X),\qquad
J_N^{[s,t]}(X)=\int_s^t\mathcal M_N(v;X)\,dv.}
\tag{29}
\]

These are complete signed gauge integrals with one full distance insertion. The same equalities hold after the original four-charge extraction. In particular, (23) evaluates the entire integrated marked current over a strong interval; it is not an endpoint saddle guess inside an otherwise unbounded strength integral.

For a complete marked expansion, put

\[
\mathcal M_{N,r}(t;X)=
\int_{SU(N)}F_N(U;X)
\int_0^{2\pi}
\mathscr D_N(U,\varphi)^r
e^{-t\mathscr D_N(U,\varphi)}
\frac{d\varphi}{2\pi}\,dU.
\]

The exact identities are

\[
\boxed{
J_N^{[s,t]}(X)=
\sum_{r\ge1}\frac{(t-s)^r}{r!}\mathcal M_{N,r}(t;X),}
\tag{30}
\]
\[
\boxed{
I_N(0;X)-I_N(t;X)=
\sum_{r\ge1}\frac{t^r}{r!}\mathcal M_{N,r}(t;X)
=\int_0^t\mathcal M_N(v;X)\,dv.}
\tag{31}
\]

Every insertion order is present, and (27) proves absolute convergence at each finite \(N\). The physical source and SU subtraction in \(F_N\) have not been altered. Even though the insertion weights are nonnegative on the unitary cycle, their signed gauge and coefficient amplitudes need not have one sign. Equation (30) is a completed sum with the opposite leading coefficient in (21).

The unknown part of (31) is explicit:

\[
\boxed{
I_N(0)-I_N(t)=
\int_0^{s_0}\mathcal M_N(v)\,dv
+\int_{s_0}^{t}\mathcal M_N(v)\,dv.}
\tag{32}
\]

The second term is evaluated for fixed strong endpoints as above. The first term is the exact residual \(I_N^{\,1-\Phi_{s_0}}\). No truncation of the marked series or extrapolation to \(s=0\) is made.

## Finite-rank endpoint and order of limits

At each fixed finite rank, the endpoint \(s\to\infty\) is different from the fixed-strength rank limit. Indeed, \(\mathscr D_N=0\) would require every Fourier moment of the \(N\)-point empirical measure to equal that of a rotation of the smooth positive density \(\rho_M\). Uniqueness of Fourier coefficients of finite measures makes this impossible. Continuity and compactness therefore give

\[
\min_{U,\varphi}\mathscr D_N(U,\varphi)>0
\qquad\text{for each fixed }N.
\tag{33}
\]

Hence \(\Phi_{N,s}\to0\) uniformly as \(s\to\infty\) at fixed \(N\), and

\[
I_N(s;X)\longrightarrow0,\qquad
c_N^s(a)\longrightarrow0
\tag{34}
\]

uniformly on fixed strict fugacity compact sets and for each fixed coefficient. In particular,

\[
I_N(0)=\int_0^\infty\mathcal M_N(v)\,dv,
\qquad
I_N(s_0)=\int_{s_0}^\infty\mathcal M_N(v)\,dv
\tag{35}
\]

are exact finite-rank currents. Their unbounded-strength tails have not been estimated here.

By contrast, taking \(N\to\infty\) at each fixed strong strength gives increasing local rates
\(\mathfrak A_s\to\mathfrak A_M>0\). Equations (33)–(35) do not permit those limits to be interchanged. They also show why the finite ladder must not be promoted to a completed infinite-strength asymptotic.

## Remaining coherent sum

The band theorem supplies an evaluated, above-gravity part of the actual \(1-\Phi_t\) complement, with an explicit opposite leading amplitude and exponential cancellation through all ranks. Its positivity as a gauge filter does not imply a lower bound for the full signed complement: the residual \(1-\Phi_{s_0}\) can cancel it in turn.

All proved strong strengths still have rates above gravity. The finite coherent cancellation in (24) only moves the known contribution down to another such strength. The weak-strength integral in (32), or an equivalent global completion retaining it, is required to determine the original coefficients. No original-index lower rate, subgravity upper rate, or counterexample follows from this finite cancellation theorem.
