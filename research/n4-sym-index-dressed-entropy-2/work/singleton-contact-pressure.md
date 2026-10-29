# Singleton contact pressure

Date: 2026-10-28. Thirteenth analytic batch, baseline 5ef911a. Status: the complete mixed scalar integral, an all-phase occupation-pressure curve, and a complete signed Gaussian endpoint are evaluated. Their exact combination leaves one large-singleton saddle current on an explicit phase set, with the complete outside-set current retained. The universal entropy equality remains unresolved. New derivations await independent review.

The full entry and twelfth continuation were reread. The later small-singleton paragraphs in the preceding non-clock note were treated as exploratory, not as input theorems. The new proofs are [mixed-singleton-current.md](mixed-singleton-current.md) and [singleton-resummation.md](singleton-resummation.md). No old proof, shared report, or commit was changed, and no numerical scan or unchanged-proof review was performed.

The main new carrier, on the phase set specified below, has more than \(N/12\) singleton centers and retains the exact finite Poisson packet

\[
\frac{N^2}{4}<k\le128N^2.
\]

Every remaining pair, triple, quartet, scalar contact, endpoint, and original source mode stays in that current. Its Gaussian fields have been completed with their signs. The common discarded raw cap remains \(12/625\). The signed saddle itself is not evaluated.

## Complete mixed scalar integral

Keep the original physical variables

\[
x=e^{-\delta+i(\sigma\pi/2+\eta)},\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\qquad f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m.
\tag{1}
\]

Use the same slow scalar radius and a new shrinking graph:

\[
\delta_N=\frac1{\log(N+e)},\qquad
\varepsilon_N=\min\{1/200,\sqrt{\delta_N}\},
\qquad z_\tau(\theta)=e^{i\theta+\sigma\tau\sin\theta}.
\tag{2}
\]

Eventually \(10\delta_N<\varepsilon_N\), while \(\varepsilon_N\to0\). The graph therefore retains the non-clock contacts, but its source-height and entire-packet costs vanish at speed \(N^2\).

The accepted relative-chain identity has the exact internal-prefix domains

\[
A_L(\tau)=
\left\{\theta:
\sigma\tau[\sin\theta-\sin(\theta+j\alpha)]>j\delta_N
\quad(1\le j<L)\right\},
\qquad
\alpha=\sigma\pi/2+\eta.
\tag{3}
\]

There is no terminal first-return condition. The fourth prefix excludes \(L\ge5\), so every length list has \(L_a\in\{1,2,3,4\}\) and \(\sum_aL_a=N\). The coefficient is \((-1)^{N-\ell}/\ell!\). Every birth face, contact face, and terminal endpoint remains in the same relative-cycle identity.

The new scalar theorem covers **all** singleton occupations:

\[
\boxed{
\int_{\prod_a A_{L_a}(\varepsilon_N)}
\left|\det\left[\frac1{1-x^{L_a}z_a/z_b}\right]\right|
\prod_a\frac{|dz_a|}{2\pi|z_a|}
\le
\ell!\left(\frac{C}{\varepsilon_N\delta_N}\right)^\ell.
}
\tag{4}
\]

Its mechanism is finite. In a determinant permutation, two consecutive small scalar denominators would force three points on the graph to be related by successive thermal shifts. The possible quarter-root equations require graph size of order \(\delta_N\), contradicting \(\varepsilon_N>10\delta_N\). Thus the small factors form a matching of disjoint variable pairs. Each remaining single crossing is a transverse, locally integrable two-angle Cauchy singularity. A uniform local \(L^p\) bound with \(1<p<2\) completes the prescribed endpoint limits.

After all canonical length sums, the scalar variation is

\[
\exp\left[O\!\left(N\log((\varepsilon_N\delta_N)^{-1})+N\right)\right]
=e^{o(N^2)}.
\tag{5}
\]

This proves ordinary integrability of the complete mixed endpoint current. It does not discard its singular faces or estimate separate divergent residues. The unique original normalization remains

\[
(1-x)e^{-G}x^{-N(N-1)/2},
\qquad G=\sum_m g_m/m,
\tag{6}
\]

with the canonical coefficient already included. No fused group receives another \(SU\) subtraction.

## All-phase occupation pressure

Let \(n_L\) count centers of length \(L\), and let \(g_m^0\) be the full regular source at \(x=\sigma i\), with the same \(u,v,p\) and \(q_0=\sigma iuv/p\). These boundary source values are regular because all transverse radii are below one.

Define

\[
c_1=\kappa(g_1^0),\qquad
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2},
\]
\[
A_o=\sum_{\substack{m\ge3\\m\ {\rm odd}}}
\frac{\kappa(g_m^0)}m,\qquad
A_e=\sum_{\substack{m\ge2\\m\equiv2\ (4)}}
\frac{\kappa(g_m^0)}m.
\tag{7}
\]

