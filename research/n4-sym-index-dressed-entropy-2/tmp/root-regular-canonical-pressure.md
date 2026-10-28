# Signed regular-factor pressure on a fifth-root domain

Date: 2026-10-28. Eleventh analytic batch. Status: an evaluated zero added-one pressure for the actual complete source-averaged regular factor at the original marker \(\lambda=1\), on an explicit open transverse phase domain at the benchmark radii. The entire fifth-root principal part has the same zero raw upper rate there, with every normal jet included. **The unstable maximizing phase and the complementary transverse domain remain unestimated, so no new original-index entropy equality or counterexample is established.** New derivations await independent review.

The full [entry](../ENTRY.md) and [tenth continuation](../output/tenth-continuation.md) were reread. The [joint root-normal theorem](../work/root-normal-resummation.md), including its complete source-averaged regular factor and common root disk, is an input. Its old-unit dependencies retain the pin fa83ee2114784bf15feb4deebdc192b9a7d71d37. No unpinned old-unit file, cache result, agent delegation, numerical scan, unchanged proof review, shared-report edit, or commit is used.

## Original source and the stable domain

Keep the original four independent fugacities \((x,u,v,p)\), with \(q=xuv/p\), and
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]
Let \(\zeta=e^{2\pi i/5}\), \(q_0=\zeta uv/p\), and choose a compact transverse set satisfying
\[
|u|,|v|,|p|,|q_0|\le t\le9/20,\qquad |p|\ge p_{\min}>0.
\tag{2}
\]
At the frozen root impose only the two strict real-activity conditions
\[
\boxed{\operatorname{Re}f_1(\zeta,u,v,p)\le1-\epsilon,\qquad
\operatorname{Re}f_2(\zeta,u,v,p)\le1-\epsilon}
\tag{3}
\]
for a fixed \(\epsilon>0\). All higher modes are retained and are controlled below. This is a condition on the original complete physical letter, not on a selected source insertion.

The domain is nonempty at the benchmark transverse radius
\[
t_*=e^{-\beta},\qquad \beta=\pi/\sqrt{15}.
\tag{4}
\]
It includes the full three-phase tube
\[
\boxed{
|u|=|v|=|p|=t_*,
\qquad
|\arg(u/p)|_{\mathbb T}\le1/1000,\quad
|\arg(v/p)|_{\mathbb T}\le1/1000,
}
\tag{5}
\]
uniformly in the free phase of \(p\), with \(\epsilon=1/8\). The phases of \(u,v,p\) remain independent within this tube.

To prove this explicitly, start at \(u=v=p\). The complete Schur identity gives
\[
\operatorname{Re}(1-f_m(\zeta))
\ge\frac{1-t_*^m}{1+t_*^m}
\left[1-\cos(2\pi m/5)\right].
\tag{6}
\]
For \(m=1,2\), the right side exceeds \(1/4\). For example, using \(t_*<9/20\) and \(\sqrt5<9/4\),
\[
\frac{1-t_*}{1+t_*}\left[1-\cos(2\pi/5)\right]
>\frac{11}{29}\frac{11}{16}=\frac{121}{464}>\frac14.
\]
The exact phase derivative is bounded by
\[
\left|\partial_{\arg u} f_m\right|,
\left|\partial_{\arg v} f_m\right|
\le \frac{4m t_*^m(1+t_*^m)}{(1-t_*^m)^3}.
\tag{7}
\]
At \(m=1\) this is less than 16, and at \(m=2\) it is less than 4. The total change across (5) is therefore less than \(32/1000\), leaving margin greater than \(1/8\). By compactness, a small open neighborhood in all three complex transverse variables also satisfies (2)–(3).

## Complete higher-mode bound

The physical source has the elementary all-mode estimate
\[
|h_m|\le H_m(t):=
\frac{4t^m+2t^{2m}}{(1-t^m)^2}.
\tag{8}
\]
At \(t\le9/20\),
\[
H_3<\frac12,\qquad H_m<\frac15\ (m\ge4),\qquad
H_m<\frac1{10}\ (5\mid m).
\tag{9}
\]
These follow by substituting \(t^3,t^4,t^5\) into the increasing rational function in (8).

