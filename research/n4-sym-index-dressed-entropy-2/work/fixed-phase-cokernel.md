# Complete cokernel pressure at the antipodal scalar phase

Date: 2026-10-28. Eleventh analytic batch. Status: a complete fixed-phase upper-pressure theorem, awaiting independent review. The entry and tenth continuation were reread in full. This note makes no report edit or commit and uses no numerical entropy calculation.

The complete reflected quotient and the actual shifted torsion channel both have zero added-one quadratic pressure at the fixed antipodal scalar phase, uniformly over every transverse phase, with a fast radial regulator:
\[
\boxed{
x_N=-r_N,\qquad r_N=e^{-N^{-4}},\qquad
|u|=|v|=|p|=t\le\frac14,\qquad q=x_Nuv/p.}
\tag{1}
\]
In particular, writing the exact single-cokernel decomposition as
\[
\mathcal I_N=\mathcal E_N^{(1)}+\mathcal S_N+\mathcal T_N,
\tag{2}
\]
one has
\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\!\left(
1+\sup_{\substack{0<t\le1/4\\
|u|=|v|=|p|=t}}
\bigl(
|\mathcal I_N|+|\mathcal S_N|+|\mathcal T_N|
\bigr)\right)=0.}
\tag{3}
\]
The suprema in (3) retain the relation in (1). More quantitatively, the expression inside the logarithm is at most \(\exp[O(N\log N)]\), with an absolute implied constant.

This is a theorem at a fixed nonzero scalar phase, with the full physical source and the original scalar denominator. It does not follow from continuation of the earlier shrinking unit-root layer. The estimate is obtained on an entire inside reference interval and then extrapolated coefficient by coefficient as a polynomial in the independent scalar reference. A fixed transverse radius gap sums all degrees after that extrapolation.

Equation (3) is an upper-pressure statement. It does not assert eventual nonvanishing of either signed channel, a fixed-width scalar arc estimate, or a bound on the original four-charge coefficient entropy. The regulator in (1) is part of the theorem; no equality of pressures with a different radial regulator is assumed.

## Exact channel and completion

Use the original physical source
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-C_m,\qquad
C_m=\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\tag{4}
\]
The independent scalar-reference character is
\[
\mathcal H_N(s;X)
=D_N(s)\int_{SU(N)}dU\,
\operatorname{PE}[(s+g(X))\chi_{\mathrm{adj}}(U)],
\qquad
D_N(s)=\prod_{j=2}^N(1-s^j).
\tag{5}
\]
Only \(s\) changes in (5). The complete physical \(g(X)\), including its \(x\)-dependence and the balance relation, stays fixed.

The exact [single Gauss-law decomposition](gauss-law-correction-entropy.md) is
\[
\begin{aligned}
\mathcal S_N(X)
&=\frac{x^{-1}\mathcal H_N(x^{-1};X)}{D_N(x)},\\
\mathcal E_N^{(1)}(X)
&=(1-x^{-1})\operatorname{sch}\mathscr B_N,\\
\mathcal T_N(X)
&=x^{-1}\operatorname{sch}H_Q(\mathscr T_N),\\
\mathscr T_N
&=\operatorname{tors}_{R_N}
\bigl(\mathscr B_N/\mathsf D_1\mathscr B_N\bigr),
\qquad \mathsf D_1Y=[\Phi,Y].
\end{aligned}
\tag{6}
\]
Here \(\mathscr B_N\) is the full original cochain algebra restricted to the principal Kostant section. Every positive-transverse-degree matrix entry and derivative mode remains. The ordinary invariant identification is made before any contraction; no invariant functor is applied to a contracted alphabet.

