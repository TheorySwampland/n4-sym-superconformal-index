# Flavor transport toward a dressed charge

Date: 2026-10-28. Status: analytic exploration, not independently reviewed. No new original dressed-index lower bound is established.

The complete symmetric-power character transport of the ordinary-core anchor can be evaluated at a genuinely scalar-dressed intensive label. Its rate is exactly the *undressed anchor* entropy, and is strictly below the fixed dressed comparison at that label. The gap tends to \(\pi\sqrt3/18\) along the high-density family. This is an actual rate estimate for the complete inserted coefficient family, not a selected Pieri summand; it identifies why this character operation cannot supply the missing dressed entropy.

Separately, the actual rectangular flavor-singlet multiplicities have both signs, with their full positive exponential size, inside a bounded charge interval at every sufficiently large rank. Thus macroscopic flavor projection does not restore local sign coherence. The known anchor remains useful, but transport must control the complementary signed contribution of a genuine physical operation.

## Completed character transport

Let \(a=a_\beta\) be a fixed sufficiently large equal-electric ordinary-core charge from [flavor-asymptotic.md](flavor-asymptotic.md), and let

\[
S_{\mathrm{eq}}(a)=\widehat s_{\mathrm{dress}}(a,a,a,0),
\qquad L=N^2-1,
\qquad k_N=\operatorname{nint}(La),
\qquad d_N=k_N+2.
\tag{1}
\]

Write \(h_d=s_{(d)}\) for the symmetric-power flavor character. The companion [exact transport proof](flavor-determinant-transport.md) gives, for the *complete original index*,

\[
\begin{aligned}
T_{N;k,d}
&=[s_{(k+d,k,k)}]\bigl(h_d F_{N;3k,0}\bigr)\\
&=\sum_{r=0}^{\min(k,d)}m_N((k+r,k,k-r),0).
\end{aligned}
\tag{2}
\]

For \(d\ge k\), the whole signed sum telescopes exactly:

\[
\boxed{
T_{N;k,d}=c_N(k,k,k,0)-c_N(k+1,k,k-1,0).
}
\tag{3}
\]

No virtual representation term is discarded. Both \(k=k_N\) and \(k=k_N+1\) obey \(d_N\ge k\), so both multiplicities belong to one common multiplied index \(h_{d_N}\mathcal I_N\). Their intensive labels tend to

\[
\alpha_{\mathrm{tr}}=(2a,a,a,0).
\tag{4}
\]

The two coefficients on the right side of (3) have the same leading ordinary Gaussian and therefore cannot be estimated separately for a lower bound. Exact flavor averaging replaces their difference insertion by

\[
1-\frac16\sum_{i\ne j}e^{i(\theta_j-\theta_i)}
=\frac{9-|\sum_i e^{i\theta_i}|^2}{6}.
\tag{5}
\]

Near the symmetric saddle it is \(\|u_E\|^2/(2L)+O(L^{-2}|u|^4)\), whose complex Gaussian mean is \((Lh_E)^{-1}\). The weighted Gaussian phase margin tends to \(3\sqrt3/8\), and a neighboring determinant power separates the two conjugate saddle phases. With the inherited complete ordinary-core contour estimate, the companion proof obtains

\[
\boxed{
c_\beta N^{-5}e^{L S_{\mathrm{eq}}(a)}
\le\max_{q=0,1}|T_{N;k_N+q,d_N}|
\le C_\beta N^{-5}e^{L S_{\mathrm{eq}}(a)}.
}
\tag{6}
\]

Thus this actual inserted family has a fully evaluated rate through every integer rank:

\[
\lim_{N\to\infty}N^{-2}
\log\left(1+\max_{q=0,1}|T_{N;k_N+q,d_N}|\right)
=S_{\mathrm{eq}}(a).
\tag{7}
\]

The asymptotic input is the pinned old [quantitative-core-coefficient.md](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), at commit `fa83ee2`, used at its recorded evidence status. The source's complete contour theorem is not independently rechecked here.

## Strict dressed-entropy gap

The old [global scalar-plateau calculation](../../n4-sym-index-dressed-entropy/work/geometry.md) fixes, for \(s>1\),

