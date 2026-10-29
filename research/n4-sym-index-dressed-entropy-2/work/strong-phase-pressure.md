# Complete original bound for the strongly unstable phase current

Date: 2026-10-28. Fourteenth analytic batch, starting from `937bbcf`. Status: the full original shrinking-window ceiling at \(\alpha_\star=(1,544/3375,544/3375,0)\) improves to below \(183/250\), and its complete four-charge Gaussian ceiling improves from below \(81/100\) to below \(733/1000\). The entire strongly unstable original current and the actual neutral-band exterior inherit this improved bound by their exact completed identities. Every physical mode, phase, original gauge configuration, SU subtraction, and charge tail remains. The bound still exceeds gravity; the signed exterior rate and the universal equality remain unresolved. New derivations await independent review.

The unit entry and fourteenth coordination were read in full, together with the thirteenth continuation. The new result uses [the complete joint-mode inequality](joint-mode-global-pressure.md) and [the exact two-radius coefficient construction](strong-phase-signed-current.md). Their fixed rational certificates are [the single-radius certificate](joint-mode-global-certificate.py) and [the two-radius certificate](strong-phase-signed-current-certificate.py). The Markdown style skill is applied. These are two prescribed algebraic certificates, with no phase grid or parameter search. No unchanged proof was rerun, and no main report or commit was edited.

## Full original ceiling

Put

\[
B_\star=\frac{544}{3375},\qquad
H_\star=2B_\star=\frac{1088}{3375},\qquad
S_\star=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]

Define

\[
C_1=\frac{91}{432}+\frac1{5000},
\quad \beta_1=\log5,\qquad
C_2=\frac3{25}+\frac1{30000},
\quad \beta_2=\log(20/3).
\tag{2}
\]

For the **entire original coefficient array**, through all integer ranks,

\[
\boxed{
s_+(\alpha_\star)\le
\max_{j=1,2}\{C_j+H_\star\beta_j\}
<\frac{4940273}{6750000}<\frac{183}{250}.
}
\tag{3}
\]

For every fixed \(\kappa\ge4096\), the full ordinary four-charge Gaussian norm has

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log(1+\|c_N\|_{\kappa,\alpha_\star})
\le\max_{j=1,2}
\left\{C_j+H_\star\beta_j+\frac{3\beta_j^2}{4\kappa}\right\}
<\frac{81014381513}{110592000000}
<\frac{733}{1000}.
}
\tag{4}
\]

The norm includes the whole original lattice, including the spin-difference coordinate and every Gaussian tail. The rank limit precedes shrinking the original window in (3). No supporting specialization \(p=q\) is used to extract a missing charge.

A simpler single-torus estimate at transverse radius \(1/6\) gives

\[
s_+(\alpha_B)\le
\frac4{25}+
\frac{4479072}{76184115875}+2B\log6,
\]
\[
\limsup_NN^{-2}\log(1+\|c_N\|_{\kappa,\alpha_B})
\le\frac4{25}+
\frac{4479072}{76184115875}+2B\log6
+\frac{3\log^26}{4\kappa}.
\tag{5}
\]

It has complete Gaussian ceiling below \(741/1000\) at \(B_\star\), and below \(337/1000\) at \(B=1035/21296\), for \(\kappa\ge4096\). The two-radius construction improves the larger target further to (4). Neither displayed small-target ceiling reaches its gravitational value.

## Why the first two modes must stay together

Always use

\[
f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad q=xuv/p.
\tag{6}
\]

At the scalar boundary only for evaluating a finite-mode envelope, put
\(x=e^{i\theta}\), \(|u|=|v|=|p|=|q|=t\), and

\[
e_m=\operatorname{Re}(f_m-1),\quad
s=|\sin(\theta/2)|,\quad v=s\sqrt{1-s^2},\quad
z_m=N^{-1}\operatorname{Tr}U^m.
\tag{7}
\]

The original index itself is never integrated at a scalar pole boundary.
For its actual empirical gauge measure,