The transverse degree is
\[
D=a_2+a_3+a_4.
\tag{7}
\]
Every source generator has strictly positive \(D\). At fixed \(D\), the harmonic expression in (5) is polynomial in \(s\), with
\[
\deg_s\bigl(\mathcal H_N(s;X)|_D\bigr)
\le(N-1)D.
\tag{8}
\]
For clarity, the [positive-root occupation proof](centralizer-orbit-resolution.md) is finite: a source monomial of transverse degree \(D\) has negative root height at most \((N-1)D\), while each scalar-reference denominator occupation contributes positive root height at least one. Its numerator contributes only nonnegative height. Thus no more than \((N-1)D\) reference occupations can enter the constant term. This is a bound on the independent reference degree, without reflecting any physical source variable.

For phases \(\omega_u,\omega_v,\omega_p\in S^1\), put
\[
u=w\omega_u,\qquad
v=w\omega_v,\qquad
p=w\omega_p,\qquad
q=xw\,\omega_u\omega_v/\omega_p.
\tag{9}
\]
The complete source is analytic in \(w\) near zero, and
\[
\mathcal H_N(s;x,w\omega)
=\sum_{D\ge0}w^D P_{N,D}(s;x,\omega).
\tag{10}
\]
Each \(P_{N,D}\) obeys (8). This common scaling retains all original charge monomials and their signs; it is not an absolute-value replacement for their four-variable coefficients.

## An inside reference interval with all transverse phases

Set
\[
t_1=\frac4{15},\qquad
x=-r,\qquad r=e^{-N^{-4}},\qquad
I_N=[-r,-9/10].
\tag{11}
\]
During this step the physical transverse radius is \(t_1\), and every transverse phase is allowed. Write the scalar reference as \(s=-a\), where \(9/10\le a\le r\), and set \(R=\sqrt r\).

The elementary estimate
\[
|h_m|\le B(t_1^m),\qquad
B(z)=\frac{4z+2z^2}{(1-z)^2},
\tag{12}
\]
follows directly by subtracting the numerator and denominator in (4). It includes both derivative directions. In particular
\[
|g_m|\le 2B(t_1^m),\qquad
\sum_{m\ge1}\frac{|g_m|}{m}\le C_g<\infty,
\tag{13}
\]
uniformly in \(N\), \(a\), and all transverse phases.

The first odd mode needs a phase-sensitive bound. For \(|z|\le t_1\), the argument of \(1-z\) has magnitude at most \(\arcsin t_1\). Consequently
\[
\begin{aligned}
\operatorname{Re}C_1
&\ge
\left(\frac{1-t_1}{1+t_1}\right)^2
\cos(4\arcsin t_1)\\
&=
\frac{121}{361}\frac{23873}{50625}
>\frac3{20}.
\end{aligned}
\tag{14}
\]
The cosine is positive at this radius. Since \(1-x=1+r\) is positive real,
\[
\operatorname{Re}(s+g_1)
\le-\frac9{10}+2\frac{17}{20}
=\frac45
\le\frac9{10}R
\tag{15}
\]
for all sufficiently large \(N\).

For every odd \(m\ge3\), (12) gives
\[
|g_m|
\le 2B(t_1^m)
\le 9t_1^m
<(9/10)^m
\le a^m.
\tag{16}
\]
Indeed \(t_1^3<1/50\), and
\((8+4z)/(1-z)^2<9\) for \(0\le z\le1/50\).
Thus
\[
\operatorname{Re}(s^m+g_m)\le0
\qquad(m\ge3\text{ odd}).
\tag{17}
\]

For even \(m=2k\), the positive Taylor coefficients of \(B(z)/z\) imply
\[
\begin{aligned}
|h_{2k}|
&\le
B(t_1^2)(t_1^2)^{k-1}\\
&=
\frac{14912}{43681}
\left(\frac{16}{225}\right)^{k-1}\\
&\le\frac{(9/10)^k}{2}
\le\frac{r^k}{1+r^k}.
\end{aligned}
\tag{18}
\]
Here \(r\ge9/10\) for all sufficiently large \(N\). Therefore
\[
\begin{aligned}
\operatorname{Re}(s^{2k}+g_{2k})
&\le r^{2k}+(1-r^{2k})|h_{2k}|\\
&\le r^k=R^{2k}.
\end{aligned}
\tag{19}
\]

