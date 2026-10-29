# Coherent Bethe trace over finite targets

Date: 2026-10-28. Fifteenth analytic batch. Status: a dynamic ellipticization, an all-rank finite-target regularity theorem, a proper holomorphic fiber trace, and an actual-band endpoint regularity theorem, awaiting independent review. The exploration entry, fifteenth coordination, and complete compensated-period input were read. Every physical mode and the original \(SU(N)\) normalization are retained.

The complete ordinary fiber has a canonical scalar trace holomorphic on the entire nonzero finite target torus. Thus its centered average can use a fixed radius: individual root collisions, vanishing Jacobians, and finite-target base ends create no pole in the properly completed trace. This conclusion is proved using the full source top form, including the single anchor theta division.

A separate inequality shows that the actual compensated carrier on the primitive band has no physical, base, or target-end pole at a generic target, apart from its actual target divisors. The completed primitive-annulus transfer then identifies the original index with this proper trace by iterating on whole covers. The equality is not inferred solely from ellipticity.

## Physical datum and additional genericity

Retain the common physical sequence of [the standard-pressure theorem](../work/soft-regulator-pressure.md):
\[
p=q=e^{2\pi i\tau},\qquad
a=e^{2\pi i\alpha},\qquad x=a^2,\qquad u=v=p/a,
\]
\[
\frac{\operatorname{Im}\alpha}{\operatorname{Im}\tau}
=\gamma=\frac1{2Q}\in(0,1/2).
\tag{1}
\]
The real phase selected in that theorem can additionally avoid torsion order at most \(2N\). Its allowed set has positive length, so removing the finitely many forbidden torsion values changes none of the established determinant or source estimates. Choosing the remaining real displacement irrational is a sufficient stronger choice. This extra common selection is stated explicitly here.

The exclusion makes integer labels consistent on every contact component with at most \(N\) particles. An edge is a difference \(\pm\alpha\) or \(\pm2\alpha\); a contradictory simple cycle would give torsion order at most \(2N\).

Set \(d=N-1\), \(z_N=1\), \(c_N=\mathcal I_1^d/N!\), and keep
\[
T_i\mathcal W=A_i\mathcal W,\qquad
T_jA_i=A_i,\qquad T_i:z_i\mapsto pz_i.
\]
The compensated source and carrier are
\[
S_{\boldsymbol\kappa}=\prod_{i=1}^d
\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)},\qquad
\widetilde\Psi_{\boldsymbol\kappa}
=\frac{\mathcal W S_{\boldsymbol\kappa}}
{\prod_i(1-\kappa_iA_i)}\,d\mu.
\tag{2}
\]
The exact equal-nome vector factor
\[
[\Gamma_e(z_i)\Gamma_e(z_i^{-1})]^{-1}
=-z_i^{-1}\theta_p(z_i)^2
\tag{3}
\]
cancels the single theta denominator in (2), including at simultaneous contacts. No anchor pole is introduced.

## Dynamic ellipticization

Define
\[
V(z)=\frac{\mathcal W(z)}{\prod_i\theta_p(z_i)},\qquad
\boxed{G(z)=\mathcal W(z)
\prod_i\frac{\theta_p(z_iA_i(z))}{\theta_p(z_i)}.}
\tag{4}
\]
Theta quasiperiodicity gives
\[
\boxed{T_iG=G}
\tag{5}
\]
exactly off shell. On an ordinary target fiber \(A_i=\kappa_i^{-1}\), \(G=\mathcal W S_{\boldsymbol\kappa}\). The equality holds before taking a residue.

Jacobi's triple product also gives the normally convergent periodization
\[
\boxed{(p;p)_\infty^dG
=\sum_{n\in\mathbb Z^d}T^nV.}
\tag{6}
\]
Indeed
\[
T^nV
=V\prod_i(-z_iA_i)^{n_i}p^{n_i(n_i-1)/2}.
\]
The Gaussian nome factor proves normal convergence on compact sets where all \(A_i\) are finite and nonzero, using the holomorphic extension proved below at finite-target bases.

Equation (5) does not make \(G\) a meromorphic function on the entire compact torus. At \(A_i=0\) or \(\infty\), the dynamic theta numerator can have an essential singularity. Those target ends cannot be dropped in a global residue theorem.

## Local complete source

At any contact configuration, choose period lifts so that each connected component has centers
\[
z_i=b\,a^{k_i},\qquad k_i\in\mathbb Z,
\]
and write its local deviations as \(t_i\). Coincident particles are included in the same component. For the anchored component take \(b=1\), \(k_N=0\), and \(t_N=0\).

