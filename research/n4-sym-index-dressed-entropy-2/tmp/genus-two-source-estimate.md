# Complete genus-two source estimate

Date: 2026-10-28. Sixteenth analytic batch, starting from 5427491. Status: a new quantitative bound for the complete gamma source, its pole-normalized coefficient, and its local end units. The normal inverse, complete first-jet residue, and proper target-domain estimate remain separate. The exploration entry, sixteenth coordination, and report completion requirement were read in full. No parameter scan or unchanged certificate was run. New derivations await independent review.

The full source can be bounded without paying the height \(d\log(1/|\rho|)\) of the parameter torus. Its \(M\)th root belongs to a two-dimensional elliptic function space. Two near-standard values determine that function with interpolation cost \(e^{Cd(Y+\log(NT))}\); raising to \(M=N/d\) costs only \(e^{CN(Y+\log(NT))}\). A quantitative low-jet argument then supplies root-coordinate end boxes and bounds the remaining physical gamma unit there. Neither step divides by a normal determinant.

## Input and target

Use the exact selected-flavour family from [the continuation theorem](selected-theta-continuation.md):

\[
Q(A,\rho;z)=\sum_{j\in\mathbb Z}
A^j\rho^{j(j-1)/2}e^{j\kappa z}\theta_1(z+j\eta;\sigma),
\qquad \eta=u_0\sigma-v_0,\quad \kappa=2\pi i u_0.
\tag{1}
\]

Here \(A\) is the raw family parameter, distinct from the physical flavour \(a_f=e^{2\pi i\widetilde\alpha_N}\). Put

\[
d=\operatorname{ord}\chi>2,\quad K=\ker\chi,\quad M=N/d,\quad
Y=\operatorname{Im}\sigma,\quad T=144Q,\quad
\mathcal L_N=1+Y+\log(NT+e).
\tag{2}
\]

The original period scale is \(|\omega|\asymp(NY)^{-1/2}\). The selected regulator has

\[
Y\le576Q\log N,\qquad Q\asymp\log^2N,
\]
\[
0<|\rho|\le
\exp[-E_H/4+C\mathcal L_N],\qquad
E_H=C_1\{T^2Y+T\log(NTY+e)\}.
\tag{3}
\]

All constants below are independent of \(N,d,M,H,\chi\) in this region. They may increase between formulas. In particular \(E_H/\mathcal L_N\to\infty\).

Let \(\mathcal Z_N(A)\) be the full original elliptic-gamma numerator, including its SU Cartan factor. Let \(\mathcal Z_H\) be its value at the actual standard configuration at the same selected physical flavour. The new target is

\[
\text{complete source norm}\le
|\mathcal Z_H|\exp[C N\mathcal L_N].
\tag{4}
\]

The exponent in (4) is subquadratic. A complete proper-current estimate still needs the actual target neighborhood and its first normal operation.

## Exact primitive coordinate and contact point

Write

\[
\tau_{\rm eff}=\tau_2-u_0\eta,\qquad
t=e^{2\pi i\tau_{\rm eff}}=e^{-\kappa\eta}\rho,\qquad
q_B=t^d.
\]

The [exact projection calculation](genus-two-contact-projection.md) gives \(B=\mathbb C/(d^{-1}\mathbb Z+\tau_{\rm eff}\mathbb Z)\). For the matched scalar characteristic \(s=(a_s,b_s)\), its contact point is

\[
b_c=\tau_{\rm eff}/2+c_s,\qquad
c_s=b_s^*-u_0(b_s-1/2)-v_0(a_s-1/2).
\]

The rational number \(c_s\) is real. Since the raw parameter coordinate is \(b=\log A/(2\pi i)-\tau_2/2\), subtracting one \(\tau_{\rm eff}\) period gives

\[
\boxed{
A_c=\exp(\pi i u_0\eta+2\pi i c_s),\qquad
e^{-CY}\le |A_c|\le e^{CY}.}
\tag{5}
\]

This contact representative is independent of \(\rho\). Use

\[
\boxed{u=(A/A_c)^d\in\mathbb C^*/q_B^{\mathbb Z}.}
\tag{6}
\]