Combining (15), (17), and (19), every mode is bounded by the same convex combination of two real scalar references:
\[
\boxed{
\operatorname{Re}(s^m+g_m)
\le b_m,\qquad
b_m=\frac{19}{20}R^m+\frac1{20}(-R)^m.}
\tag{20}
\]
The odd multiplier is \(9/10\), and the even multiplier is one. In particular no independent positive activity larger than one is inserted in an even mode.

## The complete gauge integral on that interval

The modewise comparison must be applied to the un-subtracted trace, whose square is nonnegative. Define
\[
Z_N(a_\bullet)
=\int_{U(N)}dU\,
\exp\!\left[
\sum_{m\ge1}\frac{a_m}{m}
|\operatorname{Tr}U^m|^2
\right].
\tag{21}
\]
All these integrands are invariant under the common central phase, so their \(U(N)\) and \(SU(N)\) integrals agree. The original \(SU(N)\) subtraction is restored separately:
\[
\int_{SU(N)}\operatorname{PE}[(s+g)\chi_{\mathrm{adj}}]
=(1-s)e^{-G}\,Z_N(s^m+g_m),
\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{22}
\]
By (13), \(|(1-s)e^{-G}|\le2e^{C_g}\) throughout \(I_N\).

Applying (20) pointwise to (21), followed by ordinary Hölder, yields
\[
\begin{aligned}
|Z_N(s^m+g_m)|
&\le Z_N(b_\bullet)\\
&\le
\left[Z_N^{\mathrm{sc}}(R)\right]^{19/20}
\left[Z_N^{\mathrm{sc}}(-R)\right]^{1/20}\\
&\le Z_N^{\mathrm{sc}}(R)
=\prod_{j=1}^N(1-R^j)^{-1}.
\end{aligned}
\tag{23}
\]
The exact scalar integral is the one-matrix invariant character. Both real-reference integrands are positive; the inequality
\(Z_N^{\mathrm{sc}}(-R)\le Z_N^{\mathrm{sc}}(R)\)
also follows directly from their product formulas.

Since \(|D_N(s)|\le2^{N-1}\), define
\[
M_N=2^N e^{C_g}\prod_{j=1}^N(1-R^j)^{-1}.
\tag{24}
\]
Equations (5) and (22)–(24) give the complete all-mode bound
\[
\boxed{
\sup_{s\in I_N}\sup_\omega
|\mathcal H_N(s;x,t_1\omega)|
\le M_N,\qquad
\log M_N=O(N\log N).}
\tag{25}
\]
For example \(1-R^j\ge j/(4N^4)\) for \(1\le j\le N\) and large \(N\), so
\[
\log M_N
\le 3N\log N+O(N).
\tag{26}
\]
No source mode or gauge region has been omitted.

## Polynomial extrapolation to the prescribed reflected reference

Apply Cauchy's estimate in the common scaling variable \(w\) in (10). The all-phase bound (25) gives, uniformly for each phase triple,
\[
\sup_{s\in I_N}
|P_{N,D}(s;x,\omega)|
\le M_N t_1^{-D}.
\tag{27}
\]

The reflected reference is the real point
\[
s_0=x^{-1}=-r^{-1},
\tag{28}
\]
lying just to the left of \(I_N\). For \(N\ge3\), the interval length \(L_N=r-9/10\) is at least \(1/20\), while its distance from \(s_0\) is
\[
\delta_N=r^{-1}-r=2\sinh(N^{-4})\le3N^{-4}.
\tag{29}
\]
An affine map from \(I_N\) to \([-1,1]\) therefore sends \(s_0\) to
\(-1-2\delta_N/L_N\), and
\[
\operatorname{arcosh}\!\left(1+\frac{2\delta_N}{L_N}\right)
\le\frac{16}{N^2}.
\tag{30}
\]

