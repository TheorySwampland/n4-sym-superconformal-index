# Nonstandard elliptic complement

Date: 2026-10-28. Fourteenth analytic batch, starting from 937bbcf. Status: new quantitative control of the complete cyclic normal quotient on the selected supporting regulator, an exact invariant-subspace reduction, and explicit lifted period cocycles. The original nonstandard/continuous/contact complement remains unestimated. The exploration entry and fourteenth coordination were read in full. No completed standard determinant proof was reopened, and no numerical scan or unchanged certificate was run. New derivations await independent review.

The isolated standard sum is an input. The new estimates below concern the actual continuous family formed from three horizontal orbits. They hold on its entire normalized elliptic-fiber curve, including its norm divisors and all six ramification fibers. They do not assign the curve's original gauge-contour incidence, replace its unsymmetrized normal current by a cyclic average, or discard contacts with other components.

## Selected physical family

Write $N=3m$ for the cyclic family and retain

\[
L=\log4,\qquad Q\asymp\log^2N,\qquad Q\nmid N,\qquad
\delta=\frac{2L}{2Q-1},
\]
\[
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha=-\frac{17}{36}+\frac{i\delta}{4\pi}+\frac1Q+t_N,
\qquad t_N\in\mathbb R,\quad t_N\to0.
\tag{1}
\]

Here $t_N$ is the already selected common physical regulator from the thirteenth batch. Put

\[
p=e^{2\pi i\tau},\quad a=e^{2\pi i\alpha},\quad
x=a^2,\quad u=v=p/a,
\]
\[
P=p^m,\qquad A=a^m,\qquad y_r=a^r,\qquad u_r=p^r.
\tag{2}
\]

The exact radial relations used in the new estimates are

\[
|a|=e^{-\delta/2},\qquad |p|=e^{-Q\delta},\qquad
|A|=e^{-m\delta/2}\longrightarrow0,
\]
\[
\frac{m\delta}{\log m}\longrightarrow\infty,\qquad
Q\delta\longrightarrow L.
\tag{3}
\]

In particular, the estimates are uniform in the horizontal phase, including the selected $t_N$. This is a different degeneration from the older benchmark calculation, where $A$ approached a fifth root of unity.

## Exact continuous carrier

The complete multiplication identities and fiber factorization are inherited from [the cyclic construction](../work/residue-noncancellation.md), [the complete cyclic spectrum](../work/cyclic-bethe-spectrum.md), and [the cyclic normal quotient](../work/cyclic-bethe-pressure.md). They are meromorphic identities in the physical parameters, so their use at (1) does not assume uniformity of the older fifth-root estimates.

The effective multiplier is

\[
R_{P,A}(Z)=
\frac{\theta_P(A^2Z)\theta_P(Z/A)^2}
{\theta_P(Z/A^2)\theta_P(AZ)^2}.
\tag{4}
\]

For a generic fiber choose

\[
R_{P,A}(X)=R_{P,A}(Y)=R_{P,A}(Z)=\xi,\qquad XYZ=1.
\tag{5}
\]

The reduced gauge positions $(1,XY,X)$, each lifted to a full orbit of $m$th roots, give an exact rank-$3m$ continuous Bethe family. Set

\[
\mathfrak n(\xi)=\frac{(\xi+1)^2}{\xi},\qquad
\mathcal J=\mathcal I_1(p,a^2,p/a,p/a),\qquad
\mathcal J_m=\mathcal I_1(P,A^2,P/A,P/A).
\]

The exact full gamma norm and every nonzero cyclic Fourier block satisfy

\[
\prod_{e\in\{X,Y,Z\}}W_{\rm eff}(e)=C_W\mathfrak n(\xi),
\qquad
\det L_r(\xi)=m^3d_{m,r}\mathfrak n(\xi),
\quad1\le r<m,
\tag{6}
\]
\[
C_W=\frac14W_{\rm eff}(-1)W_{\rm eff}(\sqrt P)W_{\rm eff}(-\sqrt P),
\qquad d_{m,r}=d_{m,m-r}.
\tag{7}
\]

The full SU Cartan and Weyl factors give the exact quotient