The physical contact is \(u=1\). The full \(d^2\) parameter cover, all \(K\)-copies, and original-period carries remain in the exact descent theorem; (6) does not remove an ungrouped sheet.

## Source divisor with limiting multiplicity

The ordinary-stratum identity from [the full density calculation](genus-two-density-divisor.md) is

\[
\mathcal Z_N=C_Zf_B^M,\qquad
\operatorname{div}f_B=\pi_*\operatorname{Ram}(\pi)-2[b_c].
\tag{7}
\]

For the source alone, this includes smooth projection limits in which branch values coincide or meet the contact. The vector factor is the discriminant of the finite-flat root divisor. Its divisor is the pushforward of ramification, with multiplicity \(e-1\) at an index-\(e\) point. The long-flavour pair product has norm divisor \(2[b_c]\), by the exact degree-two divisor \(D_{2V}=2[\iota P]\). Each primitive edge has exactly \(M\) original matching pairs, not \(M^2\). Hence

\[
\boxed{
\operatorname{div}_B\mathcal Z_N
=M\{\pi_*\operatorname{Ram}(\pi)-2[b_c]\}.}
\tag{8}
\]

At simultaneous ramification/contact, the zero and pole orders in (8) cancel before a value is assigned. This is a full-source divisor statement, not an isolated-root residue. The selected flavour excludes low-order physical resonance, so no additional gamma divisor enters.

The hyperelliptic involution gives \(\pi_*\operatorname{Ram}(\pi)\sim2[b_c]\). Consequently \(g_B=C_Z^{1/M}f_B\) is a meromorphic function with only a possible double pole at \(b_c\). A choice of the constant root is immaterial to every modulus estimate. If all divisor terms cancel, \(g_B\) is constant. If the fixed Cartan factor vanishes, the full source vanishes and the bounds are immediate.

## Two physical source anchors

Fix a sufficiently large constant \(C_0\), and set

\[
L=C_0\mathcal L_N,\qquad A_1=A_ce^{-L},\qquad A_2=A_1/2.
\tag{9}
\]

For large \(N\), (3) gives \(|\rho|e^{CY}\ll |A_2|^2\). Around every standard root, character covariance reduces (1), up to a common nonzero theta factor, to

\[
\theta_1(z)+A_j\xi e^{\kappa z}\theta_1(z+\eta)
+O\!\left(e^{CY}|\rho|/|A_j|\right),\qquad |\xi|=1.
\]

Theta bounds and Rouché on disjoint quotient-coordinate disks give one root near every standard root, with

\[
\max_i|u_i(A_j)-u_{H,i}|
\le |\omega|e^{CY}\bigl(|A_j|+|\rho|/|A_j|\bigr).
\tag{10}
\]

Taking \(C_0\) large makes (10) at most \(c|\omega|/(N^3T^3)\). The original vector spacing is at least \(c|\omega|\), while selected flavour shifts retain clearance \(c|\omega|/T\) from every standard physical pole. The inherited full-source logarithmic derivative estimate gives

\[
\boxed{
\left|\log\left|\mathcal Z_N(A_j)/\mathcal Z_H\right|\right|
\le C,\qquad j=1,2.}
\tag{11}
\]

Its cost is \(CN^2T|\omega|^{-1}\) times the displacement in (10). Both the numerator and the SU adjustment are original. No constant-source replacement or normal inverse is used.

## Elliptic interpolation without cylinder-height loss

Define

\[
P(u;q)=-\left(u\partial_u\right)^2\log\theta_q(u)
=\frac{u}{(1-u)^2}
+\sum_{n\ge1}\left[
\frac{q^nu}{(1-q^nu)^2}
+\frac{q^n/u}{(1-q^n/u)^2}\right].
\tag{12}
\]

This is elliptic under \(u\mapsto qu\), with only a double pole at one. Therefore

\[
g_B(u)=A_0+B_0P(u;q_B).
\tag{13}
\]

The anchors satisfy \(u_1=e^{-dL}\) and \(u_2=2^{-d}u_1\). Equation (3) implies \(|q_B|\le u_2^4\). The series (12) then gives

