# Evaluated fifth-root regular pressure

Date: 2026-10-28. Eleventh analytic batch. Status: **zero added-one quadratic pressure for the actual source-averaged regular factor and the entire fifth-root principal part on an explicit open transverse phase domain at the benchmark radii**. The entropy-maximizing phase is outside that domain. Its complementary current remains unestimated, so no new original-index equality density or counterexample is established. New derivations await independent review.

This is a rate gain for the original marker endpoint \(\lambda=1\). It does not follow from another auxiliary vanishing band or from replacing the conditional packet bath by one. The proof bounds the complete original index on an inward physical line, then propagates that bound across the scalar boundary after exact scalar normalization. It retains every physical mode, the SU subtraction, canonical rank, and the full two-Hardy-crossing return.

The full [entry](../ENTRY.md) and [tenth continuation](../output/tenth-continuation.md) were reread. The previous [root-normal theorem](root-normal-resummation.md) supplies the actual regular factor and its common analytic disk; its old-unit dependencies retain commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. No cache estimate, unpinned old-unit input, numerical scan, unchanged proof review, report edit, or commit is used.

## Evaluated domain

Keep the four independent fugacities \((x,u,v,p)\), with \(q=xuv/p\), and

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

Let \(\zeta=e^{2\pi i/5}\). On a compact strict transverse chamber with

\[
|u|,|v|,|p|,|\zeta uv/p|\le t\le9/20,
\qquad |p|\ge p_{\min}>0,
\]

impose only the two finite conditions

\[
\boxed{
\operatorname{Re}f_1(\zeta,u,v,p)\le1-\epsilon,
\qquad
\operatorname{Re}f_2(\zeta,u,v,p)\le1-\epsilon,
}
\tag{2}
\]

where \(\epsilon>0\) is fixed. Every higher mode remains in the estimate.

At the benchmark transverse radius

\[
t_*=e^{-\beta},\qquad \beta=\frac{\pi}{\sqrt{15}},
\tag{3}
\]

the domain contains the explicit three-phase tube

\[
\boxed{
|u|=|v|=|p|=t_*,\qquad
|\arg(u/p)|_{\mathbb T}\le1/1000,\qquad
|\arg(v/p)|_{\mathbb T}\le1/1000.
}
\tag{4}
\]

Here the phase of \(p\) is unrestricted and the two relative flavor phases vary independently. Equation (2) holds with \(\epsilon=1/8\). Thus the calculation is not confined to the specialization \(u=v=p\).

For a direct verification, the exact Schur identity at the center of this tube gives

\[
\operatorname{Re}(1-f_m(\zeta))
\ge\frac{1-t_*^m}{1+t_*^m}
\left[1-\cos(2\pi m/5)\right].
\tag{5}
\]

For \(m=1,2\), this exceeds \(1/4\). The two physical phase derivatives are bounded by

\[
\frac{4m t_*^m(1+t_*^m)}{(1-t_*^m)^3},
\]

which is less than 16 at \(m=1\) and less than 4 at \(m=2\). The total change across (4) is therefore below \(32/1000\), leaving the stated margin.

## Complete physical comparison

The [canonical-pressure companion](../tmp/root-regular-canonical-pressure.md) proves the all-mode estimate underlying the result. The physical activities obey

\[
|h_m|\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}.
\tag{6}
\]

At \(t\le9/20\), every nonresonant mode \(m\ge3\) has \(\operatorname{Re}f_m(\zeta)\le3/4\); every fifth-multiple activity has \(|h_m|<1/10\). The latter modes keep their actual vanishing factor \(1-x^m\).

Use the legal inward physical line and a neighboring strip

\[
x=\zeta e^{-\delta+i\eta},\qquad
N^{-3}\le\delta\le c/N,
\qquad |\eta|\le c/N,
\tag{7}
\]

with a fixed sufficiently small \(c>0\). Uniformly through every physical mode,

\[
\operatorname{Re}f_m(x)
\le \rho^m+C_t m|\eta|t^m,
\qquad \rho=e^{-\delta/2}.
\tag{8}
\]

The proof preserves the finite real-activity gaps for the logarithmically many low nonresonant modes, treats resonant modes with their exact scalar factor, and absorbs the complete geometric high-mode tail into \(\rho^m-e^{-m\delta}\). No source cutoff is left in (8).

For any actual gauge rank \(n\le N\), apply (8) to the full original SU integral. Exact positive-scalar integration gives

