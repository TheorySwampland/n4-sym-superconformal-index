# Complete signed endpoint of the mixed contact current

Date: 2026-10-28. Thirteenth analytic batch. Status: a complete signed Gaussian endpoint is evaluated across every length occupation, including every singleton count, deformed bulk, and contact endpoint. One explicit signed saddle current remains. The new derivation awaits independent review.

The unit entry and twelfth continuation were read in full. The finite prefix-domain identity is the accepted input from [nonclock-contact-current.md](nonclock-contact-current.md). The new uniform mixed scalar estimate is [mixed-singleton-current.md, equations (9) and (16)](mixed-singleton-current.md). The original Gaussian modes are fully integrated in this theorem. It is not a theorem for an arbitrary coupled radial mask.

## Statement

Let

\[
x=e^{-\delta}e^{i(\sigma\pi/2+\eta)},\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta/4,
\]
\[
|u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p,
\qquad
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\tag{1}
\]

Use the shrinking non-clock graph

\[
z_\varepsilon(\theta)
=\exp(i\theta+\sigma\varepsilon\sin\theta),
\qquad
10\delta<\varepsilon\le\frac1{200}.
\tag{2}
\]

For the inherited slow radius, take

\[
\delta_N=\frac1{\log(N+e)},\qquad
\varepsilon_N=\min\left\{\frac1{200},\sqrt{\delta_N}\right\}.
\tag{3}
\]

The inequalities in (2) hold for all sufficiently large ranks. More generally, the argument requires \(\delta\to0\), \(\varepsilon\to0\), \(10\delta<\varepsilon\le1/200\), and \(\log((\varepsilon\delta)^{-1})=o(N)\).

Put \(\omega=\sigma i\), and denote by \(g_m^0\) the exact boundary value with \(x=\omega\), \(q=\omega uv/p\), and the same transverse fugacities. Define the continuous full-phase function

\[
\boxed{
B_{\mathrm{end}}(\sigma;u,v,p)
=\sum_{m\ge2}\frac{[\operatorname{Re}g_m^0]_+}{m},
\qquad [a]_+=\max(a,0).
}
\tag{4}
\]

The series is uniformly convergent on the complete transverse phase torus. In particular every resonant term \(4\mid m\) vanishes in (4).

There is an exact decomposition of the full original index,

\[
\boxed{I_N=\mathcal E_N^{\mathrm{end}}+\mathcal S_N^{\mathrm{rad}},}
\tag{5}
\]

whose two currents are explicitly defined below on the completed finite contact hierarchy. The whole endpoint satisfies, uniformly over all transverse phases,

\[
\boxed{
|\mathcal E_N^{\mathrm{end}}(X)|
\le\exp\left[N^2B_{\mathrm{end}}(\sigma;u,v,p)+o(N^2)\right].
}
\tag{6}
\]

The \(o(N^2)\) is uniform in the full domain (1) at (3). At either conjugate native phase

\[
u=v=\sigma it,\qquad p=t e^{-\sigma i\pi/4},
\]

one has

\[
\boxed{
B_{\mathrm{end}}
\le\frac79t^3+\frac{16t^5}{15(1-t^2)}
\le\frac{191}{14400}<\frac{12}{625}.
}
\tag{7}
\]

Thus the explicit full-phase sublevel

\[
B_{\mathrm{end}}\le\frac{12}{625}
\tag{8}
\]

permits replacement of the complete original index by the one signed saddle current in (5), with error at the already saved raw allowance. This is a whole-current replacement; no singleton fraction is excluded.

The same endpoint theorem holds with the entire first-mode Poisson middle packet inserted, and even for the total variation of all Poisson degrees. It does not estimate the remaining signed saddle.

## Fixed-rank contact functional

For \(\alpha=\sigma\pi/2+\eta\), retain the exact prefix domains

\[
A_L(\varepsilon)=
\left\{\theta:
\sigma\varepsilon\{\sin\theta-\sin(\theta+j\alpha)\}
>j\delta\quad(1\le j<L)\right\},
\qquad A_1=\mathbb R/(2\pi\mathbb Z).
\tag{9}
\]

