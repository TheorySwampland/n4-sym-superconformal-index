# Local charge transport for a complete divisor channel

Date: 2026-10-28. Ninth analytic batch. Status: local recovery theorem and evaluated terminal-tail exclusions for actual derived scalar-divisor channels, awaiting independent review. The entry, current report, and eighth-batch divisor notes were reread. No numerical search, report edit, or commit was performed.

At the benchmark \((5,3,3,0)\), the original divisor \(E=\operatorname{Tr}(X^2Y)\) on the full positive-fine sector admits a \(\lfloor49N^2/20\rfloor\)-step inverse cut. Its local error is below \(1271/400\), and its complete Gaussian error is below \(21/4<\pi\sqrt{15}/2\) for \(\kappa\ge128\). This construction crosses the internal plane \(a_1=a_3\), retaining all of its fine-sector coefficients.

At the small-charge target

\[
\alpha_\star=(1,b,b,0),\qquad b=\frac{544}{3375},
\qquad S_\star=\frac{8\pi\sqrt2}{75},
\tag{1}
\]

the inverse of the actual \(E=\operatorname{Tr}(X^2Y)\) channel can be truncated after \(\lfloor499N^2/3375\rfloor\) steps. Its entire terminal tail has original local rate below \(34/75\), and the complete four-charge Gaussian error is below \(7/15<S_\star\) for \(\kappa\ge32768\). A longer retained segment, ending at \(\lfloor66257N^2/432000\rfloor\), improves the terminal local cap to \(17/64\) and the complete Gaussian cap to less than \(5/12\) for \(\kappa\ge2048\).

A separate physical-half-space construction uses the genuine divisor \(E_2=\operatorname{Tr}(XY^2)\) at \((5,3,3,0)\). Its \(\lfloor17N^2/12\rfloor\)-step inverse cut has local error below \(1279/240\), and complete Gaussian error below \(35/6<\pi\sqrt{15}/2\) for \(\kappa\ge512\). This is distinct from the stronger original-divisor construction on the full positive-fine sector.

More generally, an aligned divisor gives arbitrarily small terminal-tail rate at every asymmetric zero-spin center. This is local transfer to a complete finite divisor segment. It does not identify the original rate with the coefficient of the divisor channel at one point, and the retained segment remains unevaluated.

## Actual channel and finite inverse

Let

\[
H_N^>=\bigoplus_{a_1>a_3}(H_N)_a,
\qquad
m_N(X)=\operatorname{sch}H_N^>
=\sum_{a_1>a_3}c_N(a)X^a.
\tag{2}
\]

The complete odd differential and homotopy in [scalar-divisor-spectral-bound.md](scalar-divisor-spectral-bound.md) give an acyclic odd action \(\delta\) on this physical half-space. If \(K_N=\ker\delta\), then

\[
m_N=(1-x_2)k_N,
\qquad k_N=\operatorname{sch}K_N.
\tag{3}
\]

All fine derivative sectors are included in (2)–(3), and only afterward are their weights identified by the original relation \(pq=x_1x_2x_3\).

Choose positive integers \(\ell,k\), with \(\ell+k-1\ge2\), and the actual closed scalar classes

\[
g_{\ell,k}=\operatorname{Tr}(X^\ell Y^{k-1}),
\qquad E_{\ell,k}=\operatorname{Tr}(X^\ell Y^k),
\qquad \mu=(\ell,k,0,0).
\tag{4}
\]

They are \(\delta\)-closed and preserve the half-space because they increase \(a_1-a_3\) by \(\ell\). They also preserve the actual collision/normal ideals: they are closed cohomology multipliers, and every representative ideal used there is a dg ideal. Form the complete two-term derived multiplication quotients of \(K_N\), retaining both annihilator and cokernel homology. Their signed characters satisfy

\[
A_{\ell,k,N}=(1-x_1^\ell x_2^k)k_N,
\qquad
G_{\ell,k,N}=(1-x_1^\ell x_2^{k-1})k_N,
\]
\[
\boxed{m_N=A_{\ell,k,N}-x_2G_{\ell,k,N}.}
\tag{5}
\]

No regularity of either multiplication map is assumed. The cases \((\ell,k)=(2,1)\) and \((1,2)\) use, respectively, \((P_2,\operatorname{Tr}X^2Y)\) and \((\operatorname{Tr}XY,\operatorname{Tr}XY^2)\).