\[
\boxed{|z_2|\ge(2|z_1|^2-1)_+.}
\tag{8}
\]

The physical quotient-root identity gives

\[
e_1\le
\max_{a\in[a_-,a_+]}
2\{B_t^2s^2+2aB_tv-a^2s^2\},
\]
\[
e_2\le-8v^2+4h_tv,
\tag{9}
\]
\[
a_-=\frac{1-t}{1+t},\quad
a_+=\frac{1+t}{1-t},\quad
B_t=\frac{2t\sqrt{1+t^2}}{1-t^2},\quad
h_t=\frac{4t^2+2t^4}{(1-t^2)^2}.
\]

Both activities in (9) use one scalar phase. They are then applied to the same two moments in (8). In particular a large first moment pays the retained negative second activity on the relevant scalar interval.

The fixed \(t=1/6\) certificate proves

\[
e_1|z_1|^2+\frac{e_2}{2}|z_2|^2\le\frac4{25}
\tag{10}
\]

on the full scalar interval and every transverse phase. Its sole polynomial step is a degree-six rational inequality with positive Bernstein coefficients on the fixed interval \([7/50,6/25]\). All remaining intervals have elementary analytic bounds, including the region where the second activity can be positive.

For the sharper two-radius theorem, the exact complementary head inequalities are

\[
\boxed{
\begin{aligned}
e_1|z_1|^2+\frac{e_2}{2}|z_2|^2
&\le\frac{91}{432},
&&t=\frac15,\quad |z_1|^2\le\frac7{12},\\
e_1|z_1|^2+\frac{e_2}{2}|z_2|^2
&\le\frac3{25},
&&t=\frac3{20},\quad |z_1|^2\ge\frac7{12}.
\end{aligned}}
\tag{11}
\]

The second inequality reduces to one degree-four rational polynomial, certified by positive Bernstein coefficients on \([3/5,4/5]\) and \([4/5,1]\). It uses the exact moment constraint (8), rather than a hypothetical independently chosen second mode. The complete proofs and certificate integers are in the two companion records.

The entire positive higher tail obeys

\[
\sum_{m\ge3}\frac{[e_m]_+}{m}
\le
T(t):=\frac{8t^6(1+t^6)}
{3(1-t^2)(1-t^6)^2},
\]
\[
T(1/5)<1/5000,\qquad T(3/20)<1/30000.
\tag{12}
\]

Thus the tail in (2) includes every original mode. Negative higher activities are discarded only from the upper comparison, after the complete source is retained.

## Exact complete inner period

Use the actual strict scalar radius

\[
|x|=r_N=e^{-\delta_N},\qquad
\delta_N=\frac1{\log(N+e)}.
\tag{13}
\]

For each original unitary matrix and each fixed scalar fugacity, take the **whole** transverse coefficient period

\[
\mathcal C_{N,k}(U,x)=
\frac1{(2\pi i)^3}
\int_{|u|=|v|=|p|=t}
F_N(x,u,v,p;U)u^{-k_2}v^{-k_3}p^{-k_4}
\frac{du}{u}\frac{dv}{v}\frac{dp}{p},
\]
\[
F_N=\exp\left[
\sum_{m\ge1}\frac{f_m}{m}
\{p_mp_{-m}-1\}\right].
\tag{14}
\]

This period is independent of the common transverse radius \(0<t<1\). During its complete simultaneous radius homotopy, \(|q|=r_Nt<1\); the regular source stays in its strict chamber and the scalar pair denominators are unchanged. Consequently there is no scalar contact or transverse radial sidewall in this identity.

Partition the original gauge group by

\[
\mathcal G_1=\{|z_1|^2\le7/12\},\qquad
\mathcal G_2=\{|z_1|^2>7/12\}.
\tag{15}
\]

Choose \(t=1/5\) for the complete period (14) on \(\mathcal G_1\), and \(t=3/20\) on \(\mathcal G_2\). Then perform the gauge integral and the entire outer scalar Cauchy integral. At every finite rank this gives exact original arrays

\[
\boxed{c_N=c_N^{(1)}+c_N^{(2)}.}
\tag{16}
\]

