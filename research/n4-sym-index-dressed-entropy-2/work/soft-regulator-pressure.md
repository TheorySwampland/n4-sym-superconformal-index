# A physical regulator for complete standard pressure

Date: 2026-10-28. Thirteenth analytic batch. Status: new regulator, full-numerator continuity, and simultaneous standard-determinant pressure theorems, awaiting independent review. The exploration entry and specified input were read in full. No parameter scan or independent review of an unchanged proof was used. **The complete isolated standard Bethe sum is evaluated on one legal all-rank regulator. The original index and its coefficient-window entropy remain unresolved.**

The horizontal flavour perturbation proposed for this batch is legal and removes the distinguished modular wall. A smaller torsion level is enough: replacing $\alpha$ by $\alpha+1/Q$ already removes that wall. A further much smaller, common real perturbation quantitatively separates every remaining soft eigenvalue while preserving the controlled hard spectrum. The complete nonbasic standard-residue sum then has zero upper quadratic absolute pressure, and the complete standard sum has the known positive basic rate $P_0$.

The decisive extra input is an actual pole residue of each eigenvalue viewed as an elliptic function of the physical flavour. The soft separation is therefore anchored. The deep-cusp determinant uses a different quantitative anchor, supplied by its complete rational-centre estimate. No generic nonvanishing or small exceptional measure is substituted for either anchor.

## Physical family

Put $L=\log4$. For every sufficiently large integer $N$, choose a prime

\[
\log^2N\le Q=Q_N\le2\log^2N,\qquad Q>53,\qquad Q\nmid N,
\]
\[
\delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha_0=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\tag{1}
\]

The inherited prime-existence argument applies through all integer ranks: the interval contains more primes than can divide $N$ once $N$ is large. Finite initial ranks can use arbitrary strict physical parameters and have no effect on the limits.

For a real number $s$, set

\[
\alpha(s)=\alpha_0+s,\qquad a(s)=e^{2\pi i\alpha(s)},
\qquad x(s)=a(s)^2,\qquad u(s)=v(s)=p/a(s),
\qquad p=q=e^{2\pi i\tau}.
\tag{2}
\]

Then

\[
xuv=pq,
\qquad |x|=e^{-\delta},\qquad |u|=|v|=\frac14,
\qquad |p|=|q|=\frac14e^{-\delta/2}.
\tag{3}
\]

Every final regulator below lies in the strict original chamber. Its radial data are exactly the original ones, and $s_N\to0$ preserves the limiting supporting point. The same $s_N$ is used for every standard label and every character at rank $N$.

Retain the exact normalization

\[
\mathscr D_H(s)=\prod_{\chi\ne1}\Lambda_\chi(s),
\qquad
\mathcal B_H(s)=(-1)^{N-1}\frac{\mathcal Z_H(s)}{\mathscr D_H(s)}.
\tag{4}
\]

Here $\mathcal Z_H$ is the complete gamma numerator with the original $SU(N)$ Cartan factor. No centre multiplicity, raw Jacobian, or power of $N$ is moved into that numerator.

## Actual numerator continuity

The [all-label numerator theorem](../tmp/tall-standard-numerator.md) extends to **every real sequence $s_N\to0$** in (2):

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\!\left(1+\sum_{H\ne H_{\rm basic}}|\mathcal Z_H(s_N)|\right)=0.}
\tag{5}
\]

This conclusion requires more than pointwise continuity of a finite-rank numerator. Its proof has two uniform parts.

For every sequence with growing horizontal label $m$, the complete product bound in the cited note is already uniform over all equal-flavour phases with the radii (3):

\[
\left|\log|\mathcal Z_{m,n,r}(s)|-N\log m\right|
\le\frac{\delta N^2}{2}+C\frac{N^2}{m^2}+CN\log(QN+1).
\tag{6}
\]

Thus those sequences retain zero pressure regardless of the rate at which $s_N\to0$.

For fixed $m$, perform the radial comparison to $\delta=0$ **while holding the current phase $s_N$ fixed**. The radial exponents, strip walls, and prime clearances are unchanged. In particular, the two interior walls are still $1/Q$ and $1-1/(2Q)$, with grid clearance at least $1/(2Qn)$. The endpoint-layer estimate and the logarithmic radial-derivative estimate therefore give, uniformly in $r$ and in the phase,

