# Large singleton pressure

Date: 2026-10-28. Fourteenth analytic batch, baseline 937bbcf. Status: the complete mixed determinant now has a source-weighted electrostatic bound; it gives zero endpoint pressure on the whole quarter-root transverse torus and an explicit upper bound for the actual entire signed saddle. The native bound remains above the required allowance. New derivations await independent review.

The full entry and fourteenth coordination record were reread. The new proofs are [large-singleton-resummation.md](large-singleton-resummation.md) and [large-singleton-cycle.md](large-singleton-cycle.md). No old proof, shared report, or commit was changed. No numerical scan or unchanged-proof review was performed.

The strongest native whole-current bound obtained is

\[
\boxed{
\limsup_NN^{-2}\log(1+|I_N|)
\le\frac{11803}{83200}<\frac17
\qquad(t=1/4).
}
\tag{1}
\]

It also bounds the actual large-singleton saddle with its complete middle Poisson packet. This remains above \(27/1000\), so it does not settle the entropy comparison. The same theorem evaluates an entire original physical phase region below that allowance and retains its complete outside current.

## Exact domain and current

The uniform domain is

\[
x=e^{-\delta_N+i(\sigma\pi/2+\eta)},\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta_N/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\qquad
\delta_N=\frac1{\log(N+e)}.
\tag{2}
\]

All three transverse phases are free. Use the shrinking non-clock graph

\[
\varepsilon_N=\min\{1/200,\sqrt{\delta_N}\},\qquad
z_a=e^{i\theta_a+\sigma\varepsilon_N\sin\theta_a}.
\tag{3}
\]

Eventually \(100\delta_N<\varepsilon_N\). The exact prefix domains are

\[
A_L=
\left\{\theta:
\sigma\varepsilon_N[\sin\theta-\sin(\theta+j\alpha)]>j\delta_N
\quad(1\le j<L)\right\},
\qquad
\alpha=\sigma\pi/2+\eta.
\tag{4}
\]

Every ordered length list has \(L_a\in\{1,2,3,4\}\), \(\sum_aL_a=N\), and coefficient \((-1)^{N-\ell}/\ell!\). All moments are evaluated on the full original-particle alphabet
\(\{x^jz_a:0\le j<L_a\}\).
The canonical normalization remains

\[
(1-x)e^{-G}x^{-N(N-1)/2},\qquad
G=\sum_mg_m/m,\qquad g_m=f_m-x^m.
\tag{5}
\]

No first-return condition replaces (4). Every birth face, terminal face, and scalar contact from the accepted relative-chain identity remains.

After unmasked Gaussian completion, the saddle factor is exactly

\[
w=\sqrt{g_1}(P_1+P_{-1}),\qquad
S(w)=\mathbf1_{\{\operatorname{Re}w>0\}}
\sqrt\pi\,w e^{w^2/4},
\]
\[
\mathcal B_{\ge2}=\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m}.
\tag{6}
\]

The retained degree packet is

\[
F_N^{\rm mid}(Y)
=e^{-64Y}\sum_{N^2/4<k\le128N^2}\frac{(64Y)^k}{k!},
\qquad Y=P_1P_{-1}.
\tag{7}
\]

Thus the target contains \(F_N^{\rm mid}e^{\mathcal B_{\ge2}}S(w)\) inside every actual \(n_1>N/12\) contact integral. The estimates below apply to that complete current, and to the all-occupation saddle needed outside the old phase set. No Gaussian, trace, wedge, or energy mask is transported through this unmasked completion.

## Scalar repulsion with every contact completed

Set \(b_a=z_a\), \(a_a=x^{L_a}z_a\). The exact mixed Cauchy determinant is the two-charge ratio

\[
|\det K|
=\left(\prod_a|b_a|\right)
\frac{\prod_{a<c}|a_a-a_c|\,|b_a-b_c|}
{\prod_{a,b}|a_a-b_b|}.
\tag{8}
\]

The weighted proof smears each positive endpoint charge and negative root charge on an adaptive small circle. Opposite-sign smear disks are disjoint, so their logarithmic interaction is kept exactly. Same-sign averaging improves the required inequality. At each center at least one smear radius is bounded below by a constant times \(\delta_N\); the other possible square-root distance singularity is integrable.

For the resulting neutral measure \(\widetilde\mu\), the full bound is

\[
\boxed{
\int_{\prod A_{L_a}}
|\det K|\,e^{\mathcal E(\widetilde\mu)/2}
\prod_a\frac{|dz_a|}{2\pi|z_a|}
\le(C/\delta_N)^\ell,
}
\tag{9}
\]