Put \(q_\mu=x_1^\ell x_2^k\). The coefficientwise finite inverse is

\[
m_N=(1-x_2)\sum_{r\ge0}q_\mu^r A_{\ell,k,N}.
\tag{6}
\]

At zero fourth charge, a nonzero coefficient in this sum requires

\[
0\le r\le
\min\left\{\left\lfloor\frac{a_2}{k}\right\rfloor,
\left\lfloor\frac{a_1-a_3-1}{\ell}\right\rfloor\right\}.
\tag{7}
\]

The second term from \(1-x_2\) can only shorten this range. At nonzero fourth charge, the original support condition further requires \(a_2-kr\ge\max(0,-a_4)\). These are support restrictions on the already completed derived channel.

For every integer \(L\ge0\), define its complete finite inverse segment

\[
R_{N,L}^{\ell,k}
=(1-x_2)\sum_{r=0}^{L-1}q_\mu^r A_{\ell,k,N}.
\tag{8}
\]

The terminal tail telescopes exactly:

\[
\boxed{m_N-R_{N,L}^{\ell,k}=q_\mu^L m_N.}
\tag{9}
\]

Thus the tail is one shifted original coefficient array. It is not bounded by a sum of separately estimated divisor coefficients. This is the cancellation that makes the local estimate below quantitative.

## Explicit signed facet tube