The hard gauge boundary in (15) is not moved. Each part retains all transverse phase circles and the full scalar circle. No restricted external phase packet is carried from one torus to another.

The rule depends on the original gauge moment, and the exact operation is done before its coefficient estimate. No Jacobian for a gauge deformation is present. Common-gauge invariance allows the normalized U coordinates for the original SU integral, with its complete subtraction retained:

\[
e^{-\sum_m f_m/m}
=(1-x)e^{-\sum_m(f_m-x^m)/m}.
\tag{17}
\]

The factor in (17) is uniformly bounded at both fixed transverse radii.

The finite first and second activities at (13) differ from (9) by \(O(\delta_N)\), uniformly in all phases. The complete Haar smoothing preserves those two signed activities and adds an \(o(N^2)\) error. For every remaining mode its exact positive correction is bounded by

\[
\min\{1-r_N^m,C_t t^m\},
\]

whose full sum divided by \(m\) is \(o(1)\). The Weyl prefactor and scalar diagonal factor also have subquadratic logarithms. This is the existing completed slow-radius estimate, applied at two fixed radii; it does not discard a high scalar mode or replace the original gauge cycle.

Equations (11)–(17) therefore prove, for every charge \(a\in\mathbb Z^4\),

\[
\boxed{
|c_N^{(j)}(a)|
\le
\exp\left[
N^2(C_j+\eta_N)+\delta_Na_1
+\beta_j(a_2+a_3+a_4)\right],
\qquad \eta_N\to0.
}
\tag{18}
\]

The sequence \(\eta_N\) is uniform in every physical phase and in the charge. Polynomial window counting gives (3). Completing the square on the **entire** four-charge lattice in (18), followed by the weighted \(\ell^2\) triangle inequality in (16), gives (4). The exact positive Taylor certificates
\(\log5<161/100\) and \(\log(20/3)<949/500\)
produce the rational constants displayed there.

## Original-gauge weight and entire exterior

The same proof permits any original-gauge multiplier \(\chi_N(U)\) that is independent of the physical fugacities, invariant under common gauge rotation, and satisfies \(|\chi_N|\le1\). At fixed \(U\) it does not change the complete period identity (14), and it commutes with the partition (15). After that exact identity, the pointwise energy estimate simply uses \(|\chi_N|\le1\). No unweighted signed asymptotic or positive-coefficient inference is involved.

This extension also applies to the single-radius bound (5): its joint-mode and Haar estimates are pointwise on the original gauge cycle. Thus the same weighted arrays have cap \(4/25+4479072/76184115875+2B\log6+3\log^26/(4\kappa)\), and the smaller target's whole neutral band and completed exterior inherit the sharper ceiling \(337/1000\) for \(\kappa\ge4096\).

Thus (18) and the resulting local and full Gaussian bounds apply unchanged to the actual finite neutral-band multiplier

\[
\chi_N^{\mathcal B}(U)=e^{-Q_N(U)}
\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}
\frac{Q_N(U)^k}{k!},\qquad 0\le\chi_N^{\mathcal B}\le1.
\tag{19}
\]

All degrees in (19), all higher fields already represented by the original source, and the original physical Cauchy coefficients remain.

There are two direct complete-current consequences.

* The strongly unstable phase array on the optimized torus from [original-phase-continuation.md](original-phase-continuation.md) satisfies an exact identity \(c_N=c_N^{\rm strong}+e_N\). Its complete error has local cap \(5S_\star/6\) and Gaussian cap \(11S_\star/12\). Both are smaller than (3)–(4). Subtracting that completed error therefore gives the same new ceilings for the **entire** original strongly unstable current.
* The whole neutral-band exterior in [unstable-neutral-pressure.md](unstable-neutral-pressure.md) is its full band array minus the evaluated patch and its retained bridge/overlap terms. Their completed subgravity errors remain below (3)–(4). Applying the weighted theorem to (19), then using that exact identity, gives the same improved ceiling for the **entire** actual band exterior.