The accepted complete relative-chain expansion has only lengths \(L\in\{1,2,3,4\}\). It has no terminal first-return restriction. For an ordered length list \(\boldsymbol L=(L_1,\ldots,L_\ell)\) with \(\sum_aL_a=N\), write

\[
\mathcal P_{\boldsymbol L}
=\{x^jz_\varepsilon(\theta_a):
1\le a\le\ell,\ 0\le j<L_a\},
\qquad
K_{ab}=\frac1{1-x^{L_a}z_a/z_b}.
\tag{10}
\]

All moments \(P_m=\sum_{z\in\mathcal P_{\boldsymbol L}}z^m\) below refer to this full original-particle alphabet.

Define the linear contact functional

\[
\begin{aligned}
\mathfrak C_N[H]
:={}&(1-x)e^{-G}x^{-N(N-1)/2}
\sum_{\ell=1}^N\frac1{\ell!}
\sum_{\substack{L_a\in\{1,2,3,4\}\\\sum_aL_a=N}}
(-1)^{N-\ell}\\
&\qquad\times
\int_{\prod_a A_{L_a}(\varepsilon)}
\det K\,H(\mathcal P_{\boldsymbol L})
\prod_{a=1}^{\ell}\frac{dz_a}{2\pi i z_a},
\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\end{aligned}
\tag{11}
\]

The complete incidence, including every birth corner, contact face, and deformed bulk, is unchanged. The new mixed scalar theorem gives

\[
\int_{\prod A_{L_a}}|\det K|
\prod_a\frac{|dz_a|}{2\pi|z_a|}
\le \ell!\left(\frac{C}{\varepsilon\delta}\right)^\ell
\tag{12}
\]

with one constant independent of the length list and of rank. The ordinary integrals in (11) are the completed \(L^1\) values of the grouped relative-chain endpoints. Thus a measurable bounded split made after (11) does not introduce a separately deformed gauge boundary.

After the canonical \(1/\ell!\), all ordered length lists and the original scalar prefactor have total variation at most

\[
\exp\left[
\frac{\delta N^2}{2}
+O\!\left(N\log((\varepsilon\delta)^{-1})+N\right)
+O(1)\right]
=e^{o(N^2)}.
\tag{13}
\]

The unique \(SU(N)\) subtraction is still \((1-x)e^{-G}\). Fused strings receive no new singlet factor.

## Exact first-radial completion

At finite source cutoff, balance the two Gaussian angular slots as in the accepted contact identity. Before making the graph deformation, remove the first Gaussian angle by a common gauge rotation. Every insertion used here is invariant under common scaling of all original particle coordinates. The higher Gaussian angles shift by their corresponding multiples and keep their full original measures.

Consequently the first field may be written \(s=|Z_1|\), with measure \(2s e^{-s^2}ds\), and its conditional source is

\[
\exp(sw),\qquad
w=\sqrt{g_1}\,C,\qquad C=P_1+P_{-1}.
\tag{14}
\]

Fix the same square-root choice in all occurrences. A measurable square-root choice suffices on the full external phase torus; seams are retained in the assigned phase periods. When \(g_1=0\), set \(w=0\).

The complete radial integral is the entire function

\[
R(w)=\int_0^\infty 2s e^{-s^2+ws}\,ds
=1+\frac{\sqrt\pi\,w}{2}e^{w^2/4}
\operatorname{erfc}(-w/2).
\tag{15}
\]

It obeys the exact reflection identity

\[
R(w)-R(-w)=\sqrt\pi\,w e^{w^2/4}.
\tag{16}
\]

Define the endpoint and saddle factors by the disjoint, exhaustive partition

\[
E(w)=
\begin{cases}
R(w),&\operatorname{Re}w\le0,\\
R(-w),&\operatorname{Re}w>0,
\end{cases}
\qquad
S(w)=\mathbf1_{\{\operatorname{Re}w>0\}}
\sqrt\pi\,w e^{w^2/4}.
\tag{17}
\]

Then

\[
\boxed{R(w)=E(w)+S(w),\qquad |E(w)|\le1}
\tag{18}
\]

