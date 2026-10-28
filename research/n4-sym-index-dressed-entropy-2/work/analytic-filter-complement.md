# Coherent completion of the analytic gauge filter

Date: 2026-10-28. Eleventh analytic batch, starting from commit `036ef08`. Status: evaluated signed strength bands and center transport cancel the previously completed above-gravity contribution; the original small-charge equality tests transfer to one finite neutral-insertion band. Exact strength continuation also isolates a zero-rate explicit endpoint and a complete remainder current. The remaining band and weak-strength current are unevaluated. No original-index lower bound, below-gravity full upper bound, or counterexample is claimed. The new derivations await independent review.

The full unit entry and tenth continuation were reread. The local strong-filter proof was not rerun. This branch combines [the strength-band current](filter-complement-current.md), [the exact continuation record](filter-strength-continuation.md), and [the neutral reconstruction](filter-strength-reconstruction.md). The independent [center-partition route](filter-partition-pressure.md) supplies the completed center transport and the zero-center packet. Their exact interfaces are combined below without identifying unrelated complements.

## Result

The above-gravity filtered coefficient is no longer an isolated contribution with an entirely unspecified opposite term. An actual nonnegative band inside its complement has the same evaluated rate and cancels it exponentially, at the original four charges and through every rank. A different complete center transport cancels the whole witness to a subgravity endpoint. Enlarging that endpoint by every low neutral insertion leaves a complete packet with rate below \(B/50\).

The original problem at

\[
\alpha_B=(1,B,B,0),\qquad
B\in\{1035/21296,544/3375\},
\tag{1}
\]

therefore reduces to a finite signed sum with neutral insertion order proportional to \(N^2\). Both its low-order complement and its entire high-order tail have explicit original-coefficient errors. Its retained signed rate is still unknown.

Strength continuation has a separate exact endpoint: the explicit full-support branch ends in a rank-independent coefficient array of zero rate. Its complete compensating remainder, rather than the continued local saddle, carries the original entropy. The charged saddle must leave the small-transverse region before strength \(B/11\), and the existing auxiliary Gaussian cycle encounters a growing sequence of mode walls near zero strength.

## One exact strength family

Fix the positive analytic witness moments \(z_m\), the decay radius \(\mathfrak q=e^{-1/(20M)}\), and sufficiently large fixed \(M\). Put \(n=N^2\), and use

\[
D_N(U,\psi)=\sum_{m\ge1}\frac{\mathfrak q^m}{m}
(p_m-Nz_me^{im\psi})(p_{-m}-Nz_me^{-im\psi}),
\]
\[
\Phi_{N,s}(U)=\int_0^{2\pi}e^{-sD_N(U,\psi)}\frac{d\psi}{2\pi},
\qquad
I_N(s;X)=\int_{SU(N)}\Phi_{N,s}(U)e^{S_N(X,U)}dU.
\tag{2}
\]

The full physical source is

\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m(p_mp_{-m}-1),
\qquad q=xuv/p.
\tag{3}
\]

On the unitary cycle, \(D_N\ge0\). At every finite rank, \(I_N(s;X)\) and all its original four-charge coefficients are entire in \(s\). Strength zero gives the original index: \(I_N(0)=I_N\).

For \(0<s<t\), define the complete band

\[
\Psi_N^{[s,t]}=\Phi_{N,s}-\Phi_{N,t},
\qquad
J_N^{[s,t]}=I_N(s)-I_N(t).
\]

It obeys

\[
\boxed{0\le\Psi_N^{[s,t]}\le1-\Phi_{N,t},}
\]
\[
\boxed{
I_N=I_N(t)+J_N^{[s,t]}+I_N^{\,1-\Phi_s}.}
\tag{4}
\]

Thus the evaluated band is an actual nonnegative part of the requested complement. No saddle, pole, or gauge configuration is singled out in its definition.

## Evaluated cancellation of a positive strength band

Let \(\mathfrak A_s\) be the actual signed filtered coefficient-window rate established in the tenth batch, including the gauge integral and all four fugacity periods. At sufficiently large strengths,

\[
\mathfrak A_s'
=\frac{\kappa_M}{s^2}+O_M(s^{-3}),
\qquad
\kappa_M=\frac{5152}{3315}B+O(M^{-1})>0.
\tag{5}
\]