\[
\begin{split}
|I_n|
&\le
\exp\left[\sum_m\frac{|f_m|}{m}+O_t(n^2|\eta|)\right]
\int_{U(n)}\exp\sum_m\frac{\rho^m}{m}
|\operatorname{Tr}U^m|^2\,dU\\
&=
\exp\left[O_t(\log N)+O_t(n^2|\eta|)\right]
\prod_{j=1}^n(1-\rho^j)^{-1}
\le e^{O_{t,\epsilon}(N\log N)}.
\end{split}
\tag{9}
\]

Central-phase invariance permits the normalized U integral in this upper estimate. The outside exponential retains the entire original SU subtraction. In particular, (9) has already integrated every gauge variable and every physical source mode.

## Propagation to the useful normal layer

Set \(P_n=D_nI_n\), with the algebraic conventions \(P_0=e^{-G}\), \(P_1=1\). The previously established root-cleared analytic disk supplies

\[
\log(1+|P_n|)\le C_tN^2+O_t(N\log N),\qquad
|\log(x/\zeta)|\le2c_0/N,
\qquad n\le N.
\tag{10}
\]

This rough quadratic bound is not assumed small. On the inward diameter

\[
\log(x/\zeta)=-N^{-3}+iy,\qquad |y|\le c_0/N,
\]

equation (9) gives the smaller bound \(O(N\log N)\) for \(\log(1+|P_n|)\).

In the right halfdisk of radius \(c_0/N\) based on this diameter, a point at normal distance \(O(N^{-2})\) has harmonic measure \(O(N^{-1})\) on the outer semicircle. The two-constants principle therefore multiplies the quadratic allowance in (10) by \(O(N^{-1})\). Points on the other side lie in the physical strip already bounded by (9). For every fixed \(T<\infty\),

\[
\boxed{
\sup_{\substack{n\le N\\|\log(x/\zeta)|\le T/N^2\\(2)}}
|P_n(x,u,v,p)|
\le e^{O_{t,\epsilon,T}(N\log N)}.
}
\tag{11}
\]

This includes both inward and outward sides of the root. Zeros cause no difficulty because the propagated quantity is subharmonic. More generally, the bound is \(O(N\log N+NT_N)\) when the normal radius is \(T_N/N^2\), with \(T_N=o(N)\).

## The source-aware regular factor is evaluated

At the original marker \(\lambda=1\), the complete canonical factorization is

\[
\sum_{n=0}^N a^nJ_n(x)
=\exp\left[\frac{A_1(a)}h\right]
\mathscr R_{N,1}(a,h)\pmod{a^{N+1}},
\qquad h=x^5-1,
\]
\[
A_1(a)=\frac15\operatorname{Li}_2(-a^5).
\tag{12}
\]

The factor \(\mathscr R_{N,1}\) is the actual signed source-averaged regular factor of the root-normal theorem. Both Hardy crossings and all source terms remain in it.

On \(|h|=T/N^2\), restoring the scalar factors relating \(P_n\) to \(J_n\) costs at most \(e^{O_T(N\log N)}\), uniformly for \(n\le N\). This follows from

\[
|1-x^{5j}|\ge j|h|/2
\]

and the fixed nonresonant fifth-root gap. Hence every \(J_n\) in (12) has the same subquadratic bound as (11).

Use the purely scalar activity circle \(|a|=N^{-1/5}\). Since \(A_1\) begins at \(a^5\), the inverse polar factor \(\exp[-A_1/h]\) costs only \(e^{O_T(N)}\). Finite canonical extraction then proves

\[
\boxed{
\sup_{\substack{n\le N\\|h|\le T/N^2\\(2)}}
|[a^n]\mathscr R_{N,1}(a,h)|
\le e^{O_{t,\epsilon,T}(N\log N)}.
}
\tag{13}
\]

Maximum modulus supplies the interior of the normal circle. Thus the complete regular-factor coefficient array has **zero added-one quadratic pressure** on this domain. The estimate is for \(\lambda=1\), reached through the original full index. It does not infer a small bound on an auxiliary marker disk or replace the Hardy return by its orbital bulk.

Canonical extraction remains before Gaussian averaging in the defining factorization. Equation (13) estimates that already completed signed object; no infinite grand-rank/Gaussian interchange is made.

## Whole principal part and four-charge error

For nonnegative scalar Taylor degree \(L\), let

\[
\mathcal P_{N,\zeta}(L;u,v,p)
=-\operatorname{Res}_{x=\zeta}
\left[x^{-L-1}I_N(x,u,v,p)\,dx\right].
\tag{14}
\]

This is the entire selected-root contribution, including all normal orders through \(\lfloor N/5\rfloor-1\). Evaluate it on \(|h|=T/N^2\), using (11) and the complete scalar denominator. The result is