The only imported coefficient-norm estimate is the complete rank-uniform dual tube from [normalized-pieri.md at the input-pinned commit \(\mathtt{fa83ee2}\)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/normalized-pieri.md#transposed-macdonald-insertion). It is used at that note's recorded evidence status. Its operator and heap proof is not rerun here. The following choice and constants are new elementary deductions from its explicit radius formula.

For every fixed \(0<\eta\le1\), use the original physical radii

\[
|x_1|=|x_3|=e^{-\eta},
\qquad |p|=\frac1{16},
\qquad |x_2|=R_\eta:=\frac{\eta^2}{8192e^{14}}.
\tag{10}
\]

Then \(|q|=16e^{-2\eta}R_\eta<1\), and

\[
\boxed{
\sup_{N\ge2}\|\mathcal I_N\|_{(e^{-\eta},R_\eta,e^{-\eta},1/16)}
<\infty,
\qquad
\log R_\eta^{-1}<24+2\log(1/\eta).
}
\tag{11}
\]

The norm is the complete original coefficient \(\ell^1\) norm, after physical signs and the SU subtraction. Its finite constant may depend on \(\eta\), which is fixed before the rank limit.

Here is an explicit certificate for the tube. In the pinned normalized edge estimate, take first Macdonald radius \(a=1/16\) and arbitrary second radius below one. Its edge weights obey

\[
b_1<\frac{13}{10},
\qquad
b_d\le\frac87\left(\frac1{16}\right)^{d-1}\quad(d\ge2),
\qquad
\sum_{d\ge2}b_d<\frac8{105}.
\tag{12}
\]

Indeed the uniform bound there is
\((1+a)^2a^{d-1}/(1-a^d)^2\); at \(d=1\) it is \(289/225<13/10\), while the factor for \(d\ge2\) is at most \(73984/65025<8/7\).

Choose its auxiliary parameter \(c=1/2\). Using \(e^{1/2}<5/3\), the modified sums in that radius construction have

\[
H_c<\frac65+\frac8{63}=\frac{418}{315},
\qquad
P_c<\frac{13}{19}+\frac8{63}<\frac56.
\tag{13}
\]

The first logarithm is bounded by \(\log(19/6)<6/5\). Hence its quantities
\(\delta_c=c/[8(P_c+1)]\) and \(V_c=e^{P_c\delta_c}-1\) obey

\[
\delta_c>\frac3{88},\qquad
P_cV_c<\frac1{18},\qquad
\log C<\frac72+\frac12+\frac{418}{315}+\frac1{18}
=\frac{3391}{630}<\frac{11}{2}.
\tag{14}
\]

Here \(P_c\delta_c<1/16\), \(e^{1/16}-1<1/15\), and \(\log(88/3)<7/2\). Choosing the pinned hook margin \(\xi=1\) gives the effective dual insertion constant

\[
Q^\vee=e(2C)^2<e^{14}.
\tag{15}
\]

To apply the dual tube, set its two tangent radii to \(T=U=e^{-\eta}\), its angular radius to \(V=1/16\), and \(U'=e^{-\eta/2}\). Its balance factor is \(L_0=TU/V\le16\). The complete perturbation majorant satisfies

\[
\widetilde\eta_m^\vee(R_\eta)
\le\frac{32}{\eta}(16R_\eta)^m.
\]

This uses \(1-T^m\ge\eta/2\), \(1-(L_0R_\eta)^m\ge1/2\), and the full numerator bound \(8\cdot16^m\). Therefore

\[
\sum_{m\ge1}(Q^\vee)^m\widetilde\eta_m^\vee(R_\eta)
<\frac{32}{\eta}\sum_{m\ge1}(\eta^2/512)^m
\le\frac{32\eta}{511}<\frac\eta4
\le1-U'.
\tag{16}
\]

This is the strict all-mode tube condition. Finally \(\log8192=13\log2<10\), proving the logarithm in (11). Electric permutation places the small source radius on \(x_2\) as written in (10).

## General local recovery

Let \(\alpha=(a,b,c,0)\), with \(a>c\ge0\), \(b>0\), and choose \(\ell,k\) so that

\[
k(a-c)>\ell b.
\tag{17}
\]

Such a genuine divisor is always available: take \(\ell=1\) and any integer \(k\ge2\) with \(k(a-c)>b\). For \(0<\delta<\min(b,1)\), put

\[
L_N=\left\lfloor\frac{b-\delta}{k}N^2\right\rfloor,
\qquad
\alpha_\delta
=\left(a-\frac{\ell(b-\delta)}k,\delta,c,0\right).
\tag{18}
\]

The shifted center stays strictly inside the physical half-space by (17). Every sufficiently small original window about \(\alpha\) also lies in that half-space, so its difference from (8) is exactly the shifted original array in (9). Apply (11) with \(\eta=\delta\). The original local upper rate of this complete error is at most

\[
\begin{aligned}
E_\alpha(\delta)
&=\delta\left(a+c-\frac{\ell(b-\delta)}k\right)
+\delta\log R_\delta^{-1}\\
&<\boxed{\delta\left[a+c+24+2\log(1/\delta)\right]}.
\end{aligned}
\tag{19}
\]

The rank-dependent integer shift in (18) differs from its limiting center by \(O(N^{-2})\); enlarging or shrinking a fixed window absorbs this before its final limit. The rank-uniform bound (11) controls its entire signed coefficient mass. In particular \(E_\alpha(\delta)\to0\).

Let \(s_\pm^{R,\delta}(\alpha)\) be the original local rates of the complete finite segment (8), with (18). The triangle inequality applied in both directions to (9) proves

\[
\boxed{
\max\{E_\alpha(\delta),s_\pm^{R,\delta}(\alpha)\}
=\max\{E_\alpha(\delta),s_\pm(\alpha)\}.}
\tag{20}
\]

Consequently

\[
\boxed{
\lim_{\delta\downarrow0}s_\pm^{R,\delta}(\alpha)=s_\pm(\alpha).}
\tag{21}
\]

All rank limits remain through every integer at a fixed window and fixed \(\delta\), followed by the prescribed window limit. The added one handles vanishing coefficients throughout.

The retained coefficients of the actual \(E_{\ell,k}\) channel lie on the compact segment
\(\alpha-t\mu\), \(0\le t\le(b-\delta)/k\), up to the vanishing window width and the one-unit \(x_2\) shift. This segment stays away from both the selected electric facet and the half-space wall. Equation (21) is recovery from its complete signed sum, not equality with the local rate of \(A_{\ell,k,N}\) at \(\alpha\) or at a selected point on that segment.

## Complete Gaussian error

The same tube bounds the full Gaussian tail, without a charge cutoff. Write

\[
\mathbf b_\eta=(\eta,\log R_\eta^{-1},\eta,\log16).
\tag{22}
\]

For \(L_N/N^2\to\lambda\), the shifted error \(q_\mu^{L_N}m_N\) has Gaussian upper rate

\[
\boxed{
\mathbf b_\eta\cdot(\alpha-\lambda\mu)
+\frac{|\mathbf b_\eta|_2^2}{4\kappa}.}
\tag{23}
\]

Indeed its complete weighted coefficient norm at (10) is at most the rank-uniform index norm times the monomial radius \(e^{-L_N\mathbf b_\eta\cdot\mu}\). Completing the square gives (23).

The difference between the full index and its half-space part also needs control for a complete Gaussian statement. Since the first and third entries of \(\mathbf b_\eta\) agree, maximization over \(\beta_1\le\beta_3\) gives the raw bound

\[
\boxed{
\mathbf b_\eta\cdot\alpha
+\frac{|\mathbf b_\eta|_2^2}{4\kappa}
-\frac\kappa2(a-c)^2.}
\tag{24}
\]

For an added-one norm, its negative values are replaced by zero. Equations (23)–(24) come from the full coefficient norm in (11); no Gaussian charge tail is omitted. They do not assert that \(\delta\downarrow0\) is harmless at fixed \(\kappa\), since the second component of (22) then grows.

## Small-charge terminal cut

Use the original divisor pair \((\ell,k)=(2,1)\) at (1), and choose

\[
\delta=\eta=\frac1{75},
\qquad L_N=\left\lfloor\frac{499}{3375}N^2\right\rfloor.
\tag{25}
\]

The endpoint of the discarded tail is

\[
\alpha_\delta
=\left(\frac{2377}{3375},\frac1{75},\frac{544}{3375},0\right),
\qquad
(\alpha_\delta)_1+(\alpha_\delta)_3
=\frac{2921}{3375}<1.
\tag{26}
\]

Since \(\log75<9/2\), equation (11) has \(\log R_{1/75}^{-1}<33\). Hence

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N
L^{\mathrm{error}}_{N,\epsilon}(\alpha_\star)
<\frac{34}{75}.}
\tag{27}
\]