This derivative follows from the exact analytic stationary value, not by differentiating an unproved finite-rank error. In particular, for every sufficiently large fixed \(s\),

\[
\boxed{
\Delta_s:=\mathfrak A_{2s}-\mathfrak A_s
=\frac{\kappa_M}{2s}+O_M(s^{-2})
\ge\frac{\kappa_M}{4s}>0.}
\tag{6}
\]

Writing \(j_N^{[s,2s]}=[X^a]J_N^{[s,2s]}\), the complete original-window rates satisfy

\[
\boxed{
s_-^{[s,2s]}(\alpha_B)=s_+^{[s,2s]}(\alpha_B)
=\mathfrak A_{2s}>S_B+B/40,}
\]
\[
\boxed{
s_\pm\bigl(c^{2s}+j^{[s,2s]};\alpha_B\bigr)
=\mathfrak A_s<\mathfrak A_{2s}.}
\tag{7}
\]

Here \(S_B\) is the fixed gravitational value from the problem. The coherent sum in (7) is exactly the weaker filtered array, not an approximation.

The cancellation also holds for actual individual coefficients through every rank. Put

\[
a_N=(N^2,\operatorname{round}(BN^2),
\operatorname{round}(BN^2),0),
\]

and choose \(\epsilon_N\in\{0,1\}\) so that
\(|c_N^{2s}(a_N+\epsilon_Ne_x)|\) is the larger of the two neighboring scalar coefficients. The complete conjugate-pair theorem makes that denominator nonzero for large \(N\), and

\[
\boxed{
\frac{j_N^{[s,2s]}(a_N+\epsilon_Ne_x)}
{c_N^{2s}(a_N+\epsilon_Ne_x)}
=-1+O_M\left(e^{-\kappa_MN^2/(8s)}\right).}
\tag{8}
\]

The full two-coefficient vector has the corresponding uniform norm estimate. It would be incorrect to assert (8) for a particular neighbor that can vanish through a conjugate cosine.

Any fixed finite ladder \(s_0<s_1<\cdots<s_J\) in the proved strong domain telescopes with every band retained. Its coherent sum is the evaluated endpoint \(I_N(s_0)\), and its exact final complement is \(1-\Phi_{N,s_0}\). No rank limit is interchanged with an unbounded-strength endpoint.

## Center completion to a subgravity endpoint

The independent center route keeps strength fixed and moves a different parameter. Let \(\Phi_N^1\) be the known centered filter and

\[
Q_N(U)=\sum_{m\ge1}\frac{a_m}{m}p_mp_{-m},
\qquad a_m=\Lambda\mathfrak q^m,
\qquad \Phi_N^0=e^{-Q_N}.
\tag{9}
\]

Center zero is **not** strength zero. The former is the nontrivial suppressing filter in (9); only strength zero in (2) is the unfiltered index.

The center family scales both center slots by a common entire parameter \(t\), without conjugating that parameter. Its complete transport current is

\[
\mathcal C_N=I_N^{\Phi^0}-I_N^{\Phi^1}
=-\int_0^1\partial_t I_N^{\Phi(t)}\,dt.
\tag{10}
\]

Both endpoint residues are retained in the equivalent closed center contour. The exact complement decomposes as

\[
\boxed{1-\Phi_N^1=(\Phi_N^0-\Phi_N^1)+(1-\Phi_N^0).}
\tag{11}
\]

The first term in (11) is signed and need not be nonnegative, unlike the strength band in (4).

On the common strict external torus

\[
|x|=|u|=|v|=r=e^{-1/(10M)},
\qquad |p|=|q|=r^{3/2},
\tag{12}
\]

a sufficiently large fixed \(\Lambda\) gives \(|f_m|\le a_m/2\) in every mode and every phase. Hence

\[
|I_N^{\Phi^0}(X)|\le
\exp\left(\sum_{m\ge1}\frac{|f_m(X)|}{m}\right),
\tag{13}
\]

independently of rank. Its original coefficient-window cap is

\[
h_{M,B}=\frac{1+2B}{10M}.
\tag{14}
\]

The completed center theorem consequently gives

\[
s_\pm(\mathcal C;\alpha_B)
=\mathfrak A_{M,\Lambda}>S_B+B/40,
\qquad
s_+(c^{\Phi^1}+c^{\mathcal C};\alpha_B)
\le h_{M,B}<S_B/2.
\tag{15}
\]