\[
\boxed{
|\mathcal P_{N,\zeta}(L;u,v,p)|
\le\exp\left[O(N\log N)+\frac{C_TL}{N^2}\right].
}
\tag{15}
\]

Every compact binomial filter supported in a quadratic scalar window obeys the same bound. In particular, the whole principal part has zero added-one raw pressure for \(L=O(N^2)\), through every rank. Eventual nonvanishing is not asserted.

At (3), restrict the three transverse Cauchy integrals of (14) to the actual independent-phase tube (4), retaining the three original Fourier marks. Define the scalar Taylor coefficients to be zero for \(L<0\). The resulting exact four-charge array \(d_N\) obeys

\[
|d_N(a)|\le
\exp\left[O(N\log N)+\frac{C_Ta_1}{N^2}
+\beta(a_2+a_3+a_4)\right]
\quad(a_1\ge0).
\tag{16}
\]

Therefore, at \(\alpha_*=(5,3,3,0)\), this completed principal-part current has local upper rate

\[
\boxed{6\beta<S_* =15\beta/2,
\qquad S_*-6\beta=3\beta/2>6/5.}
\tag{17}
\]

Square completion in all four original charges gives its entire Gaussian cap

\[
6\beta+\frac{3\beta^2}{4\kappa}.
\tag{18}
\]

For \(\kappa\ge1\), the gap below gravity is greater than \(18/25\). The scalar correction tends to zero because its coefficient in (16) is \(O(N^{-2})\). This controls every charge tail of the assigned array, not just its central charge sequence.

The restriction is made after all scalar normal jets have been assembled. The transverse complement, every other scalar root, and the polynomial contribution remain in the exact original coefficient decomposition. Removing this below-gravity current preserves the benchmark equality test; it does not evaluate the retained current.

## What happens at the excluded maximizing phase

The original dressed maximizing phase has \(u/p=v/p=\zeta^2\), and lies outside (2) and (4). The [augmentation companion](../tmp/root-regular-augmentation-pressure.md) retains the exact full-source row augmentation there and checks its relation to the Baxter involution. The mixed-row operation appends five scalar slots and carries a nontrivial source return; it is not the ordinary dual index or an automatically identified Macdonald wall sector.

There is a useful evaluated dual reference, but its prefactor matters at the normal scale. At

\[
x=\zeta e^{-\delta},\qquad u=v=\zeta^2p,
\qquad q=e^{-\delta}p,\qquad |p|\le9/20,
\tag{19}
\]

the complete ordinary dual index has zero added-one quadratic pressure for polynomial approaches to the root, including \(\delta=\tau/N^2\). The original index still differs from it by the complete signed width-minus-row insertion, with both finite walls and both spectral multipliers retained.

In the exact dual prefactor an infinite scalar product survives:

\[
F_N^{\rm d}
=\exp\left[-\sum_{m\ge1}\frac{f_m^{\rm d}}m\right]
\frac{(x;x)_\infty}
{(p;p)_N(xp^N;x)_\infty}.
\tag{20}
\]

At \(\delta=\tau/N^2\), its logarithmic rate is

\[
\frac1{N^2}\log|F_N^{\rm d}|
\longrightarrow-\frac{\pi^2}{150\tau}.
\tag{21}
\]

Consequently the zero-pressure dual index does not become a zero-pressure reference term in the original decomposition at fixed \(\tau\). The complete reference has upper cap \(A_\tau=\pi^2/(150\tau)\), and the exact triangle inequalities identify the original and wall-difference pressures only after clipping both at \(A_\tau\). If \(\tau_N\to\infty\) while \(\tau_N\le cN\), the reference cap tends to zero and the full wall difference carries the original slice pressure. These are radial statements; they do not identify the separately selected root or contact currents with the dual trace.

The factor in (21) is retained explicitly rather than absorbed into a claimed subquadratic normalization. It also explains why the slow-radius dual estimate cannot simply be moved to a fixed normal parameter.

## Remaining target

The new completed estimate is (13)–(18): actual source-aware regular-factor pressure and whole-principal-part pressure are evaluated on a full-dimensional stable phase domain at finite benchmark radii. The method does not require a conditional bath approximation.

The first two real activities are unstable at the entropy-maximizing phase, so the physical boundary estimate (9) is unavailable there. The full source-aware row augmentation or, after complete assembly, the corresponding signed finite-wall difference remains unevaluated. The original full benchmark upper cap and absence of a benchmark lower bound are unchanged. No equality region for the full index, and no counterexample to the prescribed entropy formula, is claimed.
