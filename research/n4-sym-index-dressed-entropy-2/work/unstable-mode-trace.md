# First unstable mode at the physical fifth root

Date: 2026-10-28. Status: evaluated signed-integral and coefficient-sector bounds; the universal entropy proposition remains unresolved. The derivations await independent review.

At the retained fifth-root center, two actual gauge sectors can now be removed from the proposed benchmark comparison. On an explicit fixed four-phase box, their coefficient contribution has upper rate

\[
 6\beta+\frac{12161}{10000}
 =6.083034411168334\ldots
 <\frac{\pi\sqrt{15}}2,
 \qquad \beta=\frac{\pi}{\sqrt{15}}.
 \tag{1}
\]

The remaining gauge sector within that box is

\[
 \frac23<\frac{|\operatorname{Tr}U|}{N}<\frac{49}{50}.
 \tag{2}
\]

The full root-center index also has an evaluated upper pressure below \(7/4\). That estimate remains above the required \(P_*=3\beta/2\). Two further results identify limitations of possible improvements: arbitrary Laplace contour changes cannot beat the current conditional-modulus envelope, and an explicit surviving density is stationary to first order and strictly increases to second order under every small root-equivariant finite-Fourier product graph.

This note synthesizes [unstable-fock.md](unstable-fock.md) and [unstable-laplace.md](unstable-laplace.md), and proves the product-graph obstruction below. The root entry and current report were reread in full at the start of this batch.

## Physical source and evaluated pressure

Use the original four independent variables \((x,u,v,p)\), \(q=xuv/p\), and the balanced physical center

\[
 \zeta=e^{-2\pi i/5},\qquad
 p_*=e^{-\beta+i\pi/5},\qquad
 x_N=\zeta e^{-\beta/N^2},\qquad
 u_N=v_N=\zeta^2p_*e^{\beta/(2N^2)},\qquad q_N=p_*.
 \tag{3}
\]

The full source is

\[
 f_m=x^m+g_m,\qquad
 g_m=(1-x^m)
 \left[1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}\right].
 \tag{4}
\]

No source mode or singlet factor is deleted. The old unit's [complete stable remainder](../../n4-sym-index-dressed-entropy/work/finite-beta-stable-remainder.md), pinned at fa83ee2, controls every regular mode after the first. It is used with its recorded evidence status.

At the limiting root, write

\[
 a_m=\operatorname{Re}(f_m(0)-1),\qquad
 a=a_1,\qquad b=-a_2/2.
\]

The finite constants obey

\[
 a<\frac{342}{125},\qquad b>\frac{123}{100}.
 \tag{5}
\]

All other nonresonant real coefficients are nonpositive, while the complete resonant regulator allowance is subquadratic. The exact moment inequality

\[
 |\rho_2|\ge(2|\rho_1|^2-1)_+,
 \qquad \rho_m=N^{-1}\operatorname{Tr}U^m,
\]

therefore gives the full-center upper rate

\[
 \boxed{
 \limsup_N N^{-2}\log(1+|I_N|)
 \le \frac a2+\frac{a^2}{16b}
 =1.7476945347231678\ldots
 <\frac{44802}{25625}<\frac74.}
 \tag{6}
\]

The [Laplace proof](unstable-laplace.md) includes every higher mode and the finite-rank Weyl prefactor. This is an evaluated improvement over the ceiling \(a=2.7351529423\ldots\), not a pressure calculation for a first-mode-only model. It does not cross \(P_*=1.2167336027\ldots\).

## Actual gauge-sector removal

Give all four phases in (3) independent offsets of modulus at most \(10^{-8}\), retaining the displayed moduli and the exact balance relation. For all sufficiently large integer ranks, the [uniform sector proof](unstable-fock.md) gives

\[
 \operatorname{Re}(f_1-r_N)\le\frac{342}{125},\qquad
 \frac{\operatorname{Re}(f_2-r_N^2)}2\le-\frac{123}{100},
\]
\[
 \frac{\operatorname{Re}(f_3-r_N^3)}3\le-\frac{499}{1000},\qquad
 \frac{\operatorname{Re}(f_4-r_N^4)}4\le-\frac{183}{1000},
 \qquad r_N=e^{-\beta/N^2},
 \tag{7}
\]
\[
 \sum_{m\ge5}
 \frac{[\operatorname{Re}(f_m-r_N^m)]_+}{m}<10^{-6}.
 \tag{8}
\]