\[
\mathcal E(\widetilde\mu)
=-\iint\log|z-w|\,
d\widetilde\mu(z)d\widetilde\mu(w)
=\frac1{2\pi}\int_{\mathbb C}|\nabla\phi|^2\,d^2z.
\]

This controls the whole integral across every scalar intersection. No individually divergent edge norm is used. Local \(L^p\) control completes the prescribed endpoint limits. After canonical summation and (5), the contact correction has only \(e^{o(N^2)}\) cost.

The positive and negative Laurent moments of the smeared charge are exactly

\[
\mu_{\pm m}=(x^{\pm m}-1)P_{\pm m}.
\]

The energy retains both exterior/interior moments and the full annular contribution:

\[
\frac{\mathcal E(\widetilde\mu)}2
=\frac14\sum_{m\ge1}
\frac{R_+^{-2m}|\mu_m|^2+R_-^{2m}|\mu_{-m}|^2}{m}
+\mathcal D_{\rm ann},
\qquad \mathcal D_{\rm ann}\ge0,
\tag{10}
\]

where \(R_+=e^{\varepsilon_N+\delta_N}\) and
\(R_-=e^{-\varepsilon_N-2\delta_N}\).
The annular term is an accounted part of the actual energy, not an omitted contact correction. Its additional coupled-boundary lower bound is saved in the companion.

## Complete all-phase endpoint

For each arbitrary fixed \(M\), the first \(M\) terms in (10) approach

\[
\sum_{m\le M}
\frac{1-\operatorname{Re}(\sigma i)^m}{m}|M_m|^2,
\tag{11}
\]

uniformly over all occupations, where \(M_m\) are the moments of the actual unit-radius \(N\)-particle alphabet.

Every higher physical nonresonant mode is weaker than this scalar repulsion, on every transverse phase:

\[
\begin{array}{c|c|c}
m&1-\operatorname{Re}(\sigma i)^m&\text{regular source}\\ \hline
m\ge3\text{ odd}&1&|g_m^0|\le16t^m\le1/4\\
m\equiv2\pmod4&2&|g_m^0|\le64/75\\
4\mid m&0&g_m^0=0.
\end{array}
\tag{12}
\]

Here \(g_m^0\) is the complete source at \(x=\sigma i\), with the same transverse phases and the balance relation retained.

The proof does not truncate the source. Fix \(M\), apply (9) to the complete integrand, bound its entire tail by
\[
16N^2\sum_{m>M}\frac{(te^{2\varepsilon_N})^m}{m},
\]
take the all-integer-rank limit, and only then let \(M\to\infty\). The tail tends uniformly to zero at quadratic speed.

The exact reflected radial endpoint satisfies \(|E(w)|\le1\). The complete Poisson variation adds only
\(e^{128N^2\sinh^2\varepsilon_N}=e^{o(N^2)}\).
Consequently

\[
\boxed{
\limsup_NN^{-2}\log\left(
1+\sum_{k\ge0}
\sum_{\boldsymbol L\in\Lambda_N}
|\mathcal E_{N,\boldsymbol L}^{\rm end}[\Phi_k]|
\right)=0
}
\tag{13}
\]

for any occupation subfamily \(\Lambda_N\), including all occupations or \(n_1>N/12\).

This is uniform on **both complete quarter-root arcs and the entire transverse phase torus** in (2). The former condition
\(B_{\rm end}\le12/625\) is no longer needed. It remains an unmasked signed-Gaussian theorem; arbitrary coupled radial masks are not inserted into (13).

The statement concerns raw added-one pressure. Its original four-charge phase contribution at \(t=1/4\) has Cauchy rate at most
\((\alpha_2+\alpha_3+\alpha_4)\log4\), rather than zero coefficient rate. At
\[
\alpha_\star=(1,544/3375,544/3375,0),
\]
the local gap below gravity is greater than \(27/1000\). The complete Gaussian gap is greater than \(57/16000\) for localization strength \(\kappa\ge64\), with all charge tails retained.

## Evaluated bound for the whole saddle

After (11) absorbs every mode \(m\ge3\), the remaining first/second real action is bounded by

\[
N^2\left[
\gamma(\operatorname{Re}m_1)^2
-(\operatorname{Im}m_1)^2-\beta|m_2|^2
\right]+o(N^2),
\]
\[
\gamma=[\operatorname{Re}g_1^0-1]_+,\qquad
\beta=1-\frac{\operatorname{Re}g_2^0}{2}\ge43/75,
\qquad m_j=M_j/N.
\tag{14}
\]

The \(m_j\) are moments of a positive unit-circle probability measure, even for a mixed string alphabet. Therefore
\(|m_2|\ge(2(\operatorname{Re}m_1)^2-1)_+\).
Define