\[
\boxed{
\frac{\mathcal J^{3m-1}\mathcal W_{3m}}
{(3m)!\prod_{r=1}^{m-1}\det L_r}
=\mathcal A_m\mathfrak n(\xi),\qquad
\mathcal A_m=
\frac{m^3}{(3m)!\mathcal J}
\frac{(\mathcal J_m^3C_W)^m}{\prod_{r=1}^{m-1}d_{m,r}}.}
\tag{8}
\]

Equation (8) retains the entire nonzero Fourier normal product. Its apparent order-$m$ norm poles cancel exactly to one power of $\mathfrak n$, including the fibers $0,\infty,-1$. The remaining zero Fourier block and its current have not been divided out in (8).

## New uniform normal coefficient

For $1\le r\le m/2$, the exact rational coefficient in the inherited spectrum formula is

\[
d^{(0)}(A,y,u)=
\frac{(y-A)^2(y-1)^4(Ay-1)^2}
{y^6(A^2-1)^3(A^2+1)^2}
\frac{u(Ay-1)^2(A^2y-1)^2-(y-A^2)^2(y-A)^2}{1-u}.
\tag{9}
\]

At $y=a^r$, $u=p^r$, one has

\[
|A/y|\le e^{-m\delta/4},\qquad
|u/y^4|=e^{-(Q-2)\delta r}\le\frac13
\tag{10}
\]

for all sufficiently large $N$, uniformly in every such $r$. Factor $y^4$ from the second numerator in (9). The second inequality in (10) separates its two complete terms by a fixed modulus gap. Expanding the remaining factors in $A/y$, $Ay$, and $A^2$ gives

\[
d^{(0)}(A,a^r,p^r)
=(1-a^r)^4\frac{1-(p/a^4)^r}{1-p^r}
\left[1+O(e^{-m\delta/4})\right].
\tag{11}
\]

The error in (11) is relative. In particular it does not compare two terms after taking their absolute values separately.

The exact elliptic coefficient is evaluated at the fixed fiber value $\xi=2$, as permitted by (6). The three rational inverse points have the distinct scales

\[
X=\frac{A^2}{2}[1+O(A)],\qquad
Y=-2[1+O(A)],\qquad
Z=-A^{-2}[1+O(A)].
\tag{12}
\]

All arguments in the finite theta quotients for a block therefore have size between fixed powers of $|A|$ and $|A|^{-1}$. For $r\le m/2$, the omitted nome tails contain $P/u_r=p^{m-r}$ or $P$, hence are bounded, together with the required derivatives, by

\[
\exp[-c_1m+C_1m\delta].
\tag{13}
\]

The three rescaled rational roots at (12) are simple and separated from their rescaled zero and pole divisors. Rouché estimates preserve these neighborhoods with the same exponential error, allowing fixed powers of $|A|^{-1}$. Since $|1-a^r|\ge1-e^{-r\delta/2}\ge c\delta$, the error (13) remains negligible relative to (11). Equations (3), (11)–(13), and character inversion prove

\[
\boxed{
d_{m,r}=
(1-a^r)^4\frac{1-(p/a^4)^r}{1-p^r}
\left[1+O(e^{-c m\delta})\right],
\qquad1\le r\le m/2,}
\tag{14}
\]

with fixed positive $c$, and $d_{m,m-r}=d_{m,r}$. Every nonzero Fourier block is therefore invertible away from the three explicit norm fibers.

The total coefficient cost is smaller than a mode-by-mode polynomial estimate. For $|z|<1$,

\[
|\log|1-z||\le-\log(1-|z|),\qquad
\sum_{r\ge1}-\log(1-e^{-r\delta/2})\le\frac{\pi^2}{3\delta}.
\]

Both $|p|$ and $|p/a^4|$ stay below a fixed number smaller than one. Since $m e^{-cm\delta}\to0$, equation (14) yields

\[
\boxed{
\sum_{r=1}^{m-1}|\log|d_{m,r}||\le\frac C\delta=O(Q).}
\tag{15}
\]

This estimate includes every edge label. It uses the actual supporting radii; it is not an asserted phase-uniform extension of the old fifth-root proof.

## New complete scalar size

The exact gamma product and the half-period identity used in the inherited norm formula give

\[
\mathcal J_m=\frac{1+O(e^{-c m})}{1-A^2},\qquad
C_W=\frac{1+O(e^{-c m})}{A^4(1+A^2)^2},
\tag{16}
\]