For the Gaussian estimate,
\(|\mathbf b_{1/75}|_2^2<33^2+3^2+2/75^2<1099\). Thus (23) is below

\[
\frac{34}{75}+\frac{1099}{4\kappa}<\frac7{15}
\qquad(\kappa\ge32768).
\tag{28}
\]

The half-space complement has negative raw rate there: \(1-b>4/5\), \(\mathbf b_{1/75}\cdot\alpha_\star<7\), and (24) is less than
\(7+1099/(4\kappa)-(8/25)\kappa<0\) already for \(\kappa\ge128\). Therefore

\[
\boxed{
\limsup_NG^{\mathrm{error}}_{N,\kappa}(\alpha_\star)
<\frac7{15}<S_\star,
\qquad\kappa\ge32768.}
\tag{29}
\]

The existing strict comparison \(S_\star-7/15>1/150\) is the one recorded in the eighth singlet result. Thus the local error in (27) is below gravity by more than \(1/50\). The entire inverse interval with \(r/N^2\ge499/3375\), of limiting length \(1/75\), has been removed. The remaining interval is still macroscopic and signed.

There is a useful alternative with a larger retained interval and a smaller error. Take

\[
\delta=\eta=\frac1{128},
\qquad
L_N=\left\lfloor\frac{66257}{432000}N^2\right\rfloor
=\left\lfloor\left(b-\frac1{128}\right)N^2\right\rfloor.
\tag{29a}
\]

Now \(\log R_{1/128}^{-1}=14+27\log2<33\), and the two tangent electric coordinates of the shifted endpoint again have sum below one. The local terminal cap is therefore \(34/128=17/64\). The same complete Gaussian proof gives

\[
\boxed{
\limsup_NG^{\mathrm{error}}_{N,\kappa}(\alpha_\star)
<\frac{17}{64}+\frac{1099}{4\kappa}
\le\frac{3275}{8192}<\frac5{12},
\qquad\kappa\ge2048.}
\tag{29b}
\]

The half-space complement in (24) is negative-rate throughout this range. This variant can be combined with any actual collision quotient whose complete cap is below \(5/12\); that quotient then determines the combined error instead of the terminal tail. It removes a shorter terminal interval than (25), so the \(1/75\) choice remains an alternative with a smaller retained segment.

## A divisor aligned with the larger benchmark