\[
P(u_j;q_B)=\frac{u_j}{(1-u_j)^2}+O(|q_B|/u_j),
\qquad
\boxed{|P(u_1;q_B)-P(u_2;q_B)|\ge c u_1.}
\tag{14}
\]

Let \(G=\max_j|g_B(u_j)|\). Solving the two interpolation equations yields

\[
|A_0|\le CG,\qquad |B_0|\le C u_1^{-1}G.
\tag{15}
\]

Choose each torus representative in \(|q_B|^{1/2}\le|u|\le|q_B|^{-1/2}\), and put

\[
w_c(u)=\min\{1,\ |1-u|/\sqrt{|u|}\}.
\tag{16}
\]

Both boundary representatives have weight one. Thus this is an unambiguous truncated contact weight. On the centered annulus, the tails in (12) are bounded and \(w_c(u)^2|P(u;q_B)|\le C\). Raising the interpolation bound to the full power \(M\) proves

\[
\boxed{
\sup_B w_c(u)^{2M}|\mathcal Z_N(u)|
\le|\mathcal Z_H|\exp[C N\mathcal L_N].}
\tag{17}
\]

The crucial equality is \(Md=N\): the loss \(u_1^{-M}\) is \(e^{NL}\), not \(e^{Nd\log(1/|\rho|)}\). No branch-value separation is used.

If \(f_B\) has unit double-pole coefficient in the \(u\) coordinate, \(C_Z=B_0^M\), so

\[
\boxed{|C_Z|\le|\mathcal Z_H|e^{CN\mathcal L_N}.}
\tag{18}
\]

For the constant-source limit, \(|A_0|^M\) obeys the stronger anchor bound. The pole-cleared section
\(\mathcal Z_c(u)=\mathcal Z_N(u)(1-u)^{2M}u^{-M}\)
is holomorphic at \(u=1\) and has the same bound on \(|u-1|\le1/4\). Cauchy bounds its fixed-order \(u\)-jets with only a constant factor per derivative.

## Uniform end-root scale

To use (17) in an end integral, the contact must be cleared in actual root coordinates. The required scale is

\[
\boxed{
\delta_N=e^{-C\mathcal L_N},\qquad
r_u=c|\omega|\delta_N/N^3.}
\tag{19}
\]

The constant is chosen sufficiently large once; taking a fixed power of a preceding scale is absorbed by increasing it.

Every vector or contact end has a raw-parameter representative

\[
e^{-C\mathcal L_N}\le |A_e|\le e^{C\mathcal L_N}.
\tag{20}
\]

For the contact this follows from (5). If both \(A\) and \(\rho/A\) are smaller than \(e^{-C\mathcal L_N}\), the Rouché argument in (10) gives \(N\) separated simple roots. Hence there is no vector end there. If a branch lies near the other end of this long annulus, one cyclic deck transformation moves it into (20); the exact common translation preserves root collisions.

A uniform low-jet statement is

\[
\boxed{
Q(z)=0\quad\Longrightarrow\quad
\max_{1\le j\le3}|\partial_z^jQ(z)|
\ge e^{-C\mathcal L_N}.}
\tag{21}
\]

The section is locally normalized by its common theta gauge, and the actual unit character phase remains in its coefficient. To prove (21), start with
\[
F(z)=\theta_1(z)+A e^{\kappa z}\theta_1(z+\eta).
\]
At a sufficiently small value of \(F\), neither theta factor can be smaller than \(e^{-C\mathcal L_N}\): their zero divisors are separated by
\(\operatorname{dist}(\eta,\Lambda_\sigma)\ge cN^{-1/2}\),
and \(|A|^{\pm1}\le e^{C\mathcal L_N}\). The logarithmic ratio has derivatives

\[
D(z)=\kappa+E_1(z+\eta)-E_1(z),\qquad
D'(z)=\wp(z)-\wp(z+\eta).
\]