after decreasing $c$ if necessary. The arguments $\sqrt P/A$, $A^2\sqrt P$, and their gamma-reflected arguments are exponentially small because $Q\to\infty$. Fixed powers of $|A|^{-1}=e^{m\delta/2}$ are absorbed in the nome error. The original $\mathcal J$ stays bounded above and away from zero near the limiting nontrivial scalar phase.

Combining (8), (15), and (16) gives

\[
\boxed{
\log|\mathcal A_m|
=2m^2\delta-\log(3m)!+3\log m+O(Q)+o(m).}
\tag{17}
\]

In particular

\[
|\log|\mathcal A_m||
\le C(m^2\delta+m\log(m+1)+Q)=o(N^2).
\tag{18}
\]

The positive term $2m^2\delta$ is retained. It diverges along this slow regulator but is subquadratic.

## Entire ramification period

Let $K(Z)=Z\partial_Z\log R_{P,A}(Z)$ and $v_X=K(X)^{-1}$, with analogous notation for $Y,Z$. The inherited exact cyclic denominator identity gives the rational one-form

\[
\omega_m=-\frac{\mathcal A_m}{2}\mathfrak n(\xi)
(v_X^2+v_Y^2+v_Z^2)\frac{d\log\xi}{2\pi i}.
\tag{19}
\]

This section bounds its full pole set at (1), including the degenerations absent from the older phase-specific estimate.

The two ordinary critical points of the rational limit solve

\[
AZ^2+(A+1)^2Z+A=0.
\]

Their locations and values are

\[
Z_-=-A[1+O(A)],\qquad Z_+=-A^{-1}[1+O(A)],
\]
\[
\xi_-=4A[1+O(A)],\qquad \xi_+=\frac1{4A}[1+O(A)].
\tag{20}
\]

The second logarithmic derivative at the small point is $2A[1+O(A)]$; inversion gives the reciprocal case. Complete theta corrections obey (13), so these critical points remain simple and separated from the norm fibers.

The double-zero and double-pole fibers remain at $\xi=0,\infty$. Their local coefficient is

\[
c_A=-\frac{A(1+A+A^2)}{(1-A^2)^2}[1+O(e^{-cm})]
=-A[1+O(A)].
\tag{21}
\]

The remaining two critical points lie in the elliptic neck. With either $\rho=\sqrt P$ and $Z=\rho s$, the full theta product gives

\[
R_{P,A}(\rho s)
=1+c(A)\rho(s-s^{-1})+O(P|A|^{-C}),\qquad
c(A)=-\frac{(A-1)^3(A+1)}{A^2}.
\tag{22}
\]

The error, with a fixed number of derivatives, is small relative to $c(A)\rho$ because $|P|^{1/2}|A|^{-C}\to0$ for every fixed $C$. Hence

\[
Z_{{\rm neck},\pm}=\sqrt P[\pm i+o(1)],\qquad
\xi_{{\rm neck},\pm}=1\pm2i c(A)\sqrt P[1+o(1)],
\]
\[
\partial_{\log Z}^2R(Z_{{\rm neck},\pm})
=\pm2i c(A)\sqrt P[1+o(1)].
\tag{23}
\]

These are distinct, and much closer to one than either ordinary critical value. The six points in (20)–(23) exhaust ramification of the degree-three elliptic map. All are simple for sufficiently large $m$.

At a regular critical value, the exact normalized cyclic residue is

\[
\operatorname{Res}_{\xi=\xi_c}\frac{\omega_m}{\mathcal A_m}
=-\frac{(\xi_c+1)^2}
{2\,\partial_{\log Z}^2R(Z_c)}.
\tag{24}
\]

At zero and infinity its modulus is $1/(4|c_A|)$. Thus every actual pole is included in

\[
\boxed{
\sum_b\left|\operatorname{Res}_b
\frac{\omega_m}{\mathcal A_m}\right|
\le C\left(|A|^{-1}+|A|^2|P|^{-1/2}\right)
\le e^{Cm}.}
\tag{25}
\]

For any specified closed winding current, with total absolute winding $W_m=1+\sum_b|n_{m,b}|$, the whole cyclic period satisfies

\[
\boxed{
\left|\int\omega_m\right|
\le W_m\exp\{C(m^2\delta+m\log(m+1)+Q)\}.}
\tag{26}
\]

