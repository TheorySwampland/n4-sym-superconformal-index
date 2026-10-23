# Triangular stationary source and its scalar-wall jump

Date: 2026-10-23. The complete stationary Gaussian source of the triangular collinear measure reduces to seven trilogarithms. Its ordinary two-sided Fourier series has no convergence annulus at the original positive regulator, but its two one-sided germs admit explicit continuation. The apparent singularities associated with \(v/p\) cancel from the third logarithmic derivative; they leave branch-dependent quadratic polynomials. Genuine scalar singularities remain, with an explicit quadratic monodromy.

This calculation concerns the self-consistent external field assigned to the candidate measure. It does not establish that the triangular measure participates in the original gauge cycle or that its auxiliary contour contribution is nonzero.

## Exact cancellation

Retain

\[
\beta=\pi/\sqrt{15},\quad p=e^{-\beta-i\pi/5},\quad
t=\zeta e^{-\delta},\quad
v=p\zeta^2e^{\delta/2},\quad
\zeta=e^{2\pi i/5},\quad
\delta=\beta/N^2,
\]
\[
L=\log p,\qquad a=v/p,\qquad ta^2=1.
\tag{1}
\]

The full physical regular coefficient is

\[
c_m=\frac{1-t^m}{m}
\left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right].
\tag{2}
\]

For the triangular measure \(z=p^s\), \(d\mu=(1-|s|)\,ds\), \(-1<s<1\), its inversion-even moments are

\[
\mu_m=\mu_{-m}
=\left[\frac{2\sinh(mL/2)}{mL}\right]^2
=\frac{p^{-m}(1-p^m)^2}{m^2L^2}.
\tag{3}
\]

The exact Gaussian stationary equations assign both Laurent coefficients the value \(d_m=c_m\mu_m\). Cancelling the denominator in (2) against (3), and then using \(v^2/p=p/t\) and \(ta=a^{-1}\), gives

\[
\boxed{
d_m=\frac{-2+2t^m+2p^m-(tp)^m
+2a^m-2a^{-m}-(p/t)^m}{m^3L^2}.}
\tag{4}
\]

Consequently the germ at \(z=0\) is

\[
\begin{aligned}
F_\delta(z)=\sum_{m\ge1}d_mz^m
=L^{-2}\big[&
-2\operatorname{Li}_3(z)
+2\operatorname{Li}_3(tz)
+2\operatorname{Li}_3(pz)
-\operatorname{Li}_3(tpz)\\
&+2\operatorname{Li}_3(az)
-2\operatorname{Li}_3(z/a)
-\operatorname{Li}_3(pz/t)\big].
\end{aligned}
\tag{5}
\]

The formal symmetric field is

\[
\Phi_\delta(z)=F_\delta(z)+F_\delta(z^{-1}).
\tag{6}
\]

No physical source mode has been omitted.

## Failure of the ordinary full-head limit

For \(0<\delta<\beta\), \(a\) is the unique base of largest modulus in (4), with \(|a|=e^{\delta/2}>1\). Hence

\[
d_m=\frac{2a^m}{m^3L^2}[1+o(1)].
\tag{7}
\]

The positive Laurent half converges for \(|z|<e^{-\delta/2}\), and the negative half converges for \(|z|>e^{\delta/2}\). There is no common annulus; on the unit circle the individual terms eventually fail to tend to zero. This holds at every original finite rank with \(\delta_N>0\), even though \(\delta_N\) tends to zero.

At \(\delta=0\), (4) instead gives \(d_m=O(m^{-3})\). The two-sided series converges absolutely on the unit circle, but still has no open Laurent annulus. Thus a completed field obtained from (5)–(6) is an analytic continuation of separate germs, not the limit of the ordinary finite-head Fourier sums at fixed positive regulator.

Finite-head Gaussian conditioning remains exact: the omitted modes reside in the complete meromorphic pair interaction. Equation (7) rules out replacing that interaction by an ordinary convergent all-mode stationary external field.

## Intrinsic rational derivative