\[
a=\frac{s^3-s}{2},\qquad
a_*=\frac{s^3}{2},\qquad
S_{\mathrm{pl}}(a)
=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)}.
\tag{8}
\]

It proves \(\widehat s_{\mathrm{dress}}(A,a,a,0)=S_{\mathrm{pl}}(a)\) for \(A\ge a_*\), with a unique relaxed maximizing core. When \(s>\sqrt2\), \(2a>a_*\), so (4) is strictly inside the scalar-dressed phase. The relaxed maximizing core has projected first charge \(a_*=a+s/2>a\). It is not feasible at \((a,a,a,0)\). Compactness and uniqueness of that relaxed maximum therefore give the strict inequality

\[
\boxed{
S_{\mathrm{eq}}(a)<S_{\mathrm{pl}}(a)
=\widehat s_{\mathrm{dress}}(2a,a,a,0).
}
\tag{9}
\]

The exact equal-charge formula from the pinned [fixed-grading entropy bound](../../n4-sym-index-dressed-entropy/work/entropy-bound.md) is

\[
a=\frac{z^2(z-1)}2,\qquad
S_{\mathrm{eq}}(a)=\frac\pi2(z-1)\sqrt{3z^2-2z-1}.
\tag{10}
\]

Equating the two expressions for \(a\) gives \(z^3-z^2=s^3-s\), and hence

\[
z=s+\frac13-\frac{2}{9s}+\frac{2}{81s^2}+O(s^{-3}).
\tag{11}
\]

Substitution in (8) and (10) gives the explicit gap

\[
\boxed{
S_{\mathrm{pl}}(a)-S_{\mathrm{eq}}(a)
=\frac{\pi\sqrt3}{18}
-\frac{2\pi\sqrt3}{81s}+O(s^{-2}).
}
\tag{12}
\]

In particular, the completed transported signal remains below the desired entropy by a positive amount even as the fixed intensive anchor charge becomes large. Its relative gap tends to zero, but the difference in the quadratic-rank exponent does not.

This does **not** refute the original proposition: (6) concerns \(h_{d_N}\mathcal I_N\), whereas the target is \(\mathcal I_N\). Equation (3) shows exactly where its entropy comes from: original coefficients at total electric charge \(3k\), while its new representation label has total charge \(3k+d\). Polynomial character dimension does not make that displacement local. In this concrete construction, even identifying the inserted signal with some physical subsector would supply only the lower rate \(S_{\mathrm{eq}}(a)\), below the required dressed rate.

## Macroscopic sign change

The rectangular multiplicity asymptotic in [flavor-asymptotic.md](flavor-asymptotic.md) applies uniformly to any fixed finite set of determinant-depth offsets \(h\). For \(k=k_N+h\), it has the form

\[
m_N((k,k,k),0)
=A_{N,h}\left[
\cos(\Phi_N-h\omega_\beta)+e_{N,h}\right],
\tag{13}
\]

where

\[
c_{\beta,H}N^{-9}e^{LS_{\mathrm{eq}}(a)}
\le A_{N,h}\le C_{\beta,H}N^{-9}e^{LS_{\mathrm{eq}}(a)},
\qquad 0\le h\le H,
\]
\[
\omega_\beta=3\theta_e\pmod{2\pi}
=-2\beta/\sqrt3+O(\beta^2),
\qquad
\sup_{h\le H}|e_{N,h}|
\le O(e^{-\gamma/\beta})+o_{\beta,H}(1).
\tag{14}
\]

Here \(A_{N,h}\) is positive. Its bounded offset factor is already included; no sign is absorbed into it. Take \(\beta\) sufficiently small that \(0<|\omega_\beta|<\pi/12\), then choose a fixed

\[
H_\beta>2\pi/|\omega_\beta|+3.
\tag{15}
\]

For every initial phase \(\Phi_N\), the finite sequence in (13) crosses a full circle with mesh smaller than \(\pi/12\). It therefore contains two consecutive cosines above \(1/2\) and another cosine below \(-1/2\). First fix the small temperature so that the fixed error is below \(1/8\), and then take every sufficiently large rank so the remaining error is below \(1/8\). Set \(\lambda_{N,h}=(k_N+h,k_N+h,k_N+h)\). There are offsets \(h_+,h_++1,h_-\in\{0,\ldots,H_\beta\}\) with