For \(5\nmid m\), at the root,
\[
\operatorname{Re}f_m
\le\cos(2\pi m/5)+|1-\zeta^m|H_m.
\]
When \(m=3\), \(\cos(6\pi/5)<-3/4\) and \(|1-\zeta^3|<2\), so the bound is below \(1/4\). For \(m\ge4\), use \(\cos(2\pi m/5)\le5/16\), \(|1-\zeta^m|\le2\), and (9), giving a bound below \(57/80<3/4\). Thus
\[
\boxed{\operatorname{Re}f_m(\zeta)\le3/4
\quad(m\ge3,\ 5\nmid m).}
\tag{10}
\]
For \(5\mid m\), \(f_m(\zeta)=1\), but its radial response keeps the actual factor \(1-x^m\). No resonant mode is discarded.

There is a uniform source derivative bound on the physical inward chamber:
\[
|g_m(re^{i(\arg\zeta+\eta)})-g_m(r\zeta)|
\le C_t m|\eta|t^m,\qquad 0<r\le1.
\tag{11}
\]
It follows by differentiating (1), including \(q=xuv/p\). One may use
\[
C_t=\frac{4+2t}{(1-t)^2}
+\frac{2(1+t)^2}{(1-t)^3}.
\]
The bound is for the complete regular source; its summable factor \(t^m\) is essential.

## Small physical boundary for every rank

Choose a fixed sufficiently small \(c>0\), and let
\[
x=\zeta e^{-\delta+i\eta},\qquad
N^{-3}\le\delta\le c/N,\qquad |\eta|\le c/N.
\tag{12}
\]
For all sufficiently large \(N\), uniformly over (2)–(3), every mode satisfies
\[
\boxed{\operatorname{Re}f_m(x)\le
\rho^m+C_t m|\eta|t^m,\qquad \rho=e^{-\delta/2}.}
\tag{13}
\]

Here is an all-mode proof. Put \(M_N=\lceil8\log N/|\log t|\rceil\). For nonresonant \(m\le M_N\), (3), (10), and the uniform derivative bound for the complete letter preserve a fixed real-activity gap: \(m(\delta+|\eta|)=O(\log N/N)\). The reference \(\rho^m\) tends uniformly to one on those modes, so it dominates them.

For resonant \(m\le M_N\), \(x^m=r^me^{im\eta}\). On the radial line,
\[
\operatorname{Re}f_m(r\zeta)
\le r^m+\frac1{10}(1-r^m)\le r^{m/2},
\]
because \(\delta M_N\to0\). The scalar real part cannot increase when the phase \(m\eta\) is introduced from its resonant value zero; the remaining change is bounded by (11).

For \(m>M_N\), the complete regular source is at most \(2H_m=O_t(t^m)\). If \(m\delta\le1\), then
\[
\rho^m-r^m\ge m\delta/8,
\]
whereas \(t^m\le N^{-8}\). If \(m\delta>1\), the same gap is at least
\((1-e^{-1/2})e^{-m\delta/2}\), which dominates \(O_t(t^m)\) uniformly. Thus the tail is absorbed without an omitted cutoff remainder. This proves (13).

Let \(n\le N\) be any actual gauge rank. Taking the modulus of the original full \(SU(n)\) integral, retaining its singlet subtraction, and using \(|\operatorname{Tr}U^m|\le n\), gives
\[
\begin{split}
|I_n(x,u,v,p)|
&\le
\exp\left[\sum_m\frac{|f_m|}{m}
+C_tn^2|\eta|\sum_m t^m\right]
\int_{U(n)}
\exp\left[\sum_m\frac{\rho^m}{m}|\operatorname{Tr}U^m|^2\right]dU\\
&=
\exp\left[\sum_m\frac{|f_m|}{m}
+O_t(n^2|\eta|)\right]
\prod_{j=1}^n(1-\rho^j)^{-1}.
\end{split}
\tag{14}
\]
The U and SU integrals agree for the central-phase-invariant integrand. The outside scalar in (14) is the full original SU correction bound.