If $\log W_m=o(m^2)$, its added-one quadratic rate is zero. Reciprocal equal windings give the inherited exact cancellation. Equation (26) bounds an entire specified cyclic period; it does not bound the original assigned unsymmetrized component current.

The ordered-fiber normalization has genus four. The off-diagonal fiber product of a degree-three map on an elliptic curve has class $3F_1+3F_2-\Delta$ in $E_m^2$. Its self-intersection is $18-12=6$, so adjunction gives genus four when smooth. The simple, distinct ramification values established above also give this result from its degree-six $S_3$ cover of the fiber sphere. Its physical puncture set has bounded cardinality; degeneration of their distances is included in (25).

## Exact invariant-subspace reduction

The nonzero Fourier variables are not frozen by assumption. Let $V_0$ be the two-dimensional quotient of configurations constant within each orbit, and let $V_h$ contain all nonzero cyclic Fourier modes. For arbitrary reduced positions, not only at a Bethe solution, multiplier multiplication gives

\[
A_{a,j}=A_{{\rm eff},a},
\]

independently of $j$. Every nonzero Fourier equation therefore vanishes identically on $V_0$. On a regular part of the continuous curve, (14) makes their derivative invertible. The holomorphic implicit-function theorem gives

\[
\boxed{h(U,0)=0}
\tag{27}
\]

for the exact hard-elimination graph. Generic auxiliary targets give the analytic extension $h(U,\eta_h)$; their full transported boundary remains part of the current.

In a logarithmic Bethe-map normalization, the hard-reduced density at zero hard target is the full gamma density on this subspace divided by $\prod_{r\ne0}\det L_r(U)$. The actual quotient-coordinate differential and the change from $1-A_i$ to $\log A_i$ must still be included. The former contributes explicit finite-dimensional rank powers; the latter is the exact holomorphic unit

\[
\prod_{i=1}^{N-1}\frac{\log A_i}{1-A_i}.
\tag{28}
\]

Equation (28), together with its transformed target boundary, is retained. It has a fixed nonzero value at the curve and an explicit first jet. The remaining equation problem is the two-variable effective system with its excess curve.

The unsymmetrized excess normal residue also depends on the first transverse jet of the hard density. Write $\mathcal W_{\rm eff}(U)=\prod_{a<b}W_{\rm eff}(Z_a/Z_b)$ for the full reduced pair product in a two-variable neighborhood of the curve. The jet has the exact expression

\[
\partial\log\mathcal D_m
=m\,\partial\log\mathcal W_{\rm eff}
-\sum_{r=1}^{m-1}\operatorname{tr}
\bigl(L_r^{-1}\partial L_r\bigr),
\tag{29}
\]

apart from the explicitly retained Cartan, coordinate and unit factors. Restriction to the curve, equation (8), does not evaluate (29). The fixed-subspace argument identifies the actual jet rather than substituting a frozen-row residue.

## Lifted period cocycle

A collective nome shift of one original orbit multiplies the full numerator by $A_{{\rm eff},a}^{m}$. Every hard block is periodic under that shift. The scalar hard density before conversion (28) therefore obeys

\[
T_a^*\mathcal D_m=A_{{\rm eff},a}^{m}\mathcal D_m.
\tag{30}
\]

Put $F_a=1-A_{{\rm eff},a}$ and

\[
\Psi_m=\frac{\mathcal D_m\Omega_{\rm eff}}{F_1F_2}.
\]

The exact full-form cocycle is

\[
\boxed{
(T_1^*-1)\Psi_m
=-\left(\sum_{j=0}^{m-1}A_{{\rm eff},1}^{j}\right)
\frac{\mathcal D_m\Omega_{\rm eff}}{F_2},}
\tag{31}
\]

and analogously for the other coordinate. Its simple normal residue uses only (8), so the intrinsic increments are

\[
\boxed{
\nu_{1,m}=-m\mathcal A_m\mathfrak n(\xi)v_Xv_Y
\frac{d\log\xi}{2\pi i},\qquad
\nu_{2,m}=-m\mathcal A_m\mathfrak n(\xi)v_Yv_Z
\frac{d\log\xi}{2\pi i}.}
\tag{32}
\]

The factor $m$ is required by the original orbit shift. Reusing the unlifted rank-three cocycle without it would change the cap. With $H_a=\log|Z_a|/\log|P|$, the representative-invariant completion is

