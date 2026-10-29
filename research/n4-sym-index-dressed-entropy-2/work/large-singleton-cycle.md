# Large singleton cycle

Date: 2026-10-28. Fourteenth analytic batch. **The complete signed saddle now has an explicit upper bound on every transverse phase of both quarter-root arcs, including every large-singleton occupation and the full middle packet. All higher modes are absorbed by the retained scalar energy.** The bound evaluates an entire original phase region below gravity, but remains above the required allowance at the native \(t=1/4\) phase. A separate calculation gives a strictly larger-than-allowance gauge-total-variation floor for the actual native bulk saddle after complete Gaussian integration; that floor is an obstruction to a modulus estimate, not a lower bound for the signed current.

The entry and fourteenth coordination record were read in full. The accepted old files are unchanged. The scalar input is the new weighted theorem in [large-singleton-resummation.md](large-singleton-resummation.md), which retains every contact endpoint. The new applications here await independent review. No numerical scan, auxiliary determinant substitution, or gauge-mask transport is used.

## Full current

Use
\[
x=e^{-\delta+i(\sigma\pi/2+\eta)},\qquad
\sigma=\pm1,\qquad |\eta|\le\delta/4,\qquad
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\]
\[
g_m=(1-x^m)\left[
1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}
\right],
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]
The inherited slow regulator is
\[
\delta_N=\frac1{\log(N+e)},\qquad
\varepsilon_N=\min\{1/200,\sqrt{\delta_N}\}.
\tag{2}
\]
Eventually \(100\delta_N<\varepsilon_N\). The complete prefix graph is
\[
z_a=e^{i\theta_a+\sigma\varepsilon_N\sin\theta_a},\qquad
A_L=\{\theta:
\sigma\varepsilon_N[\sin\theta-\sin(\theta+j\alpha)]>j\delta_N,\
1\le j<L\},
\quad \alpha=\sigma\pi/2+\eta.
\tag{3}
\]
All length lists have \(L_a\in\{1,2,3,4\}\), \(\sum_aL_a=N\), and canonical coefficient
\((-1)^{N-\ell}/\ell!\). The alphabet is
\(\mathcal P=\{x^jz_a:0\le j<L_a\}\), with moments \(P_m\).

Let \(\mathfrak C_N^\Lambda\) be the exact contact functional restricted to any occupation family \(\Lambda\), retaining the original factor
\[
(1-x)e^{-G}x^{-N(N-1)/2},
\]
the scalar determinant \(K_{ab}=(1-x^{L_a}z_a/z_b)^{-1}\), every prefix domain, and its prescribed endpoints. In particular \(\Lambda\) may be all occupations or \(n_1>N/12\).

After the complete signed Gaussian integration, put
\[
w=\sqrt{g_1}(P_1+P_{-1}),\qquad
\mathcal B_{\ge2}=\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m},
\]
\[
S(w)=\mathbf1_{\{\operatorname{Re}w>0\}}
 \sqrt\pi\,w e^{w^2/4}.
\tag{4}
\]
The reflected endpoint \(E(w)\) obeys
\[
R(w)=E(w)+S(w),\qquad
R(w)=\int_0^\infty2s e^{-s^2+ws}\,ds,\qquad |E(w)|\le1.
\tag{5}
\]
This split is made only after the complete final scalar integrals exist. Its partition face is not deformed.

For \(Y=P_1P_{-1}\), set
\[
\Phi_k(Y)=e^{-64Y}\frac{(64Y)^k}{k!},\qquad
F_N^{\mathrm{mid}}=\sum_{N^2/4<k\le128N^2}\Phi_k.
\tag{6}
\]
The actual retained saddle is
\[
\mathcal S_N^{\mathrm{rad},>1/12}[F_N^{\mathrm{mid}}]
=\mathfrak C_N^{>1/12}
 [F_N^{\mathrm{mid}}e^{\mathcal B_{\ge2}}S(w)].
\tag{7}
\]
The theorem below bounds this current itself. It also bounds the complete outside-phase saddle with all occupations. Its Gaussian scope is unmasked; the earlier coupled radial masks enter only through the already completed exact reassembly.

## Retained scalar energy and all-mode absorption

