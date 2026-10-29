# Completed cancellation at the maximizing fifth root

Date: 2026-10-28. Thirteenth analytic batch, starting at `5ef911a`. Status: two entire signed returns have evaluated nonzero amplitudes at the excluded maximizing phase. Their complete cancellation produces one original coefficient carrier whose explicit reference has zero added-one quadratic pressure at every fixed original target. The original local and complete Gaussian pressures are therefore preserved exactly. A fixed inward interval also controls the whole scalar-normal maximum with no positive prefactor threshold. **The retained signed rate is still unknown. No original-index equality region or counterexample is established.** New derivations await independent review.

The new result concerns the maximizing phase itself. It does not add another easy phase cube. The [signed-amplitude companion](../tmp/maximizing-signed-amplitude.md) evaluates the whole Toeplitz-minus-Szegő return on one convergent all-mode Gaussian cycle. The [native-return companion](../tmp/maximizing-native-return.md) cancels its complete scalar counterpart and bounds the same finite reference on every fixed strict transverse torus. The [normal-transfer companion](../tmp/maximizing-normal-transfer.md) then propagates a signed estimate from a short inward radial interval to the entire normal contour, retaining every normal order.

The full [entry](../ENTRY.md) and [twelfth continuation](../output/twelfth-continuation.md) were reread. The complete cap below \(7/4\), the common normal disk, and the native inverse-kernel identity are inherited inputs from [unstable-root-regular.md](unstable-root-regular.md) and its companions. The old-unit pin remains `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. No old record, report, or repository instruction is modified; no unchanged proof or numerical scan is repeated. The Markdown style skill is applied.

## Maximizing source and complete return

Keep the original four independent fugacities and every physical mode:

\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]

At the excluded maximum put

\[
\zeta=e^{2\pi i/5},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad t_*=e^{-\beta},
\]
\[
x=\zeta e^{-\delta},\qquad
p=t_*e^{-i\pi/5},\qquad
u=v=\zeta^2p,\qquad q=e^{-\delta}p.
\tag{2}
\]

The scalar normal approach remains physical for every \(\delta>0\). Write \(\Gamma=\sum_mf_m/m\) and \(G=\sum_mg_m/m\).

The first Gaussian plane can be rotated by the fixed phase \(\gamma_1=e^{i\pi/3}\), while \(\gamma_m=1\) for every \(m\ge2\). The companion proves the strict complete first-mode precision

\[
\operatorname{Re}\{e^{i\pi/3}(1-f_1)\}>\frac35
\tag{3}
\]

for sufficiently small inward \(\delta\). Every higher precision has positive real part. The potentially critical resonant modes are retained exactly:

\[
1-f_{5k}
=\frac{(1-e^{-5k\delta})(1-p^{5k})}
{1-e^{-5k\delta}p^{5k}}.
\tag{4}
\]

Their small precisions are not replaced by a fixed positive margin.

Let \(T_N\) denote the complete linear-source Haar Toeplitz integral, and \(S\) its exact quadratic Szegő expression. On the final normalized complex Gaussian cycle, both are integrable with every mode present. The complete decomposition is

\[
\boxed{
I_N=G_0+\mathcal C_N,
\qquad
G_0=e^{-\Gamma}\prod_{m\ge1}(1-f_m)^{-1},
\qquad
\mathcal C_N=e^{-\Gamma}\mathbb E_\gamma(T_N-S).
}
\tag{5}
\]

Only the full finite-rank Toeplitz integral is transported from the original plane; its end caps vanish. The quadratic expression is introduced directly on the final convergent cycle. It is not rotated through a divergent Gaussian wall. Equation (5) includes the whole field domain and its complete tail, rather than a central-field approximation.

## Evaluated nonzero amplitude at finite normal scale

The physical balance factorizes the reference exactly. Define

\[
\boxed{
A(x,u,v,p)=e^{-G(x)}
\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty}.
}
\tag{6}
\]

Then \(A\) is analytic and nonzero near the scalar root in the strict transverse chamber, and

\[
\boxed{G_0=A\frac{1-x}{(x;x)_\infty}.}
\tag{7}
\]

The full fifth-root product has the asymptotic

\[
(x;x)_\infty
=e^{-i\pi/5}\sqrt{\frac{2\pi}{5\delta}}
\exp\left[-\frac{\pi^2}{150\delta}\right]
\{1+O(\delta)\}.
\tag{8}
\]

Consequently, if \(\delta=\tau/N^2\) with fixed \(\tau>0\), then

\[
G_0=
A(\zeta)(1-\zeta)e^{i\pi/5}
\sqrt{\frac{5\tau}{2\pi}}\,N^{-1}
\exp\left[\frac{\pi^2}{150\tau}N^2\right]
\{1+O(N^{-2})\}.
\tag{9}
\]

The nonzero amplitude and its phase are therefore explicit. Put \(A_\tau=\pi^2/(150\tau)\). Combining (5) with the inherited **complete** maximizing-phase cap \(<7/4\) proves

\[
\boxed{
\mathcal C_N=-G_0
\left\{1+O\!\left(e^{-(A_\tau-7/4)N^2+o(N^2)}\right)\right\},
\qquad A_\tau>7/4.
}
\tag{10}
\]

This is an evaluated amplitude of the entire signed return, through every integer rank. It is not a selected saddle or an inference that the original index equals its quadratic reference.

For the concrete choice \(\tau=1/50\), the return has rate \(\pi^2/3\) and leading amplitude

\[
-\frac{A(\zeta)(1-\zeta)e^{i\pi/5}}{N\sqrt{20\pi}}
e^{\pi^2N^2/3}.
\tag{11}
\]

The reference and complete return cancel to an exponentially small relative error. Their large rate exceeds both the required canonical allowance \(3\beta/2\) and the complete upper cap; neither may be kept as the original amplitude by itself.

## A second completed return removes the infinite factor

The pure scalar source has the exact finite-rank index and quadratic reference

\[
I_N^{\rm sc}=\frac1{D_N(x)},\qquad
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
G_0^{\rm sc}=\frac{1-x}{(x;x)_\infty}.
\tag{12}
\]

Its whole return \(\mathcal C_N^{\rm sc}=I_N^{\rm sc}-G_0^{\rm sc}\) is also a complete Toeplitz-minus-Szegő integral on the same final convergent Gaussian cycle. Since \(G_0=AG_0^{\rm sc}\), the exact paired return is

\[
\boxed{
U_N=\mathcal C_N-A\mathcal C_N^{\rm sc}
=I_N-\frac{A}{D_N}.
}
\tag{13}
\]

At the finite normal scale of (9), the second completed return satisfies

\[
A\mathcal C_N^{\rm sc}
=-G_0\left\{1+O\!\left(e^{-A_\tau N^2+o(N^2)}\right)\right\}.
\tag{14}
\]

Thus both entire returns have the same evaluated large amplitude, and (13) cancels it before estimating the retained current. The factor \(\pi^2/(150\tau)\) has been cancelled by another complete signed object; it has not been discarded as a normalization error.

The finite reference \(A/D_N\) has only \(O(N\log N)\) logarithmic size at every fixed \(\tau>0\). Hence

\[
\boxed{
\frac1{N^2}\log(1+|I_N|)
-\frac1{N^2}\log(1+|U_N|)\longrightarrow0
}
\tag{15}
\]

on those radial sequences, without a positive clipping threshold. This does not evaluate the common rate.

The corresponding original pole-cleared function is particularly simple:

\[
\boxed{D_NU_N=P_N-A,\qquad P_N=D_NI_N.}
\tag{16}
\]

Both terms on the right are analytic on the full established normal disk. Separate infinite-product Szegő terms need no continuation through the unit circle. All normal orders remain in (16).

## A global original coefficient carrier

The explicit reference is controlled on the whole original fugacity torus, including every phase:

\[
|x|=e^{-N^{-3}},\qquad |u|=|v|=|p|=t_*,
\qquad q=xuv/p.
\tag{17}
\]

The complete regular source in (6) is uniformly geometrically summable, and all transverse products stay strictly inside the unit disk. Therefore \(A\) is uniformly bounded, while

\[
\sup_{(17)}|D_N^{-1}|
\le\prod_{j=2}^N(1-e^{-jN^{-3}})^{-1}
=e^{O(N\log N)}.
\tag{18}
\]

Let \(b_N(a)\) be the original four-charge coefficient array of \(A/D_N\). For every charge,

\[
|b_N(a)|\le
\exp\!\left[O(N\log N)+N^{-3}a_1
+\beta(a_2+a_3+a_4)\right].
\tag{19}
\]

At \(\alpha_B=(5,3,3,0)\), with \(S_B=15\beta/2\), this gives the complete local and Gaussian reference caps

\[
\boxed{
\text{local cap}\le6\beta<S_B-\frac65,
}
\tag{20}
\]

\[
\boxed{
\text{full Gaussian cap}\le6\beta+\frac{3\beta^2}{4\kappa}
<S_B-\frac7{10},\qquad \kappa\ge1.
}
\tag{21}
\]

Every original charge tail is included, and the rank limit precedes the shrinking window. The scalar Cauchy slope has vanishing quadratic cost. These are bounds for the entire reference array, including all scalar roots and the scalar analytic contribution of \(A\).

These explicit benchmark margins can be strengthened to a zero-pressure theorem for the same reference array. Replace \(\beta\) in (17) by any fixed transverse decay \(b>0\). The all-mode bound for \(A\) still holds; its constant may depend on \(b\), but not on rank or phase. Therefore, for every fixed original target \(\alpha\), with \(H(\alpha)=\alpha_2+\alpha_3+\alpha_4\),

\[
\text{local reference cap}\le[bH(\alpha)]_+,
\qquad
\text{Gaussian reference cap}\le
\left[bH(\alpha)+\frac{3b^2}{4\kappa}\right]_+.
\tag{21a}
\]

The same fixed coefficient array is being estimated at different legal Cauchy radii. First take the all-rank limit, at each fixed original window or fixed \(\kappa>0\), and only then let \(b\downarrow0\). No rank-dependent radius with uncontrolled constants is introduced. Since the added-one rates are nonnegative,

\[
\boxed{
\text{every fixed-target local reference pressure}=0,
\qquad
\text{every fixed-}\kappa\text{ complete Gaussian reference pressure}=0.
}
\tag{21b}
\]

This includes all original charge tails. Thus

\[
\boxed{c_N=c_N^{U}+b_N}
\tag{22}
\]

is one exact full original decomposition with a zero-pressure error. Both lower and upper original local pressures of \(c_N\) equal those of \(c_N^U\), at every fixed target; the same holds for every fixed-strength complete Gaussian pressure. Indeed the difference of their normalized added-one logarithms is bounded by the reference's normalized added-one logarithm, which tends to zero at each fixed window or localization strength. No transverse phase, other scalar root, polynomial term, or derivative background has been removed from \(U_N\).

## Complete native kernel after the cancellation

Let \(\mathscr R_{N,1}\) be the actual source-averaged canonical regular factor, with the source-independent connected pole \(\operatorname{Li}_2(-a^5)/(5h)\) removed. Put

\[
B_h=\prod_{m\ge1}(1-h_m)^{-1}=e^G A.
\tag{23}
\]

The paired current has the exact canonical regular factor

\[
\boxed{
\mathscr R_{N,1}^{\rm ren}
=\mathscr R_{N,1}-B_h\mathscr R_N^{\rm free},
}
\tag{24}
\]

where

\[
\mathscr R_N^{\rm free}
=e^{-\operatorname{Li}_2(-a^5)/(5h)}
\prod_{k\ge1}(1+ax^{-k})^{-1}
\pmod{a^{N+1}}.
\tag{25}
\]

The exterior product in (25) is read canonically through degree \(N\), then its pole-cleared coefficients continue to the common normal disk. Their maximum through rank \(N\) is \(e^{O(N)}\): after the connected pole is removed, the degree-\(\ell\) logarithmic coefficient is uniformly \(O(1/\ell)\), so Cauchy extraction on \(|a|=1/2\) suffices. The subtraction therefore has zero added-one quadratic coefficient-array cost.

The first term in (24) is still the full native inverse Schur-complement determinant from the preceding batch. Its complete dressed Hardy return, all scalar strings, and the full physical source remain. Canonical extraction precedes its Gaussian average. Equation (24) subtracts a completely evaluated scalar reference from that same completed object; it does not replace its return by the free determinant.

## A fixed radial interval controls every normal order

The normal-transfer companion proves a useful sharp consequence of (16). Fix \(T,\tau>0\). For any actual rank \(n\le N\), define

\[
M_{n,N}(T)=\sup_{|\varepsilon|\le T/N^2}
\log(1+|P_n(\varepsilon)|),\qquad
\varepsilon=\log(x/\zeta),
\]
\[
V_{n,N}(\tau)=
\sup_{\tau/N^2\le\delta\le2\tau/N^2}
\log(1+|U_n(\zeta e^{-\delta})|).
\tag{26}
\]

Then, through every integer rank,

\[
\boxed{
\sup_{n\le N}|M_{n,N}(T)-V_{n,N}(\tau)|
=O_{T,\tau}\!\left(\frac{N^2}{\log N}+N\log N\right)
=o(N^2).
}
\tag{27}
\]

This is a full normal-maximum pressure identity, valid even at \(\tau=1/50\), where the two unpaired returns have rate \(\pi^2/3\). No clipping at that positive rate remains after (13).

The proof uses the existing rough \(O(N^2)\) bound on the pole-cleared disk of radius \(c/N\). The Green function of the short radial slit \([-2\tau/N^2,-\tau/N^2]\) bounds the outer-boundary harmonic measure by \(O(1/\log N)\) on the useful normal circle. The two-constants principle gives one direction of (27); the three-circle inequality gives the other. The propagated analytic function is \(P_n-A\), rather than either separately divergent Szegő term.

The finite canonical convolution and the scalar normalization have only \(O(N\log N)\) cost on this normal circle. Therefore the complete regular coefficient-array norm in (24), maximized over \(n\le N\), has exactly the lower and upper pressures of \(\max_{n\le N}V_{n,N}(\tau)\).

For the entire selected-root functional at scalar charge \(L\), one obtains

\[
\boxed{
\log\left(1+\left|
-\operatorname{Res}_{x=\zeta}
\{x^{-L-1}I_N(x)\,dx\}\right|\right)
\le V_{N,N}(\tau)
+O_{T,\tau}\!\left(\frac{N^2}{\log N}+N\log N\right)
+\frac{C_T|L|}{N^2}.
}
\tag{28}
\]

Every required Laurent coefficient and normal jet is assembled before (28). It includes all scalar charge tails. No principal-part lower bound follows: the full normal function also contains holomorphic information that can cancel under residue projection. The exact original decomposition (22), rather than a separately continued infinite product, remains the coefficient carrier.

## Remaining signed rate

The original ordinary-dual prefactor still has rate \(-\pi^2/(150\tau)\) on the inward finite-normal sequence. The Baxter comparison is unchanged. The absence of that clipping threshold in (15) and (27) comes from the evaluated paired-return cancellation (13), with the same infinite-product cost retained throughout.

The current \(U_N\) now has three compatible complete descriptions: the difference of two evaluated large returns, the original index with a globally zero-pressure finite reference removed, and the native regular-factor difference (24). A signed estimate on any fixed short radial interval in (26) would control its entire normal upper problem. Its actual rate at the maximizing phase remains unknown, as does the coherent original coefficient rate of (22).

This batch establishes complete signed cancellation and a sharper full-normal carrier. It does not establish the desired \(3\beta/2\) canonical allowance, a benchmark coefficient lower bound, a matching full-index upper bound, an original equality region, or a counterexample.