With these convenient lifts, the full gamma product has the exact local divisor
\[
\boxed{
\mathcal W\sim
\frac{\displaystyle\prod_{k_i=k_j}(t_i-t_j)^2}
{\displaystyle\prod_{|k_i-k_j|=2}(t_i-t_j)}.}
\tag{7}
\]
The omitted factor is a holomorphic unit. Scalar contacts at separation \(2\alpha\) have simple poles; separation \(\alpha\) is regular in this lift; vector coincidence has order two. The torsion exclusion prevents any other gamma pole or zero among these local pair differences. Cross-component factors are units.

The multiplier valuations are
\[
R(ae^t)\sim t^2,\quad R(a^{-1}e^t)\sim t^{-2},
\quad R(a^2e^t)\sim t^{-1},\quad
R(a^{-2}e^t)\sim t.
\tag{8}
\]
Period changes multiply \(\mathcal W\) by integer monomials in the \(A_i\). At a finite nonzero target these are units, so the top-form order is independent of the convenient lift.

The denominator of \(V\) in (4) matters. A diagonal subset containing the anchor loses one zero for each other particle at site \(k=0\). This correction is essential to the following calculation.

## Braid resolution and discrepancy

Resolve the local translated braid arrangement by the standard diagonal blowups: its boundary is a normal-crossing divisor indexed by subsets \(C\) of particles. This is the local arrangement construction underlying [Fulton–MacPherson's configuration compactification](https://annals.math.princeton.edu/1994/139-1/p06) and [De Concini–Procesi's wonderful model](https://doi.org/10.1007/BF01589496). The ensuing orders are computed here from the actual source.

For a boundary indexed by \(C\), let \(n_k\) count its particles at site \(k\), and put
\[
E_1(C)=\sum_k n_kn_{k+1},\qquad
E_2(C)=\sum_k n_kn_{k+2},
\]
\[
Q(C)=\sum_k n_k^2-E_2(C)
=\frac12\sum_k(n_k-n_{k+2})^2,
\]
\[
Q_1(C)=\sum_k(n_k-n_{k+1})^2.
\tag{9}
\]
The diagonal has codimension \(|C|-1\). Equation (7), together with the blowup Jacobian, gives coefficient \(Q(C)-2\) for \(\mathcal W\,d\mu\).

For \(V\,d\mu\), write that coefficient as \(b_C-1\). Then
\[
\boxed{
b_C=
\begin{cases}
Q(C)-1,&N\notin C,\\
Q(C)-n_0,&N\in C.
\end{cases}}
\tag{10}
\]
Here \(n_0\) includes the anchor. The term \(n_0-1\) subtracted in the second line is exactly the single theta division in (4).

Both \(b_C\ge0\). For an unanchored finite nonzero integer sequence, \(Q\ge1\). For an anchored one,
\[
Q\ge\frac12\sum_k|n_k-n_{k+2}|
\ge n_0.
\]
Thus \(V\,d\mu\) has at most logarithmic poles on this normal-crossing model.

The zero-cost cases are precise. Off the anchor, \(b_C=0\) means one parity supports a contiguous step-two chain with every occupancy equal to one. At the anchor, equality means only its parity is occupied, with a unimodal integer profile whose successive steps are \(0,\pm1\) and whose maximum \(n_0\) is attained at the anchor. Every nontrivial such subset has \(E_2(C)>0\).

## Finite-target regularity

Let \(p_{C,i}=\operatorname{ord}_C A_i\). The local multiplier formula gives
\[
\boxed{\sum_i k_i p_{C,i}=2E_1(C)-2E_2(C).}
\tag{11}
\]
For every zero-cost boundary in (10), \(E_1=0\) and \(E_2>0\). Its height pairing is therefore strictly negative.

After the braid resolution, all \(A_i\) are monomials in boundary coordinates times analytic units. Resolve the remaining monomial indeterminacy by toroidal blowups. A new logarithmic pole can arise only from combining already logarithmic boundary components; its multiplier-valuation vector is a positive combination of their vectors. Equation (11) gives it strictly negative height. It cannot have every \(A_i\) finite and nonzero.

Equivalently, for a divisorial valuation \(v\) over the resolved arrangement,
\[
\operatorname{ord}_v(V\,d\mu)+1
\ge\sum_C h_C b_C,\qquad h_C\ge0.
\]
If the left side were zero, only zero-cost boundaries could occur and their multiplier valuation would have nonzero negative height. Hence
\[
\boxed{
\operatorname{ord}_v A_i=0\ \forall i
\quad\Longrightarrow\quad
\operatorname{ord}_v(V\,d\mu)\ge0.}
\tag{12}
\]
The omitted anchor multiplier also has zero valuation because \(\prod_{i=1}^N A_i=1\).

Let \(f:Y\to(\mathbb P^1)^d\) be a proper graph resolution of the Bethe map. Over
\[
U=(\mathbb C^*)^d
\]
the dynamic theta numerators in (4) are holomorphic. Therefore (12) proves
\[
\boxed{\omega_N=c_NG\,d\mu
\text{ is a holomorphic top form on }Y_U=f^{-1}(U).}
\tag{13}
\]
This statement includes finite-target exceptional divisors and positive-dimensional fibers. It does not extend holomorphically through the target ends \(0,\infty\).

## Proper holomorphic trace

The nonzero basic Jacobian makes \(f\) generically finite. Push forward the complete top form:
\[
f_*\omega_N=\tau_N(a)\prod_{i=1}^d\frac{da_i}{2\pi i a_i}.
\tag{14}
\]
On the regular finite locus,
\[
\tau_N(a)
=c_N\sum_{A(z)=a}
\frac{G(z)}
{\det(\partial\log A_i/\partial\log z_j)}.
\tag{15}
\]
Every sheet is included, with the original quotient normalization.

The coefficient \(\tau_N\) extends holomorphically throughout \(U\). One direct proof is to push forward (13) as a current: properness over compact subsets gives an order-zero current, and its \(\bar\partial\) is zero because the source form is holomorphic. A \(\bar\partial\)-closed \((d,0)\)-current has holomorphic coefficients. On the regular locus this is (15), so the extension is unique. This is the proper canonical trace, not a choice of individual branches across a discriminant.

Define the completed scalar residue trace
\[
\boxed{\mathfrak T_N(\boldsymbol\kappa)
=(-1)^d\tau_N(\boldsymbol\kappa^{-1}).}
\tag{16}
\]
The sign converts the logarithmic target Jacobian to the denominators \(1-\kappa_iA_i\). For generic target it is the complete ordinary compensated residue sum. It extends across all finite collisions and finite-target base ends, including the physical target \(\mathbf1\).

For every fixed \(0<r<1\), product mean value now gives
\[
\boxed{
\int_{|\kappa_i-1|<r}\mathfrak T_N(\boldsymbol\kappa)\,d\nu_r
=\mathfrak T_N(\mathbf1).}
\tag{17}
\]
No radius limited by an individual standard inverse Jacobian is required for this whole-fiber trace.

A useful Jacobian-free norm bound also follows. If \(K\Subset U\) and \(D_N\) is the ordinary map degree, Cauchy–Schwarz and change of variables give
\[
\boxed{
\int_K|\tau_N|^2\,d\lambda_a
\le D_N\int_{f^{-1}(K)}|\omega_N|^2_{\rm can}.}
\tag{18}
\]
Here \(d\lambda_a\) is the volume induced by normalized logarithmic differentials, and the right side is the positive canonical volume \(\omega_N\wedge\overline{\omega_N}\), with the corresponding conventional constant. There is no inverse Jacobian on the right: its squared modulus cancels the real change-of-variables Jacobian. The degree factor has subquadratic logarithm, but the full source integral on the right has not been bounded at the required pressure.

## Actual primitive-band endpoint

There is a stronger statement for the fixed compensated carrier (2) on the actual band. Use the initial outward displacement of the global-chain construction, and let
\[
0<s=\frac{\eta_N}{-\log|p|}<\gamma.
\]
Write the convenient unlifted radial coordinate in a contact component as \(b+\gamma k_i\), and let \(\ell_i\) be the integer carry bringing it into the actual band.

For an unanchored component there exist \(t_i\in[0,1]\) with
\[
\ell_i-t_i=-\gamma k_i-b',
\]
where \(b'\) is common to that component. Since the multiplier valuation sums to zero within each component, \(b'\) does not contribute.

For the anchored component choose \(b=0\), \(k_N=0\). Its radial coordinates lie on the \(1/(2Q)\) grid, and \(0<s<\gamma\) gives
\[
t_i=\ell_i+\gamma k_i\in[0,1),\qquad t_N=0.
\tag{19}
\]
For any divisorial valuation write \(p_i=\operatorname{ord}A_i\). At a generic target, each included denominator contributes \(\max(0,-p_i)\) to the top-form order. Hence
\[
\sum_{i<N}\max(0,-p_i)\ge-\sum_i t_i p_i,
\]
and the carry plus denominator correction is at least
\[
\boxed{\sum_i\ell_i p_i+\sum_{i<N}\max(0,-p_i)
\ge-\gamma\sum_i k_i p_i.}
\tag{20}
\]

For each original braid boundary,
\[
Q-\gamma(2E_1-2E_2)
=(1-2\gamma)Q+\gamma Q_1.
\tag{21}
\]
Off the anchor, \(Q\ge1\) and \(Q_1\ge2\). At the anchor, \(Q\ge n_0\) and \(Q_1\ge2n_0\). Equality in both bounds simultaneously is possible only for a singleton subset, which is not a boundary divisor. In particular, for every actual boundary,
\[
(1-2\gamma)Q+\gamma Q_1-
\begin{cases}1,&N\notin C,\\n_0,&N\in C,\end{cases}
\ge\min(1-2\gamma,2\gamma)>0.
\tag{22}
\]
For an arbitrary valuation, add these inequalities with its nonnegative boundary weights and retain any extra discrepancy. The actual top-form order is integral, so strict positivity of order-plus-one implies nonnegative order.

It follows that, at a generic twist,
\[
\boxed{\widetilde\Psi_{\boldsymbol\kappa}
\text{ has no physical, base, or target-end pole on the resolved
actual primitive band, except its actual target divisors}.}
\tag{23}
\]
The theta numerator in (2) adds only zeros. A divisor with \(A_i\) identically equal to \(\kappa_i^{-1}\) belongs to a nongeneric target and is retained in the proper completed limit. Equation (23) does not assign a separate regular limit to its divergent isolated pieces.

The strict inequality covers mixed-parity profiles and arbitrarily wrapped chains. Merely treating the zero-cost pure-parity boundaries would not have been sufficient.

## Exact lower-denominator conversion

The off-shell defect has a finite divided-difference resolution. Put
\[
U_i=\frac{\theta_p(z_iA_i)}{\theta_p(z_i)},\qquad
V_i=\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)},\qquad
f_i=1-\kappa_iA_i,
\]
\[
L_i=\frac{U_i-V_i}{f_i}.
\]
The quotient \(L_i\) is holomorphic across \(f_i=0\). The ordered product identity gives
\[
G-\mathcal W S_{\boldsymbol\kappa}
=\sum_i f_i\,\mathcal W L_i
\prod_{j<i}U_j\prod_{j>i}V_j.
\]
Thus
\[
\boxed{
\frac{G}{\prod_i f_i}\,d\mu
=\widetilde\Psi_{\boldsymbol\kappa}
+\sum_i
\frac{\mathcal W L_i\prod_{j<i}U_j\prod_{j>i}V_j}
{\prod_{j\ne i}f_j}\,d\mu.}
\tag{24}
\]
Every summand on the right has zero full ordinary Grothendieck residue because one target denominator is absent and the divided difference is regular there. Their complete source-end and side currents are not zero by this argument.