For the original \((2,1)\) inverse at \((5,3,3,0)\), equation (7) stops at \(r/N^2=1\). Its endpoint is \((3,2,3,0)\), on the artificial half-space wall and away from every electric support facet. The facet tube does not bound that endpoint at a small rate. No removal of this terminal region for that physical-half-space-restricted original-divisor channel is claimed; the full positive-fine channel is treated separately below.

Instead use the genuine pair

\[
g_{1,2}=\operatorname{Tr}(XY),
\qquad E_{1,2}=\operatorname{Tr}(XY^2),
\qquad \mu=(1,2,0,0).
\tag{30}
\]

Its inverse reaches the electric facet first, at \(r/N^2=3/2\), while the half-space remains strict. Choose

\[
L_N=\lfloor17N^2/12\rfloor,
\qquad \alpha_\delta=(43/12,1/6,3,0),
\qquad\eta=1/20.
\tag{31}
\]

Now \(\log R_{1/20}^{-1}<30\), because \(\log20<3\). The exact terminal tail (9) has local rate below

\[
\boxed{
\frac1{20}\left(\frac{43}{12}+3\right)
+\frac{30}{6}
=\frac{1279}{240}<\frac{\pi\sqrt{15}}2.}
\tag{32}
\]

Also \(|\mathbf b_{1/20}|_2^2<910\). For \(\kappa\ge512\), (23) is below

\[
\frac{1279}{240}+\frac{910}{4\kappa}
<\frac{16}{3}+\frac12=\frac{35}{6}
<\frac{\pi\sqrt{15}}2.
\tag{33}
\]

The half-space complement has negative raw bound by (24): its bound is at most \(91+910/(4\kappa)-2\kappa<0\) in this range. The strict final comparison in (33) follows already from \(\pi>25/8\), \(\sqrt{15}>19/5\), which give \(\pi\sqrt{15}/2>95/16>35/6\).

Thus (32)–(33) are complete original-coefficient and Gaussian error bounds for the finite inverse segment of the actual derived \(\operatorname{Tr}(XY^2)\) channel. No ordinary quotient replaces either derived homology endpoint.

## Transfer to an actual collision ideal

The facet tube (11) bounds the full original index. It does not automatically bound the ordinary dimension or signed character of an arbitrary cohomology subspace. Let \(J_N^>\subset H_N^>\) be an actual retained ideal, let \(e_N=\operatorname{sch}(H_N^>/J_N^>)\), and construct its own complete derived channel \(A^J\) and finite segment \(R^J_{N,L}\). Exact telescoping gives

\[
\boxed{
\mathcal I_N-R^J_{N,L}
=(\mathcal I_N-m_N)
+q_\mu^L m_N
+(1-q_\mu^L)e_N.}
\tag{34}
\]

Consequently only the discarded quotient at the target and at the shifted endpoint must be controlled. There is no absolute sum of quotient errors over all inverse steps. If their complete local and Gaussian caps lie below the desired entropy, (27)–(29) or (32)–(33) combine with them by the triangle inequality.

At the larger benchmark, the fixed collision/normal quotient of [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md) already has local cap below \(6.071\) and complete Gaussian cap below \(6.082\) for \(\kappa\ge16\). Its full ordinary-dimension Cauchy bound decreases along (31), since the physical grade decreases from \(22\) to \(27/2\). Therefore (34), with (30)–(31), preserves those strict subgravity caps for the finite divisor segment of that actual ideal, for \(\kappa\ge512\).

At the small-charge target, the same extension requires the separately proved small-charge quotient bound at the target and shifted point. If that cap is below \(5/12\), it is below the full-index terminal cap \(34/75\), and (34) preserves (27) and (29). Alternatively, using (29a)–(29b) gives combined local and complete Gaussian caps below \(5/12\) for \(\kappa\ge2048\), whenever the quotient has those caps. This implication uses a quotient bound; it does not infer a subspace estimate from the signed full-index tube.

## Original divisor through the half-space wall

There is a second way to handle the larger benchmark while keeping the original divisor \(E=\operatorname{Tr}(X^2Y)\). It uses the full positive-fine sector rather than the physical half-space sector in (2). This is a different actual derived channel.

Write

\[
H_N=H_{N,0}\oplus H_{N,+},
\qquad h=n_{\theta_1}+n_{\theta_3},
\qquad H_{N,0}=H_N[h=0].
\tag{35}
\]

