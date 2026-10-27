# Uniform first-mode ray and complete-bath pressure

Date: 2026-10-27. Batch 57, baseline 35a9ac0. The exploration entry was read in full, together with the current phase-torus reduction. The physical first-mode image on its exceptional set stays uniformly away from the positive real ray. This gives an explicit admissible ray and a source-uniform reduction to a signed macroscopic core plus an exact outer tail. A separate finite-rank energy argument bounds a nonempty exceptional strip below the gravitational comparison target. Every higher mode and the physical scalar remain present. No phase scan, old numerical rerun, or independent review is used.

## Uniform source

Use the complete balanced phase family from the [phase-torus bath theorem](one-nome-phase-torus-stable-bath-56.md):

\[
 1\le\vartheta\le\frac{13}{10},\qquad
 P=e^{-\vartheta/17},\quad Q=P^{50},\quad X=e^{-\vartheta},
 \qquad |p|=P,\quad |q|=Q,\quad |x_j|=X,\quad
 pq=x_1x_2x_3.
 \tag{1}
\]

All four original phases are independent. Set

\[
 f_m=1-\frac{\prod_{j=1}^3(1-x_j^m)}{(1-p^m)(1-q^m)},
 \quad f=f_1,\quad
 H_N=\sum_{m\ge2}\frac{f_m}{m}|P_m|^2,\quad
 Z_N=\mathbb E_{\mu_N}e^{f|P_1|^2+H_N},
 \quad \mathcal I_N=\mathcal C^{-1}Z_N.
 \tag{2}
\]

Here \(\mu_N\) is probability Haar measure and \(\mathcal C\) is the original rank-independent \(SU\) scalar. Define

\[
 \rho=\frac{19}{20},\quad \delta_0=\frac1{60},\quad
 a_m=\max(\operatorname{Re}f_m,0),\quad
 D_\omega=\sum_{m\ge2}a_m,\quad
 D_0=\frac{15\rho^2}{1-\rho}=\frac{1083}{4}.
 \tag{3}
\]

The [sector estimate](one-nome-torus-higher-mode-sector-56.md) proves uniformly
\[
 a_m\le1-\delta_0,\qquad |f_m|\le15\rho^m,\qquad
 D_\omega\le D_0,\qquad
 |\mathcal C|^{\pm1}\le20^{150}.
 \tag{4}
\]

The bath constants
\[
 B_\infty=\prod_{m\ge2}(1-f_m)^{-1},\qquad
 C_b=\prod_{m\ge2}(1-a_m)^{-1},\qquad
 K_B=e^{60D_0}
 \tag{5}
\]
therefore obey \(|B_\infty|^{\pm1}\le K_B\) and \(C_b\le K_B\).

## Separation of the physical first-mode image

Put \(t=1-f\). The same elementary disk-angle estimate used for the higher modes now gives
\[
 |\arg t|\le3\arcsin X+\arcsin P+\arcsin Q.
 \tag{6}
\]
The source moduli satisfy \(P<19/20\), \(X<3/8\), and \(Q<1/16\). Moreover,
\[
 \arcsin P<\frac{13}{10},\qquad
 \arcsin X<\frac25,\qquad
 \arcsin Q<\frac1{15}.
 \tag{7}
\]
For the first two comparisons, use
\[
 \frac{13}{10}-\frac{(13/10)^3}{6}
 +\frac{(13/10)^5}{120}-\frac{(13/10)^7}{5040}
 >\frac{19}{20},\qquad
 \frac25-\frac{(2/5)^3}{6}>\frac38.
\]
For the third, \(\arcsin(1/16)\le1/\sqrt{255}<1/15\). Thus
\[
 |\arg t|<\frac{77}{30}<\frac{5\pi}{6}.
 \tag{8}
\]
In particular the sum of factor arguments already lies in \((-\pi,\pi)\), so (6) specifies the principal argument without a winding ambiguity. The modulus bounds are
\[
 |t|>
 \frac{(5/8)^3}{(39/20)(17/16)}
 =\frac{625}{5304}>\frac1{10},\qquad
 |t|<\frac{(11/8)^3}{(1/20)(15/16)}
 =\frac{1331}{24},
 \qquad |f|<57.
 \tag{9}
\]