The proof of (8) uses a finite split only for a continuity estimate; its geometric allowance includes the entire omitted mode tail.

For \(X=|\rho_1|\le2/3\), equations (7)–(8) bound the actual signed integral on that event by pressure

\[
 \frac{342}{125}\frac49+10^{-6}=1.216001.
 \tag{9}
\]

For \(X\ge49/50\), rotation of the probability measure and
\(1-\cos(m\theta)\le m^2(1-\cos\theta)\) give

\[
 \operatorname{Re}\rho_m\ge m^2X-(m^2-1).
\]

Retaining \(m=2,3,4\) consequently gives the polynomial upper bound

\[
 V(X)=\frac{342}{125}X^2
 -\frac{123}{100}(4X-3)^2
 -\frac{499}{1000}(9X-8)^2
 -\frac{183}{1000}(16X-15)^2.
 \tag{10}
\]

It is decreasing on \([49/50,1]\), and

\[
 V(49/50)=\frac{2916089}{2500000}=1.1664356.
\]

Adding (8) leaves a cap \(1.1664366\). Both events therefore obey the common pressure cap

\[
 q_*=\frac{12161}{10000}<P_*=\frac{3\beta}{2}.
 \tag{11}
\]

The \(SU(N)\) subtraction, Haar normalization, and scalar regulator cost are kept in the proof and have only \(O(N\log(N+1))\) logarithmic size.

Let \(d_N(a)\) be the original four-charge Cauchy integral restricted to this phase box and either gauge event. Its exact inverse monomial weight is

\[
 \exp\left[
 \beta(a_2+a_3+a_4)
 +\frac{\beta}{N^2}\left(a_1-\frac{a_2+a_3}{2}\right)
 \right].
 \tag{12}
\]

The second term has bounded logarithmic size on every quadratic charge window. At \(\alpha_*=(5,3,3,0)\), (11) thus proves (1) for the complete restricted coefficient array.

The added-one triangle inequalities imply the precise decision equivalence: both original local rates equal \(\pi\sqrt{15}/2\) if and only if both rates of \(c_N-d_N\) do. This assumes no prior lower bound. Outside the phase box, that complementary array still contains the full original gauge integral; inside the box it retains (2).

The new [256-bit certificate](unstable-fock-certificate.json) checks the finite physical mode bounds, complete tail allowance, polynomial constants, and strict gap. Its scope does not include independent review of the imported old all-mode theorem.

## Limitation of the conditional Laplace envelope

The full stable higher-mode measure supplies an exact conditional function \(H_N\), with

\[
 I_N^U=\int_0^\infty e^{-z}H_N(g_1z)\,dz.
\]

Keeping additional real moment penalties improves its upper envelope but does not by itself exploit the phase of that signed conditional measure. The [curved-contour theorem](unstable-laplace.md) makes this limitation precise. If

\[
 F(A)=\sup_{\rho}\{2A|\rho_1|+R(\rho)\},\qquad
 R(\rho)\le0,
\]

is the available directional modulus bound, then for \(\operatorname{Re}g>0\),

\[
 \inf_\Gamma\sup_{z\in\Gamma}
 \left\{-\operatorname{Re}z+
 F(|\operatorname{Re}\sqrt{gz}|)\right\}
 =
 \sup_\rho\{\operatorname{Re}g\,|\rho_1|^2+R(\rho)\}.
 \tag{13}
\]

The infimum allows arbitrary continuous Laplace paths with the prescribed decaying ends. It is not limited to straight rays.

For the full physical moment energy, the right side is the original gauge-modulus variational value. A degree-three positive density has its exact value
\(1.426570673705\ldots>P_*\). Hence perfect optimization of this envelope, including a curved Laplace path, cannot cross the required pressure. This is a limitation of an upper estimator, not a lower bound on the signed index.

## Legal root-equivariant graph

There is a contour class that avoids the small scalar-pole clearance at the exact root. Let \(V(\theta)\) be real, smooth, and \(2\pi/5\)-periodic, and define the common graph

\[
 z_\varepsilon(\theta)=e^{i\theta-\varepsilon V(\theta)}.
 \tag{14}
\]