Set \(w=\log z\), \(\mathcal D=\partial_w=z\partial_z\), and

\[
S_b(z)=\operatorname{Li}_3(bz)+\operatorname{Li}_3(b/z),
\quad
D_b(z)=(1-bz)(1-b/z),
\]
\[
R_b(z)=\frac{bz}{1-bz}-\frac{b}{z-b}.
\tag{8}
\]

On any local branch,

\[
\mathcal D^2S_b=-\log D_b,\qquad
\mathcal D^3S_b=R_b.
\tag{9}
\]

The identities \(D_a=a^2D_{a^{-1}}\) and \(R_a=R_{a^{-1}}\) are exact. Therefore

\[
\boxed{
L^2\mathcal D^3\Phi_\delta
=-2R_1+2R_t+2R_p-R_{tp}-R_{p/t}.}
\tag{10}
\]

In particular, the \(a\) and \(a^{-1}\) terms do not produce intrinsic poles in (10). Their completed contribution is locally a polynomial of degree at most two in \(w\).

Equivalently, writing \(z=e^{i\theta}\),

\[
\boxed{
\exp\!\left(L^2\partial_\theta^2\Phi_\delta\right)
=t^{-2}\frac{D_t(z)^2D_p(z)^2}
{D_1(z)^2D_{tp}(z)D_{p/t}(z)}.}
\tag{11}
\]

The exponential removes the local logarithmic branch ambiguity. A choice of the logarithm in (11) still matters for the completed field and its force.

## Polynomial sector change

For a consistent branch, the elementary inversion relation is

\[
\operatorname{Li}_3(x)-\operatorname{Li}_3(x^{-1})
=-\frac{\log(-x)^3}{6}
-\frac{\pi^2\log(-x)}6.
\tag{12}
\]

One may verify (12) by differentiating three times with respect to \(\log x\), then matching its value and first two derivatives at \(x=-1\).

Near \(z=1\), take

\[
B=\log(-a)=\delta/2-i\pi/5.
\]

Using (12) for \(x=az\) and \(x=a/z\) gives

\[
\boxed{
2[S_a(z)-S_{a^{-1}}(z)]
=-2Bw^2-\frac23(B^3+\pi^2B).}
\tag{13}
\]

The right side continues analytically across the apparent \(a^{\pm1}\) singularities on its chosen sheet. A principal-value prescription can switch sheets when the arguments cross the positive real polylogarithm cut. At \(\delta=0\), these sector boundaries lie at the angular positions \(\arg z=\pm4\pi/5\). Such a switch changes (13) by a quadratic polynomial; it does not create a pole in the branch-independent expression (10).

Thus a boundary-sector jump and a genuine scalar branch point are distinct. The vanishing of the \(a\)-terms from (10) should not be interpreted as permission to discard their polynomial contribution to the self-consistent force.

## Scalar-wall monodromy

At an isolated scalar point \(w_*=\pm\log t\), the term \(R_t\) has residue \(-1\) with respect to \(w\). The other terms in (10) are regular there for the physical collar. Consequently

\[
\mathcal D^3\Phi_\delta(w)
=-\frac{2}{L^2(w-w_*)}+O(1),
\]
\[
\boxed{
\Phi_\delta(w)
=-\frac{(w-w_*)^2}{L^2}\log(w-w_*)+
\text{an analytic function}.}
\tag{14}
\]

The singularity is finite at the level of the field and its first derivative, while its second derivative is logarithmic. A counterclockwise circuit around this scalar point gives

\[
\boxed{\begin{aligned}
\Delta\Phi_\delta&=-\frac{2\pi i}{L^2}(w-w_*)^2,\\
\Delta\mathcal D\Phi_\delta&=-\frac{4\pi i}{L^2}(w-w_*),\\
\Delta\mathcal D^2\Phi_\delta&=-\frac{4\pi i}{L^2}.
\end{aligned}}
\tag{15}
\]