On the closed exceptional set
\[
 \overline{\mathcal E}=\{\operatorname{Re}f\ge1\},
\]
one has \(\operatorname{Re}t\le0\). Equations (8)–(9) consequently imply
\[
 \boxed{|\operatorname{Im}f|>\frac{|1-f|}{2}>\frac1{20},
 \qquad 1\le|f|<57\quad\hbox{on }\overline{\mathcal E}.}
 \tag{10}
\]
Thus the physical exceptional image does not approach a real coupling \(f>1\). This conclusion uses the complete independent-phase source and holds on the whole scale interval, including \(\vartheta=1\).

## Explicit admissible ray

Define on \(\overline{\mathcal E}\)
\[
 v=e^{i\phi}
 =\frac{f}{|f|}\exp\!\left(-\frac{i}{2}\arg(1-f)\right).
 \tag{11}
\]
The principal \(\arg f\) lies in \((-\pi/2,\pi/2)\). Since
\[
 \cos\frac{\arg(1-f)}2>\cos\frac{5\pi}{12}>\frac14,
\]
the ray has the two uniform margins
\[
 \boxed{
 d:=\operatorname{Re}\frac vf
 =\frac{\cos(\arg t/2)}{|f|}>\frac1{228},\qquad
 A:=\operatorname{Re}\!\left[v\left(\frac1f-1\right)\right]
 =\frac{|t|\cos(\arg t/2)}{|f|}>\frac1{2280}.
 }
 \tag{12}
\]
The first margin ensures finite-rank convergence of the actual Laplace integral; the second makes its Gaussian core decrease.

For completeness, the entire bath transform is
\[
 B_N(s)=\mathbb E_{\mu_N}
 \left[e^{H_N}I_0(2\sqrt{s}\,|P_1|)\right],
 \qquad
 |B_N(s)|\le C_b
 \exp\!\left(2N|\operatorname{Re}\sqrt{s}|\right).
 \tag{13}
\]
The square-root branch disappears in the Bessel series. The [exact first-mode reduction](one-nome-first-mode-bath-reduction-42.md), equation (14), therefore gives
\[
 \boxed{Z_N=\frac vf\int_0^\infty e^{-vu/f}B_N(vu)\,du.}
 \tag{14}
\]
This is an absolutely convergent identity at every finite rank, with the complete bath retained.

There is also a uniform deformation from the positive ray to (11). Both endpoint angles belong to the same open damping interval
\(\{\psi:|\psi-\arg f|<\pi/2\}\). The positive-ray margin is
\(\operatorname{Re}(1/f)\ge1/57^2=1/3249\), and (12) bounds the other endpoint. Along the intervening angular segment, the margin is at least the smaller endpoint margin. Thus the closing arc at radius \(L\) is bounded by a source-independent fixed-rank multiple of
\[
 L\exp(-L/3249+2N\sqrt L),
 \tag{15}
\]
which tends to zero. No singularity, missing side contour, or large-rank approximation is used to obtain (14).

## Common macroscopic core and exact retained tail

The [rotated-bath theorem](one-nome-rotated-bath-macroscopic-core-46.md) uses only a strict higher-mode real-part gap and geometric decay. Both are uniform in (4). Here are common constants making its application explicit.

For each mode let
\[
 \alpha_m=\frac{1-\bar f_m/2}{|1-f_m/2|},\qquad
 \lambda_m^2=\alpha_mf_m,\qquad
 c_m=|1-f_m/2|-|f_m|/2.
 \tag{16}
\]
The complete finite-cutoff Gaussian representation in that theorem is exact. Its positive comparison satisfies
\[
 1\ge c_m\ge
 \frac{\delta_0}{1+|f_m|}
 \ge c_0:=\frac4{3489},\qquad
 1-c_m\le|f_m|.
 \tag{17}
\]
It follows that \(\prod_{m\ge2}c_m^{-1}\le C_0:=e^{D_0/c_0}\), uniformly. Fix
\[
 R=\rho^{-1/4},\qquad \ell=\log R,\qquad
 S_0=\sqrt{\frac{15}{c_0}}
 \sum_{m\ge2}\frac{(R^m+R^{-m})\rho^{m/2}}{\sqrt m},
 \qquad C_R=\frac{R^{-2}}{(1-R^{-2})^2}.
 \tag{18}
\]
The sum is finite because \(R\sqrt\rho<1\). It bounds the actual bath-field analytic norm constant for every source. Define
\[
 \begin{gathered}
 r_0=\min\left\{\frac{\ell}{2(R+R^{-1})},
                   \frac{\ell}{8S_0}\right\},\qquad
 \Delta=r_0^2>0,\qquad \kappa=\frac{\ell^2}{64S_0^2}>0,\\
 A_0=C_0C_R\exp(2+C_R+2S_0^2),\qquad
 \varepsilon_N=A_0R^{-N}+2eC_0e^{-\kappa N^2}.
 \end{gathered}
 \tag{19}
\]
The finite-bath Gaussian estimate and complete Fredholm remainder from that theorem, followed by its uniform cutoff removal, yield
\[
 \boxed{\sup_{\vartheta,\omega}\sup_{|s|\le\Delta N^2}
 |e^{-s}B_N(s)-B_\infty|\le\varepsilon_N.}
 \tag{20}
\]
All constants in (19) are explicit positive numbers independent of the source and rank. Their usefulness here is that \(\Delta\) is fixed; no assertion that it is numerically large is made.