\[
\left|\log|\mathcal W_{m,n,r}(\delta,s_N)|
-\log|\mathcal W_{m,n,r}(0,s_N)|\right|
\le C_m\{\delta N^2\log(N+1)+N\log(QN+1)\}
=o(N^2).
\tag{7}
\]

The scalar Cartan factor is kept in its existing $O_m(N\log(QN+1))$ term; it is not evaluated at a possibly singular boundary argument. The original abelian factor stays uniformly nonzero near the limiting physical phase.

At the boundary, the exact Fourier reduction in the cited note remains valid with

\[
A_N=e^{2\pi im(-17/36+s_N)},\qquad
E_{\ell,N}=A_N^{2\ell}+A_N^{-2\ell}-2,
\]
\[
D_{\ell,N}=A_N^{2\ell}-A_N^{-2\ell}
+2A_N^{-\ell}-2A_N^\ell.
\tag{8}
\]

Its complete Fourier tail is bounded by

\[
\frac4{m^2L}\sum_{\ell>J}\ell^{-2}
+\frac8{m^3L^2}\sum_{\ell>J}\ell^{-3},
\tag{9}
\]

independently of $N,s_N,r$. Each fixed coefficient in (8) tends to its original rational-phase value. The same complete subsequence classification of the shear therefore gives the same cubic $P_{C,d}$: every nonbasic limit is nonpositive, and the only positive limit is the basic label. Combining this fixed-$m$ conclusion with (6) proves (5). This proof also covers the slower shift $s_N=1/Q$; a worst-case per-pair derivative estimate would miss that larger legal window.

## Complete basic amplitude

Use the additive electric representatives

\[
\Delta_1(\delta,s)=\frac1{18}+2s+\frac{i\delta}{2\pi},
\qquad
\Delta_2(s)=\Delta_3(s)=\frac{19}{72}-s+\frac{iL}{2\pi}.
\tag{10}
\]

Their sum is $2\tau+1$. The strict modular box of [the basic-residue proof](../tmp/supporting-standard.md) persists on a fixed rectangle $0\le\delta\le\delta_0$, $|s|\le s_0$. Indeed the quantities

\[
X_a=e^{-2\pi i\Delta_a/\tau},\qquad
\mathfrak q=e^{-2\pi i/\tau},\qquad Y_a=\mathfrak q/X_a
\]

depend continuously on $(\delta,s)$, and the original compact box lies strictly inside $|X_a|,|Y_a|<1$. After shrinking the fixed rectangle there are constants $\rho<1$ and $c>0$ with

\[
|X_a|,|Y_a|,|\mathfrak q|\le\rho,
\qquad
\left|\frac{\prod_a(1-X_a^k)}{1-\mathfrak q^k}\right|\ge c
\quad(k\ge1).
\tag{11}
\]

The full Cartan factor and modular product also stay nonzero. The exact alias argument and every modular-product remainder are therefore uniform on this two-parameter rectangle, giving

\[
\boxed{
\mathcal B_{\rm basic}(\delta,s)
=N\mathcal C(\delta,s)
\exp\!\left[-\frac{\pi iN^2\Delta_1(\delta,s)\Delta_2(s)^2}{\tau^2}\right]
[1+O(N^2\rho^N)].}
\tag{12}
\]

The prefactor $\mathcal C$ is the exact one in the cited proof with the parameters (10), and it is bounded above and away from zero. Hence every real $s_N\to0$ has

\[
\lim_{N\to\infty}N^{-2}\log|\mathcal B_{\rm basic}(\delta_N,s_N)|
=P_0>0.0270078920178706.
\tag{13}
\]

The complete finite-$N$ action in (12) is retained; replacing it by its limit inside the exponential is unnecessary and generally loses an unbounded subquadratic term.

## A rational centre without the distinguished wall

Choose first

\[
s_N^*=1/Q,
\qquad \alpha_*:=\alpha_0+1/Q
=\frac{-68Q+159}{144Q}+\frac{\tau}{2Q}.
\tag{14}
\]

For $Q>53$, its exact torsion order on the original torus is

\[
T=144Q.
\tag{15}
\]