The complete source bound gives
\[
\sum_m|f_m|/m\le-\log(1-e^{-\delta})+O_t(1)=O(\log N).
\]
Also, because \(n\le N\) and \(\delta\ge N^{-3}\),
\[
\prod_{j=1}^n(1-e^{-\delta j/2})^{-1}
\le\frac{(4/\delta)^n}{n!}
\le e^{O(N\log N)}.
\tag{15}
\]
Consequently
\[
\boxed{
\sup_{\substack{n\le N\\(12),\ (2)-(3)}}
\log(1+|I_n|)=O_{t,\epsilon,c}(N\log N).
}
\tag{16}
\]
All physical modes and all Gaussian fields have already been integrated in this estimate. No fieldwise Fredholm norm or unsigned cohomology replaces the index.

## Propagation across the scalar boundary

Use
\[
\varepsilon=\log(x/\zeta),\qquad
P_n(x)=D_n(x)I_n(x),
\]
with \(P_0=e^{-G}\), \(P_1=1\). The common normal-domain theorem gives a fixed \(c_0>0\) and a finite \(C_t\) such that \(P_n\), for all \(n\le N\), is holomorphic on
\[
|\varepsilon|\le2c_0/N
\]
and has the complete rough bound
\[
\log(1+|P_n|)\le C_tN^2+O_t(N\log N).
\tag{17}
\]
This is precisely where the earlier quadratic allowance is used; it is not assumed small.

On the physical segment
\[
\varepsilon=-N^{-3}+iy,\qquad |y|\le c_0/N,
\tag{18}
\]
equations (16) and \(|D_n|\le2^{n-1}\) give the much smaller bound \(O(N\log N)\). Consider the right halfdisk centered at \(-N^{-3}\), of radius \(R_N=c_0/N\). Its diameter has bound (18), while its semicircle has bound (17).

For a point \(z=\varepsilon+N^{-3}\) in that halfdisk, the harmonic measure of the outer semicircle is
\[
\omega(z)=\frac4\pi\operatorname{Re}\arctan(z/R_N).
\tag{19}
\]
In particular, for \(|z|\le R_N/2\),
\[
0\le\omega(z)\le C|z|/R_N.
\]
At \(|\varepsilon|\le T/N^2\), this is \(O_T(N^{-1})\). Apply the two-constants principle to the subharmonic function \(\log(1+|P_n|)\). The formerly quadratic outer allowance is multiplied by this harmonic measure, giving only \(O_T(N)\). Points to the left of the diameter satisfy the direct physical estimate already proved. Therefore
\[
\boxed{
\sup_{\substack{n\le N\\|\log(x/\zeta)|\le T/N^2\\(2)-(3)}}
|P_n(x,u,v,p)|
\le e^{O_{t,\epsilon,T}(N\log N)}
}
\tag{20}
\]
for every fixed \(T<\infty\).

More generally, the proof gives
\[
\log(1+|P_n|)\le O(N\log N)+O(NT_N)
\]
when \(|\varepsilon|\le T_N/N^2\), \(T_N=o(N)\), within the common disk. Thus the normalized complete signed function has zero added-one quadratic pressure on a substantially wider range than a fixed normal parameter.

This argument uses the actual original \(\lambda=1\) function. No small bound on an auxiliary marker disk is inferred.

## Actual source-aware regular factor at \(\lambda=1\)

The complete original canonical factorization is
\[
\sum_{n=0}^N a^nJ_n(x)
=\exp\left(\frac{A_1(a)}h\right)
\mathscr R_{N,1}(a,h)
\pmod{a^{N+1}},
\qquad
h=x^5-1,
\]
\[
A_1(a)=\frac15\operatorname{Li}_2(-a^5).
\tag{21}
\]
The factor \(\mathscr R_{N,1}\) retains the two-Hardy-crossing return and the signed full Gaussian average. It is the original marker endpoint, not the pole-canceling auxiliary marking.

Fix a small \(T>0\) and use the normal circle \(|h|=T/N^2\). On this circle, the nonresonant factors in \((x;x)_n\) have a fixed fifth-root gap. The resonant factors satisfy
\[
|1-x^{5j}|\ge j|h|/2.
\]
Thus, uniformly for all \(n\le N\),
\[
|(x;x)_n|^{-1}\le e^{O_T(N\log N)}.
\tag{22}
\]
Equations (2), (20), and (22) give
\[
|J_n(x)|\le e^{O_{t,\epsilon,T}(N\log N)}.
\tag{23}
\]