\[
\eta_m-H_1\nu_{1,m}-H_2\nu_{2,m},\qquad
\mathcal K_m=dH_1\wedge\nu_{1,m}+dH_2\wedge\nu_{2,m},
\tag{33}
\]

with its swept two-chain and puncture caps. Formula (33) records the scalar hard-density cocycle; conversion (28) and its target/current transformation remain in the full physical representative. The contact residues in (32) cannot be discarded because a cyclic all-puncture period cancels.

## Global trace interface

The generic degree bound $3^{N-1}N^{N-2}$ for the ordinary quotient map is inherited from [the pinned closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md), equations (28)–(30), rather than a new theorem. Its $A_i$ are the actual quotient-period operators. The determinant-one operators involve $A_i/A_N$; sector and Jacobian conversions remain distinct.

A global trace object can retain gamma automorphy. Resolve the graph of $A:E^{N-1}\dashrightarrow(\mathbb P^1)^{N-1}$, with projections $\pi,F$. Over $F^{-1}((\mathbb C^*)^{N-1})$, pull back the holomorphic line bundle defined on the logarithmic cover by

\[
(u,t,s)\sim(u+\ell+\tau k,t,t^k s),\qquad
k,\ell\in\mathbb Z^{N-1}.
\tag{34}
\]

The identity $\mathcal W(u+\tau k)=A(u)^k\mathcal W(u)$ makes the full gamma numerator a meromorphic section of this bundle on the graph. Its physical polar divisor is retained. A root-fiber trace is bundle-valued until paired with the relative current and its inverse transition data. One cannot sum local scalar values in independently chosen period lifts.

The original scalar pairing remains the complete expression

\[
\frac{\mathcal I_1^{N-1}}{N!}
\sum_{S\subseteq[N-1]}\kappa_S(1-\kappa)_{S^c}
\int_{\mathcal C_S}
\frac{\mathcal W\,\Omega}{\prod_i(1-\kappa_iA_i)}.
\tag{35}
\]

On the graph this uses (34), the pushed relative chains, every exceptional physical-contact piece, and every original proper face. Their signed pairing is not evaluated. An absolute norm of any pullback/regrouping whose kernels sum to one is at least the original gauge total variation, whose inherited rate is greater than $29/400>P_0$. An absolute graph or Čech norm therefore does not prove the desired bound.

The wheel remains a concrete exceptional chart. At $(a^2,a,1)$, use $\xi,\eta$ with $A_1\sim(\xi-\eta)^2/\xi$, $A_2\sim\eta^2/(\xi-\eta)^2$, and $\mathcal W\sim1/\xi$. In the weighted chart $\xi=t^2s$, $\eta=t$, the numerator times volume has a regular leading factor, while the exceptional divisor maps to $A_2=1$. Generic ordinary-root properness away from the base locus does not remove this physical-target current. Its known local branch/root cancellation is retained, and its global exterior is not evaluated.

## Source finding and remaining current

[Fazzi–Krawczyk, arXiv:2608.18209v1, Section 3](https://arxiv.org/html/2608.18209v1#S3) still describes exhaustion of isolated type-$A$ solutions by the Hong–Liu family as conjectural. Its new complete classifications concern rank-two non-$A$ cases. The companion [arXiv:2608.19324v1, Sections II.5–III](https://arxiv.org/html/2608.19324v1#S2.SS5) constructs the Calogero–Moser limiting map but states bijectivity as a conjecture and supplies no all-rank continuous-sector amplitude. Section III.1 distinguishes the torus-valued Bethe geometry from the quasi-periodic gamma integrand. These sources do not close (35).

The [generalized-expansion paper](https://arxiv.org/html/2411.12018v2#S2.SS4) supplies a continuous-component residue prescription. Its concrete rank-three calculation does not give a quantitative large-rank estimate for the selected supporting complement, and the original current labels remain necessary. No stronger classification or incidence claim is imported.

The new estimate is the complete supporting-regulator quotient (14)–(18) and entire specified cyclic-period bound (25)–(26), with the actual fixed-subspace reduction and lifted cocycle (27)–(33). The original component still retains its assigned zero-mode current, first normal jet (29), differences between the three cyclically transported chains, their winding data, and every contact cap. Their combination has not been bounded below $P_0$. The complement outside this cyclic family also remains. No all-rank supporting-index pressure, four-charge coefficient rate, or counterexample follows.
