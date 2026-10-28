# Complete Bethe boundary and a null base cluster

Date: 2026-10-28. Twelfth analytic batch. Status: a sharp obstruction for the complete undeformed corner/face norm, an explicit twist achieving that norm to relative factor $e^{O(1/N)}$, and an all-rank local vanishing theorem for a nonresonant physical base cluster. The resonant cluster, deformed Leray boundary, original incidence, and signed full-index pressure remain unestimated. New derivations await independent review.

The [entry](../ENTRY.md) and [eleventh continuation](../output/eleventh-continuation.md) were read in full. The input is the exact original-cycle completion, holomorphic cleared numerator, and generic-root count in equations (11), (17), and (28) of the pinned [Bethe current closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md). No scalar-string hierarchy or standard-determinant estimate is rerun here.

## Physical source and complete current

Write $L=\log4$ and use the rational supporting family

\[
x=e^{-\delta}e^{2\pi i/18},\qquad
u=v=\frac14e^{2\pi i19/72},\qquad
p=q=\frac14e^{-\delta/2}e^{-2\pi i5/24},\qquad xu^2=p^2.
\tag{1}
\]

All finite-rank assertions below hold for sufficiently small $\delta>0$. The boundary-pressure conclusion holds for every $\delta_N\downarrow0$, including the prime regulator of the [all-label theorem](../work/tall-grid-current.md). The explicit small-twist cost is recorded separately as a function of $N$ and $\delta$.

Set $d=N-1$, $z_N=1$, and retain the complete pair kernel

\[
W(z)=\frac{\Gamma_e(xz;p,p)\Gamma_e(x/z;p,p)
\Gamma_e(uz;p,p)^2\Gamma_e(u/z;p,p)^2}
{\Gamma_e(z;p,p)\Gamma_e(1/z;p,p)}.
\]

Let $\mathcal W=\prod_{i<j}W(z_i/z_j)$, $\mathcal I_1=(p;p)_\infty^2\Gamma_e(x;p,p)\Gamma_e(u;p,p)^2$, and $d\mu=\prod_{i=1}^d dz_i/(2\pi i z_i)$. The original index is

\[
I_N=\frac{\mathcal I_1^d}{N!}\int_{\mathcal A}\mathcal W\,d\mu,
\qquad \mathcal A=\mathbb T^d.
\tag{2}
\]

The full transport multiplier and Bethe operators are

\[
R(z)=-z\frac{\theta_p(xz)\theta_p(uz)^2}
{\theta_p(x/z)\theta_p(u/z)^2},\qquad
A_i=\prod_{j\ne i}R(z_i/z_j).
\tag{3}
\]

The exact identities $T_i\mathcal W=A_i\mathcal W$ and $T_jA_i=A_i$ continue to hold at (1). The proof in the pinned closure uses only the balance and the location of the one-period physical poles; both apply here. In particular the physical poles in the ratio band are $x^{\pm1}$ and $u^{\pm1}$, with multiplicities one and two.

Use its unreduced theta products $B_i,C_i$, with the scalar called $x$ and the repeated flavor called $u$, and put

\[
F_i=C_i-\kappa_iB_i,\qquad
\mathcal P=\mathcal W\prod_{i=1}^dC_i,
\qquad
\Psi_{\boldsymbol\kappa}
=\frac{\mathcal P}{F_1\cdots F_d}\,d\mu.
\tag{4}
\]

Thus $\mathcal P$ is holomorphic on the open one-period polyannulus. Physical contact poles and their confluent intersections are already included in (4); no separate physical-pole denominator has been discarded.

For $S\subseteq[d]$, let $J_S$ be the signed face current of the pinned completion. Its exact pullback is

\[
J_S(\boldsymbol\kappa)
=\int_{\mathcal A}\mathcal W
\frac{\prod_{i\in S}(1-A_i)}
{\prod_i(1-\kappa_iA_i)}\,d\mu.
\tag{5}
\]

The complete physical packet is