\[
\boxed{
\begin{aligned}
\min\{m_N(\lambda_{N,h_+},0),m_N(\lambda_{N,h_++1},0)\}
&\ge c_\beta N^{-9}e^{LS_{\mathrm{eq}}(a)},\\
m_N(\lambda_{N,h_-},0)
&\le-c_\beta N^{-9}e^{LS_{\mathrm{eq}}(a)}.
\end{aligned}
}
\tag{16}
\]

All these signed multiplicities lie in every fixed local window around \((a,a,a,0)\) for all sufficiently large \(N\), and all have the same positive exponential scale.

Even a rank-dependent multiplicative phase on the determinant variable cannot make this entire local family nonnegative real. Two consecutive positive coefficients force the phase ratio between adjacent determinant powers to be positive real; the negative coefficient then stays negative. Thus the sign obstruction persists at macroscopic charge and full entropy, beyond the fixed-degree cubic example. It rules out local common-sign character transport, while leaving signed norm estimates and a genuine parity-preserving cohomology map as separate questions.

## Charge reachability

For every polynomial flavor representation,

\[
s_{(k,k,k)}s_\nu=s_{(k+\nu_1,k+\nu_2,k+\nu_3)}.
\tag{17}
\]

Consequently polynomial flavor multiplication of the rectangular anchor never reduces its determinant depth or any of its electric weights below \(k\). This remains true for a linear combination of polynomial characters, even if some coefficients have signs. In particular, the known high-density anchor with \(a_\beta>3\) cannot reach the fixed benchmark's transverse charges \((3,3)\) by such multiplication. The \(SU(3)\) identity \(\det U=1\) does not erase this restriction: the separate common electric grading records the determinant power.

Reaching that finite-density benchmark therefore needs an additional analytic continuation or a physically justified operation that lowers transverse charge. The independent source-continuation investigation addresses that issue. A formal Laurent determinant inverse is not such a physical operation.

## Physical scalar module

The separate [scalar-module investigation](flavor-scalar-module.md) finds an actual classical-cohomology dressing family, rather than an external flavor-character insertion. Using the explicitly cited v2 source constructions, its displayed fortuitous BMN class \(v_N^{(K)}\) obeys

\[
(\det\Phi)^r v_N^{(K)}\ne0
\qquad(N\ge3,\ K\ge13,\ r\ge0),
\]

while a power of the single-scalar discriminant annihilates it. The note derives \(\sqrt{\operatorname{Ann}_{R_N}v_N^{(K)}}=(\Delta_N)\), with \(\deg\Delta_N=N(N-1)\). In particular, no nonzero homogeneous scalar invariant of smaller degree annihilates that generator. The determinant-survival proof uses a monic polynomial after a rank-two block restriction; it does not infer injectivity on the whole cyclic module from the radical statement.

These are classical \(Q_0\)-cohomology statements with explicit source assumptions. The entire constructed scalar-dressing family, including its flavor orbit, has only \(\exp[O(N)]\) multiplicity through quadratic charge. It therefore supplies genuine surviving determinant towers but no positive \(N^2\) entropy lower bound.

There is also an exact-index obstruction to treating injectivity as sufficient. The determinant Euler defect is \((1-x_1^N)\mathcal I_N\), whose two local rates equal the full ordinary-core entropy by the pinned scalar-transport theorem. If multiplication were injective on all relevant cohomology, its cokernel would still have this full Euler rate. A relative bound on the actual signed defect across the scalar corridor remains necessary.

## Record

The exact Pieri and Gaussian calculations are in [flavor-determinant-transport.md](flavor-determinant-transport.md); the original rectangular lower theorem is in [flavor-asymptotic.md](flavor-asymptotic.md). The latter's displayed two-saddle formula has also had its two omitted plus signs restored; this is a notation correction only.

One exact inline SymPy series calculation, executed through `uv run --no-project --with sympy python -`, checked (11) and returned

\[
\frac{2}{\pi}(S_{\mathrm{pl}}-S_{\mathrm{eq}})
=\frac{\sqrt3}{9}-\frac{4\sqrt3}{81s}+O(s^{-2}).
\]

No numerical search, old-certificate rerun, or separate independent review was performed. None of the results above supplies the missing original dressed coefficient lower bound.