The weighted scalar theorem gives, for every fixed positive integer \(M\),
\[
\int_{\prod A_{L_a}}|\det K|e^{Q_M}
 \prod_a\frac{|dz_a|}{2\pi|z_a|}
\le (C/\delta_N)^\ell,
\tag{8}
\]
where
\[
Q_M=\frac14\sum_{m=1}^M
\frac{
e^{-2m(\varepsilon_N+\delta_N)}|1-x^m|^2|P_m|^2+
e^{-2m(\varepsilon_N+2\delta_N)}|1-x^{-m}|^2|P_{-m}|^2
}{m}.
\tag{9}
\]
The constant is independent of \(M\), rank, and the length list. It is a weighted integral inequality, not a pointwise bound on a scalar pole. The full two-charge Dirichlet energy and its annular part remain available in the companion, but only (9) is needed here.

Let
\[
\omega=\sigma i,\qquad
M_m=\sum_{a,j}e^{im\theta_a}\omega^{mj},\qquad
m_m=M_m/N.
\]
These are the moments of an actual probability measure on the unit circle after division by \(N\), regardless of the occupation list. For fixed \(M\), uniformly over all lists and angles,
\[
\frac{Q_M}{N^2}
=\sum_{m\le M}
 \frac{1-\operatorname{Re}\omega^m}{m}|m_m|^2+o(1).
\tag{10}
\]
The error tends to zero first with \(N\), at fixed \(M\).

Let \(g_m^0\) denote the full physical source at \(x=\omega\), with the same transverse phases and \(q_0=\omega uv/p\). The complete source bounds are
\[
|g_m^0|\le16t^m,\qquad
|g_m-g_m^0|\le C_t m\delta_Nt^m.
\tag{11}
\]
Every actual particle has logarithmic radius between \(-\varepsilon_N\) and \(\varepsilon_N\). Hence all moment replacements by \(M_m\) have a normally summable \(O_t(\varepsilon_NN^2)\) source error.

Every higher nonresonant mode is absorbed by (10). For odd \(m\ge3\),
\[
\operatorname{Re}g_m^0\le16t^m\le1/4
<1-\operatorname{Re}\omega^m=1.
\]
For \(m\equiv2\pmod4\), the elementary letter bound gives
\[
|g_m^0|
\le\frac{8t^m+4t^{2m}}{(1-t^m)^2}
\le\frac{44}{75}<\frac{64}{75}<2
=1-\operatorname{Re}\omega^m.
\tag{12}
\]
For \(4\mid m\), both \(g_m^0\) and the limiting scalar coefficient vanish.

This is an all-mode argument. Retain all modes through an arbitrary fixed \(M\), bound the complete remaining source by
\[
16N^2\sum_{m>M}\frac{(te^{2\varepsilon_N})^m}{m},
\]
take \(N\to\infty\), and then \(M\to\infty\). The limiting tail is at most
\[
\frac{16t^{M+1}}{(M+1)(1-t)}N^2,
\tag{13}
\]
and tends to zero. No higher physical mode is deleted.

Consequently the entire reflected endpoint, across all occupations and all Poisson degrees, has zero added-one quadratic pressure on every transverse phase. This is the all-phase zero-endpoint theorem proved in the companion's equations (25a)--(25f). In particular the old condition \(B_{\mathrm{end}}\le12/625\) is no longer needed to remove the endpoint.

## Evaluated whole-saddle bound

Write
\[
u_1=\operatorname{Re}m_1,\qquad v_1=\operatorname{Im}m_1,
\]
\[
\gamma=[\operatorname{Re}g_1^0-1]_+,\qquad
\beta=1-\frac{\operatorname{Re}g_2^0}{2}.
\tag{14}
\]
Equation (12) implies the uniform lower bound \(\beta\ge43/75\); the sharper \(44/75\) envelope would give \(53/75\), but is not needed below.

On the shrinking graph,
\[
\operatorname{Re}\frac{w^2}{4}
=N^2(\operatorname{Re}g_1^0)u_1^2+o(N^2).
\]
After subtracting (10), keeping the exact second mode, and absorbing every higher mode as above, the complete real exponent is at most
\[
N^2\left[
\gamma u_1^2-v_1^2-\beta|m_2|^2
\right]+o(N^2).
\tag{15}
\]
The factor \(\sqrt\pi\,w\) is at most \(C_tN\). The saddle indicator only restricts the integration domain.