\[
I_N=\frac{\mathcal I_1^d}{N!}
\sum_{S\subseteq[d]}
\kappa_S(1-\boldsymbol\kappa)_{S^c}J_S(\boldsymbol\kappa).
\tag{6}
\]

Initially (5)–(6) are ordinary nonsingular integrals for sufficiently small twists. Their common continuation retains every crossed generalized Bethe divisor and every proper face. Nothing below replaces their continuation by a sum over ordinary roots alone.

## An unavoidable boundary pressure

Define the original gauge total variation

\[
V_N=\frac{|\mathcal I_1|^d}{N!}
\int_{\mathcal A}|\mathcal W|\,|d\mu|.
\tag{7}
\]

It equals the original $SU(N)$ Haar integral of the modulus of the complete adjoint source. The quotient-coordinate normalization is exactly (2).

First combine the translated corner tori in (6) whenever they coincide. Their coefficients become $(-1)^{|T|}\kappa_T$ for $T\subseteq[d]$; this is the original operator $\prod_i(1-\kappa_iT_i)$, not a deletion of the proper faces. The total variation of these weighted corner tori is

\[
\boxed{
\mathfrak M_N^{\rm corner}(\boldsymbol\kappa)
=\frac{|\mathcal I_1|^d}{N!}
\int_{\mathcal A}|\mathcal W|
\prod_{i=1}^d
\frac{1+|\kappa_i A_i|}{|1-\kappa_iA_i|}\,|d\mu|
\ \ge V_N.}
\tag{8}
\]

The expression applies whenever these original corner contours avoid the auxiliary poles. At an auxiliary pole an infinite norm does not improve the inequality. The equality for the norm follows from $T_T\mathcal W=(\prod_{i\in T}A_i)\mathcal W$ and ellipticity of every denominator. The lower bound is just $|1-z|\le1+|z|$ in each factor.

One can perform more signed algebra before taking the modulus: pair the corners inside each $J_S$ using (5), and only then sum the face norms. That smaller estimate is

\[
\boxed{
\mathfrak M_N^{\rm face}(\boldsymbol\kappa)
=\frac{|\mathcal I_1|^d}{N!}
\int_{\mathcal A}|\mathcal W|
\prod_{i=1}^d
\frac{|\kappa_i|\,|1-A_i|+|1-\kappa_i|}
{|1-\kappa_iA_i|}\,|d\mu|
\ \ge V_N.}
\tag{9}
\]

Here the factorwise inequality follows from the exact identity

\[
\kappa_i(1-A_i)+(1-\kappa_i)=1-\kappa_iA_i.
\]

The same obstruction survives any further pointwise regrouping on $\mathcal A$: if the complete pulled-back packet is $\sum_\alpha\mathcal W K_\alpha$ with $\sum_\alpha K_\alpha=1$, then

\[
\frac{|\mathcal I_1|^d}{N!}
\int_{\mathcal A}|\mathcal W|\sum_\alpha|K_\alpha|\,|d\mu|
\ge V_N.
\tag{10}
\]

This includes cancellation inside any chosen pointwise cluster before the remaining cluster norms are added. It does not concern a genuinely deformed gauge/Leray contour or cancellation after integration at different gauge points.

At the physical family (1), the [complete-source gauge estimate](supporting-global-cycle.md), equations (3)–(6), gives

\[
\liminf_{N\to\infty}\frac1{N^2}\log V_N
\ge \frac14\operatorname{Re}(f_1(0)-1)
>\frac{29}{400},
\quad
f_m=1-\frac{(1-x^m)(1-u^m)^2}{(1-p^m)^2}.
\tag{11}
\]

For completeness, its trial density $1+\cos\phi$ has only the first positive moment $1/2$. Jensen's inequality gives the leading term $N(N-1)\operatorname{Re}(f_1-1)/4$; the complete other source modes contribute only $O(N)$, and entropy and normalization cost $O(N\log N)$. The certified value is $\operatorname{Re}(f_1(0)-1)=0.297880432955\ldots$, strictly above $29/100$. This is an imported full-source estimate, not a one-mode replacement of the index.