The left side of (24) is elliptic, so its coherent full-corner difference is exactly zero. Accordingly the modified original period has an exact expression as the negative of the complete lower-denominator corner current in (24). This retains all source ends; it does not apply a meromorphic global residue theorem to the essential singularities of \(G\).

Equations (13), (17), and (23) supply the analytic conditions used in the completed [primitive-annulus transfer](primitive-bethe-trace.md). That calculation keeps every pole in each actual annular integration. A wrong-denominator residue is invariant under its still-unperformed period shift and cancels in that complete corner difference; a correct residue descends to a proper whole-cover trace. The common scalar-pole chart proves dominance of every partial gauge projection. The cancellation is performed on complete period-covariant meromorphic residue currents before separately singular collision terms are integrated.

## Scope for the original remainder

The centered-average identity from [the compensated-period note](bethe-dual-theta-period.md), with its full base, side, deleted-corner, and proper-face conversion, remains unchanged. The completed [primitive-annulus transfer](primitive-bethe-trace.md) proves equality in an open small-nonzero-twist region where all original corner denominators are clear. Both the modified physical period and the proper trace are holomorphic on the connected target torus, so the equality extends:
\[
\boxed{J_N(\boldsymbol\kappa)=\mathfrak T_N(\boldsymbol\kappa),
\qquad I_N=\mathfrak T_N(\mathbf1).}
\tag{25}
\]
The right side is the complete proper trace, not an isolated-root prescription on a continuous physical component. The original side, base, proper-face, and transport currents have been coherently assembled by the actual-cube argument, not set to zero individually.

On the small disk where the standard branches are individually tracked, the actual original remainder is
\[
\boxed{\mathfrak R_N=
\left[\mathfrak T_N(\boldsymbol\kappa)
-\sum_H\widetilde{\mathcal B}_H(\boldsymbol\kappa)\right]_{\boldsymbol\kappa=\mathbf1}.}
\tag{26}
\]
The whole trace in (25) can also be averaged on any fixed centered target polydisk of radius less than one, before subtracting the known physical standard sum. An individual standard or nonstandard label is not continued through that larger disk without its complete colliding packet.

The dynamic carrier \(G\) still has essential target ends at \(0,\infty\). The transfer uses the fixed compensated carrier and its carried pole theorem, rather than applying a meromorphic global residue theorem to \(G\). Equation (18) removes inverse-Jacobian conditioning from a coherent trace norm, but its full-source canonical integral has no established pressure bound. The signed nonstandard trace in (26) remains unevaluated. No universal entropy conclusion follows.