The homotopy is acyclic on \(H_{N,+}\). The entire character \(z_N=\operatorname{sch}H_{N,0}\) is supported on the physical plane \(a_1=a_3\), because \(h=0\) forces both fine theta degrees to vanish. No bound on \(z_N\) by the signed full index is inferred.

Let \(A_N^+\) be the complete derived \(E\)-channel formed on \(H_{N,+}\). With \(q=x_1^2x_2\), define

\[
\widetilde R_{N,L}=(1-x_2)\sum_{r=0}^{L-1}q^rA_N^+.
\]

Exact telescoping now gives

\[
\boxed{\mathcal I_N-\widetilde R_{N,L}
=q^L\mathcal I_N+(1-q^L)z_N.}
\tag{36}
\]

At \(\alpha_*=(5,3,3,0)\), choose

\[
L_N=\lfloor49N^2/20\rfloor,
\qquad
\alpha_*-(49/20)(2,1,0,0)=(1/10,11/20,3,0).
\tag{37}
\]

The unshifted and shifted \(z_N\) terms lie on planes with limiting \(a_1-a_3\) equal to \(0\) and \(49/10\). Both miss every sufficiently small window about the target difference \(2\). Thus the local error in (36) is exactly the shifted full index. Permute the tube (10) so that \(x_1\) has the small radius, and take \(\eta=1/20\). Its local cap is

\[
\boxed{
\frac{30}{10}+\frac1{20}\left(\frac{11}{20}+3\right)
=\frac{1271}{400}<\frac{\pi\sqrt{15}}2.}
\tag{38}
\]

For the complete Gaussian norm, the shifted full-index cap is at most \(1271/400+910/(4\kappa)<21/4\) for \(\kappa\ge128\). The two fine-zero terms require a separate dimension estimate. Bosonizing the complete one-color cochain alphabet at physical-grade radius \(e^{-1}\) gives

\[
\sum_a\dim(H_{N,0})_a e^{-j(a)}
\le\exp[10\zeta(3)(N^2-1)]<e^{13N^2}.
\]

The Cauchy vector is \((2,2,2,3)\), with squared norm \(21\). Restricting the two Gaussian maxima to their exact supporting planes gives raw caps

\[
35+\frac{21}{4\kappa}-2\kappa,
\qquad
\frac{203}{10}+\frac{21}{4\kappa}-\frac{841}{200}\kappa,
\]

respectively. Both are negative for \(\kappa\ge128\). Therefore the entire error in (36) satisfies

\[
\boxed{
\limsup_NG^{\mathrm{error}}_{N,\kappa}(\alpha_*)
<\frac{21}{4}<\frac{\pi\sqrt{15}}2,
\qquad\kappa\ge128.}
\tag{39}
\]

This construction crosses the internal plane \(a_1=a_3\) inside its retained divisor segment. All coefficients of that positive-fine derived channel on the plane are kept; they are not replaced by full-index coefficients there. Only the original target and the final endpoint avoid the plane, as required for (38). The physical-half-space channel of (2) still has the endpoint obstruction described before (30).

The same construction can be formed on the positive-fine part of the actual collision ideal. The additional error is the discarded quotient and its single shifted copy, as in (34). Its ordinary dimension bound from the fixed benchmark kernel decreases when the physical grade drops from \(22\) to \(73/10\), while its fine-zero part is bounded by the full cochain estimate just used. Thus the previous collision-ideal caps \(6.071\) locally and \(6.082\) for the complete Gaussian norm remain valid for this original-divisor finite segment, for \(\kappa\ge128\).

## Scope

The result is a quantified local recovery from a compact complete divisor segment, with evaluated macroscopic tails at two previously uncontrolled densities. It retains the specified physical-half-space or positive-fine cohomology projection, SU normalization, all derivative modes, and both homologies of every derived scalar quotient. The Gaussian statements follow from new full charge-tail bounds, not from the earlier global norm equivalence.

The full retained segment can still contain exponentially large cancellations and contributions from many intensive charges. No estimate of its completed amplitude below or at gravity is supplied. In particular, the original dressed-entropy equality is still unresolved, and no pointwise local equality between a single divisor coefficient and the original index is asserted.