\[
\boxed{
H(\gamma,\beta)
=\max_{0\le v\le1}
\{\gamma v-\beta(2v-1)_+^2\}
=
\begin{cases}
\gamma/2+\gamma^2/(16\beta),&0\le\gamma\le4\beta,\\
\gamma-\beta,&\gamma\ge4\beta.
\end{cases}
}
\tag{15}
\]

The complete source-weighted theorem proves

\[
\boxed{
\limsup_NN^{-2}\log\left(
1+\sum_{k\ge0}
|\mathcal S_N^{\rm rad,\Lambda}[\Phi_k]|
\right)
\le H(\gamma,\beta).
}
\tag{16}
\]

It holds for every occupation selection \(\Lambda\), including the **entire** \(n_1>N/12\) saddle and all its remaining occupations. It retains the whole middle packet and all scalar endpoint faces. The prefactor \(\sqrt\pi w\) is polynomial in rank; the partition \(\operatorname{Re}w>0\) is kept.

By (13), the complete original index itself also has

\[
\boxed{
\limsup_NN^{-2}\log(1+|I_N|)
\le H(\gamma,\beta)
}
\tag{17}
\]

on every phase in (2). This is a whole physical-current upper estimate.

At the native \(t=1/4\) phase,
\(\gamma\le11/40\) and \(\beta\ge13/12\), which yield (1). The result remains above the desired \(27/1000\). The native signed amplitude is not evaluated.

There is nevertheless an entire original phase contribution below gravity:

\[
\operatorname{Re}g_1^0\le21/20
\quad\Longrightarrow\quad
H\le\frac{1391}{55040}
<\frac{13}{500}<\frac{27}{1000}.
\tag{18}
\]

Every other transverse phase is free subject to this one physical condition. At \(t=1/4\), its complete original local coefficient contribution has a gap greater than \(1/1000\) below gravity. Its full four-charge Gaussian gap exceeds \(1/2000\) for \(\kappa\ge4096\). The complementary strongly unstable phase current remains.

## Exact retained phase current

Let \(c_0=12/625\), \(\rho=1/12\), and define

\[
\mathfrak O=\{\Pi_{\sigma,t,\varphi}(\rho)\le c_0\},
\qquad
\mathfrak T(c_0)=\{\varphi:H(\gamma,\beta)\le c_0\}.
\tag{19}
\]

The full occupation function \(\Pi\) is the preceding complete-source curve in [singleton-contact-pressure.md](singleton-contact-pressure.md). Because (13) is global, the old additional endpoint phase condition is removed.

On \(\mathfrak O\), the original index equals the large-singleton middle-packet saddle plus the low-occupation current, its completed endpoint, and the entire degree error:

\[
I_N=
\mathcal S_N^{\rm rad,>\rho}[F_N^{\rm mid}]
+\mathcal C_N^{\le\rho}[1;F_N^{\rm mid}]
+\mathcal E_N^{\rm end,>\rho}[F_N^{\rm mid}]
+\mathcal A_N^{\rm deg}.
\tag{20}
\]

The three errors have caps \(c_0,0,4/243\). Outside \(\mathfrak O\), use the exact all-occupation completion

\[
I_N=
\mathcal S_N^{\rm rad}[F_N^{\rm mid}]
+\mathcal E_N^{\rm end}[F_N^{\rm mid}]
+\mathcal A_N^{\rm deg}.
\tag{21}
\]

This evaluates the change of carrier for the **entire outside-phase contribution**. It does not drop that contribution: its all-occupation signed saddle remains explicit and obeys the general bound (16).

Remove the whole-index phase region \(\mathfrak T(c_0)\) first. The retained quarter-arc current is

\[
\boxed{
\begin{aligned}
\mathcal J_N={}&
\mathbf1_{\mathfrak O\setminus\mathfrak T(c_0)}
\mathcal S_N^{\rm rad,>\rho}[F_N^{\rm mid}]\\
&+\mathbf1_{\mathfrak O^c\setminus\mathfrak T(c_0)}
\mathcal S_N^{\rm rad}[F_N^{\rm mid}],
\end{aligned}
}
\]
\[
I_N=\mathcal J_N+\mathcal A_N,\qquad
\limsup_NN^{-2}\log(1+\sup|\mathcal A_N|)
\le c_0.
\tag{22}
\]

The phase selections are disjoint pieces of the same original Cauchy torus. Outside the quarter-root arcs, the previous complete original current remains unchanged. Thus the common local coefficient gap \(39/5000\) and full Gaussian gap \(621/320000\), for \(\kappa\ge256\), remain valid.