After quotienting by any standard subgroup of order $N$, its order divides $T$ and remains divisible by $Q$, because $Q\nmid N$. Thus the number of translated sectors is at most $144$ as before.

For a modular matrix with bottom row $(c,d)$ and top row $(a,b)$, write

\[
\alpha_* /(c\tau+d)=A_*+\beta_*\tau'.
\]

The exact coefficients are

\[
\boxed{
\beta_* =\frac{17c}{36}+\frac{24d-53c}{48Q},
\qquad A_*=-\frac{17a}{36}+\frac{53a-24b}{48Q}.}
\tag{16}
\]

Put $K_1=24d-53c$, $J_1=53a-24b$ and retain the physical nome direction $K_0=24d-5c$. Then

\[
aK_1+cJ_1=24.
\tag{17}
\]

For a transformed layer count $g\mid N$, an exact integer or half-integer strip wall forces $Q\mid K_1$. Primitivity then gives $Q\nmid c,d,J_1$, and

\[
K_0\equiv48c\not\equiv0\pmod Q.
\tag{18}
\]

In particular, every exact wall has $K_0\ne0$. The formerly distinguished primitive direction $(c,d)=(24,5)$ gives $K_1=-1152$ and is never an exact wall for these primes. Every nonzero strip margin is at least $1/(144Q)$.

On an exact wall, the unit flavour factor retains its nontrivial $Q$-part, by (17). Its full horizontal alias is neither $1$ nor the forbidden $-1$. The two soft conditions still imply $Q\mid b_1$ or $Q\mid(M-b_1)$, respectively. The full root spacing and soft count are therefore unchanged from the nonzero-direction wall theorem. The [arithmetic companion](../tmp/soft-regulator-arithmetic.md) records these identities and the tested $Q^{-2}$ candidate.

The new [complete cusp-centre theorem](perturbed-cusp-pressure.md) consequently gives, for every standard label with reduced quotient height $Y\ge576Q\log(N+e)$,

\[
\boxed{
\log|\mathscr D_H(1/Q)|
\ge\frac{N-1}{2}\log\frac{NY}{y}
-C\left\{\frac{N^2}{Qg^2}+N\log(NQ+e)\right\}.}
\tag{19}
\]

Here $y=\operatorname{Im}\tau$, and the constant is uniform over all modular data, shear, and allowed prime. In particular, all deep labels have the common explicit lower anchor $\log|\mathscr D_H(1/Q)|\ge-A_N$, where

\[
A_N=C\{N^2/Q+N\log(NQ+e)\}.
\tag{20}
\]

## Physical-flavour pole anchor

Fix $N,\tau,H$ and a nontrivial actual character $\chi$. Let $E_1(z)=\partial_z\log\theta_1(z;\tau)$. As a function of the **physical** variable $\alpha$,

\[
\Lambda_\chi(\alpha)=\frac1{2\pi i}\sum_{h\in H}(1-\chi(h)^{-1})
\{E_1(h+2\alpha)+2E_1(h-\alpha)
-E_1(h-2\alpha)-2E_1(h+\alpha)\}.
\tag{21}
\]

The theta quasi-periods cancel, so this is elliptic on the original torus. Every pole is simple and belongs to $[2]^{-1}H$, a set of $4N$ points. Its zero degree is consequently at most $4N$.

At $h_0\in H$, put $z=\chi(h_0)$. Combining all coincident terms gives the exact residue

\[
\boxed{
\operatorname{Res}_{\alpha=h_0}\Lambda_\chi
=-\frac{(z-1)^4}{4\pi i z^2}.}
\tag{22}
\]

Every nontrivial finite character has an image point with $|z-1|\ge\sqrt3$, so one actual pole has residue modulus at least $9/(4\pi)$. Distinct poles are separated by $c/N$ on the fixed compact family of original tori. These facts provide a uniform analytic normalization; no small finite-rank value is used as the soft anchor.

For completeness, let $G_\tau$ be the torus Green function normalized so that $G_\tau(w)=\log|w|+O(1)$ near zero and $G_\tau\le C$ globally, with uniform constants on this base family. For an elliptic function $F$ with at most $4N$ simple poles, write its exact logarithmic divisor identity as