Keep the actual signed tail
\[
 T_N(L;\omega)=\frac vf\int_L^\infty e^{-vu/f}B_N(vu)\,du.
 \tag{21}
\]
Using (20) only on \(0\le u\le\Delta N^2\), and integrating the full Gaussian model exactly, gives
\[
 \left|Z_N-\frac{B_\infty}{1-f}-T_N(\Delta N^2;\omega)\right|
 \le\frac{\varepsilon_N}{|f|A}
 +\frac{|B_\infty|}{|1-f|}e^{-A\Delta N^2}.
 \tag{22}
\]
Consequently the complete source family on \(\overline{\mathcal E}\) obeys
\[
 \boxed{
 \left|Z_N-\frac{B_\infty}{1-f}-T_N(\Delta N^2;\omega)\right|
 \le2280\varepsilon_N+
 10K_Be^{-\Delta N^2/2280}.
 }
 \tag{23}
\]
Multiplication by the bounded physical \(\mathcal C^{-1}\) gives the corresponding index formula. This is a uniform signed-core reduction, not a bound on the outer tail. In particular it never inserts the unweighted density error from batch 56 into an unstable Laplace integral.

The [Ward-tail obstruction](one-nome-first-mode-ward-tail-42.md), equations (26)–(27), still applies: when \(\operatorname{Re}f>1\), the rank-independent envelope
\(|B_N(s)|\le C_b e^{(|s|+\operatorname{Re}s)/2}\)
is nonintegrable after Laplace weighting along every proper unbounded contour. Equation (23) uses the stronger signed macroscopic-core estimate and leaves precisely the part for which that envelope is insufficient.

## Complete finite-rank energy bound

There is a separate useful bound that does not require estimating (21). The following argument works for any complete bath satisfying
\[
 a_m=\max(\operatorname{Re}f_m,0)\le1-\delta,\qquad
 D_\omega=\sum_{m\ge2}a_m<\infty,
 \qquad g:=\operatorname{Re}f>1.
 \tag{24}
\]
For the uniform family, take \(\delta=\delta_0\). A subsequently improved gap can be substituted without changing the proof.

Let \(N\ge2\), \(r_N=1-1/N\), and let \(\rho_N\) be the empirical eigenvalue measure. Denote its Poisson smoothing with parameter \(\sqrt{r_N}\) by \(\nu\), so
\[
 \nu_m=r_N^{m/2}(\rho_N)_m,\qquad
 E(\nu)=\sum_{m\ge1}\frac{|\nu_m|^2}{m},\qquad x=|\nu_1|<1.
\]
The exact smoothed Vandermonde inequality from [the nonlinear first-trace theorem](one-nome-first-trace-nonlinear-tail-42.md), equations (4)–(6), bounds the probability-Haar eigenvalue density by
\[
 \log\left(\frac1{N!}\prod_{i<j}|z_i-z_j|^2\right)
 \le-N^2E(\nu)+\frac{3N}{2}.
 \tag{25}
\]
The passage from the original source to its smoothed moments costs only order \(N\). Indeed \(1-r_N^m\le m/N\) and \(|(\rho_N)_m|\le1\), hence
\[
 g|P_1|^2+\operatorname{Re}H_N
 \le N^2\left[gx^2+
       \sum_{m\ge2}\frac{a_m}{m}|\nu_m|^2\right]
       +N(g+D_\omega).
 \tag{26}
\]
This is where geometric source decay is used; no positive constant bath coefficient is summed over infinitely many modes.

Combining (24)–(26), the full logarithmic density is bounded by
\[
 N^2\{(g-1+\delta)x^2-\delta E(\nu)\}
 +N(3/2+g+D_\omega).
 \tag{27}
\]
The exact constrained circle-energy inequality, proved in equation (7) of the same nonlinear first-trace note, is
\[
 E(\nu)\ge J(x),\qquad
 J(x)=
 \begin{cases}
 x^2,&0\le x\le1/2,\\
 \displaystyle\frac14-\frac12\log(2(1-x)),&1/2\le x<1.
 \end{cases}
 \tag{28}
\]
It is an inequality for the actual smoothed probability measure, not a Gaussian approximation.