The elementary Chebyshev extrapolation inequality says that a polynomial \(P\) of degree at most \(d\), bounded by \(M\) on a real interval, obeys
\[
|P(s_0)|
\le M\exp\!\left[
d\,\operatorname{arcosh}|z_0|
\right]
\tag{31}
\]
at a real outside point with normalized coordinate \(z_0\).
For complex coefficients, rotate \(P(s_0)\) to the positive real axis and apply the real inequality to the real part on the real line. The real inequality follows from the alternating extrema of the degree-\(d\) Chebyshev polynomial; its value outside the interval is
\(\cosh(d\,\operatorname{arcosh}|z_0|)\).
Thus (31) does not require any analytic continuation of a gauge-contour formula.

Combining (8), (27), and (30)–(31),
\[
\boxed{
|P_{N,D}(x^{-1};x,\omega)|
\le M_N t_1^{-D}e^{16D/N}.}
\tag{32}
\]
The degree grows with \(N\), but the outside displacement is \(O(N^{-4})\), so its complete extrapolation cost is only \(e^{O(D/N)}\).

At the requested physical transverse radius \(t\le1/4\),
\[
\frac{t}{t_1}e^{16/N}
\le\frac{15}{16}e^{16/N}
\le\frac{30}{31}
\qquad(N\ge512).
\tag{33}
\]
The last inequality uses \(e^{1/32}\le32/31\). Hence the whole source is absolutely summable in common degree after reflection:
\[
\boxed{
\sum_{D\ge0}
t^D|P_{N,D}(x^{-1};x,\omega)|
\le31M_N.}
\tag{34}
\]
In particular, there is no omitted large-\(D\) tail.

This evaluates the exact prescribed reflected polynomial before its source completion. It does not replace the reflected Borel expansion by a unit-gauge-torus expansion outside its convergence chamber, and it requires no unaccounted crossed-pole term.

## The original scalar denominator

The denominator in (6) remains the original \(D_N(x)\). At \(x=-r\),
\[
|D_N(-r)|^{-1}
\le D_N(r)^{-1},
\qquad
\log D_N(r)^{-1}=O(N\log N).
\tag{35}
\]
For example \(1-r^j\ge j/(2N^4)\) for \(2\le j\le N\), giving
\[
\log D_N(r)^{-1}
\le3N\log N+O(N).
\tag{36}
\]
Combining (6), (24), and (34)–(36) proves
\[
\sup_\omega|\mathcal S_N|
\le31r^{-1}M_N|D_N(-r)|^{-1}
\le\exp[6N\log N+O(N)].
\tag{37}
\]
The bound includes the unbounded positive scalar expansion of \(D_N(x)^{-1}\). It is not inferred from the finite reference-degree support alone.

For the original index, use the inside value \(s=x=-r\) in (22)–(23). This directly gives
\[
\sup_\omega|\mathcal I_N|
\le2e^{C_g}\prod_{j=1}^N(1-R^j)^{-1}
=\exp[O(N\log N)].
\tag{38}
\]
Alternatively (25) gives the same pressure after division by \(D_N(x)\). Applying the common-radius Cauchy estimate at \(t_1\) also gives absolute convergence in \(D\) at every \(t\le1/4\).

## The full auxiliary factor and actual torsion

It remains to control the evaluated auxiliary term in (2), rather than infer a torsion bound from the reflected term alone.

Write \(S_N(y)=1+y+\cdots+y^{N-1}\). The exact complete auxiliary character is
\[
D_N(x)\operatorname{sch}\mathscr B_N
=\exp\!\left[
\sum_{m\ge1}\frac{g_m}{m}
\left(S_N(x^m)S_N(x^{-m})-1\right)
\right].
\tag{39}
\]
This is the full signed character from (6), equivalently
\(\operatorname{PE}[(B_N-A_N)(\mathcal C-1)]\);
it is used here only for \(\mathcal E_N^{(1)}\).