\[
\log|F(z)|=C_F+\sum_jG_\tau(z-z_j)-\sum_kG_\tau(z-p_k).
\tag{23}
\]

Evaluating the constant at the pole in (22), using its fixed residue, the pole spacing $c/N$, and the global upper bound on $G_\tau$, gives $C_F\ge-CN\log(N+e)$. Therefore, whenever $z$ stays at distance at least $\eta<1$ from every zero,

\[
\boxed{
\log|\Lambda_\chi(z)|\ge-CN\{\log(N+e)+\log(1/\eta)}.}
\tag{24}
\]

The bound holds for every label and every actual nontrivial character. It will only be multiplied over the polylogarithmic soft set.

## One common quantitative selection

Let $Y_{\max}=576Q\log(N+e)$ and take

\[
E_N=C\{T^2Y_{\max}+T\log(NTY_{\max}+e)\}
=O(Q^3\log N),
\]
\[
r_N=\frac{e^{-2E_N}}{C N^4T^2}.
\tag{25}
\]

Choose the constants larger than the fixed constants in the transition spectrum theorem. The [selection companion](../tmp/soft-regulator-selection.md) supplies the complete simultaneous argument summarized here.

The centre $\alpha_*$ stays at distance at least $c/(NT)$ from every point of $[2]^{-1}H$, uniformly for all labels. This follows from torsion clearance and $Q\nmid N$. On $|\alpha-\alpha_*|\le12r_N$, the full eigenvalues satisfy

\[
|\Lambda_\chi|\le CN^2T,
\qquad |\partial_\alpha\Lambda_\chi|\le CN^3T^2.
\tag{26}
\]

The derivative follows directly from (21) and the squared pole clearance. Thus every hard eigenvalue in the [compact and transition theorem](compact-bethe-spectrum.md) retains at least half of its centre modulus throughout this disk. Their total inverse cost stays $O(NE_N)$. Each label has at most $T=144Q$ remaining soft characters.

There are at most $N(1+\log N)$ standard labels. The zero divisors of all their retained soft eigenfunctions have total degree at most

\[
K_N=4N^2T(1+\log N).
\tag{27}
\]

Delete real intersections of zero disks of radius $\eta_N=r_N/(100(K_N+1))$. They remove less than $r_N/10$ from the real interval $[r_N/2,r_N]$. Outside them, (24) gives every retained soft character logarithmic inverse cost $O(N(E_N+\log N))$. Multiplying only these $T$ characters yields the full compact/transition cost

\[
\boxed{
\log|\mathscr D_H(1/Q+t)|\ge-CNT(E_N+\log N)
=-O(NQ^4\log N).}
\tag{28}
\]

The deep labels use their complete determinant anchor (20). On the same disk, (26) gives

\[
\sup\log|\mathscr D_H|\le B_N=CN\log(NT+e).
\tag{29}
\]

Apply the one-variable anchored Cartan estimate to $\mathscr D_H(1/Q+12r_Nz)$ on the unit disk, with centre lower bound $-A_N$, upper bound $B_N$, and exclusion parameter $H_N=6\log(N+e)+C$. The estimate is stated with explicit dependence in [Goldstein–Schlag–Voda, Lemma 2.2](https://arxiv.org/pdf/1609.09164): outside disks of total radius less than $e^{-H_N}$, the logarithm is at least $B_N-C H_N(A_N+B_N)$ on $|z|<1/6$. The fixed real interval in use lies inside that smaller disk after scaling.

Taking the union over every deep label removes less than another $r_N/10$. Importantly, the loss depends on $\log N$, while the disk radius $r_N$ is scaled out. Applying this estimate on a large fixed disk would incur an unnecessary $\log(1/r_N)$ loss. On the remaining interval points,

\[
\boxed{
\log|\mathscr D_H(1/Q+t)|
\ge-C\left\{\frac{N^2\log(N+e)}Q+N\log^2(NQ+e)\right\}.}
\tag{30}
\]

The two deleted sets have total length smaller than the interval length. Choose one real $t_N\in[r_N/2,r_N]$ outside their union and define

\[
\boxed{s_N=1/Q+t_N.}
\tag{31}
\]

This gives one legal physical regulator through every sufficiently large integer rank. Its construction uses actual zeros and quantitative anchors, rather than a qualitative generic choice. Equations (28) and (30) imply

\[
\boxed{
\max_H\log^+\frac1{|\mathscr D_H(s_N)|}
\le C\left\{NQ^4\log(N+e)+\frac{N^2\log(N+e)}Q
+N\log^2(NQ+e)\right\}=o(N^2).}
\tag{32}
\]

No arithmetic lower bound for a non-torsion moving zero is asserted or needed. Arithmetic controls the rational deep centre; the physical-flavour pole anchor and the finite simultaneous selection control the final regulator.

## Complete standard pressure

Combining (5) with (32) and the exact normalization (4) gives

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\!\left(1+\sum_{H\ne H_{\rm basic}}|\mathcal B_H(s_N)|\right)=0.}
\tag{33}
\]