Now take the purely scalar activity circle \(|a|=N^{-1/5}\). Since \(A_1\) begins at \(a^5\),
\[
|A_1(a)/h|=O_T(N).
\]
Multiplying the finite canonical polynomial in (21) by \(\exp[-A_1/h]\), and extracting any degree at most \(N\), costs only \(e^{O_T(N\log N)}\). Consequently
\[
\boxed{
\sup_{\substack{n\le N\\|h|=T/N^2\\(2)-(3)}}
|[a^n]\mathscr R_{N,1}(a,h)|
\le e^{O_{t,\epsilon,T}(N\log N)}.
}
\tag{24}
\]
The regular coefficients are holomorphic inside this normal circle, so maximum modulus gives the same estimate for \(|h|\le T/N^2\), including the root itself.

Thus every canonical coefficient of the actual complete source-aware regular factor has zero added-one quadratic pressure on this physical transverse domain. Canonical extraction remains before the Gaussian average throughout the defining identity; (24) estimates the already completed signed factor using the original integral. It does not replace that factor by its uncompressed orbital bulk.

## Entire fifth-root principal part

For any integer scalar charge \(L\), define the complete selected-root functional
\[
\mathcal P_{N,\zeta}(L;u,v,p)
=-\operatorname{Res}_{x=\zeta}
\left[x^{-L-1}I_N(x,u,v,p)\,dx\right].
\tag{25}
\]
This contains every Laurent coefficient of that root, including all normal orders through \(\lfloor N/5\rfloor-1\).

Evaluate it on \(|h|=T/N^2\). Equations (20) and (22), together with the original SU normalization, bound the entire integral by
\[
\boxed{
|\mathcal P_{N,\zeta}(L;u,v,p)|
\le
\exp\left[
O_{t,\epsilon,T}(N\log N)+\frac{C_T|L|}{N^2}
\right].
}
\tag{26}
\]
In particular, for \(|L|\le C_LN^2\),
\[
\boxed{
\frac1{N^2}\log\left(1+
|\mathcal P_{N,\zeta}(L;u,v,p)|\right)\longrightarrow0
}
\tag{27}
\]
uniformly through all integer ranks and throughout (2)–(3). A compact binomial filter supported on a quadratic scalar window obeys the same estimate. No normal derivative is estimated separately, and no root or rank congruence class is omitted.

This is an evaluated added-one pressure. Eventual nonvanishing of the selected-root amplitude is not asserted.

## Original four-charge consequence and limitation

At the benchmark radii (4), restrict the three transverse Cauchy phase integrals of (25) to the actual stable patch (5), keeping all four original Fourier marks. Define the scalar Taylor array for L at least zero and set it to zero for L below zero. Equation (26) gives the all-charge envelope
\[
|d_N(a)|\le\exp\left[O(N\log N)+\frac{C_Ta_1}{N^2}+\beta(a_2+a_3+a_4)\right]\quad(a_1\ge0).
\]
Its complete local coefficient error has upper rate
\[
\boxed{
6\beta<\frac{15\beta}{2}=S_*,
\qquad S_*-6\beta=\frac{3\beta}{2}.
}
\tag{28}
\]
The restriction is made after the full scalar principal part has been assembled, so the entire normal-jet range is included. The same pointwise estimate (26) controls all scalar charge tails; a four-charge Gaussian localization adds only
\[
\frac{3\beta^2}{4\kappa}
\]
to the cap. For \(\kappa\ge1\), the remaining gap is greater than \(18/25\), because \(4/5<\beta<1\) and \(3\beta/2-3\beta^2/4>18/25\).

Equation (28) concerns this stable transverse patch of one complete root contribution. Its transverse complement, every other scalar root, and the polynomial part remain in the exact coefficient decomposition. The dressed maximizing phase has an unstable first real activity and is outside the asserted patch. No full benchmark coefficient lower bound, improved complete benchmark upper cap, new equality density, or counterexample follows.

The new rate gain is for the actual \(\lambda=1\) two-Hardy-crossing regular factor and the entire selected-root principal part. It comes from a complete finite-rank scalar comparison on an inward physical line and a quantitative holomorphic propagation to the genuine normal layer. It does not rely on another root-value identity, a truncated source, or a coarse-only rank replacement.