At scalar phase \(\arg x=\arg\zeta\), a scalar pole requires an angular difference equal to \(\pm2\pi/5\). Periodicity then forces equal graph radii, incompatible with the required ratio \(e^{\pm\beta/N^2}\). Thus the simultaneous graph homotopy crosses no scalar pole, even for fixed \(\varepsilon\) independent of rank. The regular physical source stays holomorphic if

\[
 2|\varepsilon|\,\|V\|_\infty<\beta
 \tag{15}
\]

with a fixed strict margin. Its complete Fourier source then converges uniformly. The graph Jacobian contributes \(O(N)\) to the logarithm.

On a scalar phase tube
\(|\arg x-\arg\zeta|\le\delta/N^2\), the same pole argument holds if

\[
 |\varepsilon|\operatorname{Lip}(V)\delta<\beta.
 \tag{16}
\]

Indeed the radial difference at a possible shifted scalar contact is at most the left side divided by \(N^2\), while a scalar pole requires \(\beta/N^2\). These statements concern the full gauge cycle. They do not authorize deforming a sharply cut gauge sector without its boundary terms.

For a finite Fourier polynomial \(V\), the limiting root action has a well-defined Taylor expansion along (14). One way to see this is to write \(F_\varepsilon(w)=w e^{-\varepsilon V(w)}\), where \(V(w)\) is the Laurent polynomial on the circle. Root equivariance gives \(F_\varepsilon(\zeta w)=\zeta F_\varepsilon(w)\). With

\[
 h_\varepsilon(a,b)=
 \frac{F_\varepsilon(a)-F_\varepsilon(b)}{a-b},
\]

the change of the scalar-plus-Haar pair factor is

\[
 \frac{h_\varepsilon(a,b)^2}
      {h_\varepsilon(b,\zeta a)h_\varepsilon(a,\zeta b)}.
 \tag{17}
\]

For small \(\varepsilon\), these divided differences are uniformly close to one, including coincident and root-translated arguments. Their logarithms are analytic. At a positive scalar regulator, the corresponding divided differences remain uniformly bounded near the translated contact: \(V(a)-V(\zeta^{-1}b)\) vanishes linearly in the angular separation from that contact. This justifies taking the regulator limit in the first two derivatives. The regular source is handled by (15).

## A surviving stationary density

The graph class (14) does not immediately produce the needed decrease. Consider the fixed probability density

\[
 d\rho(\theta)=
 \frac{|1+\sqrt2\,e^{i\theta}+e^{2i\theta}|^2}{8\pi}\,d\theta.
 \tag{18}
\]

Its only nonzero positive moments are

\[
 \rho_1=\frac1{\sqrt2},\qquad
 \rho_2=\frac14.
\]

Thus it lies in the retained intermediate trace range (2). Its complete real root energy is

\[
 E_0=\frac{a_1}{2}+\frac{a_2}{32}.
 \tag{19}
\]

The finite certificate also establishes

\[
 a_1>\frac{547}{200},\qquad
 a_2>-\frac{2461}{1000},\qquad P_*<\frac{1217}{1000}.
\]

Consequently

\[
 \boxed{
 E_0>\frac{41299}{32000}=1.29059375>P_*.}
 \tag{20}
\]

There is no omitted mode contribution in (19): the trial density has Fourier degree two.

For every \(2\pi/5\)-periodic velocity, the first variation of the entire complex action at this density is zero. A Fourier velocity of frequency \(5k\) changes a moment of degree \(m\) only through moments of degree \(m\pm5k\). The first derivative of a quadratic moment product therefore vanishes when both supported degrees are at most two. This includes the complete regular source and the scalar-plus-Haar factor; (17) justifies the latter calculation at the root.

The obstruction also holds at second order for every small finite-Fourier graph in this class. For \(L=5k\ge5\), take \(V=\cos(L\theta)\) or \(\sin(L\theta)\), and let \(Q_L\) be the coefficient of \(\varepsilon^2\) in the real action. Write \(r_1^2=1/2\), \(r_2^2=1/16\). Direct differentiation of the holomorphic moments gives

\[
 Q_L=
 \sum_{j=1}^{2}r_j^2
 \left\{
 \frac{j a_j}{2}
 -\frac{(L-j)a_{L-j}+(L+j)a_{L+j}}4
 \right\}
 -\frac{La_L}{4}.
 \tag{21}
\]