Every standard character is present, and every complete finite-rank numerator and determinant is retained. The entire nonbasic sum is exponentially smaller than the basic term. Thus the complete standard sum obeys

\[
\sum_H\mathcal B_H(s_N)
=\mathcal B_{\rm basic}(s_N)
\left[1+O\!\left(e^{-(P_0-o(1))N^2}\right)\right],
\]
\[
\boxed{
\lim_{N\to\infty}N^{-2}\log\left|\sum_H\mathcal B_H(s_N)\right|=P_0.}
\tag{34}
\]

These are actual grouped isolated standard contributions on a common physical family. They do not identify the original gauge-cycle incidence of the standard sum or bound the complementary nonstandard, continuous, and contact current.

## Original coefficient legality

The four independent fugacities are $(x,u,v,y)$ with $y=p$. Their radii are unchanged by (31). For a coefficient index $a=(a_1,a_2,a_3,a_4)$, the exact Cauchy modulus cost is

\[
-\log|x^{a_1}u^{a_2}v^{a_3}y^{a_4}|
=\delta a_1+L(a_2+a_3)+(L+\delta/2)a_4.
\tag{35}
\]

The phase shift multiplies its character by $e^{2\pi i s_N(2a_1-a_2-a_3)}$, of modulus one. Hence neither the coefficient array nor its local absolute envelope changes. At the fixed target $\alpha_\star=(1,544/3375,544/3375,0)$, the limiting Cauchy cost is still $(1088/3375)L$. On every fixed intensive window, the additional radial cost $\delta(a_1+a_4/2)/N^2$ tends uniformly to zero; the remaining variation from the target cost is $O(\epsilon)$ and vanishes when the window shrinks. The all-rank condition is preserved by the simultaneous construction.

The final physical point still lies on $p=q$. A value of the standard sum there does not extract the independent spin-difference coefficient, nor does its positive pressure lower-bound the full signed index. The certified basic gap above the gravitational allowance remains a statement about this completed standard current. The unknown original complementary current could cancel it.

## Candidate and source boundary

The originally proposed $s_N=Q^{-2}$ is also valid. Its exact torsion order is $144Q^2$, its off-wall margin is at least $1/(144Q^2)$, and an exact wall forces $c=Qk$, $d\equiv2k\pmod Q$, with $Q\nmid k$. Thus $K_0\ne0$ and the unit horizontal factor has full $Q^2$-part. The soft count is $O(N/Q^2+g)$ and the sufficient deep cutoff is $576Q^2\log(N+e)$. Its numerator and basic amplitude are covered by (5) and (12). The larger shift $Q^{-1}$ is preferable because it reaches the same pressure conclusion with the original torsion scale.

The inherited deep phase estimate uses the fixed-logarithm, algebraic-coefficient bound of [Waldschmidt, *A lower bound for linear forms in logarithms*](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37125.pdf), with dependence made explicit in the growing-cusp phase companion. The previously available [Nesterenko modular transcendence bound](https://doi.org/10.4213/sm158) has a much larger growing-degree cost and is not used for (24), (30), or (32). The new analytic selection supplies the needed quadratic-scale control without assuming a sharper arithmetic measure for the genuine soft zero locations.

The universal entropy equality is not decided by (34). The remaining task is the signed original-cycle completion and the original four-charge coefficient extraction, with all nonstandard and continuous contributions retained.