These statements do not intersect masks on different tori. They compare exact coefficient arrays after the relevant whole-period identities have already been established. The global new cap concerns all of each assigned exterior, while its signed value remains unevaluated.

## A genuine modulus barrier above gravity

The gain in (3)–(4) does not make a gauge-dependent common transverse radius sufficient to reach gravity. A single fixed probability density gives an obstruction for the corresponding complete-modulus variational estimates at **every** common radius.

For \(0<t<1\), set

\[
c_t=\frac{1-it}{1+it},\qquad
x=c_t^2,\qquad u=v=-it,\qquad p=q=itc_t.
\tag{20}
\]

These are balanced boundary phases of a legal inward scalar family. Direct algebra gives

\[
f_1-1=
\frac{8t^2}{(1-t^2)^2}
-i\frac{4t}{1-t^2}.
\tag{21}
\]

Use the radius-independent probability density

\[
d\rho(\varphi)=(1+\cos\varphi)\frac{d\varphi}{2\pi}.
\tag{22}
\]

It has \(z_1=1/2\) and every \(z_m=0\) for \(m\ge2\). Thus its **complete** source-plus-Haar boundary energy, with no source tail omitted, is

\[
\mathcal E_t(\rho)=\frac{2t^2}{(1-t^2)^2}\ge2t^2.
\tag{23}
\]

One may replace the cosine coefficient by \(1-\epsilon\) and let \(\epsilon\downarrow0\) if strict positivity of the density is desired. This leaves the variational obstruction unchanged.

For either small target, every common-radius complete phase-and-gauge modulus envelope is consequently at least

\[
\inf_{0<t<1}
\left\{-2B\log t+\frac{2t^2}{(1-t^2)^2}\right\}
\ge
\inf_{t>0}\{-2B\log t+2t^2\}
=\boxed{B\{1+\log(2/B)\}.}
\tag{24}
\]

The same obstruction holds for the idealized bound obtained by choosing a common radius as a function of the limiting gauge measure alone, before taking the full transverse and scalar phase maximum: the one density (22) works for every possible radius assigned to it. In particular it applies to the class containing the two-radius moment rule used above. It does not authorize reversing a minimum and maximum.

Both prescribed \(B\)'s satisfy \(B<1/6\) and \(S_B<\pi B\). The latter follows directly from their explicit gravitational values: \(45\sqrt2<68\) for \(B_\star\), and \(22\sqrt{2115}<1035\) for the smaller target. Also

\[
\log12=3\log2+\log(3/2)>\frac{12}{5},
\qquad \pi<\frac{22}{7}.
\]

Therefore the lower barrier in (24) exceeds gravity by a fixed positive amount:

\[
\boxed{
B\{1+\log(2/B)\}-S_B>\frac{9B}{35}>0.
}
\tag{25}
\]

This is a lower bound on the stated modulus estimators, not on the original signed index or any coefficient. It explains why a further small adjustment of those radii cannot close the entropy problem.

The barrier does not cover a radius that also depends on the scalar phase after a completed full inner coefficient identity, nor a genuinely signed gauge/electric cancellation. The existing charge-matched local radial Hessian does not establish the global fixed-phase saddle needed to rule out that larger class. No such minimax interchange is made here.

## Remaining signed problem

The full original array, the actual neutral band, and their completed strongly unstable exterior now have the global ceilings (3)–(4). These improve the inherited complete ceiling, with every original mode and outside current accounted for. They still exceed \(S_\star\); the smaller target also remains above its gravitational value.

The native and supporting slow-radius signed amplitudes are not inferred from this coefficient theorem. Their shrinking bath margins, complete scalar contacts, weighted Hardy returns, and original Bethe incidence retain their separate scope. The completed stable-region amplitude and the evaluated unstable neutral patch remain inputs, with their full outside current preserved.

The next substantive step is a completed signed inner-period or gauge mechanism on the retained exterior, or a scalar-phase-dependent complete contour whose whole estimate evades (25). Another modulus-only constant refinement within the present radius class cannot decide the original gravity comparison.