Here \(a_L=0\), since every fifth-multiple regular source vanishes at the physical root center. The two trigonometric velocities give the same coefficient.

For clarity, the new moments of degrees \(L\), \(L\pm1\), \(L\pm2\) have first derivatives whose paired products equal
\(-m^2r_{|m-L|}^2/4\). The old moments of degrees one and two acquire the paired second-order term \(j^2r_j^2/2\). All other terms vanish. The Fourier calculation of the first two derivatives is finite; (17) controls the apparent scalar singularities.

Set

\[
 d_j=1-\cos(2\pi j/5),\qquad
 a_m=-d_m+\operatorname{Re}g_m.
\]

The imported stable-remainder estimate at zero regulator gives, for every nonresonant \(m\ge2\),

\[
 |g_m|\le\frac{89}{100}\,
 d_m\,e^{-2(m-1)/5}.
 \tag{22}
\]

For \(m\ge3\), the function \(m e^{-2(m-1)/5}\) decreases and is below three. Because \(L\) is divisible by five, \(d_{L\pm j}=d_j\). Let

\[
 B_0=\frac{\operatorname{Re}g_1}{4}
             +\frac{\operatorname{Re}g_2}{16}.
\]

The certified lower bounds above and \(d_1>2/3,\ d_2>7/4\) imply

\[
 B_0
 =\frac{a_1+d_1}{4}+\frac{a_2+d_2}{16}
 >\frac{38687}{48000}>\frac45.
 \tag{23}
\]

The scalar part of (21) is at least its value at \(L=5\), namely
\(d_1+3d_2/32\). The absolute loss from the regular modes \(L\pm1,L\pm2\), using (22), is at most
\(267d_1/400+267d_2/3200\). Therefore

\[
 \boxed{
 Q_L>B_0+\frac{133}{400}d_1+\frac{33}{3200}d_2
 >\frac45+\frac{133}{600}+\frac{231}{12800}
 =\frac{1597}{1536}>1
 \quad(L=5,10,\ldots).}
 \tag{24}
\]

For distinct root frequencies \(5k\ne5\ell\), the mixed Hessian is zero on (18). A mixed derivative would require supported density degrees whose sum or difference equals a nonzero multiple of five, while their absolute total is at most four. Thus, for every real finite Fourier polynomial

\[
 V(\theta)=V_0+
 \sum_{k\ge1}\bigl(A_k\cos(5k\theta)+B_k\sin(5k\theta)\bigr),
\]

the real action satisfies

\[
 E_\varepsilon
 =E_0+\varepsilon^2
       \sum_{k\ge1}Q_{5k}(A_k^2+B_k^2)
       +O_V(\varepsilon^3).
 \tag{25}
\]

The constant velocity \(V_0\) is a common radial scaling and leaves the action unchanged.

Equations (20), (24), and (25) show that every nonconstant fixed finite-Fourier root-equivariant graph initially increases this actual surviving trial energy. The usual product-measure Jensen lower bound for contour total variation then retains a value above \(P_*\) for sufficiently small fixed graph parameter. Scalar logarithmic contacts are integrable for the smooth density (18); (17) controls their deformation, while the Jacobian and trial-density entropy cost are only linear in rank.

This is an obstruction to obtaining a target-crossing upper estimator by a small graph of the form (14). It is not a signed-index lower bound. It does not exclude a finite-amplitude graph, an \(N\)-dependent singular deformation, non-product gauge motion, or an estimate that keeps cancellation after contour integration.

## Remaining problem

The new evaluated bounds isolate an actual intermediate gauge sector on a fixed physical phase box, with all sources retained. The full-center cap below \(7/4\) and the explicit conditional-field bound are useful inputs, but neither evaluates that intermediate signed sector at \(P_*\).

The Laplace minimax identity shows that further optimization of the present real conditional envelope cannot close the gap. The surviving degree-two density shows why the simplest pole-preserving product graph also needs more than its local first- or second-order response. A successful continuation must use signed conditional information or a contour class that acts on this remaining density without merely increasing its real action.

The new finite certificates concern only bounded arithmetic checks. No finite-rank sampling, numerical variational search, or independent review was performed. The original universal dressed-entropy proposition remains unresolved.