These are exact local jump formulas, retaining the original finite regulator. Analogous jumps at the shifted points \(w=\pm\log(tp)\) and \(w=\pm\log(p/t)\) follow from their coefficients \(-1\) in (10). They encode endpoint shifts of the scalar singularity under convolution with the triangular measure.

The completion problem is therefore finite at the level of local branch data: the divergent stationary Fourier field has the rational third derivative (10), a branch-dependent quadratic part, and explicit scalar jumps (15). Selecting and transporting these branches on the physical cycle remains necessary. Neither the rational derivative nor the existence of this continuation determines the signed saddle contribution.

## Exact finite-head boundary saddle

The full triangle already has an exact positive-tilt boundary force at the original regulator, proved in [the boundary-force calculation](finite-beta-triangular-boundary-force-26.md). Thus the present source formula can be connected to every finite head without solving a new smooth-density equation.

Let \(\mathcal E_\delta(\mu)\) denote the full pair action on that boundary prescription. For a finite head \(m\le M\), retain the pair interaction with precisely those regular modes removed, and include their independent external fields \(u_m,w_m\). The combined conditional and Gaussian action is

\[
\begin{aligned}
\mathcal A_M(\mu,u,w)
={}&\mathcal E_\delta(\mu)
-\sum_{m\le M}c_m\mu_m\mu_{-m}\\
&+\sum_{m\le M}(u_m\mu_m+w_m\mu_{-m})
-\sum_{m\le M}\frac{u_mw_m}{c_m}.
\end{aligned}
\tag{16}
\]

For nonzero \(c_m\), completing the product gives exactly

\[
\boxed{
\mathcal A_M(\mu,u,w)
=\mathcal E_\delta(\mu)
-\sum_{m\le M}
\frac{(u_m-c_m\mu_{-m})(w_m-c_m\mu_m)}{c_m}.}
\tag{17}
\]

Zero coefficients may be handled in Cartesian Gaussian coordinates or omitted. At the triangular measure, put \(u_m=w_m=d_m\) from (4). All head derivatives vanish. The remaining measure variation equals that of the complete physical action, including its vector-zero contact term, so its positive-tilt boundary force also vanishes. Therefore every finite head has an explicit common boundary stationary configuration with the complete tail retained.

This is a continuum stationary statement, not a finite-rank eigenvalue saddle. It strengthens the interface with the exact Gaussian reduction: the same boundary configuration works for every head cutoff, but its source and retained interaction need not lie in the small analytic neighborhood used by a regular one-cut theorem. The full source cannot be approximated there merely by increasing \(M\).

## Diagonal limit on the original circle

The absence of a common Fourier annulus at fixed \(\delta>0\) does not rule out a diagonal head limit as the original regulator tends to zero. Such a limit exists in \(C^1\) on the unit circle and has an explicit rate.

Define

\[
\Phi_{M,\delta}(\theta)
=\sum_{m=1}^M d_m(\delta)
(e^{im\theta}+e^{-im\theta}),
\qquad
\Phi_0(\theta)=\sum_{m\ge1}d_m(0)
(e^{im\theta}+e^{-im\theta}).
\tag{18}
\]

For \(0\le\delta\le\delta_0<\beta\), differentiation of the exact numerator in (4) gives

\[
|d_m(0)|\le\frac{12}{|L|^2m^3},
\qquad
|\partial_\delta d_m(\delta)|
\le\frac{6e^{\delta m/2}}{|L|^2m^2}.
\tag{19}
\]

The six contributions in the derivative are \(2t^m,(tp)^m,a^m,a^{-m},(p/t)^m\), counted with their displayed coefficients; all are bounded by their coefficient times \(e^{\delta m/2}\). Summing the coefficient difference and the limiting tail yields

\[
\boxed{
\|\Phi_{M,\delta}-\Phi_0\|_\infty
\le\frac{2\pi^2\delta e^{\delta M/2}+12M^{-2}}{|L|^2},}
\tag{20}
\]
\[
\boxed{
\|\partial_\theta\Phi_{M,\delta}
-\partial_\theta\Phi_0\|_\infty
\le\frac{12\delta e^{\delta M/2}(1+\log M)+24M^{-1}}{|L|^2}.}
\tag{21}
\]