The addition formula expresses \(D'\), up to its nonzero theta normalization, as
\[
\frac{\theta_1(2z+\eta)\theta_1(\eta)}
{\theta_1(z)^2\theta_1(z+\eta)^2}.
\]
Its four zeros are \(-\eta/2+E_\sigma[2]\). At each zero, \(D''\) is bounded below by \(e^{-C\mathcal L_N}\). Simultaneous vanishing would imply that \(z\) is two-torsion and \(2z+\eta\) is a period, forcing \(\eta\) to be a period. Theta products also give this bound when \(D'\) is merely small: a small numerator places \(z\) quantitatively near one of the four simple zeros, where the derivative has the stated lower bound. Differentiating \(F\) now proves (21) for the two-term section. The full \(\rho\)-tail and its first four derivatives are smaller than every fixed power of this bound by (3), so (21) persists.

The same estimates give \(|\partial_AQ|\ge e^{-C\mathcal L_N}\) on these root charts. Thus \(A=A(z)\) locally. Its first nonzero \(z\)-jet has order at most three, coefficient at least \(e^{-C\mathcal L_N}\), and a fourth-derivative bound \(e^{C\mathcal L_N}\). Choose root and parameter radii that are sufficiently large fixed powers of \(e^{-C\mathcal L_N}\). Rouché applied to the degree-at-most-three Taylor polynomial gives the following quantitative local construction:

* A root cluster has at most three roots.
* Its separating circle has a section lower bound \(e^{-C\mathcal L_N}\).
* The local monic Weierstrass polynomial and its nonzero unit have bounds \(e^{\pm C\mathcal L_N}\).
* Away from its at most two critical values by \(e^{-C\mathcal L_N}\), the root gaps are bounded below by \(e^{-C\mathcal L_N}\).

For the last item, the discriminant of the degree-\(e\le3\) polynomial is its nonzero unit times the product of the local critical-value factors with total multiplicity \(e-1\le2\). The normalization is controlled by the nonzero order-\(e\) jet and \(\partial_AQ\) above. Its lower bound away from those factors therefore has the same exponential form. All powers and degrees in this construction are fixed; none is multiplied by \(d\).

The near-flavour version uses

\[
w_{j\beta}(z)=
\theta_1(z+j\beta)\theta_1(z+\eta)
-e^{j\kappa\beta}\theta_1(z+j\beta+\eta)\theta_1(z),
\qquad j=1,2.
\tag{22}
\]

These are degree-two theta sections with anchors
\(w_{j\beta}(0)=\theta_1(j\beta)\theta_1(\eta)\).
The selected torsion-centre clearance gives the lower bound
\(e^{-C\mathcal L_N}\).
The matched scalar factor is exponentially smaller. The exact half-period formulas therefore place the two zeros of \(w_\beta\) near \(p,p+\beta\), with separation at least \(c/T\), and both zeros of \(w_{2\beta}\) near \(p\). Their theta-product normalization is controlled by the displayed anchors.

Eliminating \(A\) from \(F(z)=F(z+j\beta)=0\) gives exactly (22). On root charts the map
\(A(z)=-e^{-\kappa z}\theta_1(z)/\theta_1(z+\eta)\)
and its derivative have bounds \(e^{C\mathcal L_N}\). Hence a vector or flavour gap smaller than the scale in (19) must lie in one of the complete ramification/contact clusters. The corresponding two-term contact parameter values differ from the exact \(A_c\) by an exponentially small \(\rho\)-error; the complete family has exactly the contact value (5). Choosing a sample parameter away from that value bounds every such gap by a fixed power of the scale in (19). The complete \(\rho\)-tail is smaller than these lower bounds.

The character phases are separated by \(c/d\). The local parameter disks above are smaller than \(|A_e|/(Cd)\), so they are injective into the primitive base and identify one primitive end lift, together with all \(M\) original copies. Cross-copy gaps retain the nonzero \(K\)-spacing. There are at most two primitive ramification points and one primitive contact value. Thus only \(O(M)\) unordered pairs are near-polar in an end box. At simultaneous contact, the profiles have at most five primitive roots, with the multiplicity types already listed in the projection note. All other vector or flavour divisors stay outside twice the product root box of radius \(r_u\). No lower bound on branch/contact separation is required.

## Physical gamma unit on an end box

Factor the actual vector and long-flavour divisors meeting the doubled box:

\[
\mathcal Z_N(x)=
U_\gamma(x)\,
\frac{\prod_{\text{near vector pair}}(u_i-u_j)^2}
{\prod_{\text{near long pair}}(u_i-u_j-2\widetilde\alpha_N)}.
\tag{23}
\]

Orientations and period representatives are fixed locally. Negative shifts give the same factors after reversing orientation. Every displayed factor belongs to the complete physical source. There are \(O(M)\) of them. The remaining \(U_\gamma\) is holomorphic and nonzero on the doubled box.

Choose one center of each complete collision cluster in the original primitive band, then use its actual short flavour offsets for the other nodes. The cluster has bounded length, so these convenient lifts differ from primitive-band representatives by uniformly bounded integer carries. On the physical family their full source values agree because every \(A_i=1\). Off shell the exact factor \(\prod_iA_i^{k_i}\) is retained; on a compact finite-target polydisk it costs at most \(e^{CN}\), and the dynamically elliptic source below cancels it exactly. This local choice does not discard period transport.

Choose a sample fiber inside that box at distance at least \(e^{-C\mathcal L_N}\) from every branch and contact value in its local parameter disk. At most two branch values and one contact value must be avoided. The fixed-degree construction after (21) bounds every factored vector gap there below by \(|\omega|e^{-C\mathcal L_N}\); (22) gives the corresponding long-gap bound. The sample stays inside the root box after increasing \(C\), because a root moves by at worst a cube root of the parameter displacement.

The contact weight at that sample is one or at least \(e^{-C\mathcal L_N}\). Apply (17), then divide by only the \(O(M)\) factors in (23). This gives
\[
|U_\gamma(x_{\rm sample})|
\le|\mathcal Z_H|e^{CN\mathcal L_N}.
\]
Every remaining pair gamma unit has logarithmic derivative at most
\(C/(|\omega|\delta_N)\)
on the doubled box. This is its actual pole-clearance bound; a factor removed in (23) is replaced by its analytic gamma unit. Moving all coordinates by \(r_u\) changes the logarithm of the complete unit by at most
\[
CN^2r_u/(|\omega|\delta_N)\le C.
\]
Consequently

\[
\boxed{
\sup_{\text{complete end root box}}|U_\gamma|
\le|\mathcal Z_H|\exp[C N\mathcal L_N].}
\tag{24}
\]

All unaffected pairs were anchored together in (17). A separate \(e^{CN^2}\) estimate for them is not substituted for that anchor.

## Proper source and end-integral interface

The dynamically elliptic proper source is
\[
\mathcal G_N=\mathcal W_N
\prod_{i\ne r}\frac{\theta_p(z_iA_i)}{\theta_p(z_i)}.
\tag{25}
\]
On a fixed compact finite-target polydisk, each numerator is uniformly bounded after actual primitive-band representatives are chosen. An anchor denominator either belongs to the retained vector factor or is bounded below by (19). There are only \(N-1\) such divisions. The full Weyl/reference grouping keeps their vector cancellation, with coordinate and normalization cost \(e^{O(N\log N)}\).

For uniform end-chart statements, use a compact strip for all \(N\) row multipliers, with their product constraint retained. An independent \((N-1)\)-target polydisk of radii \(c/N\) lies in that strip and costs only \(O(N\log N)\). This prevents the omitted row from silently leaving the compact target range as \(N\) grows.

Thus the remaining proper gamma/theta unit obeys the same bound as (24). The all-opening substitutions and their monomial Jacobians must still be the actual ones. The [end estimate](genus-two-end-estimate.md) supplies those fixed-degree charts for ordinary and simultaneous contact, retaining every independent \(K\)-opening. The source input furnished here is

\[
\boxed{U_N\le|\mathcal Z_H|e^{CN\mathcal L_N}.}
\tag{26}
\]

A small physical chart radius does not introduce an inverse gamma-unit cost. Source zeros and opening Jacobians stay inside the end integral.

Equations (17), (18), (24), and (26) use no normal block or scalar inverse. They are source estimates, not bounds for \(\mathcal Z/F\) or its completed first normal derivative. An end chart is not by itself a separately holomorphic proper-trace summand. These estimates do not construct a target polydisk whose complete preimage is the intended packet. Quantitative confinement, target-radius cost, and every excess/intersection current remain requirements of the complete packet estimate.