for every complex \(w\). The bound follows directly from the defining radial integral on the left half-plane and its reflection on the right half-plane.

The partition face \(\operatorname{Re}w=0\) belongs to the first branch of \(E\), with \(S=0\). Equation (18) holds there as written. Neither factor is asserted to be holomorphic across that face; their sum is the original entire function. The split is performed only on the already completed final contact integrals, with no subsequent deformation of its hard boundary. The scalar \(L^1\) estimate (12) makes both pieces integrable at every retained contact intersection.

## Full signed completion of the higher bath

Every higher Gaussian is now integrated without a radial restriction. At every fixed rank,

\[
\mathbb E_{Z_{\ge2}}
\exp\sum_{m\ge2}\sqrt{\frac{g_m}{m}}
\left(Z_mP_m+\overline Z_mP_{-m}\right)
=
\exp\left[\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m}\right].
\tag{19}
\]

Write the exponent on the right as \(\mathcal B_{\ge2}\). Its coefficients are \(g_m\), not \(|g_m|\) or \(\kappa(g_m)\). The real signs that will be used below are available because (19) integrates the complete signed higher bath.

The fixed-rank exchanges are legitimate. Every actual particle in the prefix domain obeys

\[
e^{-\varepsilon}\le |z_j|\le e^\varepsilon.
\tag{20}
\]

Since \(te^{2\varepsilon}<1\), the full regular source is normally convergent on this strip. The complete Gaussian exponential moments have a finite uniform majorant on the compact particle contours at each fixed rank. Together with (12), this permits the finite-cutoff identity to pass to the all-mode identity before any large-rank estimate.

For every allowed Gaussian-independent insertion \(F\), (11), (15), and (19) give the exact finite-rank identity

\[
I_N[F]=\mathfrak C_N\!\left[F e^{\mathcal B_{\ge2}}R(w)\right].
\tag{21}
\]

In particular, define

\[
\boxed{
\mathcal E_N^{\mathrm{end}}[F]
=\mathfrak C_N\!\left[F e^{\mathcal B_{\ge2}}E(w)\right],
\qquad
\mathcal S_N^{\mathrm{rad}}[F]
=\mathfrak C_N\!\left[F e^{\mathcal B_{\ge2}}S(w)\right].
}
\tag{22}
\]

Then \(I_N[F]=\mathcal E_N^{\mathrm{end}}[F]+\mathcal S_N^{\mathrm{rad}}[F]\), with every length occupation present in each current. Equation (5) is the case \(F=1\).

This completion is specific to the unmasked Gaussian expectation. An arbitrary original radial mask depending on \(s\), or on the higher radii, would prevent respectively (15) or (19). No such mask is silently removed.

There is also no replacement of the saddle exponent by the physical first pair activity. On the actual contact alphabet,

\[
\frac{w^2}{4}
=\frac{g_1}{4}(P_1+P_{-1})^2
=g_1P_1P_{-1}
+\frac{g_1}{4}(P_1-P_{-1})^2.
\tag{23}
\]

The last term, the factor \(\sqrt\pi\,w\), the indicator in (17), and all prefix domains remain in the signed saddle current.

## Uniform all-phase endpoint bound

Write every particle in (20) as \(z_j=e^{a_j+i\theta_j}\), with \(|a_j|\le\varepsilon\), and let

\[
M_m=\sum_{j=1}^N e^{im\theta_j}.
\]

Directly expanding the two moment products gives

\[
\left|P_mP_{-m}-|M_m|^2\right|
\le N^2(e^{2m\varepsilon}-1).
\tag{24}
\]

The following full-phase source estimates hold uniformly for \(t\le1/4\):

\[
|g_m|\le16t^m,\qquad
|g_m-g_m^0|\le20m\delta\,t^m.
\tag{25}
\]

For the second bound, \(|x^m-\omega^m|\le5m\delta/4\), while \(q^m\) changes by at most \(5m\delta\,t^m/4\). The derivative of \(h_m\) with respect to \(q^m\), on the disk \(|q^m|\le t^m\), is bounded by

\[
\frac{(1+t^m)^2}{(1-t^m)^3}\le4.
\]