The unit-circle moment inequality
\[
|m_2|\ge(2u_1^2-1)_+
\tag{16}
\]
follows from \(\operatorname{Re}m_2=2\langle\cos^2\theta\rangle-1
\ge2\langle\cos\theta\rangle^2-1\). Thus define the explicit continuous phase function
\[
\boxed{
H(\gamma,\beta)
=\max_{0\le v\le1}\{\gamma v-\beta(2v-1)_+^2\}
=
\begin{cases}
\gamma/2+\gamma^2/(16\beta),&0\le\gamma\le4\beta,\\
\gamma-\beta,&\gamma\ge4\beta.
\end{cases}}
\tag{17}
\]

Combining (8), the canonical length sums, the original \(SU(N)\) factor, and the exact full Poisson variation
\[
\sum_{k\ge0}|\Phi_k(Y)|
\le e^{128N^2\sinh^2\varepsilon_N}=e^{o(N^2)}
\]
proves
\[
\boxed{
\limsup_N\frac1{N^2}
\log\left(1+\sum_{k\ge0}
\left|\mathcal S_N^{\mathrm{rad},\Lambda}[\Phi_k]\right|\right)
\le H(\gamma,\beta).
}
\tag{18}
\]
The estimate is uniform over all transverse phases on both quarter-root arcs. It holds for every occupation selection \(\Lambda\), including the entire \(n_1>N/12\) saddle in (7), with all remaining occupations and endpoint faces included.

The all-occupation endpoint has zero pressure. Therefore the complete original index also satisfies
\[
\boxed{
\limsup_NN^{-2}\log(1+|I_N|)
\le H(\gamma,\beta)
}
\tag{19}
\]
through all integer ranks on these arcs. The same conclusion holds for the complete middle-packet current. This is a whole physical-current estimate, although it does not reach the desired native allowance.

At the native \(t=1/4\) phases, the exact letters give
\[
\operatorname{Re}g_1^0\le\frac{51}{40},\qquad
\operatorname{Re}g_2^0\le-\frac16.
\]
Hence
\[
\boxed{
H\le\frac{11}{80}
+\frac{(11/40)^2}{16(13/12)}
=\frac{11803}{83200}<\frac17.
}
\tag{20}
\]
The bound is substantially above \(27/1000\). No native rate below gravity follows from it.

## Entire physical phase contribution

The whole-current theorem evaluates the complete phase region
\[
\mathfrak H_{\sigma,t}
=\{\varphi:\operatorname{Re}g_1^0\le21/20\}
\tag{21}
\]
without restricting the other transverse phases. There \(\gamma\le1/20\), and the uniform bound \(\beta\ge43/75\) gives
\[
\boxed{
H\le\frac1{40}
+\frac{(1/20)^2}{16(43/75)}
=\frac{1391}{55040}<\frac{13}{500}<\frac{27}{1000}.
}
\tag{22}
\]
Every scalar contact and occupation is included in this phase contribution.

At the original quarter-arc target
\[
\alpha_\star=(1,544/3375,544/3375,0),
\qquad S_\star=8\pi\sqrt2/75,
\]
the previously proved Cauchy-radius allowance exceeds \(27/1000\). The complete contribution from (21), at \(t=1/4\), therefore lies below gravity by more than \(1/1000\) in the local window. Completing the full four-charge Gaussian square adds at most
\(3\log^24/(4\kappa)<3/(2\kappa)\). For \(\kappa\ge4096\), a gap greater than \(1/2000\) remains, with every charge tail retained.

More generally, the entire explicit set
\[
\mathfrak T_{\sigma,t}(c)
=\{\varphi:H(\gamma,\beta)\le c\}
\tag{23}
\]
has raw upper cap \(c\). The complement is not dropped. The native phases lie outside the small-cap region established by (22).

## Exact outside-phase reassembly

