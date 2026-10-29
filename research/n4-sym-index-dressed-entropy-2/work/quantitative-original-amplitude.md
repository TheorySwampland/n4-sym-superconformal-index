# Quantitative boundary of the original amplitude continuation

Date: 2026-10-28. Thirteenth analytic batch, starting from `5ef911a`. Status: a sharp complete-modulus obstruction and an explicit higher-bath degeneration are established for extending the unfiltered \(G_0\) theorem to the native quarter phase. The exact real Gross–Witten–Wadia pressure does not repair the straight-plane comparison. At \(t=2/9\), its required signed loss stays bounded below as \(\delta\downarrow0\), whereas the actual resonant Gaussian comparison tail has only an \(O(\delta)\) rate. A Hölder separation of the first real pressure from that complete bath necessarily loses the GWW improvement. The original native amplitude and its full return remain unresolved. No claim about their sign or pressure follows from these comparison obstructions.

The unit entry and [twelfth continuation](../output/twelfth-continuation.md) were read in full. The exact all-mode cycle and fixed-neighborhood theorem in [mixed-strength-cycle.md](mixed-strength-cycle.md), and the native full-source inequalities in [first-field-native-bath.md](first-field-native-bath.md), are used without rechecking their unchanged proofs. The Markdown style skill is applied. One fixed algebraic evaluation was used to inspect the new constants; no parameter scan, child assignment, report edit, or commit was performed.

## Original cycle and exact comparison

Keep the complete physical letter, its balancing relation, and the original SU subtraction:

\[
f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad q=xuv/p,
\qquad \Gamma=\sum_{m\ge1}\frac{f_m}{m}.
\tag{1}
\]

Write \(f_1=a+ib\), with \(a>1\). For any unit complex number \(g\) with \(u_g:=\operatorname{Re}g>0\), rotate both real coordinates of the first standard Gaussian by a square root of \(g\), and put

\[
\alpha=\sqrt{g f_1},\qquad A=\operatorname{Re}\alpha.
\tag{2}
\]

The entire original index is still the exact all-mode integral

\[
\begin{aligned}
I_N={}&e^{-\Gamma}\frac g\pi\int_{\mathbb C}e^{-g|Z_1|^2}
\mathbb E_{Z_{\ge2}}
\int_{U(N)}\exp\left[
\alpha(Z_1p_1+\overline Z_1p_{-1})
+\sum_{m\ge2}\sqrt{\frac{f_m}{m}}
(Z_mp_m+\overline Z_mp_{-m})
\right]dU\,d^2Z_1.
\end{aligned}
\tag{3}
\]

The same square root appears on each mode's two slots. The original common rotation makes the normalized U integral equal to the intended SU current, with \(e^{-\Gamma}\) retained. The first-plane rotation has decaying end caps throughout its path because its Gaussian real part stays positive. The finite-rank infinite-mode passage is the completed one in the saved theorem. A rank-dependent choice of \(g\) is also legal when its real part stays uniformly positive; no unretained end term is introduced below.

Take the modulus **before** the gauge integration in this same representation. Every Gaussian can then be integrated positively, giving the exact comparison

\[
\boxed{
\mathfrak M_N(g)
=\frac{|e^{-\Gamma}|}{u_g}
\int_{U(N)}
\exp\left[
\frac{A^2}{u_g}|p_1|^2
+\sum_{m\ge2}\frac{\kappa(f_m)}m|p_m|^2
\right]dU,}
\tag{4}
\]
\[
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2}\ge0.
\]

Thus (4) retains every higher source mode. It is the completed absolute comparison of (3), not the modulus of the already integrated signed Toeplitz value.

There is a sharp elementary identity

\[
A^2-a u_g
=\frac{|f_1|-\operatorname{Re}(g\overline{f_1})}{2}\ge0.
\tag{5}
\]

Equality occurs at \(g=f_1/|f_1|\), which is admissible because \(a>0\). Hence

\[
\boxed{\inf_{\operatorname{Re}g>0}\frac{A^2}{u_g}=a.}
\tag{6}
\]

Even the optimal plane cannot reduce the integrated first-mode modulus below the original real activity \(a\).

The strictly positive density \(\rho(\theta)=1+\tfrac12\cos\theta\) has first moment \(1/4\) and every other nonzero moment zero. Its complete Haar energy in (4) is