Consequently every norm in (8)–(10) has lower quadratic rate above $29/400$. In particular these complete undeformed norms cannot prove a bound below the basic residue's approximately $0.027$ rate. This conclusion includes all nonstandard, continuous, and base contributions carried by (6), because no localization or root classification was used. It does not prove that the signed packet itself has positive pressure.

## A sharp explicit twist scale

The preceding lower bound is attained to a subquadratic relative cost by a completely explicit admissible twist. For $0<\delta\le1/10$ and $|z|=1$, the defining theta products give

\[
|\theta_p(x/z)|\ge\delta/4,\qquad
|\theta_p(u/z)|\ge\delta/8,
\qquad
|\theta_p(xz)|,|\theta_p(uz)|\le12.
\tag{12}
\]

For the first lower bound isolate $1-x/z$; every other factor is uniformly separated from zero. For the second isolate $1-pz/u$, whose modulus is at least $1-e^{-\delta/2}\ge\delta/3$, and retain $|1-u/z|\ge3/4$. The remaining product is bounded below by $e^{-5/9}$. The corresponding scalar remaining product is bounded below by $e^{-38/39}$. The upper bound follows by $\prod(1+a_k)\le e^{\sum a_k}$ and $|p|\le1/4$. These bounds are deliberately loose and require no scan.

Thus

\[
\sup_{\mathcal A}|A_i|
\le M_N(\delta):=
\left(2^{20}\delta^{-3}\right)^{N-1}.
\tag{13}
\]

Choose the same positive real twist in every coordinate,

\[
\boxed{\kappa_N=\frac1{8N^2M_N(\delta)}.}
\tag{14}
\]

Then $|\kappa_N A_i|\le q_N=1/(8N^2)$ on every translated corner. There are no auxiliary poles on these contours. Since $\kappa_N\in(0,1)$, both the corner factor and the face factor are at most $(1+q_N)/(1-q_N)$. Therefore

\[
\boxed{
V_N\le\mathfrak M_N^{\rm face}(\kappa_N)
\le\mathfrak M_N^{\rm corner}(\kappa_N)
\le e^{1/N}V_N.}
\tag{15}
\]

The face norm is no larger than the corner norm for this positive twist because $\kappa_N|1-A_i|+1-\kappa_N\le1+\kappa_N|A_i|$. The elementary estimate $\log((1+q)/(1-q))\le3q$ for $q\le1/8$ proves (15).

All twist and rank costs are explicit:

\[
\log\kappa_N^{-1}
=\log8+2\log N+(N-1)(20\log2+3\log\delta^{-1}).
\tag{16}
\]

For the prime regulator this is $O(N\log\log N)$, and for $\delta=\beta/N^2$ it is $O(N\log N)$. Neither scale allows one to discard the proper faces in a later $\boldsymbol\kappa\to\mathbf1$ continuation. At the small twist they are explicitly part of the complete packet.

The ordinary-fiber bound $3^{N-1}N^{N-2}$ has logarithm $O(N\log N)$, but supplies no improvement to (11). The bound (15) controls the whole global boundary without any inverse individual Jacobian; its pressure is exactly that of the original total variation. Localizing it and then taking a modulus separately on each root cluster can increase the cost.

## A physical nonresonant base cluster

There is a smaller exact result that does not estimate a determinant. Put

\[
a=p/u,\qquad x=a^2,
\qquad z_N=1,\quad z_1=a^2e^s,\quad z_2=ae^w.
\tag{17}
\]

Let $\mathbf y=(z_3,\ldots,z_d)$ denote every spectator. Work on a local spectator patch where no additional theta/gamma divisor or particle collision passes through $(s,w)=(0,0)$. The spectator equations themselves may vanish or have multiple zeros; no spectator Jacobian is assumed invertible.