Let \(c_0=12/625\), \(\rho=1/12\), and let
\[
\mathfrak O_{\sigma,t}
=\{\varphi:\Pi_{\sigma,t,\varphi}(\rho)\le c_0\}
\tag{24}
\]
be the full occupation-pressure sublevel from the preceding batch. Because the endpoint is now zero on every phase, the previous extra condition on \(B_{\mathrm{end}}\) can be removed.

On \(\mathfrak O_{\sigma,t}\), the exact identity is
\[
I_N
=\mathcal S_N^{\mathrm{rad},>\rho}[F_N^{\mathrm{mid}}]
+\mathcal C_N^{\le\rho}[1;F_N^{\mathrm{mid}}]
+\mathcal E_N^{\mathrm{end},>\rho}[F_N^{\mathrm{mid}}]
+\mathcal A_N^{\mathrm{deg}}.
\tag{25}
\]
The last three terms have caps at most \(c_0,0,4/243\), respectively. Outside \(\mathfrak O_{\sigma,t}\), use instead the all-occupation identity
\[
I_N
=\mathcal S_N^{\mathrm{rad}}[F_N^{\mathrm{mid}}]
+\mathcal E_N^{\mathrm{end}}[F_N^{\mathrm{mid}}]
+\mathcal A_N^{\mathrm{deg}}.
\tag{26}
\]
This retains the complete outside-phase current as an explicit signed saddle with the same middle packet; no old radial mask is silently removed.

For example, additionally remove the whole-index region
\(\mathfrak T_{\sigma,t}(c_0)\). The remaining quarter-arc carrier is exactly
\[
\begin{split}
\mathcal J_N={}&
\mathbf1_{\mathfrak O\setminus\mathfrak T(c_0)}
 \mathcal S_N^{\mathrm{rad},>\rho}[F_N^{\mathrm{mid}}]\\
&+\mathbf1_{\mathfrak O^c\setminus\mathfrak T(c_0)}
 \mathcal S_N^{\mathrm{rad}}[F_N^{\mathrm{mid}}],
\end{split}
\]
\[
\boxed{I_N=\mathcal J_N+\mathcal A_N,\qquad
\limsup_NN^{-2}\log(1+\sup|\mathcal A_N|)\le c_0.}
\tag{27}
\]
All phase cuts are external pieces of the same original four-fugacity Cauchy functional. The current outside the quarter-root arcs remains the unchanged exact part of the parent decomposition. No hard gauge, trace, field, or energy mask is moved through a scalar contour.

## Physical obstruction to a gauge-modulus closure

The remaining native saddle cannot be bounded below \(27/1000\) by taking gauge moduli term by term on the shrinking graph, even after all Gaussian integrations and with the complete middle packet retained.

Consider its genuine \(n_1=N\) term, and let
\[
d\rho_b(\theta)=\frac{1+2b\cos\theta}{2\pi}\,d\theta,
\qquad b=\frac25.
\tag{28}
\]
This is a strictly positive smooth probability density. Its only nonzero positive Fourier moment is \(b\). Sample the singleton angles independently from this density. Since \(\varepsilon_N,\delta_N,\eta_N\to0\), the full actual moments satisfy, in probability,
\[
P_1/N\to b,\qquad P_{-1}/N\to b,\qquad
P_m/N,\ P_{-m}/N\to0\quad(m\ge2).
\tag{29}
\]
The complete higher source has vanishing quadratic rate by its geometric envelope. The saddle indicator is eventually one on a set of probability tending to one, because
\(\operatorname{Re}\sqrt{g_1^0}>0\) at the native point. Its completed first exponent tends to
\((\operatorname{Re}g_1^0)b^2N^2\).

The scalar determinant has the limiting real logarithmic energy
\[
\frac1{N^2}\log|\det K_x|
\longrightarrow
-\sum_{m\ge1}\frac{1-\cos(m\pi/2)}m
 |\widehat\rho_b(m)|^2
=-b^2
\tag{30}
\]
in probability. This convergence includes the approaching scalar contacts. To justify it, use the exact Cauchy numerator/denominator logarithms. Their cross kernels are bounded in absolute value by
\(C+|\log|\sin((\theta-\phi-\alpha)/2)||\); the self kernel has the analogous diagonal bound. These bounds are uniformly square integrable against the fixed smooth density. Translation continuity of the logarithmic kernel and uniform integrability give the limiting two-angle mean, and the elementary variance estimate for a two-variable empirical sum is \(O(1/N)\). Diagonal and canonical \(N!\) terms have only \(o(N^2)\) logarithmic cost.