Combining this with \(|h_m|\le8t^m\) and \(|1-\omega^m|\le2\) proves (25).

Equations (24)–(25) imply

\[
\begin{aligned}
\operatorname{Re}\mathcal B_{\ge2}
&\le N^2 B_{\mathrm{end}}
+N^2\sum_{m\ge2}\frac{|g_m-g_m^0|}{m}\\
&\qquad
+N^2\sum_{m\ge2}\frac{|g_m|}{m}(e^{2m\varepsilon}-1).
\end{aligned}
\tag{26}
\]

The two errors have the simple uniform bounds

\[
\sum_{m\ge2}\frac{|g_m-g_m^0|}{m}
\le20\delta\,\frac{t^2}{1-t}\le\frac53\delta,
\]
\[
\sum_{m\ge2}\frac{|g_m|}{m}(e^{2m\varepsilon}-1)
\le32\varepsilon\,\frac{T^2}{1-T}<3\varepsilon,
\qquad T=te^{2\varepsilon}\le\frac{25}{99}.
\tag{27}
\]

Here \(e^a-1\le ae^a\) and \(e^{1/100}\le100/99\) suffice. Therefore

\[
\boxed{
\operatorname{Re}\mathcal B_{\ge2}
\le N^2\left(B_{\mathrm{end}}+3\varepsilon+\frac53\delta\right).
}
\tag{28}
\]

This is uniform over every singleton occupation, every other string occupation, and every angle in the complete prefix domains. It also retains every higher mode. It does not use a first-field sign condition.

Using \(|E|\le1\), (13), and (28) proves (6). More explicitly, for \(F=1\),

\[
\log|\mathcal E_N^{\mathrm{end}}|
\le N^2\left(B_{\mathrm{end}}+3\varepsilon+\frac{13}{6}\delta\right)
+O\!\left(N\log((\varepsilon\delta)^{-1})+N\right).
\tag{29}
\]

The harmless fixed \(SU(N)\) factor is included in the final \(O(N)\). The same bound controls the absolute sum of all occupation contributions to the endpoint. Thus no cancellation between singleton counts is required after the genuine signed Gaussian completion.

## Native phase and a full phase sublevel

At the positive native boundary, put \(y=t^m\). For \(m\equiv2\pmod4\), the exact \(g_m^0\) is one of a conjugate pair with representative

\[
-\frac{4y(1+y-i)}{(1+iy)^2},
\]
\[
\operatorname{Re}g_m^0
=-\frac{4y(1-y-y^2-y^3)}{(1+y^2)^2}<0,
\qquad 0<y\le\frac1{16}.
\tag{30}
\]

The resonant coefficients \(g_{4j}^0\) vanish. The complete native odd-mode envelopes from [nonclock-contact-current.md, equation (27)](nonclock-contact-current.md) are

\[
|g_3^0|\le\frac73t^3,\qquad
|g_m^0|\le\frac{16}{3}t^m
\quad(m\ge5\text{ odd}).
\tag{31}
\]

Consequently

\[
\begin{aligned}
B_{\mathrm{end}}
&\le\sum_{\substack{m\ge3\\m\ \mathrm{odd}}}\frac{|g_m^0|}{m}\\
&\le\frac79t^3+\frac{16}{15}\frac{t^5}{1-t^2}\\
&\le\frac7{576}+\frac1{900}
=\frac{191}{14400}.
\end{aligned}
\tag{32}
\]

Conjugating the physical native point gives the same bound on the negative-quarter-root arc.

The function (4) is continuous in all transverse phases by its uniform geometric majorant. Since \(191/14400<3/200\), there is a fixed native transverse neighborhood on either arc where \(B_{\mathrm{end}}<3/200\). More generally, the entire explicit sublevel (8), rather than only this neighborhood, is covered by the error allowance. No numerical phase scan or unproved full-torus smallness is asserted.

## Complete Poisson occupation and the old carrier

Let

\[
Y=P_1P_{-1},\qquad
\Phi_k(Y)=e^{-64Y}\frac{(64Y)^k}{k!}.
\]

On the strip (20), the same two-slot inequality used for the earlier contact hierarchy gives