\[
\frac1{16}\left(\frac{A^2}{u_g}-1\right)
\ge\frac{a-1}{16}>0.
\tag{7}
\]

The positive-density Haar lower construction already used in [completed-scalar-period.md](completed-scalar-period.md) applies to this fixed density. All higher terms in (4) are nonnegative and may be left unrestricted. Whenever \(\log|e^{-\Gamma}|=o(N^2)\), it gives

\[
\boxed{
\liminf_{N\to\infty}N^{-2}\log\mathfrak M_N(g_N)
\ge\liminf_{N\to\infty}\frac{a_N-1}{16},}
\tag{8}
\]

for any admissible plane choices. The native family below satisfies the normalization condition. This is an evaluated positive rate of the complete comparison, not a lower bound on \(|I_N|\).

## The exact real GWW pressure leaves a positive interval

Let

\[
Z_N^{\rm GWW}(v)=\int_{U(N)}e^{Nv(p_1+p_{-1})}\,dU,
\qquad v\ge0.
\]

Its real quadratic pressure is

\[
P(v)=
\begin{cases}
v^2,&0\le v\le\tfrac12,\\
2v-\tfrac12\log(2v)-\tfrac34,&v\ge\tfrac12.
\end{cases}
\tag{9}
\]

These are the full real GWW branches, in the normalization of [Copetti–Grassi–Komargodski–Tizzano, equation (3.8)](https://arxiv.org/html/2008.04950v2#S3.SS1), with their coupling equal to \(2v\). The first branch also follows immediately from the exact Haar square completion and the admissible density \(1+2v\cos\theta\).

At a first field \(|Z_1|=rN\), with the higher linear slots set to zero solely to test a proposed pointwise comparison, the best real-pressure envelope is

\[
\Psi_g(r)=-u_g r^2+P(|A|r).
\tag{10}
\]

The higher slots are not being deleted from (3). A global comparison must in particular be valid at these values of its field variables.

Choose \(r_g=1/(4|A|)\). The real gauge potential is then strictly inside the ungapped branch: \(|A|r_g=1/4\). Equations (5)–(6) give

\[
\boxed{
\Psi_g(r_g)
=\frac1{16}\left(1-\frac{u_g}{A^2}\right)
\ge\frac{a-1}{16a}>0.}
\tag{11}
\]

Consequently the exact gapped real GWW pressure improves the large-field bound but cannot remove the entire intermediate interval for any \(a>1\). This conclusion is independent of \(b\). A completed signed Toeplitz loss remains necessary even when the real comparison pressure is evaluated exactly.

The best unintegrated quadratic coefficient has a second useful form. For \(1<a<2\),

\[
\boxed{
\inf_{|g|=1,\ \operatorname{Re}g>0}
\{A^2-u_g\}
=\frac{|f_1|-|2-f_1|}{2}>0.}
\tag{12}
\]

Indeed \(u_g-A^2=\operatorname{Re}[g(1-f_1/2)]-|f_1|/2\), whose maximum is \((|2-f_1|-|f_1|)/2\). Its maximizing plane is admissible because \(a<2\). A fixed translation of the Gaussian plane adds linear and constant terms and cannot change (12).

At the old rational supporting reference, \(f_1=(297-240i)/169\), equations (11)–(12) give

\[
\Psi_g(r_g)\ge\frac8{297},
\qquad
\inf_g(A^2-u_g)
=\frac{\sqrt{145809}-\sqrt{59281}}{338}>\frac25.
\tag{13}
\]

For the last inequality, use \(\sqrt{145809}>381\) and \(\sqrt{59281}<244\). Nearby strict physical points retain positive fixed margins. This does not exclude a signed \(G_0\) theorem there, but it quantifies how much stronger it must be than a straight-plane modulus argument. No one-mode saddle is promoted to the full physical source.

## Native first-mode margin

The native physical family is

\[
x=ir,\quad u=v=it,\quad p=te^{-i\pi/4},\quad q=rp,
\quad r=e^{-\delta},\quad
t\in\{1/4,2/9\},
\quad \delta_N=\frac1{\log(N+e)}.
\tag{14}
\]

At \(t=2/9\), the exact root-limit first activity is

\[
f_1(1)=a_0+ib_0,
\quad
a_0=\frac{4100-288\sqrt2}{7873-3060\sqrt2},
\quad
b_0=\frac{8989-1296\sqrt2}{7873-3060\sqrt2}.
\tag{15}
\]

Direct rational bounds, for example \(707/500<\sqrt2<99/70\), give

\[
\frac{41}{1000}<a_0-1<\frac1{24},
\qquad 2<b_0<\frac{41}{20}.
\tag{16}
\]

In particular \(a_0-1>1/25\). Since both \(|f_1(1)|\) and \(|2-f_1(1)|\) are less than \(23/10\),

\[
\frac{|f_1(1)|-|2-f_1(1)|}{2}
=\frac{2(a_0-1)}{|f_1(1)|+|2-f_1(1)|}
>\frac2{115}.
\tag{17}
\]

The inherited source estimates give \(|\partial_r f_1|<4\) and \(|\partial_r\operatorname{Re}f_1|<3\). Therefore, for \(r\ge9999/10000\),

\[
\boxed{
\operatorname{Re}f_1(r)-1>\frac1{25},
\qquad
\inf_g(A^2-u_g)>\frac1{60}.}
\tag{18}
\]

For the second inequality, (12)'s expression is Lipschitz in \(f_1\) with constant one, and \(2/115-1/2500>1/60\). Consequently the actual slowly regulated native family eventually has

\[
\boxed{
\Psi_{g_N}(r_{g_N})>\frac1{416},
\qquad
\liminf N^{-2}\log\mathfrak M_N(g_N)>\frac1{400}.}
\tag{19}
\]

The first inequality uses \((a-1)/a>1/26\), and the second uses (8). The first-mode comparison cost thus does not tend to zero with the regulator. The same obstruction is larger at \(t=1/4\); the smaller \(t=2/9\) already suffices to exhibit it.

## The complete resonant bath has an exactly slow tail

The native fourth activity is real and, for \(r\) sufficiently close to one, positive:

\[
\boxed{
f_4=1-D_4,
\qquad
D_4=(1-r^4)\frac{(1-t^4)^2}{(1+t^4)(1+r^4t^4)}.}
\tag{20}
\]

Thus \(\kappa(f_4)=f_4\), and

\[
0<D_4<1-r^4<4\delta,
\qquad
D_4=4\left(\frac{1-t^4}{1+t^4}\right)^2\delta+O(\delta^2).
\tag{21}
\]

Retain the entire higher Gaussian comparison and put

\[
\mathfrak B(\delta)=\prod_{m\ge2}(1-\kappa(f_m))^{-1}.
\]

Its finiteness at every fixed \(\delta>0\) follows from the inherited complete bath bounds in [signed-marker-field.md, equation (43)](../tmp/signed-marker-field.md):

\[
\kappa(f_m)\le1-\frac{1-r^m}{8},
\qquad
\kappa(f_m)\le r^m+16t^m\quad(m\ge2).
\tag{22}
\]

They also imply \(\log\mathfrak B=O(\delta^{-1}\log(1/\delta))\), by splitting at a fixed multiple of \(\delta^{-1}\log(1/\delta)\). This cost is subquadratic when \(\delta=1/\log(N+e)\).

The rate of its macroscopic fourth-field tail is nevertheless sharp and small. Independence gives the **complete** identity

\[
\boxed{
\mathbb E\left[
\mathbf1_{\{|Z_4|>RN\}}
e^{\sum_{m\ge2}\kappa(f_m)|Z_m|^2}
\right]
=\mathfrak B(\delta)e^{-D_4R^2N^2}.}
\tag{23}
\]

Every other higher field is unrestricted and integrated in (23). There is no omitted physical source or Gaussian tail. In particular a fixed-threshold analytic-norm exterior that includes this event cannot have a uniform positive quadratic loss under this comparison. Its rate is at most \(D_4R^2=O(\delta)\).

This is the precise failure in transplanting the fixed-neighborhood proof: its bounded first-field interval pays a fixed positive quadratic cost such as (18), while the full higher-field Chernoff loss at a fixed threshold vanishes. Taking a threshold of order \(\delta^{-1/2}\) can compensate that loss, but then the remaining analytic potential family and its strip are no longer fixed. The old compact-family debit cannot be invoked with an unchanged constant.

## Hölder separation loses the real GWW improvement

There is a separate obstruction to replacing that compact-family argument by the exact first real pressure while bounding the bath independently. Let \(p,q>1\), \(p^{-1}+q^{-1}=1\). Applied to the real part of the full linear Toeplitz source, Hölder and the exact quadratic bound on its entire higher part give

\[
|T_N|\le
\bigl[Z_N^{\rm GWW}(p|A|r)\bigr]^{1/p}
\exp\left[q\sum_{m\ge2}\kappa(f_m)|Z_m|^2\right],
\quad |Z_1|=rN.
\tag{24}
\]

After Gaussian integration of the higher fields, this particular full comparison is finite only if \(q\kappa(f_m)<1\) for every mode. The fourth mode alone forces

\[
q<\frac1{f_4},
\qquad
\boxed{p>\frac1{1-f_4}=\frac1{D_4}>\frac1{4\delta}.}
\tag{25}
\]

The condition is necessary for the displayed comparison, not for the original signed integral.

For every fixed \(r>0\), (9) and (25) imply

\[
\frac1p P(p|A|r)
=2|A|r-
\frac{\tfrac12\log(2p|A|r)+\tfrac34}{p}
\longrightarrow2|A|r.
\tag{26}
\]

For \(p\asymp\delta^{-1}\), the discarded correction is only \(O(\delta\log(1/\delta))\). Thus the exact real GWW comparison degenerates to the earlier linear source bound, rather than supplying a fixed improvement on the native macroscopic annulus.

This conclusion is compatible with finite rank. Haar smoothing gives uniformly for real \(v\ge0\)

\[
\log Z_N^{\rm GWW}(v)
\le N^2P(v)+C N\log(N+1)+C Nv.
\tag{27}
\]

For a direct justification, the smoothed empirical measure converts the first potential to \(v e^{1/(2N)}\), whose pressure differs from \(P(v)\) by at most \(2v(e^{1/(2N)}-1)\), since \(|p_1|/N\le1\). The usual Haar diagonal prefactor costs \(O(N\log N)\). Dividing (27) by \(p\) leaves only \(o(N^2)\) error when \(p\asymp\log N\). The failure in (26) is therefore a quadratic-rate failure, not an uncontrolled finite-rank remainder.

## Required new input and scope

The completed first-plane comparisons establish three quantitative boundaries:

* At the old rational witness, the smallest planar quadratic deficit exceeds \(2/5\). The full signed original amplitude cannot be inferred from a real-pressure envelope there.
* At native \(t=2/9\), even the most favorable straight plane leaves the explicit positive interval (19). A signed debit that merely tends to zero with \(\delta\) is insufficient.
* The exact complete bath tail (23) has rate \(O(\delta)\), and the Hölder route (25)–(26) cannot turn it into a fixed real GWW gain.

The new [native clock-energy criterion](native-clock-energy.md) supplies a uniform first-harmonic force on its retained original-gauge current. It also constructs positive-energy profiles with quarter-orbit concentration. These facts do not provide a fixed analytic strip: a non-clock first-sine graph can meet a genuine scalar wall after displacement of order \(\delta\). In the auxiliary representation, the analogous difficulty is the complete resonant bath, whose small tail rate was computed above. A uniform signed joint-field estimate, or a pole/contact-completed original-gauge deformation, is still needed to absorb the positive losses (18)–(19).

The prefactor itself causes no native quadratic pressure problem. From the exact factorization in (1), its transverse products remain finite and nonzero as \(r\uparrow1\), and

\[
\log|G_0|
=\frac{\pi^2}{96\delta}+O(\log(1/\delta)).
\tag{28}
\]

Indeed, in \(-\log|(ir;ir)_\infty|\), only logarithmic-series indices divisible by four contribute a \(\delta^{-1}\) term; their sum is one quarter of \(-\log(r^4;r^4)_\infty\). The other congruence classes cost \(O(\log(1/\delta))\), and the original SU exponential is bounded on this native approach. Hence \(\log|G_0|=O(\log N)\) for the specified regulator. The unresolved issue is the signed return \(I_N-G_0\), not this explicit endpoint normalization.

No new native \(G_0\) amplitude theorem is asserted. No original outside-phase current, contact, higher mode, scalar pole endpoint, or SU term is removed by this record. The fixed strict-torus theorem in [weak-strength-pressure.md](weak-strength-pressure.md) and the new [original phase continuation](original-phase-continuation.md) have their own completed domains; these estimates do not silently enlarge either domain to the native slowly regulated quarter phase.