These are continuous functions of all three transverse phases, given by uniformly convergent physical source series. The resonant coefficients \(g_{4j}^0\) vanish.

On the limiting prefix domains, pair and triple first slots are real and nonpositive. Hence the complete original first radial average costs only \(c_1(n_1/N)^2N^2+o(N^2)\). No sign condition on the imaginary part of \(\sqrt{g_1}\) is needed: its graph correction vanishes with \(\varepsilon_N\).

Every higher original radial mask is retained using exact Gaussian-angle integration and \(\kappa(g_mP_mP_{-m})\). At unit radius the complete odd moments are bounded by \(n_1+\sqrt2n_2+n_3\); the \(m\equiv2\pmod4\) moments are bounded by \(n_1+n_3\). Maximizing these two bath costs jointly, subject to \(2n_2+3n_3\le N-n_1\), gives the pressure curve

\[
\boxed{
\begin{aligned}
\Pi_{\sigma,t,\varphi}(\rho)
={}&c_1\rho^2\\
&+\max\left\{
A_o\left[\rho+\frac{1-\rho}{\sqrt2}\right]^2+A_e\rho^2,\,
(A_o+A_e)\left[\frac{1+2\rho}{3}\right]^2
\right\}.
\end{aligned}
}
\tag{8}
\]

The convex occupation maximum occurs at the pure pair or pure triple bath; their separate maxima are not added. The function is nondecreasing in \(\rho\).

Let \(\mathcal C_N^{\le\rho}[\chi;F]\) be the complete new graph sum with \(n_1\le\rho N\), and \(\mathcal C_N^{>\rho}\) its exact complement. For every bounded original radial mask \(\chi\),

\[
I_N[\chi;F]
=\mathcal C_N^{\le\rho}[\chi;F]
+\mathcal C_N^{>\rho}[\chi;F].
\tag{9}
\]

For \(Y=P_1P_{-1}\), the entire Poisson partition

\[
\Phi_k(Y)=e^{-64Y}\frac{(64Y)^k}{k!}
\]

has total variation at most \(e^{128N^2\sinh^2\varepsilon_N}=e^{o(N^2)}\) on every actual particle contour. Therefore the new theorem gives

\[
\boxed{
\limsup_NN^{-2}\log\left(
1+\sum_{k\ge0}
|\mathcal C_N^{\le\rho}[\chi;\Phi_k]|
\right)
\le\Pi_{\sigma,t,\varphi}(\rho).
}
\tag{10}
\]

This is uniform over both complete quarter-root arcs, every transverse phase, and every original radial mask, including the previous all-field annulus and first-field band. All source modes, all degree tails, and all length occupations in the selected family are included.

At the native \(t=1/4\) points

\[
u=v=\sigma it,\qquad p=te^{-\sigma i\pi/4},
\]

the complete source certificates give

\[
c_1\le3/2,\qquad
A_o\le191/14400,\qquad A_e\le44/1275.
\]

In particular,

\[
\boxed{
\Pi(1/12)<9/500<12/625,\quad
\Pi(1/10)<23/1000,\quad
\Pi(1/9)<53/2000<27/1000.
}
\tag{11}
\]

The first estimate evaluates a whole positive-density singleton family at the existing common allowance. The larger two families are separately below the \(t=1/4\) gravitational pressure allowance. No corresponding \(0.003056\) claim at \(t=2/9\) is inferred.

Unlike the old unspecified continuity box, the entire phase set

\[
\mathfrak O_{\sigma,t}(\rho,c)
=\{\varphi:\Pi_{\sigma,t,\varphi}(\rho)\le c\}
\tag{12}
\]

is specified by complete physical source series. It contains an open native neighborhood for the strict choices in (11), but the theorem applies to every point of the full sublevel, including points outside the old box. Outside the sublevel, the general bound (10) remains true without asserting that it is subgravity.

## Complete signed radial endpoint

The second mechanism completes the Gaussian fields with their signs. Its scope is the **unmasked Gaussian expectation**. An arbitrary mask coupling the first and higher Gaussian radii cannot be inserted into this completion.

At fixed original rank, balance the angular slots on the original unitary representation and remove the first-field angle by a common gauge rotation. After the complete non-clock incidence, put

\[
w=\sqrt{g_1}(P_1+P_{-1}),\qquad
\mathcal B_{\ge2}
=\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m}.
\tag{13}
\]

Every higher field is integrated exactly to \(e^{\mathcal B_{\ge2}}\). The complete first radial integral is