Set \(\varepsilon=N^{-4}\). For even \(m\),
\[
|1-x^m|\le m\varepsilon,\qquad
|S_N(x^m)S_N(x^{-m})-1|
\le N^2 e^{mN\varepsilon}.
\tag{40}
\]
For odd \(m\), the alternating geometric sums satisfy
\[
|S_N(x^m)|\le1,\qquad
|S_N(x^{-m})|\le e^{m(N-1)\varepsilon},
\tag{41}
\]
and consequently
\[
|S_N(x^m)S_N(x^{-m})-1|
\le2e^{mN\varepsilon}.
\tag{42}
\]
Together with \(|h_m|\le K_t t^m\), where \(K_t\) is uniform for \(t\le t_1\), these bounds give
\[
\begin{aligned}
\sum_{\substack{m\ge1\\m\ {\rm even}}}
\frac{|g_m|}{m}
|S_N(x^m)S_N(x^{-m})-1|
&=O(N^2\varepsilon)=O(N^{-2}),\\
\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{|g_m|}{m}
|S_N(x^m)S_N(x^{-m})-1|
&=O(1).
\end{aligned}
\tag{43}
\]
Both complete sums converge uniformly over the transverse phases, including at the larger radius \(t_1\). Therefore
\[
\left|D_N(x)\operatorname{sch}\mathscr B_N\right|
\le e^{O(1)},
\qquad
\sup_\omega|\mathcal E_N^{(1)}|
\le\exp[O(N\log N)].
\tag{44}
\]
The same larger-radius estimate supplies absolute convergence in the common degree \(D\) at \(t\le1/4\).

All three explicit terms in (2) therefore have the stated original completion on (1). The exact identity now yields
\[
\sup_\omega|\mathcal T_N|
\le
\sup_\omega
\left(
|\mathcal I_N|+|\mathcal S_N|+|\mathcal E_N^{(1)}|
\right)
\le\exp[O(N\log N)].
\tag{45}
\]
This is the actual canonical scalar-base torsion after the full \(Q\)-differential. It is not an unsigned invariant, a linearized collision packet, or an unprojected local Euler factor. Equations (37), (38), and (45) prove (3).

## Scope and remaining obstruction

The useful new estimate is a complete fixed-phase theorem: at \(x_N=-e^{-N^{-4}}\), the full reflected quotient and the actual torsion both have zero added-one \(N^2\) pressure for all transverse phases at \(t\le1/4\). Their source completion and the full scalar denominator have been controlled separately and retained.

The proof depends on two strict margins. The radius \(t_1=4/15\) allows the convex mixture bound (20), while \(t/t_1\le15/16\) absorbs the growing harmonic degree in (32). The faster regulator makes the extrapolation cost \(e^{O(D/N)}\). Replacing it by the earlier \(e^{-\tau/N^2}\) regulator would make this elementary interval method cost \(e^{O(D)}\), which is not covered by the displayed fixed margins.

A single scalar phase does not control its full coefficient contour. No fixed-width neighborhood of the antipodal phase, full scalar-circle norm, same-density lower bound, or new entropy equality region follows from this note. Neither the exact reflected/torsion cancellation nor a nonzero leading torsion amplitude is asserted at this phase. The prior unit-root amplitude remains a separate result on its own regulator and shrinking domain.

## Source

* [gauss-law-correction-entropy.md](gauss-law-correction-entropy.md) supplies the exact single-operator cokernel decomposition and the physical source-reference distinction.
* [centralizer-orbit-resolution.md](centralizer-orbit-resolution.md) supplies the positive-root constant-term presentation and the finite root-occupation bound (8).
* [cokernel-signed-asymptotic.md](cokernel-signed-asymptotic.md) records the earlier complete unit-root amplitude and the exact auxiliary character used in (39). Its asymptotic theorem is not used to continue to (1).
* Equations (12)–(45) above give the new all-mode fixed-phase estimate. The only approximation is through explicit uniform inequalities; no finite source truncation or numerical inference enters the theorem.