The middle packet does not remove this event. On a fixed neighborhood of (29),
\[
\operatorname{Re}(Y/N^2)\ge3/20,\qquad |Y/N^2|\le9/50.
\]
The entire omitted lower Poisson packet has exponent at most
\[
-64(3/20)+\frac14\left[1+\log\left(\frac{64(9/50)}{1/4}\right)\right]<-1.
\]
The omitted \(k>128N^2\) tail has an even more negative Chernoff exponent. Therefore, uniformly on that neighborhood,
\[
F_N^{\mathrm{mid}}(Y)=1+O(e^{-N^2}).
\tag{31}
\]
Every omitted degree in this estimate is bounded as part of its complete tail.

Let \(\mathcal M_N^{\mathrm{bulk}}\) be the absolute gauge integral of this actual \(n_1=N\) saddle term, with the original normalization and \(F_N^{\mathrm{mid}}\) included. Equations (29)--(31) give
\[
\liminf_NN^{-2}\log\mathcal M_N^{\mathrm{bulk}}
\ge(\operatorname{Re}g_1^0-1)b^2.
\tag{32}
\]
For a direct integral lower bound, the good empirical event has probability tending to one, and its normalized Lebesgue measure is at least that probability times \((1+2b)^{-N}\). This entropy cost is subquadratic. The scalar and source lower estimates on that event therefore pass to the integral.

At \(t=1/4\), the exact native first letter is
\[
\operatorname{Re}g_1^0
=\frac{186-16\sqrt2}{321-136\sqrt2}>\frac54.
\tag{33}
\]
For the last inequality, the positive-denominator comparison reduces to
\(616\sqrt2>861\), already implied by \(\sqrt2>7/5\). Consequently
\[
\boxed{
\liminf_NN^{-2}\log\mathcal M_N^{\mathrm{bulk}}
>\frac1{25}>\frac{27}{1000}.
}
\tag{34}
\]
This term belongs to \(n_1>N/12\) at every rank and to the actual retained saddle at the native point. The lower bound persists on a small fixed native phase neighborhood by strictness.

Equation (34) is a physical obstruction to estimating the remaining current by the sum of gauge total variations of its completed occupation terms. It is not a lower bound for the signed bulk integral, for the signed occupation sum, or for an original coefficient. The missing step must use further signed angular/contact cancellation or a different complete contour.

## Fixed-amplitude direction

A fixed graph remains a legal possible next contour after reassembly on the original unitary cycle. The original unfiltered degree complement has already been bounded by \(4/243\), so one may first reassemble \(F_N^{\mathrm{mid}}\) to \(F=1\), change the entire graph, and keep that known degree current explicitly. One must not delete the packet pointwise from the saddle or carry its shrinking-graph occupation bounds to a different graph.

There is a genuine nonuniform contact effect in such a change. For the smooth test density (28), the exact-root scalar cross-log develops
\[
-\pi|\varepsilon|
 \int_0^{2\pi}|\sin\theta+\cos\theta|\,
 \rho_b(\theta)\rho_b(\theta-\pi/2)\,d\theta
=
-\frac{\sqrt2}{\pi}|\varepsilon|
 \left(1+\frac23b^2\right)
\tag{35}
\]
at leading order. The regular first-saddle source changes by
\(-(\operatorname{Im}g_1^0)b\varepsilon\) at first order; the full higher bath starts at second order on this particular density. The strict-\(r\) scalar derivative at \(\varepsilon=0\) cannot be transported across the contact layer in place of (35).

This is only a test-density expansion. The overlap in (35) is not uniformly positive over every occupation and every measure, and no debit from it is assigned to the complete saddle here. The companion retains the full annular Dirichlet energy needed for a genuine fixed-graph optimization. Its full physical maximum remains unestimated.

The completed result is (18)--(22), with the exact outside-phase current (25)--(27), together with the estimator obstruction (34). The native signed rate and the universal entropy equality remain unresolved.