\[
R(w)=\int_0^\infty2s e^{-s^2+ws}\,ds,
\qquad
R(w)-R(-w)=\sqrt\pi\,w e^{w^2/4}.
\]

Define

\[
E(w)=
\begin{cases}
R(w),&\operatorname{Re}w\le0,\\
R(-w),&\operatorname{Re}w>0,
\end{cases}
\qquad
S(w)=\mathbf1_{\{\operatorname{Re}w>0\}}
\sqrt\pi\,w e^{w^2/4}.
\tag{14}
\]

Then \(R=E+S\) exactly and \(|E(w)|\le1\) for every complex \(w\). The partition face belongs to \(E\), with \(S=0\). Both currents are defined on the already completed final scalar integrals; that face is not moved through a later contour deformation.

Let \(\mathfrak C_N\) denote the complete canonically normalized mixed contact functional from (3)–(6). For any permitted Gaussian-independent Poisson packet \(F\), define

\[
\mathcal E_N^{\rm end}[F]
=\mathfrak C_N[F e^{\mathcal B_{\ge2}}E(w)],
\qquad
\mathcal S_N^{\rm rad}[F]
=\mathfrak C_N[F e^{\mathcal B_{\ge2}}S(w)].
\tag{15}
\]

The exact full-index identity is

\[
\boxed{I_N[F]=\mathcal E_N^{\rm end}[F]
+\mathcal S_N^{\rm rad}[F].}
\tag{16}
\]

No scalar contact, first-field tail, higher field, or original \(SU(N)\) factor is omitted.

Define the full-phase function

\[
B_{\rm end}(\sigma,t,\varphi)
=\sum_{m\ge2}\frac{[\operatorname{Re}g_m^0]_+}{m}.
\tag{17}
\]

The source companion proves, uniformly over **every** length occupation,

\[
\operatorname{Re}\mathcal B_{\ge2}
\le N^2\left(B_{\rm end}+3\varepsilon_N+\frac53\delta_N\right).
\tag{18}
\]

Combining \(|E|\le1\) with the full mixed scalar \(L^1\) bound yields

\[
\boxed{
\limsup_NN^{-2}\log\left(
1+\sum_{k\ge0}|\mathcal E_N^{\rm end}[\Phi_k]|
\right)\le B_{\rm end}.
}
\tag{19}
\]

The proof controls the absolute sum of all occupation contributions after the signed Gaussian completion. Consequently it also controls any selected occupation subfamily, including \(n_1>\rho N\).

At the native points, the full \(m\equiv2\pmod4\) source has negative real part, and the resonant regular source vanishes. Hence

\[
\boxed{B_{\rm end}\le191/14400<12/625.}
\tag{20}
\]

The full sublevel \(B_{\rm end}\le12/625\) is an explicit all-mode phase region. It is not assumed to be the entire transverse torus.

## One large-singleton saddle

The two estimates combine on the same fixed-rank contact sum. Let

\[
F_N^{\rm mid}(Y)
=\sum_{N^2/4<k\le128N^2}\Phi_k(Y).
\tag{21}
\]

Split the completed Gaussian identity by the discrete singleton count. Since the endpoint bound controls every occupation subfamily,

\[
\boxed{
I_N[F_N^{\rm mid}]
=\mathcal C_N^{\le\rho}[1;F_N^{\rm mid}]
+\mathcal E_N^{\rm end,>\rho}[F_N^{\rm mid}]
+\mathcal S_N^{\rm rad,>\rho}[F_N^{\rm mid}].
}
\tag{22}
\]

Here the first term is the full Gaussian current on \(n_1\le\rho N\); the last two are the exact endpoint and saddle on every remaining occupation. This is not an intersection inferred from independent signed norm bounds.

The previously completed original degree partition, with no radial mask, gives

\[
I_N=I_N[F_N^{\rm mid}]+\mathcal A_N^{\rm deg},
\qquad
\limsup_NN^{-2}\log(1+\sup_X|\mathcal A_N^{\rm deg}|)
\le4/243.
\tag{23}
\]

It includes the degree-zero filter, the whole low-degree packet, and the entire infinite upper tail. Its scope is both full quarter-root arcs and all transverse phases.

For \(\rho=1/12\), define the specified phase set

\[
\boxed{
\mathfrak V_{\sigma,t}
=\left\{\varphi:
\max\bigl(\Pi_{\sigma,t,\varphi}(1/12),
B_{\rm end}(\sigma,t,\varphi)\bigr)
\le12/625\right\}.
}
\tag{24}
\]

Both corresponding native \(t=1/4\) points lie in its interior by (11) and (20). Equations (10), (19), (22), and (23) give, on this entire set,