Consequently, for \(\delta_N=\beta/N^2\) and any \(M_N\to\infty\) with \(\sup_N\delta_NM_N<\infty\), the explicit stationary heads converge in \(C^1\) on the original circle. For instance \(M_N=N^2\) gives \(O(N^{-2}\log N)\) in (21). This is a deterministic field estimate; it does not alter the dimension or error requirements of the auxiliary Gaussian saddle analysis.

There is no corresponding uniform analytic limit. The undamped part of the numerator in (4), at \(\delta=0\), has average \(-2\) over the fifth residue classes. Its nonconstant harmonic sums remain bounded. Thus

\[
\partial_\theta^2\Phi_{M,0}(0)
=\frac{4}{L^2}\log M+O(1).
\tag{22}
\]

By (19), changing the regulator contributes at most
\(12\delta M e^{\delta M/2}/|L|^2\) to this second derivative. Hence (22) remains true with an \(O(1)\) remainder uniformly along every sequence with bounded \(\delta_NM_N\). The convergent heads are not uniformly bounded in \(C^2\), and therefore cannot form a bounded holomorphic family on any fixed neighborhood of the circle.

The complex triangular support requires another distinction. At \(\delta=0\), for every fixed \(z=p^s\) with \(s\ne0\), the terms of the ordinary Laurent series fail to tend to zero along each nonzero fifth residue class: their magnitude grows as \(e^{\beta|s|m}/m^3\). The \(C^1\) circle limit does not continue by termwise summation to the saddle support. Equations (5), (10), and the appropriate sector polynomial provide the required completion there.

Nor does the \(C^1\) limit give a bounded rare-head Gaussian norm. At zero regulator, write \(m\equiv j\pmod5\), \(j\ne0\), and

\[
A_j=2(1-\zeta^j)(\zeta^{2j}-1)\ne0.
\]

The exact moments and coefficients imply

\[
c_m(0)=\frac{A_jp^m}{m}[1+O(e^{-\beta m})],
\qquad
\mu_m=\frac{p^{-m}}{m^2L^2}[1+O(e^{-\beta m})],
\]
\[
\boxed{
\frac{|d_m|^2}{|c_m|}
=|c_m|\,|\mu_m|^2
=\frac{|A_j|e^{\beta m}}{|L|^4m^5}
[1+O(e^{-\beta m})].}
\tag{22a}
\]

Thus the balanced squared Gaussian displacement
\(\sum_{m\le M}|d_m|^2/|c_m|\) grows exponentially along the nonneutral classes. The same conclusion holds uniformly along the diagonal limit above: when \(0\le\delta m\le C\), the leading coefficient is
\(2(1-\zeta^je^{-\delta m})(\zeta^{2j}e^{\delta m/2}-1)\),
whose modulus has a positive minimum for every \(j\ne0\) on this compact interval. Therefore \(|d_m|^2/|c_m|\ge C_1e^{\beta m}/m^5\) on those classes for all sufficiently large \(m\), with \(C_1>0\) depending only on \(C\). In particular the choice \(M_N=N^2\) does not give a bounded Gaussian displacement.

The ordinary complex penalty terms \(d_m^2/c_m=c_m\mu_m^2\) do not even tend to zero. At fixed positive regulator their absolute growth rate is \(e^{(\beta+\delta/2)m}/m^5\). The finite-head product completion (17) allows these large terms to cancel against the retained conditional interaction; the \(C^1\) statement by itself gives no ordinary all-mode Gaussian limit. This agrees with [the source-space obstruction](finite-beta-full-source-gaussian-domain.md).

## Corner of the completed source

The rational derivative determines the singularities met by the triangular support itself. Near \(w=0\), \(R_1=-2/w+O(w)\), so

\[
\Phi_\delta(w)
=\frac{2}{L^2}w^2\log w+\text{an analytic function}.
\tag{23}
\]