This is actual above-gravity cancellation to a subgravity current, with both gauge and original four-charge integrations completed. The residual in (11) remains essential.

## One finite neutral-insertion carrier

The zero-center residual can be reduced further without a hard gauge cutoff. Introduce the exact marker

\[
H_N(\zeta;X)=\int_{SU(N)}
e^{S_N(X,U)}e^{-(1-\zeta)Q_N(U)}dU
=\sum_{k\ge0}\zeta^k H_{N,k}(X).
\tag{16}
\]

Marker zero is \(I_N^{\Phi^0}\), and marker one is the original index. The coefficients are the entire neutral insertions

\[
H_{N,k}(X)=\int_{SU(N)}
e^{S_N-Q_N}\frac{Q_N^k}{k!}\,dU.
\tag{17}
\]

No physical source mode or physical charge is marked. Since \(0\le Q_N\le A_\Lambda N^2\), with
\(A_\Lambda=-\Lambda\log(1-\mathfrak q)\), the marker is entire at every finite rank.

The whole disk \(|\zeta|\le1/2\) obeys the rank-independent bound (13). For

\[
\eta=B/100,\qquad K_N=\lfloor\eta N^2\rfloor,
\]

the complete low packet therefore has local error rate

\[
h_{M,B}+\eta\log2<B/50,
\tag{18}
\]

after increasing the fixed \(M\) so that \(h_{M,B}<B/100\).

At the other end, the exact high-order multiplier is a Poisson upper tail. For \(\Theta>A_\Lambda\), it is bounded by

\[
\exp[-N^2J(\Theta\mid A_\Lambda)],
\qquad
J(\Theta\mid A_\Lambda)
=\Theta\log(\Theta/A_\Lambda)-\Theta+A_\Lambda.
\tag{19}
\]

The complete coefficient error is at most
\(R^{-a}\exp[N^2(C_R-J)]\), with \(C_R=\sum_m\sup|f_m|/m\) on (12). Thus its raw local rate can be made arbitrarily negative by choosing a sufficiently large fixed \(\Theta\). The full four-charge Gaussian error is also controlled, with the explicit additional term \(|\log R|_2^2/(4\kappa)\).

The exact retained current is the finite signed band

\[
\boxed{
\mathcal B_N(X)=
\sum_{\lfloor\eta N^2\rfloor<k\le\lceil\Theta N^2\rceil}
H_{N,k}(X).}
\tag{20}
\]

All three underlying unitary multipliers are nonnegative and sum to one. In particular the band contains its complete analytic transition region. The original local rates satisfy

\[
\boxed{
\max\{s_\pm(c;\alpha_B),B/50\}
=\max\{s_\pm(\mathcal B;\alpha_B),B/50\}.}
\tag{21}
\]

The equality test at gravity is therefore equivalent for the original index and (20). The retained band is unevaluated. Equations (18)–(21) do not assert equality of arbitrary rates below the discarded cap.

The full derivation and Gaussian tail bound are recorded in [filter-strength-reconstruction.md](filter-strength-reconstruction.md); the independent [center-partition parent](filter-partition-pressure.md) integrates this carrier with (10)–(15).

## Exact continuation of the explicit branch

The large-strength gauge formula has the explicit functions

\[
\mathcal H_{N,s}(X)=G_s(X)e^{N^2\mathcal P_s(X)},
\qquad
\mathcal R_{N,s}=I_N(s)-\mathcal H_{N,s}.
\tag{22}
\]

This defines the complete return \(\mathcal R\) wherever the explicit branch is holomorphic; it does not assert a small return at weaker strengths.

On the small-transverse positive-strength sector, the formal branch reaches

\[
G_0(X)=
e^{-\sum_{m\ge1}f_m(X)/m}
\prod_{m\ge1}(1-f_m(X))^{-1},
\qquad \mathcal P_0=0.
\tag{23}
\]

The full physical factorization of \(1-f_m\) gives an absolute graded coefficient bound

\[
\log\sum_a|[X^a]G_0|e^{-\delta j(a)}
\le\frac{10\zeta(3)}{\delta^2}
+\frac{13\zeta(2)}{6\delta},
\tag{24}
\]