The larger region (18) may instead be removed with raw cap \(13/500\) and its stated smaller gaps. It is not silently substituted into the \(12/625\) error statement.

## Native trace and wedge interface

For the all-occupation unfiltered saddle, the exact identity is now

\[
I_N=\mathcal S_N^{\rm rad}[1]+\mathcal E_N^{\rm end}[1],
\qquad
\log(1+|\mathcal E_N^{\rm end}[1]|)=o(N^2).
\tag{23}
\]

Hence its lower and upper added-one pressures agree with those of the original index through all integer ranks. No positive threshold is needed for this statement.

The saved [native trace/wedge theorem](native-signed-annulus.md) writes the normalized original index as that original-gauge carrier plus a zero-rate error. Its normalization and inverse have subquadratic logarithms. Combining it with (23) shows that the native trace/wedge current equals the correspondingly normalized **all-occupation, unfiltered** contact saddle plus a zero-rate error. Its lower and upper added-one pressures therefore agree without the previous positive-cap limitation.

This does not put a hard trace or wedge mask on the contact contour. It also does not give a zero-error equivalence for the \(n_1>N/12\), middle-packet subcurrent: its separate occupation and degree deletions still have their positive caps.

## Why the remaining modulus estimate is insufficient

The complete middle packet supplies no damping on a substantial macroscopic complex sector. For any compact interval
\[
1/256<v_-<|Y|/N^2<v_+<2,
\]
the companion proves the full-tail estimate

\[
|1-F_N^{\rm mid}(Y)|
\le2\exp\left[
64(|Y|-\operatorname{Re}Y)-J_*N^2
\right],
\tag{24}
\]

with an explicit \(J_*>0\). On the shrinking graph,
\(|Y|-\operatorname{Re}Y=o(N^2)\), so the entire retained packet is \(1+O(e^{-cN^2})\) there. Its degree sum cancels the apparent \(e^{-64Y}\) damping. This statement includes every omitted degree in both tails.

There is also a rigorous physical modulus floor for the actual retained saddle. In its genuine \(n_1=N\) term, use the strictly positive density

\[
d\rho(\theta)
=\frac{1+(4/5)\cos\theta}{2\pi}\,d\theta.
\tag{25}
\]

Its sole positive Fourier moment is \(2/5\). The complete Cauchy determinant has limiting scalar energy \(-(2/5)^2N^2\), with the approaching scalar-contact logarithms controlled. Every higher regular moment has vanishing quadratic contribution, while the completed first saddle contributes
\((\operatorname{Re}g_1^0)(2/5)^2N^2\).
The saddle indicator is nonzero and the full middle packet tends to one at exponential speed.

Since the native source has \(\operatorname{Re}g_1^0>5/4\), the absolute gauge integral of this actual term obeys

\[
\boxed{
\liminf_NN^{-2}\log
\mathcal M_N^{\rm bulk}
>\frac1{25}>\frac{27}{1000}.
}
\tag{26}
\]

The canonical factor, original \(SU(N)\) subtraction, and all physical source modes are included. This term belongs to the retained large-singleton current at every rank.

Equation (26) rules out finishing that current by summing the gauge total variations of its completed occupation terms on the shrinking graph. It is **not** a lower bound for the signed bulk integral, the signed contact sum, or an original coefficient. It does not contradict (16).

## Fixed graph and unresolved signed cancellation

The weighted theorem also holds for \(100\delta<\varepsilon\le1/10\). It retains the full annular Dirichlet energy rather than only the exterior/interior moments. This supplies a complete framework for a different fixed-amplitude deformation.

The original degree current may first be reassembled on the unitary cycle, with its known error retained, before using \(F=1\) on a new graph. The middle packet is not deleted pointwise from the old saddle, and occupation bounds from the shrinking graph are not silently transferred to a fixed one.

A fixed graph has a nonuniform scalar-contact effect. On one smooth first-harmonic test density, its exact-root cross-log energy has a negative \(|\varepsilon|\) cusp. That diagnostic is saved with its explicit coefficient in the cycle companion. Evenness under graph reflection does not remove such a cusp, and a strict-radius derivative is not its substitute.

No uniform debit from that frozen profile is assigned to the full signed saddle. The full weighted contact sum and every remaining occupation still need to be controlled at fixed amplitude. The annular energy and all crossed contacts remain in that missing variational problem.

The fourteenth result is therefore the complete weighted scalar theorem, the global zero endpoint, the whole-saddle bound (16), and the original phase contribution (18), with exact outside-phase assembly. The strongly unstable native saddle and the remaining outside current have not been bounded below the required gravitational allowance. No new original-index equality region or entropy counterexample is established.