Near either endpoint \(w_*=\pm L\), the \(2R_p\) term instead gives

\[
\Phi_\delta(w)
=-\frac{1}{L^2}(w-w_*)^2\log(w-w_*)
+\text{an analytic function}.
\tag{24}
\]

The local sheets in these formulas must agree with the selected boundary prescription. The field and its first derivative remain finite, while the curvature is logarithmic. These singularities persist at every original positive regulator; no scalar-wall crossing is needed to create them.

Thus the explicit common finite-head saddle approaches a boundary source with a central corner and singular endpoint curvature. Its exact scalar-wall monodromy is known, but a regular analytic one-cut continuation cannot be assumed to extend through this final source class. The remaining bridge must match the sector polynomials and the positive vector-zero contact prescription while retaining the compensating pair interaction. The signed physical-cycle connection and noncancellation remain separate requirements.

## Four-fugacity parallelogram extension

The cancellation is not limited to equal angular nomes. Return to the original four fugacities, with

\[
Q=x_1,\qquad p=y,\qquad q=x_1x_2x_3/y,\qquad
pq=Qx_2x_3,
\]
\[
c_m=\frac{1-Q^m}{m}
\left[1-\frac{(1-x_2^m)(1-x_3^m)}
{(1-p^m)(1-q^m)}\right].
\tag{25}
\]

Here \(q\) is the second angular nome, not the scalar Cauchy parameter \(Q\). Choose logarithms \(L_p,L_q\), and consider the centered uniform parallelogram candidate

\[
z=e^{L_ps+L_qt},\qquad
-\tfrac12\le s,t\le\tfrac12,\qquad d\mu=ds\,dt.
\]

Its moments are

\[
\boxed{
\mu_m=\mu_{-m}
=\frac{(pq)^{-m/2}(1-p^m)(1-q^m)}
{m^2L_pL_q}.}
\tag{26}
\]

The square-root branch in (26) is defined by \(r=e^{(L_p+L_q)/2}\). Set

\[
a=p/r,\qquad b_2=x_2/r,\qquad b_3=x_3/r,
\qquad b_2b_3=1/Q.
\]

Then the complete stationary coefficient is

\[
\boxed{
d_m=\frac{1-Q^m}{m^3L_pL_q}
\left[-a^m-a^{-m}+r^m+b_2^m+b_3^m-(r/Q)^m\right].}
\tag{27}
\]

Thus the same finite-polylogarithm completion exists. After expansion and symmetrization, the relative-flavor part is
\(S_{b_2}+S_{b_3}-S_{b_2^{-1}}-S_{b_3^{-1}}\).
Its third derivative vanishes exactly. The resulting rational formula is

\[
\boxed{
L_pL_q\,\mathcal D^3\Phi
=-2R_a+2R_r-R_{r/Q}
+R_{Qa}+R_{Q/a}-R_{Qr}.}
\tag{28}
\]

This retains every coefficient in (25), including all independent fugacity phases consistent with balancing. When \(p=q\), one has \(a=1,r=p\), and (28) reduces to (10).

On a fixed local sheet, write \(B_j=\log(-b_j)\). The part removed by the third derivative is explicitly

\[
\sum_{j=2}^3(S_{b_j}-S_{b_j^{-1}})
=-(B_2+B_3)w^2
-\frac13\sum_{j=2}^3(B_j^3+\pi^2B_j).
\tag{29}
\]

At fixed \(Q,p,q\), the sum \(B_2+B_3\) is fixed until a sheet changes. Hence a relative-flavor variation changes only the additive completed-source constant locally; its force remains unchanged on that sheet. This does not remove flavor dependence from the action, because the constant matters, and crossing a sector can change the quadratic completion.

Equations (26)–(29) assign and continue the stationary Gaussian field of the specified candidate measure. They do not by themselves prove that a generic parallelogram is a physical critical measure or select its cycle. They make the full four-fugacity continuation target explicit and show exactly where the branch data enter.