where \(j(a)=2(a_1+a_2+a_3)+3a_4\). Hence the entire original coefficient array of \(G_0\) has \(e^{O(j^{2/3})}\) growth. Its local and complete fixed-strength four-charge Gaussian rates are zero.

For a fixed strong endpoint \(s_0\), exact finite-rank continuation gives

\[
\boxed{
I_N^{1-\Phi_{s_0}}
=G_0-\mathcal H_{N,s_0}
-\int_0^{s_0}\partial_s\mathcal R_{N,s}\,ds,}
\]
\[
\boxed{
I_N=G_0+
\left[\mathcal R_{N,s_0}
-\int_0^{s_0}\partial_s\mathcal R_{N,s}\,ds\right].}
\tag{25}
\]

Both identities hold in the original four-charge lattice. The bracket is the complete actual current \(I_N-G_0\), and it has exactly the original local and fixed-strength Gaussian rates. The large explicit branch and its coherent derivative current cancel to a zero-rate array; the unknown integrated return must not be discarded.

## Where continuation still fails

Absence of a positive-strength denominator zero does not preserve the charged saddle or the auxiliary cycle. With all four transverse physical magnitudes at most \(3/10\), the full sector estimate gives

\[
\boxed{
|D_u\mathcal P_s|,\ |D_v\mathcal P_s|,\ |D_p\mathcal P_s|<11s,}
\tag{26}
\]

uniformly even as the scalar radius tends to one. Thus the target with electric response \(B>0\) cannot continue in that region at strengths \(s\le B/11\). On every fixed strict compact set, all physical responses are \(O(s^2)\).

At the all-positive external point, the Fourier Gaussian coefficient \(b_m=s\mathfrak q^m-f_m\) vanishes at infinitely many positive strengths accumulating at zero. These are auxiliary cycle walls, not poles of the finite-rank index. The number of modes needing a changed contour grows as strength decreases. Off-axis singularities of \(\mathcal H_{N,s}\) likewise have exact compensating principal parts in \(\mathcal R_{N,s}\), since the finite-rank filtered integral is entire in strength.

There is also an exact reconstruction-cost obstruction. At an SU clock matrix, the witness distance is at least \(N^2\mathfrak q w\). Any gauge-independent finite-variation combination of filters with \(\operatorname{Re}s\ge s_0>0\) that approximates the identity there with error at most \(\varepsilon<1\) must have

\[
\|\mu_N\|_{\rm TV}
\ge(1-\varepsilon)e^{s_0\mathfrak q wN^2}.
\tag{27}
\]

Subextensive neutral insertion order also fails to reconstruct that identity. Conversely, (19) gives a sufficient macroscopic reconstruction with controlled original-charge error. The known fixed-strength \(O(e^{-cN})\) relative asymptotic cannot simply be differentiated \(O(N^2)\) times without new error control.

## Moderate-strength scope

The first-mode algebra at the rational witness gives a possible moderate interval. If
\(F_1=f_1-1=(128-240i)/169\), then

\[
\operatorname{Re}(a_1-f_1)>0,
\qquad
\operatorname{Re}\frac{a_1F_1}{a_1-F_1}<0
\]

hold together precisely when

\[
\frac{297}{169}<a_1<\frac{578}{169}.
\tag{28}
\]

This does not extend the strong-filter theorem. The global conditional source and its auxiliary field current still require estimates.

Moreover, that pair of criteria cannot hold on the entire original phase torus. Write \(F_1=e+ib\), with \(e>0\). They require

\[
a_1>1+e,\qquad a_1<e+\frac{b^2}{e},
\]

so necessarily \(b^2>e\). A physical phase family near the unit scalar root violates this strictly. At the scalar boundary, take

\[
u=v=-it,\quad
\omega=\frac{\lambda+i}{\lambda-i},\quad
x=\omega^2,\quad p=q=-i\omega t,
\qquad
\frac14\le t\le\frac3{10},\quad\lambda=\frac1{100}.
\]

Its exact first-mode difference is

\[
F_1(\lambda)
=\frac{4i\lambda(1+it)^2}
{\{\lambda-t+i(\lambda t-1)\}^2}.
\tag{29}
\]