\[
\boxed{
I_N=
\mathcal S_N^{\rm rad,>1/12}[F_N^{\rm mid}]
+\mathcal A_N^{(13)},
\qquad
\limsup_NN^{-2}\log(1+\sup|\mathcal A_N^{(13)}|)
\le12/625.
}
\tag{25}
\]

The new carrier is explicit. In every length list with \(n_1>N/12\), its integrand contains the original scalar determinant, normalization (6), finite packet (21), and

\[
\boxed{
\mathbf1_{\{\operatorname{Re}w>0\}}\sqrt\pi\,w
\exp\left[
\frac{g_1}{4}(P_1+P_{-1})^2
+\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m}
\right].
}
\tag{26}
\]

All prefix domains, remaining occupations, and birth and terminal faces remain. In particular

\[
\frac{g_1}{4}(P_1+P_{-1})^2
=g_1P_1P_{-1}+\frac{g_1}{4}(P_1-P_{-1})^2
\]

is not replaced by the original first pair activity. The prefactor and partition face in (26) also remain.

This carrier has no auxiliary Gaussian field left to estimate. It is still a signed gauge/contact period, and no sufficient upper rate for it is proved here.

## Mask, outside-set, and native gauge interface

The occupation theorem (10) preserves every original radial mask. The signed completion (16) does not. Equation (25) uses the unmasked index only after the original Gaussian and degree errors have been reassembled through exact identities.

Let \(I_N=\mathcal A_N^{(12)}+\mathcal R_N^{(12)}\) be the complete twelfth-batch decomposition, whose error cap is \(12/625\). On the previously retained quarter-root portion of (24), subtracting it from (25) gives

\[
\mathcal R_N^{(12)}
=\mathcal S_N^{\rm rad,>1/12}[F_N^{\rm mid}]
+\bigl(\mathcal A_N^{(13)}-\mathcal A_N^{(12)}\bigr).
\tag{27}
\]

The bracket has the same raw cap. Thus one may replace the entire old singleton-containing or outside-box carrier there by (26), without pretending that its coupled radial mask survives unmasked Gaussian completion.

Outside (24), retain the complete twelfth-batch current with its original field band, degree packet, phase cuts, and contact endpoints. No extension of the small endpoint bound to the full outside-set source is asserted. The resulting global decomposition still has common error \(12/625\).

The native gauge trace-band/wedge current has a separate legal interface. Its saved theorem first reassembles the original unmasked index with a zero-rate error and a normalization whose value and inverse have subquadratic logarithms. Apply (25) to that full index and subtract its controlled complement. The native gauge current therefore equals the normalized large-singleton saddle plus an error of cap \(12/625\). No hard trace or wedge mask is transported through the graph, and equality of rates is asserted only above that error threshold.

The newer strict-compact \(G_0\) amplitude theorem is also kept at its stated radii and phase scope. Its uniform extension to this slow quarter-root layer is being studied by the phase-continuation route. It is not assumed in (25) or used to fill the outside-set contribution.

## Original four-charge consequence

All identities are at fixed original canonical rank, before external coefficient extraction. Let \(a_N(a)\) denote the original Cauchy coefficient of the discarded error, with the selected phase restrictions retained. Uniformity on those sublevels gives

\[
|a_N(a)|\le
\exp\left[
N^2(12/625+o(1))
+\delta_Na_1+\log4\,(a_2+a_3+a_4)
\right]
\tag{28}
\]

for every original \(a\in\mathbb Z^4\), at \(t=1/4\). The assigned phase pieces need not be holomorphic across their explicit partition faces; their Fourier sum is exactly the original extraction.

At

\[
\alpha_\star=(1,544/3375,544/3375,0),
\qquad S_\star=8\pi\sqrt2/75,
\]

the common local error gap remains greater than \(39/5000\). Completing the full four-charge Gaussian square retains the gap \(621/320000\) for localization strength \(\kappa\ge256\), with every charge tail included.

There is a separate larger-occupation option. On
\[
\max\bigl(\Pi(1/9),B_{\rm end}\bigr)\le53/2000,
\]
the same exact construction keeps only \(n_1>N/9\). Its original local error gap is greater than \(1/2000\). Using \(\log^24<2\), the full Gaussian gap is greater than \(137/1024000\) for \(\kappa\ge4096\). This alternative consumes a larger raw allowance; it is not substituted into the \(12/625\) statement.

## Remaining target

The thirteenth result completes the mixed singleton scalar mechanism as a new proof, makes its phase scope explicit through physical source sublevels, and evaluates a whole signed Gaussian endpoint across every occupation. The remaining object is the large-singleton saddle (26) on (24), together with the complete outside-set current. Their signed pressures remain unknown. No full unstable amplitude, new original-index equality region, or entropy counterexample is claimed.