For \(u=g-1>0\), maximizing \((u+\delta)x^2-\delta J(x)\) gives
\[
 x_*=\frac{1+\sqrt{u/(u+\delta)}}2,\qquad
 \boxed{
 F_\delta(u)=\frac{u+\sqrt{u(u+\delta)}}2
 +\frac{\delta}{2}
       \log\!\left(1-\sqrt{\frac{u}{u+\delta}}\right).
 }
 \tag{29}
\]
The critical point is the unique maximum on \((1/2,1)\), and its value exceeds the maximum \(u/4\) on \([0,1/2]\). The function \(F_\delta\) increases with \(u\), directly from its variational definition, and extends continuously with \(F_\delta(0)=0\).

Integrating (27) over the probability angular torus proves the complete finite-rank bound
\[
 \boxed{
 |\mathcal I_N(\omega)|
 \le|\mathcal C(\omega)|^{-1}
 \exp\!\left[
 N^2F_\delta(\operatorname{Re}f_1-1)
 +N\left(\frac32+\operatorname{Re}f_1+D_\omega\right)\right],
 \qquad N\ge2.
 }
 \tag{30}
\]
For the full physical exceptional family, (4) and (9) give the simple uniform version
\[
 |\mathcal I_N(\omega)|
 \le20^{150}
 \exp\!\left[N^2F_{1/60}(\operatorname{Re}f_1-1)
                  +\frac{1317}{4}N\right].
 \tag{31}
\]
The exact physical normalization has only the displayed rank-independent cost. Negative higher-mode real parts were discarded in this upper bound; retaining them can improve it.

## Explicit subthreshold strip

Two rational comparisons make (30) useful without a parameter scan. First,
\[
 F_{1/60}\!\left(\frac9{50}\right)
 =\frac{54+\sqrt{3186}}{600}
 +\frac1{120}\log\!\left(1-\sqrt{\frac{54}{59}}\right)
 <\frac4{25}.
 \tag{32}
\]
Indeed \(\sqrt{3186}<113/2\), \(\sqrt{54/59}>19/20\), and \(\log20>29/10\). These inequalities bound the right side strictly by
\((54+113/2)/600-(29/10)/120=4/25\).
Thus the complete strip \(1<\operatorname{Re}f_1\le59/50\) has an \(L^2\) upper rate strictly below the earlier target \(\eta_0>4/25\).

For any improved coefficient target \(\eta>3/10\), a wider strip is available:
\[
 F_{1/60}\!\left(\frac{13}{40}\right)
 =\frac{39+\sqrt{1599}}{240}
 +\frac1{120}\log\!\left(1-\sqrt{\frac{39}{41}}\right)
 <\frac3{10}.
 \tag{33}
\]
Here \(\sqrt{1599}<40\), \(\sqrt{39/41}>39/40\), and \(\log40>7/2\). Therefore the right side is strictly smaller than
\((39+40)/240-(7/2)/120=3/10\).
The logarithm bounds in (32)–(33) follow elementarily from \(e<11/4\): use \(e^{1/10}>11/10\) for \(\log20>29/10\), and \(\sqrt e<5/3\) for \(e^{7/2}<6655/192<40\).

Since the phase measure has mass one, (30) gives the same exponential upper rate for the actual \(L^2\) norm over either strip. In particular,
\[
 \limsup_{N\to\infty}\frac1{N^2}
 \log\|\mathcal I_N\|_{L^2(\{1<\operatorname{Re}f_1\le53/40\})}
 \le F_{1/60}(13/40)<\frac3{10}.
 \tag{34}
\]
Together with the closed stable-set bound from batch 56, this removes
\(\operatorname{Re}f_1\le53/40\) from any necessary \(L^2\) lower growth target strictly above \(3/10\). It does not control the deeper exceptional region. The companion [sharper pressure-strip theorem](one-nome-full-bath-pressure-strip-57.md) improves the higher-mode gap and therefore the removable strip through the same general inequality (30).

The two results have distinct roles. Equations (14) and (23) supply a globally admissible, source-uniform signed first-mode reduction on the entire exceptional family. Equation (30) supplies an actual full-integral upper bound on explicit portions of that family. The remaining macroscopic tail or deeper exceptional region still needs an additional estimate; no cancellation there has been assumed.
