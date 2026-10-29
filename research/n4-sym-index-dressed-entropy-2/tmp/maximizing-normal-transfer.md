# Signed radial return and the whole normal contour

Date: 2026-10-28. Thirteenth analytic batch, starting at `5ef911a`. Status: an exact quadratic-pressure transfer from a complete signed radial return to the whole scalar-normal maximum, together with an upper bound for every normal jet assembled into the entire fifth-root principal part. After the complete scalar-return cancellation below, even a fixed finite-normal radial interval suffices, with no positive clipping threshold. **The retained signed return pressure is not evaluated. No principal-part lower bound or original coefficient entropy is inferred.** New derivations await independent review.

The full unit [entry](../ENTRY.md) and [twelfth continuation](../output/twelfth-continuation.md) were reread. The common pole-cleared disk and rough complete-source bound come from [root-normal-resummation.md](../work/root-normal-resummation.md). The maximizing-phase complete upper cap comes from [unstable-root-regular.md](../work/unstable-root-regular.md). The source boundary retains old-unit pin `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. No old proof or certificate is rerun, and no parameter scan, shared-report edit, commit, or independent review is performed. The Markdown style skill is applied.

The point of the transfer is its order. A signed estimate is used only on a physical inward interval. The original finite-rank function is then pole-cleared and propagated holomorphically. A separate infinite-product reference or its compensating return is never presumed to continue across the scalar root.

## Original complete normal function

Keep

\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]

Let \(\zeta=e^{2\pi i/5}\), \(\varepsilon=\log(x/\zeta)\), and \(h=x^5-1\). The original SU normalization is

\[
P_n(x)=D_n(x)I_n(x),\qquad
D_n(x)=\prod_{j=2}^n(1-x^j),
\tag{2}
\]

with the established algebraic conventions at ranks zero and one. On a fixed compact strict transverse set, the complete theorem gives constants \(c,C>0\) such that, for every \(n\le N\),

\[
P_n\text{ is holomorphic on }|\varepsilon|\le2c/N,
\qquad
\log(1+|P_n|)\le CN^2+O(N\log N).
\tag{3}
\]

This bound already includes the full derivative source, every string, the Hardy return, and the original SU subtraction. The constant in (3) is not assumed sharp.

For fixed \(T>0\), define the actual complete normal maximum

\[
M_{n,N}(T)=
\sup_{|\varepsilon|\le T/N^2}\log(1+|P_n(\varepsilon)|).
\tag{4}
\]

No source selection or restriction of normal order is made in (4).

## A short inward interval suffices

Take a positive sequence \(\tau_N\) and put

\[
a_N=\frac{\tau_N}{N^2},\qquad R_N=\frac cN,
\qquad
\mathcal S_N=[-2a_N,-a_N],
\tag{5}
\]

with \(\tau_N\ge2T\) and \(\tau_N=o(N)\). This is an inward physical scalar interval. Let

\[
B_{n,N}=\sup_{\varepsilon\in\mathcal S_N}
\log(1+|P_n(\varepsilon)|).
\tag{6}
\]

The following bound is uniform in \(n\le N\):

\[
\boxed{
M_{n,N}(T)
\le B_{n,N}
+\frac{C_1N^2}{\log(cN/\tau_N)}+O(N\log N).
}
\tag{7}
\]

In particular, there is no need to establish the improved boundary estimate on a vertical scalar phase strip.

Here is an explicit harmonic barrier. For the segment \([-2a,-a]\), set

\[
w(z)=2z/a+3,
\qquad
g_a(z)=\log\left|w(z)+\sqrt{w(z)^2-1}\right|,
\tag{8}
\]

where the square root is chosen so that its sum with \(w\) is asymptotic to \(2w\) at infinity. The function \(g_a\) is harmonic and positive off the segment, continuous with value zero on it. On \(|z|\le a/2\),

\[
g_a(z)\le\log(4+\sqrt{17})<\log9.
\tag{9}
\]

On \(|z|=R\), with \(R/a\ge3\), it obeys

\[
g_a(z)\ge\log(R/a).
\tag{10}
\]

To see the latter, write \(\Phi=w+\sqrt{w^2-1}\). Since \(|\Phi|>1\) and \(w=(\Phi+\Phi^{-1})/2\), one has \(|\Phi|\ge|w|\ge2R/a-3\ge R/a\).

The harmonic measure \(\omega_N\) of the outer circle in the slit disk \(\{|z|<R_N\}\setminus\mathcal S_N\) is consequently at most \(g_{a_N}(z)/\log(R_N/a_N)\). At every point in (4),

\[
\omega_N\le\frac{\log9}{\log(cN/\tau_N)}.
\tag{11}
\]

Apply the two-constants principle to \(\log(1+|P_n|)\), using (6) on the slit and (3) on the outer circle. This proves (7). The endpoints of the slit cause no issue: (8) is the explicit continuous Green barrier, and the subharmonic comparison follows by ordinary exhaustion.

There is a useful reverse comparison. The maximum of \(\log(1+|P_n|)\) on concentric circles is convex in the logarithm of the radius. Since the segment in (6) lies inside \(|z|\le2a_N\), the three-circle inequality gives

\[
\boxed{
B_{n,N}
\le M_{n,N}(T)
+C_2N^2\frac{\log(2\tau_N/T)}{\log(cN/T)}
+O(N\log N).
}
\tag{12}
\]

The positive rough outer allowance is used only with the displayed small weight. Equations (7) and (12) retain the full finite-rank holomorphic function, rather than estimating its jets individually.

If

\[
\boxed{\tau_N\longrightarrow\infty,
\qquad \log\tau_N=o(\log N),}
\tag{13}
\]

then

\[
\boxed{
\sup_{n\le N}\frac{|M_{n,N}(T)-B_{n,N}|}{N^2}
\longrightarrow0.
}
\tag{14}
\]

The same conclusion holds after taking the maximum over all canonical ranks \(n\le N\). The choice \(\tau_N=\log(N+e)\) is convenient and will be used below. Different fixed positive normal radii \(T\) have the same upper and lower quadratic pressures, by the same three-circle estimate.

## A complete signed return on the radial interval

At the excluded maximizing transverse point,

\[
\beta=\frac\pi{\sqrt{15}},\qquad t_*=e^{-\beta},
\qquad p=t_*e^{-i\pi/5},\qquad u=v=\zeta^2p,
\tag{15}
\]

the [signed-amplitude companion](maximizing-signed-amplitude.md) constructs one convergent complete Gaussian cycle for the original Haar integral and its quadratic Szegő branch. It retains every physical mode. Define that branch by

\[
G_0(x)=e^{-\sum_mf_m/m}\prod_{m\ge1}(1-f_m)^{-1}
=\frac{H(x)}{(x;x)_\infty},
\tag{16}
\]

where the exact analytic factor is

\[
H(x)=(1-x)e^{-G(x)}
\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty},
\qquad G(x)=\sum_mg_m(x)/m.
\tag{17}
\]

The factor \(H\) is analytic and nonzero near the fifth root in the strict transverse chamber. The entire signed return is

\[
\mathcal E_n(x)=I_n(x)-G_0(x).
\tag{18}
\]

Its full-field construction is in the companion; it is not a small-field truncation. The following propagation would also apply to any other complete exact subtraction with the same explicit radial reference bound.

The scalar product in (16) has the retained asymptotic

\[
(x;x)_\infty
=e^{-i\pi/5}\sqrt{\frac{2\pi}{5\delta}}
\exp\left[-\frac{\pi^2}{150\delta}\right]
\{1+O(\delta)\},
\qquad x=\zeta e^{-\delta}.
\tag{19}
\]

Consequently, uniformly for \(\delta\in[a_N,2a_N]\),

\[
\sup\log(1+|G_0|)
\le\frac{\pi^2}{150\tau_N}N^2+O(\log N+|\log\tau_N|).
\tag{20}
\]

The exact constant is not absorbed into an unspecified normalization. At fixed \(\tau\), it is a genuine quadratic cost.

On the same radial interval, the finite scalar normalization in (2) has two-sided logarithmic cost \(O(N\log N)\), uniformly for \(n\le N\). For nonresonant factors this follows from the fixed fifth-root gap. For resonant factors use \(1-e^{-5j\delta}\asymp j\delta\), uniformly because \(N\delta\to0\). There are at most \(N/5\) such factors. Thus define

\[
E_{n,N}=\sup_{\delta\in[a_N,2a_N]}
\log(1+|\mathcal E_n(\zeta e^{-\delta})|).
\tag{21}
\]

The two exact triangle inequalities from (18) give

\[
\boxed{
|B_{n,N}-E_{n,N}|
\le\frac{\pi^2}{150\tau_N}N^2+O(N\log N).
}
\tag{22}
\]

In particular, no lower bound or nonvanishing for \(I_n\) is needed.

Combining (7), (12), and (22), and choosing \(\tau_N=\log(N+e)\), proves the complete transfer

\[
\boxed{
\sup_{n\le N}|M_{n,N}(T)-E_{n,N}|
=O\!\left(\frac{N^2\log\log(N+e^e)}{\log(N+e)}
+N\log N\right)=o(N^2).
}
\tag{23}
\]

Thus the lower and upper added-one pressures of the full normal maximum at rank \(N\) are exactly those of the complete signed radial-return maximum in (21). The same statement holds for the maximum over all canonical ranks. This is an equality of these specified maximum pressures; it is not an evaluated value for either side.

For a fixed \(\tau>0\), the same reasoning retains a clipped comparison at \(A_\tau=\pi^2/(150\tau)\). It would be false to remove that threshold merely because the ordinary dual index has zero added-one pressure. In particular, when \(A_\tau>7/4\), the signed-amplitude companion evaluates \(\mathcal E_N\) with rate \(A_\tau\), while the complete original bound remains below \(7/4\); the reference and return cancel. Only the growth in (13) removes the reference cost in (23).

The reference \(G_0\) contains infinitely many scalar poles accumulating on the unit circle. Neither \(G_0\) nor \(\mathcal E_n\) is asserted to be a meromorphic function on the full normal disk. The analytic function propagated in (7) is the original completed \(P_n\). Equation (22) is used on the inward slit first; (23) does not put the separate return or the infinite product inside a principal-part contour.

## Actual regular coefficient array

The original complete factorization is

\[
\sum_{n=0}^N a^nJ_n(x)
=e^{A_1(a)/h}\mathscr R_{N,1}(a,h)
\pmod{a^{N+1}},
\qquad A_1(a)=\frac15\operatorname{Li}_2(-a^5),
\tag{24}
\]

with

\[
P_n=(x;x)_n e^{-G}x^{-n(n-1)/2}J_n.
\tag{25}
\]

On \(|h|=T/N^2\), both the scalar normalization in (25) and its inverse have logarithmic cost \(O(N\log N)\), uniformly in \(n\le N\). For the finite canonical convolution, take \(|a|=N^{-1/5}\). Both \(e^{A_1/h}\) and its inverse then have modulus at most \(e^{O_T(N)}\). Every coefficient through degree \(N\) in either finite convolution costs at most \(e^{O_T(N\log N)}\).

The two coefficient arrays are therefore comparable in both directions, after taking their maxima over \(n\le N\). Maximum modulus restores the interior of the normal disk. Since \(h=5\varepsilon+O(\varepsilon^2)\), the harmless change of fixed normal radius is covered by (12). With

\[
\mathfrak M_N(T)=
\max_{0\le n\le N}\sup_{|h|\le T/N^2}
\log\left(1+|[a^n]\mathscr R_{N,1}(a,h)|\right),
\tag{26}
\]

equation (23) yields

\[
\boxed{
\mathfrak M_N(T)-\max_{0\le n\le N}E_{n,N}=o(N^2).
}
\tag{27}
\]

This is the actual complete \(\lambda=1\) regular factor, including the full native inverse kernel and both Hardy crossings. Canonical extraction still precedes its defining Gaussian average. Equation (27) concerns the whole coefficient array norm; individual canonical coefficients are not declared to have identical pressures under an oscillatory convolution.

## Entire principal part

For every scalar integer charge \(L\), the complete selected-root functional is

\[
\mathcal P_{N,\zeta}(L;u,v,p)
=-\operatorname{Res}_{x=\zeta}
\bigl[x^{-L-1}I_N(x,u,v,p)\,dx\bigr].
\tag{28}
\]

A single circle \(|h|=T/N^2\) includes every required Laurent coefficient and every normal order. The exact finite denominator and inverse monomial give

\[
\boxed{
\log(1+|\mathcal P_{N,\zeta}(L)|)
\le E_{N,N}
+O\!\left(\frac{N^2\log\log(N+e^e)}{\log(N+e)}
+N\log N\right)
+\frac{C_T|L|}{N^2}.
}
\tag{29}
\]

Thus a sharp uniform signed radial-return upper cap would transfer to the entire principal part with no additional quadratic allowance. This includes all scalar charge tails and every compact binomial filter on a quadratic charge window. The ordinary three transverse Cauchy costs can then be applied exactly as in the preceding complete-root theorem, on whatever transverse region supports the uniform return estimate.

There is no converse lower bound for the principal part in (29). The original normal function also contains the locally holomorphic contribution of the original index after scalar normalization. Its high normal orders may carry pressure that does not survive the residue projection. The other roots and polynomial contribution remain in the exact original coefficient formula. Equations (23) and (27) therefore must not be promoted to a coefficient-window equality.

## Remaining conditional input

The interval needed for a future signed theorem can now be chosen concretely:

\[
\boxed{
x=\zeta e^{-\delta},\qquad
\frac{\log(N+e)}{N^2}\le\delta
\le\frac{2\log(N+e)}{N^2}.
}
\tag{30}
\]

A complete estimate of the actual return (18) on (30), at the maximizing transverse point or on a stated independent-phase neighborhood, is enough for the full normal upper problem. The complete original and return maximum pressures agree there, and the precise infinite-product allowance tends to zero. No complex exterior operator estimate is required once this radial signed bound is established.

The signed value on (30) is still unknown. The theorem is a proved full-normal pressure transfer with an explicit error, together with the independently evaluated fast-normal cancellation of the companion. The next section strengthens the interval requirement by cancelling the complete scalar return first. Neither statement is a substitute for the missing cancellation-aware saddle or global signed estimate.

## Complete scalar cancellation at a fixed normal parameter

The [native-return companion](maximizing-native-return.md) completes the explicit scalar comparison as an actual difference of whole returns. Set

\[
A(x)=e^{-G(x)}\prod_{m\ge1}(1-h_m(x))^{-1}
=e^{-G(x)}\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty}.
\tag{31}
\]

Thus \(H=(1-x)A\) in (17). Let

\[
I_n^{\rm sc}=D_n^{-1},\qquad
G_0^{\rm sc}=\frac{1-x}{(x;x)_\infty},\qquad
\mathcal E_n^{\rm sc}=I_n^{\rm sc}-G_0^{\rm sc}.
\tag{32}
\]

The scalar current and its quadratic branch are both complete, with their own exact common Gaussian cycle. The actual paired return is

\[
\boxed{
\mathcal U_n
=\mathcal E_n-A\mathcal E_n^{\rm sc}
=I_n-\frac{A}{D_n},
\qquad
\widehat P_n:=D_n\mathcal U_n=P_n-A.
}
\tag{33}
\]

At small fixed \(\tau\), the two returns on the first side have the same explicitly evaluated leading amplitude \(-G_0\); their difference on the second side cancels it exactly. In particular, the cost \(\pi^2/(150\tau)\) has not been dropped or estimated as subquadratic. It is removed by a completed signed subtraction.

The factor \(A\) is analytic and uniformly bounded on the whole common normal disk, with all transverse derivative modes present. Therefore \(\widehat P_n\) has the same analyticity and rough bound as (3), and its normal maximum differs from (4) by only \(O(1)\). On the radial interval, multiplication by \(D_n\) still costs only \(O(N\log N)\).

Fix any \(\tau>0\), without letting it grow. Define

\[
U_{n,N}(\tau)=
\sup_{\tau/N^2\le\delta\le2\tau/N^2}
\log(1+|\mathcal U_n(\zeta e^{-\delta})|).
\tag{34}
\]

Apply (7) and (12) directly to \(\widehat P_n\), first with a fixed normal radius \(T_0\le\tau/2\), and then compare \(T_0\) with any other fixed \(T\) by the three-circle estimate. This proves

\[
\boxed{
\sup_{n\le N}|M_{n,N}(T)-U_{n,N}(\tau)|
=O_{T,\tau}\!\left(\frac{N^2}{\log N}+N\log N\right)
=o(N^2).
}
\tag{35}
\]

This is the stronger finite-normal transfer. It is valid, for example, at \(\tau=1/50\), where the two unpaired returns separately have the much larger pressure \(\pi^2/3\). The corresponding entire normal maximum and the paired return have the same lower and upper added-one pressure, with no threshold at \(\pi^2/3\).

The regular coefficient-array comparison (24)–(27) now gives

\[
\boxed{
\mathfrak M_N(T)-\max_{n\le N}U_{n,N}(\tau)
=O_{T,\tau}\!\left(\frac{N^2}{\log N}+N\log N\right).
}
\tag{36}
\]

Every source-averaged regular coefficient remains in this norm. In the native determinant itself, the subtraction has the exact canonical form

\[
\mathscr R_{N,1}^{\rm ren}
=\mathscr R_{N,1}
-\left[\prod_m(1-h_m)^{-1}\right]\mathscr R_N^{\rm free},
\tag{37}
\]

where \(\mathscr R_N^{\rm free}\) is the complete source-free regular factor, with the same connected scalar polar factor removed. Its coefficient array has zero added-one quadratic pressure on the normal disk, so (36) is equally a theorem for this completed native inverse-kernel difference. The full Hardy return has not been discarded.

Finally, the entire principal-part upper bound strengthens to

\[
\boxed{
\log(1+|\mathcal P_{N,\zeta}(L)|)
\le U_{N,N}(\tau)
+O_{T,\tau}\!\left(\frac{N^2}{\log N}+N\log N\right)
+\frac{C_T|L|}{N^2}.
}
\tag{38}
\]

No individual scalar jet is extracted in proving (38). The finite reference \(A/D_N\) itself has zero added-one quadratic pressure at every fixed original target and at every fixed complete Gaussian strength, as proved in the native-return companion by taking the infimum over fixed strict transverse radii. Thus the original lower and upper coefficient pressures are preserved exactly by \(\mathcal U_N\); the reference need not be assigned one scalar root at a time. The remaining rate of \(\mathcal U_N\), including any cancellation within the principal-part projection and the original phase integration, is still unknown.