For \(0<\lambda\le1/100\), direct differentiation gives \(\operatorname{Re}F_1'(0)=4\sin(4\arctan t)>3\). The denominator in (29) has magnitude at least \(\sqrt{1+t^2}(1-\lambda)\), so

\[
|F_1''|\le\frac{16}{(1-\lambda)^3}
+\frac{24\lambda}{(1-\lambda)^4}<18,
\qquad
|F_1|\le\frac{4\lambda}{(1-\lambda)^2}<5\lambda.
\]

Hence

\[
e>\frac{29}{10}\lambda>25\lambda^2>b^2.
\tag{30}
\]

These strict inequalities persist at the actual interior scalar radius and the \(O(M^{-1})\) transverse-radius adjustments for sufficiently large \(M\). Thus the coercive-Fourier/negative-center-precision criterion cannot be global, even if the positive first-mode strength is selected pointwise.

The violating family lies near the unit scalar root. This does not exclude a compatible phase-patched original-current estimate. A moderate-strength amplitude on an open neighborhood of the rational witness is in fact completed below, with its narrower scope explicit.

## Completed moderate center disk

The new [moderate-filter theorem](moderate-filter-amplitude.md) proves a changed-estimate specialization of the independent small-linear-source result. It fixes \(a_1=2\), keeps the higher filter modes strong, and centers only the first moment at a sufficiently small complex \(z\). It does not extrapolate the large-strength theorem.

At the rational reference,

\[
b_1=2-f_1=\frac{41+240i}{169},\qquad
\operatorname{Re}(1/b_1)=\frac{6929}{59281}>\frac19,
\]
\[
K_1(X)=\frac{2(f_1(X)-1)}{3-f_1(X)},\qquad
K_1(X_0)=-\frac{1024+2704i}{1695}.
\tag{31}
\]

Choose an actual strict physical neighborhood near \(X_M^+\), with \(\operatorname{Re}K_1\le-1/2\), and a fixed nonzero center radius \(r_0\). Direct first-mode covariance bounds and the completed auxiliary annulus theorem give the entire signed amplitude

\[
\boxed{
I_N^{\Phi_z}(X)
=G_a(X)e^{N^2K_1(X)|z|^2}
\{1+O(e^{-cN})\},\qquad |z|\le r_0.}
\tag{32}
\]

Here \(G_a=e^{-\sum f_m/m}\prod_m(1+a_m-f_m)^{-1}\) retains every physical mode, filter-tail factor, and SU term. The small center controls the Gaussian shift cost while the moderate covariance remains fixed; central, annular, exterior, and infinite-tail fields are all included.

For a fixed \(0<R\le r_0\), integrate the whole center disk with normalization \(2N^2/\pi\). Its actual signed current satisfies

\[
\boxed{
J_N^R(X)
=-\frac{2G_a(X)}{K_1(X)}
\{1+O(e^{-c'N})\},}
\tag{33}
\]

and has zero raw quadratic pressure. A complete fixed annulus \(R_1\le|z|\le R_2\le r_0\) has the evaluated negative rate \(R_1^2\operatorname{Re}K_1\le-R_1^2/2\). These are full center packets, not selected radial endpoint terms.

The complete first-mode center plane resolves only the higher-mode tail-filtered current. The outside-disk center current and the higher-filter-tail complement both remain explicitly in the original index. Equation (32) is proved on this strict external neighborhood, not on the complete four-fugacity torus; no new original four-charge coefficient bound is inferred from it.

## Remaining original current

The strength band, center completion, and neutral-insertion packet are complete signed objects. They explicitly demonstrate that the already evaluated above-gravity filtered contribution can be cancelled by terms lying inside its exact complement. They do not evaluate the final current in (20) or the equivalent full return in (25).

No original scalar pole was crossed in these identities. All source and SU terms remain. A future deformation of the retained current must still include every pole/contact term and all external phase competitors. The independent contact hierarchy and its [finite-head zero-center filter](extensive-defect-filter.md) use a different exact decomposition; no intersection with (20) is assumed.

The all-mode filter and neutral insertions in (20) are holomorphic on their common gauge annulus. Their continuation can introduce additional logarithmic or branch divisors beyond that annulus. No transport through those auxiliary divisors, or through the original contact hierarchy with this filter inserted, is supplied by the unitary-cycle identities above.

The remaining target is now a finite, macroscopic, gauge-neutral insertion band or an equivalent completed weak-strength/center-boundary current. Its coherent original four-charge sum, rather than the known strong filtered saddle, must be controlled to decide the entropy proposition.