\[
\sum_{k\ge0}|\Phi_k(Y)|
=e^{64(|Y|-\operatorname{Re}Y)}
\le e^{128N^2\sinh^2\varepsilon}.
\tag{33}
\]

Because \(\varepsilon\to0\), this has only subquadratic cost. Equations (12), (28), and (33) show the stronger endpoint statement

\[
\boxed{
\sum_{k\ge0}
\left|\mathcal E_N^{\mathrm{end}}[\Phi_k]\right|
\le
\exp\left[N^2B_{\mathrm{end}}+o(N^2)\right].
}
\tag{34}
\]

Every degree subset, including the inherited finite middle packet

\[
F_N^{\mathrm{mid}}
=\sum_{N^2/4<k\le128N^2}\Phi_k,
\tag{35}
\]

is therefore carried through (21)–(22), with its complete endpoint estimate. The all-degree interchange follows from the fixed-rank domination in (33), not from a formal or asymptotic series.

For a clean connection to the old masked carrier, use \(F=1\) in (5) and reassemble the already completed errors. On the quarter-root portion under consideration, [unfiltered-defect-current.md](unfiltered-defect-current.md) gives a pointwise exact decomposition

\[
I_N=\mathcal A_N^{(12)}+\mathcal R_N^{(12)},
\qquad
\limsup_NN^{-2}\log(1+\|\mathcal A_N^{(12)}\|_\infty)
\le\frac{12}{625}.
\tag{36}
\]

Inside its non-clock phase box, \(\mathcal R_N^{(12)}\) is the complete saved singleton-containing current with the original Gaussian annulus, first-field band, and middle packet. Outside that box, it is the complete old contact band. Every removed field range, degree range, earlier contact family, and phase contribution in (36) has already been accounted for.

Subtracting (36) from (5) is an exact identity:

\[
\boxed{
\mathcal R_N^{(12)}
=\mathcal S_N^{\mathrm{rad}}[1]
+\left(\mathcal E_N^{\mathrm{end}}[1]
-\mathcal A_N^{(12)}\right).
}
\tag{37}
\]

On the phase sublevel (8), the parenthesis has raw upper pressure at most \(12/625\). This controls the whole change of carrier, including all overlap errors. It does not claim that the reflected endpoint identity can be inserted directly into the old coupled radial mask, or that its saddle is an independently justified intersection with that mask.

The new carrier in (37) is thus the explicit signed saddle on every length occupation. In particular its phase-box replacement does not retain a special unresolved singleton sum. Outside the sublevel (8), (5) remains exact, but its endpoint has only the more general cap (4); no subgravity deletion there is claimed.

## Original charge period and remaining amplitude

The identities are proved at fixed canonical \(N\), before the Gaussian asymptotic and before any external coefficient is extracted. The full original four-fugacity source, physical balancing relation, and unique \(SU(N)\) subtraction remain. The endpoint and saddle split is an assigned phase-current decomposition; the pieces need not be holomorphic across their explicit partition faces.

Apply the original four-charge Cauchy phase functional to (37), retaining the same radii and every external phase in the selected sublevel. The uniform raw error cap is still \(12/625\), so the previously saved local gap greater than \(39/5000\) and complete Gaussian gap \(621/320000\) for localization strength at least \(256\), at the saved quarter-arc target, remain unchanged. Outside the selected sublevel the preceding carrier is retained. No phase boundary is deformed and no coefficient is replaced by a limiting Gaussian pole.

The remaining signed current is given explicitly by (11) and (22), with

\[
\mathbf1_{\{\operatorname{Re}(\sqrt{g_1}(P_1+P_{-1}))>0\}}
\sqrt\pi\,\sqrt{g_1}(P_1+P_{-1})
\exp\left[
\frac{g_1}{4}(P_1+P_{-1})^2
+\sum_{m\ge2}\frac{g_m}{m}P_mP_{-m}
\right]
\tag{38}
\]

inside every actual prefix-domain integral. Its scalar determinant, every ordered occupation, original normalization, and partition face remain. No sufficient signed pressure or amplitude estimate for (38) is proved here. The full entropy question remains unresolved.