At this physical triad, $R(ae^w)$ has a double zero, $R(a^2e^s)$ has a simple pole, and the only physical gamma pole among the three core pairs is the scalar pole at $a^2$. These assertions are exactly the local divisor calculation in the pinned closure, with the new spectators retained as analytic units. Accordingly there are nonvanishing analytic units $c_1,c_2$ and analytic functions $\alpha,b,p_0$ such that

\[
F_1=c_1 f_1,\qquad
f_1=s-\kappa_1\alpha(s,w,\mathbf y)(s-w)^2,
\]
\[
F_2=c_2 f_2,\qquad
f_2=(s-w)^2-\kappa_2b(s,w,\mathbf y)w^2,
\qquad
\mathcal P=(s-w)^2p_0(s,w,\mathbf y).
\tag{18}
\]

Here $p_0$ is holomorphic; on the stated regular patch it is a nonzero unit. Its full spectator interaction and every physical source mode remain. The limiting coefficient in the second equation is explicitly

\[
\boxed{b(0,0,\mathbf y)
=\prod_{j=3}^{d}R(a/y_j).}
\tag{19}
\]

The two core factors in $A_2$ are $R(ae^w)/R(ae^{s-w})$, so their ratio of double-zero coefficients is one. This proves (19), including its normalization. For $N=3$ the empty product is one, reproducing the pinned rank-three resonance.

Assume the nonresonance condition

\[
\boxed{1-\kappa_2\prod_{j=3}^{d}R(a/y_j)\ne0.}
\tag{20}
\]

Then, in the local analytic ring,

\[
\boxed{\mathcal P\in(F_1,F_2).}
\tag{21}
\]

Here is an exact proof. Since $\partial_s f_1(0,0,\mathbf y)=1$, eliminate $f_1$ by its unique holomorphic solution $s=h(w,\mathbf y)$, where $h=O(w^2)$. Write $h-w=-w\,v(w,\mathbf y)$ with $v(0,\mathbf y)=1$. Modulo $f_1$,

\[
f_2=w^2q(w,\mathbf y),\qquad
q=v^2-\kappa_2b(h,w,\mathbf y),
\qquad q(0,\mathbf y)\ne0,
\]
\[
\mathcal P=w^2v^2p_0(h,w,\mathbf y).
\tag{22}
\]

Thus the restriction of $\mathcal P$ is $f_2$ times a holomorphic function. Holomorphic division by the smooth equation $f_1$ lifts this equality to (21). No asymptotic expansion is used in the divisibility conclusion.

Every complete isolated local zero packet supported on this nonresonant base stratum therefore has exactly zero Grothendieck residue:

\[
\boxed{
\operatorname{Res}_{\rm complete\ cluster}
\frac{\mathcal P\,d\mu}{F_1\cdots F_d}=0.}
\tag{23}
\]

The residue annihilates the denominator ideal. Equivalently, the two-dimensional normal residue vanishes before any spectator residue is taken. Multiple spectator roots are permitted. If a spectator component is continuous, the same vanishing holds for any completed local packet obtained by perturbing only the spectator equations inside the patch, or for a genuine normal residue tube paired with a spectator current whose boundary avoids the remaining divisors. The identity (21) remains unchanged under such spectator perturbations. It is not a prescription for arbitrary independent perturbations of $F_1,F_2$ or for an unfinished open normal chain.

At fixed rank, nonresonance also excludes ordinary nearby roots from a sufficiently small normal neighborhood: after eliminating $f_1$, the zero set of $f_2$ is exactly $w=0$ there. Thus (23) includes the complete local base cluster; it is not the cancellation of a selected residue while an unaccounted neighboring root remains in the same neighborhood.

## A forced physical resonance at rank four

The nonresonance condition cannot simply be assumed at the physical twist. There is already an exact rank-four obstruction beyond the empty-spectator rank-three example. With one spectator $y$, its physical equation on the base stratum is

\[
T(y):=R(y)R(y/a)R(y/a^2)=1.
\tag{24}
\]

Put $y=a\xi$ and $S(\xi)=T(a\xi)$. The divisor of $R$ on $E=\mathbb C^*/p^{\mathbb Z}$ is $2[a]+[a^{-2}]-2[a^{-1}]-[a^2]$. Cancellation in the product defining $S$ gives

\[
\operatorname{div}S
=[a^{-3}]+[a]+[a^2]-[a^{-2}]-[a^{-1}]-[a^3].
\tag{25}
\]

For the positive small regulators in (1), these six points are distinct. Thus $S$ has degree three. At each of the three nonidentity two-torsion points $\xi\in E[2]$, one has $R(\xi)=1$. For $\xi=-1$ this follows directly from (3); for $\xi=\pm\sqrt p$ it follows from theta quasiperiodicity and $xu^2=p^2$. Also $\xi/a=(a\xi)^{-1}$ on $E$, and hence $R(a\xi)R(\xi/a)=1$. Therefore $S(\xi)=1$ at all three such points, exhausting the degree-three fiber.

Every solution of the regular spectator equation (24) consequently has

\[
y=a\xi,\qquad \xi\in E[2]\setminus\{1\},\qquad
b(0,0,y)=R(a/y)=R(\xi^{-1})=1.
\tag{26}
\]

Thus at $\kappa_2=\kappa_3=1$ all these rank-four base packets lie on the resonance divisor. Their generic-twist null residues do not determine the physical completed limit. This calculation does not assert that nonresonant physical base packets are empty at every higher rank.

## Exact complement and quantitative scope

The null cluster can be removed only after a completed local residue tube has been extracted with its induced coefficient. Its contribution is zero for any finite induced coefficient; no incidence value need be guessed. The exact complementary current must retain:

* The resonance divisor $1-\kappa_2\prod_{j=3}^{d}R(a/y_j)=0$ and every ordinary or continuous zero meeting it.
* Additional physical contacts, theta common-zero loci, and collisions excluded from the spectator patch.
* Every chart boundary or unfinished normal-chain boundary introduced by localizing to the patch.
* All unlocalized current and every proper-face term of (6), until its own completion has been justified.

In particular the physical rank-three packet is resonant at $\boldsymbol\kappa=\mathbf1$ and is not removed by (23). The neighboring resonance problem is assigned to the separate continuous-cluster calculation. The argument does not identify a standard-only current or delete a continuous component by generic finiteness.

The vanishing in (23) is exact at every $N$ and every positive regulator; it has zero numerical cost and requires no uniform local radius. A uniform quantitative covering of this null region would additionally require a chosen spectator clearance and a resonance gap. If the clearance is $\varepsilon$ and the gap in (20) is at least $\gamma$, the normal analytic units and their first derivatives involve only $O(N)$ factors and admit bounds of the form

\[
\exp\!\bigl[C N\log(C/\varepsilon)\bigr],
\]

on a smaller compact patch. The full spectator numerator is not covered by that bound. A normal chart can consequently be taken with logarithmic inverse radius bounded by

\[
C N\log(C/\varepsilon)+C\log(1/\gamma)+C\log(1/\delta).
\tag{27}
\]

This follows by the holomorphic implicit-function estimate for the first equation and a lower bound $|q|\ge\gamma/2$ in (22). Polynomial spectator clearances and a gap with $\log(1/\gamma)=O(N\log N)$ therefore require only an $e^{-O(N\log N)}$ normal scale. Equation (27) controls the local normal construction, not the number of spectator charts, their original incidence, their boundary norm, or the resonant complement.

The actual advance is a complete global norm obstruction with explicit rank/regulator cost, together with an exact all-rank null subcluster. A new deformed Leray contour may still evade (8)–(10); to do so it must control its transported contact and face current rather than merely regroup the original boundary. No global signed rate, lower entropy bound, or original four-charge coefficient theorem follows. The source throughout is the complete physical specialization $p=q$, $u=v$; the independent fourth-charge extraction has not been replaced by that specialization.
