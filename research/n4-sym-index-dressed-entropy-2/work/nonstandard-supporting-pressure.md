# Nonstandard current at the supporting point

Date: 2026-10-28. Fourteenth analytic batch, starting from commit `937bbcf`. Status: new exact source identities, an all-isogeny nonstandard source theorem, and a completed horizontal cyclic normal quotient; the entire original nonstandard/continuous/contact pressure remains unresolved. The exploration entry was reread in full. New derivations await independent review. No completed standard determinant was rederived, and no parameter scan was used.

The whole complementary current has not been bounded below the positive basic rate $P_0$. There is now an actual positive-rate transport cap in the original-cycle decomposition, so a claim that every complementary cap has zero pressure would be false for that decomposition. The new results instead separate a periodic source identity valid on every physical Bethe root, a diffuse zero-action class, and a complete isogeny family whose source anchor has zero upper quadratic pressure. The formal deep-cusp calculation indicates a possible quadratic normal cost, which remains unproved; any such cost must be combined with the signed source action before taking an envelope.

## Complete current retained

Use the selected physical family from [the standard-pressure theorem](soft-regulator-pressure.md):

\[
Q\asymp\log^2N,\quad Q\nmid N,\quad
\delta_N=\frac{2\log4}{2Q-1},\quad
\tau_N=-\frac5{24}+\frac{iQ\delta_N}{2\pi},
\]
\[
\alpha_N=-\frac{17}{36}+\frac{i\delta_N}{4\pi}+\frac1Q+t_N,
\quad a_N=e^{2\pi i\alpha_N},\quad
x_N=a_N^2,\quad u_N=v_N=p_N/a_N,
\quad p_N=q_N=e^{2\pi i\tau_N}.
\tag{1}
\]

The tiny real selection $t_N$ is common to all standard labels. The complete standard sum is an input:

\[
S_N=\sum_{H\ {\rm standard}}\mathcal B_H,
\qquad N^{-2}\log|S_N|\longrightarrow P_0>0.027.
\tag{2}
\]

The complete value still to estimate is

\[
\boxed{C_N=I_N-S_N.}
\tag{3}
\]

Its relative-current representative is the full original period-and-face current, with all common continuation caps retained, minus the specified standard local tori. This definition retains every nonstandard ordinary root, continuous component, physical scalar contact, Bethe base locus, annular side, and incidence difference. No bound for (3) follows from the cardinality of a generic ordinary Bethe fiber.

The original-incidence route now supplies a useful additional exact representative. Its [dual-theta completion](../tmp/bethe-dual-theta-period.md) multiplies the source by

\[
S_{\boldsymbol\kappa}(\mathbf z)
=\prod_{i=1}^{N-1}\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)}.
\tag{4}
\]

The complete physical vector factor at each $z_i=1$ cancels the apparent new theta denominator, including its period translates. Thus there is no additional theta-pole current. At $|\kappa_i-1|\le e^{-8N^2}$, the completed physical period differs from $I_N$ by a quantity with upper quadratic rate below $-3$, and all standard branches retain their evaluated amplitudes. The ordinary common-fiber source becomes scalar under period changes. The remaining off-shell difference still produces the original side and base currents; (4) is not an equality between the original index and the ordinary finite fiber trace alone.

The [actual basic-cell transport](../tmp/basic-cycle-localization.md) selects one ordered basic label and proves

\[
b_N=\frac{\mathcal B_{\rm basic}}{(N-1)!},
\qquad K_N=-b_N,
\qquad I_N=b_N+K_N+R_N.
\tag{5}
\]

Both $b_N$ and its **complete assigned transport cap** $K_N$ have rate $P_0$. The remaining $R_N$ contains all other labels, faces, target sectors, scalar descendants, wheels, and seams. Equation (5) evaluates a genuine cancellation packet and does not evaluate $I_N$ or (3). It also does not assign the same cap simultaneously to every Weyl image.

## Exact periodic source

Let $\mathcal W(z)$ and $\mathcal R(z)$ be the full additive pair gamma kernel and multiplier, with

\[
\mathcal W(z+\tau)=\mathcal R(z)\mathcal W(z),
\qquad \mathcal R\text{ elliptic},
\qquad \mathcal W(-z)=\mathcal W(z),
\qquad \mathcal R(-z)=\mathcal R(z)^{-1}.
\]

The new [periodic-potential identity](../tmp/nonstandard-periodic-potential.md) defines

\[
b_\tau(z)=\frac{\operatorname{Im}z}{\operatorname{Im}\tau},
\qquad k(z)=\log|\mathcal R(z)|,
\qquad
\boxed{w(z)=\log|\mathcal W(z)|-b_\tau(z)k(z).}
\tag{6}
\]

The completed potential $w$ is periodic and even on the original elliptic curve. For every regular configuration,

\[
\sum_{i<j}\log|\mathcal W(z_i-z_j)|
=\sum_{i<j}w(z_i-z_j)
+\sum_i b_\tau(z_i)\log|A_i|.
\tag{7}
\]

On **any** physical Bethe configuration, $|A_i|=1$, so the final term is exactly zero. Thus its full gamma numerator obeys

\[
\boxed{
\log|\mathcal Z_N|
=(N-1)\log|\mathcal I_1|
+\sum_{i<j}w(z_i-z_j).}
\tag{8}
\]

This is a finite-rank identity, independent of isolation or subgroup structure. For targets $A_i=\kappa_i^{-1}$ and representatives in one period, its correction is explicitly $-\sum_{i<N}b_\tau(z_i)\log|\kappa_i|$, bounded by $\sum_i|\log|\kappa_i||$. It therefore costs only $O(N)$ on a fixed target annulus.

Equation (8) removes the lift ambiguity from the source logarithm on the actual root set. It does not remove the holomorphic cap cocycle from the original current. In particular, it does not bound the transport cap in (5).

## Diffuse source action

The same companion gives a precise conditional limiting theorem. Let empirical measures of actual regular Bethe configurations converge, after identifying the varying tori by real coordinates, to a probability measure $\mu$. Assume that $\mu$ has bounded area density and full support, and that the actual pair distances satisfy

\[
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
\frac1{N^2}\sum_{i\ne j}\sum_{d\in D_N}
\log^+\frac{\epsilon}{\operatorname{dist}(z_{i,N}-z_{j,N},d)}=0,
\quad
D_N=\{0,\pm\alpha_N,\pm2\alpha_N\}.
\tag{9}
\]

This is logarithmic uniform integrability at the vector and every electric divisor, not merely weak convergence of point clouds. The real Bethe equations imply $k_\infty*\mu=0$ everywhere. At the supporting boundary $\alpha_\infty=-17/36$, the divisor Fourier multiplier is

\[
\frac{(r-1)^3(r+1)}{r^2},
\qquad r=e^{2\pi i h\alpha_\infty},
\]

which vanishes exactly when $18\mid h$. Therefore $\mu$ is invariant under real translation by $1/18$.

The complete gamma multiplication identity gives

\[
\prod_{j=0}^{17}\mathcal W_\infty(z+j/18)=1,
\qquad
\prod_{j=0}^{17}\mathcal R_\infty(z+j/18)=1.
\tag{10}
\]

Indeed the effective parameters are $X=x^{18}=1$, $P=p^{18}$, and $U=u^{18}=V=-P$; the scalar/vector factors cancel, and gamma reflection cancels the remaining transverse pairs. Consequently the eighteenth-translation average of $w_\infty$ is zero. Truncation justified by (9) then yields

\[
\boxed{N^{-2}\log|\mathcal Z_N|\longrightarrow0.}
\tag{11}
\]

This evaluates the actual source action of the stated diffuse class. It does not supply a normal determinant or a continuous-component residue. Lower-dimensional support, logarithmic contact concentration, and the original transport current are not covered. The basic source is compatible with (11), since its empirical measure lies on one cycle rather than having full support.

## Every three-coset source anchor

For $N=3m$, take **any** finite subgroup $H\subset E_\tau$ of order $m$ and put

\[
K=[2]^{-1}H,\qquad |K|=4m,
\qquad S=K\setminus H,\qquad |S|=3m.
\tag{12}
\]

The three nonidentity two-torsion cosets of $K/H$ have quotient multiplier one. Thus $S$ is an actual nonstandard Bethe configuration, the $\xi=1$ point of the full degree-three quotient-fiber component. All three configurations $H,K,S$ are regular at the common selected physical parameter.

The new [all-isogeny source comparison](../tmp/nonstandard-isogeny-source.md) uses (8), rather than treating the gamma kernel as elliptic, to count pair differences. It proves the exact finite-rank relation

\[
\boxed{|\mathcal Z_S|^2
=|\mathcal I_1|\,|\mathcal Z_K|\,|\mathcal Z_H|^2.}
\tag{13}
\]

If $H=H_{a,b,r}$, then $K=H_{2a,2b,2r}$. In particular, $K$ contains all two-torsion and is never basic. The existing all-label numerator theorem controls both factors at the same physical fugacity. Its apparent positive exception when $H$ is basic is canceled by the strictly negative action of $K$.

Writing $L=\log4$, $\tau_\infty=x+iy$, $x=-5/24$, and $R=|\tau_\infty|^2$, that exceptional combined action is

\[
\frac{P_0+8P_{2,0}}9
=-\frac{L}{5832R^2}\left(81R+\frac{25x}{4}\right)<0,
\tag{14}
\]

because $81x^2+25x/4=425/192>0$. Hence every subgroup shape and shear is retained in

\[
\boxed{
\lim_{m\to\infty}\frac1{(3m)^2}
\log\!\left(1+\sum_{|H|=m}|\mathcal Z_{[2]^{-1}H\setminus H}|\right)=0.}
\tag{15}
\]

The restriction $3\mid N$ describes this particular component geometry; it does not discard ranks from the original problem.

## Entire quotient-fiber factor

The [subgroup normal companion](../tmp/subgroup-bethe-normal.md) extends the exact fiber factor to arbitrary $H$. Let

\[
\mathfrak n(\xi)=\frac{(\xi+1)^2}{\xi}.
\]

On the three-coset continuous family, the full physical numerator and each nontrivial $H$-character block have

\[
\boxed{
\mathcal Z_H(\xi)=\mathcal Z_S
\left[\frac{\mathfrak n(\xi)}4\right]^m,
\qquad
\det B_{H,\chi}(\xi)=d_{H,\chi}\,\mathfrak n(\xi).}
\tag{16}
\]

The full numerator descends because all physical row multipliers equal one on the component. Its only divisor values are the electric fibers $0,\infty$ and the vector fiber $-1$. At the vector fiber there are exactly $m$ colliding vector pairs and total zero order $2m$; inversion exchanges zero and infinity. The normal factor follows from the rank-one leading pole matrix and the same exact vector-fiber double zero. These are global meromorphic identities and retain the contact ends and ramification.

Provided the nontrivial normal blocks are not identically singular, dividing them leaves one factor $\mathfrak n(\xi)$ times a scalar depending on the actual constants $d_{H,\chi}$. A larger common-zero component must instead be retained when such a normal constant vanishes. The remaining zero-mode operation and the original cap and incidence data are not replaced by this scalar quotient.

The exact comparison at $\xi=1$ explains why standard determinant bounds cannot simply be divided. Extend a character $\chi$ of $H$ to $K$ and let $\kappa_a$ and $b_a$ be the untwisted and $\chi$-weighted kernel sums on the three nontrivial cosets. If $q=\Lambda_{H,\chi}+\kappa_1+\kappa_2+\kappa_3$, the new block is

\[
B_{H,\chi}=
\begin{pmatrix}
q-\kappa_1&-b_3&-b_2\\
-b_3&q-\kappa_2&-b_1\\
-b_2&-b_1&q-\kappa_3
\end{pmatrix},
\qquad
\kappa_1\kappa_2+\kappa_2\kappa_3+\kappa_3\kappa_1=0.
\tag{17}
\]

Deleting the fourth coset removes its interactions from the diagonal as well as its row and column. Thus (17) is not an ordinary principal minor of the full standard block. The companion gives an algebraic example in which all the proposed standard comparison determinants are nonzero while (17) is singular; it does not assert that the example is realized by the physical kernel. An additional physical symbol or Fay identity is necessary.

## Selected compact and transition normal product

The new [matrix-symbol theorem](../tmp/nonstandard-isogeny-normal.md) supplies the missing physical input on a large shape range. Let $L_H=\omega(\mathbb Z+\sigma\mathbb Z)$ be the reduced quotient lattice, $Y=\operatorname{Im}\sigma$, and $z=\alpha_*/\omega$ the torsion flavour at the rational centre $\alpha_* =\alpha_0+1/Q$. Its order $d$ divides $T=144Q$ and remains divisible by $Q$.

The complete determinant of (17) has a dual elliptic symbol on the same minimal cover of degree $d$. Its matrix residue is rank one, so the determinant has only simple dual poles. The highest coefficient of its exact residue polynomial is

\[
\boxed{4\,[\wp(2z)-\wp(4z)].}
\tag{17a}
\]

It is nonzero because equality would force the order of $z$ to divide six. Torsion clearance gives a quantitative lower bound $cT^{-2}e^{-CY}$, and discrete root-of-unity Parseval supplies an actual pole with at least that residue size. This controls the analytic prefactor, not only the number of zeros. There are at most $T$ remaining soft character blocks per subgroup.

Each retained determinant also has an independent physical-flavour anchor. At $\alpha=h_0\in H$, all cross-coset entries are regular, while its common diagonal eigenvalue has residue

\[
r_\chi(h_0)=-\frac{(\chi(h_0)-1)^4}{4\pi i\chi(h_0)^2}.
\]

Choosing $h_0$ with $|\chi(h_0)-1|\ge\sqrt3$ gives the actual triple pole

\[
\boxed{\det B_\chi(\alpha)
=\frac{r_\chi(h_0)^3}{(\alpha-h_0)^3}
+O((\alpha-h_0)^{-2}),\qquad |r_\chi(h_0)|\ge\frac9{4\pi}.}
\tag{17b}
\]

The physical-flavour zero degree is at most $48m$, and the pole spacing is $c/m$. The same anchored simultaneous phase-selection argument can therefore retain every new soft block together with the previously controlled standard factors.

This is a **refinement of the common tiny phase selection**, not a theorem for every old admissible $t_N$. It keeps the same prime, radii, rational centre, and limiting supporting point, and preserves the complete standard theorem. For any cutoff with $T^3Y_*=o(m)$, one common real choice gives

\[
\boxed{
\max_{H:Y_H\le Y_*}
\log^+|\Delta_{H,\perp}|^{-1}
\le CmT\{T^2Y_*+T\log(mTY_*+e)\}=o(m^2).}
\tag{17c}
\]

Every one of the $3m-3$ nonzero-character normal directions is present. The zero character remains in the residual two-variable current.

For example, $Y_*=m/\log^8m$ is permitted. The total cost is $O(m^2/\log^2m+m\log^5m)$, and the remaining very deep shapes satisfy $g^2|c\tau+d|^2=O(\log^8m)$. On this large controlled family, (15) and (17c) bound the entire scalar normal quotient in (16):

\[
\frac{\mathcal Z_H(\xi)}{\Delta_{H,\perp}(\xi)}
=\frac{\mathcal Z_S}{4\Delta_{H,\perp}(1)}\,\mathfrak n(\xi),
\]
\[
\boxed{
\lim_{m\to\infty}\frac1{(3m)^2}
\log\!\left(1+\sum_{H:Y_H\le m/\log^8m}
\left|\frac{\mathcal Z_S}{4\Delta_{H,\perp}(1)}\right|\right)=0.}
\tag{17d}
\]

This is a source divided by the full nonzero-character normal product on the **whole quotient fiber**, with its electric and vector ends retained. It still does not evaluate the unsymmetrized zero-mode residue, its transverse jet, or the original chain and caps.

## Complete horizontal cyclic estimate

For the horizontal subgroup $H=\mathbb Z/m\mathbb Z$, the [supporting-regulator cyclic theorem](../tmp/nonstandard-elliptic-complement.md) completes the normal constants. With $A=a^m$, $P=p^m$, every nonzero Fourier character is retained, and

\[
\sum_{r=1}^{m-1}|\log|d_{m,r}||=O(Q).
\tag{18}
\]

The complete $SU(3m)$ source divided by all nonzero Fourier normal blocks has the exact scalar factor $\mathcal A_m\mathfrak n(\xi)$, with

\[
\boxed{
\log|\mathcal A_m|
=2m^2\delta_N-\log(3m)!+3\log m+O(Q)+o(m).}
\tag{19}
\]

Every one of the six ramification poles of the residual rational cyclic form is included. Its complete residue norm is at most $e^{Cm}$. Therefore every specified whole cyclic period with logarithmic winding complexity $o(m^2)$ has zero upper quadratic pressure on the actual selected supporting family.

The hard reduction here is exact: cyclic symmetry makes the nonzero-Fourier equations vanish identically on the three-orbit subspace, so their implicit elimination graph is $h=0$. The resulting two-variable source density still retains its first normal jet. Its collective period shift has the actual lifted cap cocycle

\[
(T_1-1)\Psi
=-\left(\sum_{j=0}^{m-1}A_1^j\right)
\frac{D_m\,\Omega}{1-A_2}.
\tag{20}
\]

In particular its normal residue is multiplied by $m$ on the physical component. The original chain differences, unsymmetrized zero-mode term, and all physical caps remain. A specified cyclic period is not the entire original component current.

## Cusp normal cost requiring completion

The following is a **formal alias candidate, not a proved pressure theorem**. It is retained because it changes the appropriate target for the all-isogeny calculation.

In a transformed horizontal cusp with one layer and flavour vertical fraction $\beta\in(1/4,1/2)$, the exact theta floor terms give leading coset sums proportional to

\[
(\kappa_1,\kappa_2,\kappa_3)\sim(1,-2,-2)/\omega,
\qquad q\sim-2/\omega.
\tag{21}
\]

Thus the bulk part of (17) has two zero diagonal directions. Their actual aliases cannot be discarded or treated as uniformly invertible. The first complete symmetric alias assembly suggests, for a bulk character,

\[
\det B_{H,\chi}(1)
\sim4m^3(p'/a'^2)^m.
\tag{22}
\]

If (22) is the correct complete asymptotic, multiplying all such characters gives a quadratic inverse cost. The horizontal small-$\beta$ estimate (18) cannot be extrapolated across the quarter strip: its discarded terms cease to be relatively small there. A purported extension growing exponentially per block would also contradict the polynomial upper bound from physical torsion clearance at the fixed configuration $S$.

For the vertical basic direction, $\beta\to17/36$ and $P'=-\log|p'|\to L/R$. The formal normal offset from (22) is $P'(1-2\beta)/9=L/(162R)$ after division by $(3m)^2$. Combining it with the exact signed source action (14) gives the candidate total quotient action

\[
P_{\rm cand}
=-\frac{L}{5832R^2}\left(45R+\frac{25x}{4}\right)<0,
\qquad
45x^2+\frac{25x}{4}=\frac{125}{192}>0.
\tag{22a}
\]

This is only a candidate. The full tail, every edge character, all strip cases, and the original residual period remain to be controlled before (22a) can be asserted as a rate.

The coarse upper envelope (15) must not be substituted before this comparison: it would discard the negative numerator allowance that can absorb the genuine normal cost.

There is a new exact interface for completing that calculation. The [matrix-symbol companion](../tmp/nonstandard-isogeny-normal.md), equation (24b), writes the full normalized determinant as a sum of six completed Kronecker differences. If $\zeta$ denotes its character phase, distinct from the component parameter $\xi$, then

\[
D_\zeta(\eta)=\sum_{k=1}^6 r_k(z)
\left[\zeta^kF_{kz}(\eta)+\zeta^{-k}F_{kz}(-\eta)
-2\widehat E_1(kz)\right].
\tag{22b}
\]

The coefficients are the exact Laurent coefficients of the dual-pole residue polynomial, and $r_6=-4[\wp(2z)-\wp(4z)]$. Uniqueness of the relevant flat meromorphic section proves (22b); every nome alias remains in the Kronecker factors. This reduces the deep calculation to a fixed finite set of dilations, but does not by itself bound their endpoint cancellation or justify (22).

## Direct original-integral boundary

The [direct-amplitude companion](../tmp/nonstandard-original-amplitude.md) tests two independent mechanisms and keeps their exact limitations.

For a common one-body vertical graph $z(\theta)=e^{i\theta-v(\theta)}$, a straight homotopy from the original circles that crosses no physical scalar pair pole must satisfy

\[
|(e^{im\phi_x}-1)v_m|\le2\delta_N,
\qquad \phi_x=\arg x_N.
\tag{23}
\]

Every fixed nonresonant Fourier displacement is therefore $O(\delta_N)$. A fixed first-mode graph displacement necessarily crosses genuine scalar contacts. Equation (23) concerns that stated class of contours; it does not rule out a completed interacting contour with its scalar residue current included.

There is also a complete stable amplitude for the **fused effective index** with $X=x_N^{18}$, $U=u_N^{18}$, $P=p_N^{18}$. Its activities satisfy $|F_m|\le e^{-9m\delta_N}$, giving zero quadratic pressure and a nonzero stable-product asymptotic in the stated regime. A bare array of eighteen-clocks has inter-block weight $W_{\rm eff}^{18}$, however, so identifying that effective index with an original current requires its actual normal/contact Jacobian and incidence. It is not used as a value for (3).

## Current endpoint

The new unconditional statements are the finite-rank periodic source identity (7), the exact source comparison (13), the all-isogeny source bound (15), and the global fiber factors (16). The refined selected regulator also gives the complete compact/transition normal quotient (17d). The diffuse source action (11) has explicit limiting hypotheses. The horizontal cyclic period (19) includes its entire stated normal and ramification structure, with its original chain obligation still present. The deep-cusp expression (22) is explicitly pending.

No estimate of the whole $C_N$ in (3) below $P_0$, and no evaluated rate of that whole complement, has been obtained. The actual cap in (5) shows why componentwise small-cap reasoning cannot close that gap. A complete coherent grouping must keep the periodic source, normal product, zero-mode residue, cap cocycle, and original incidence together. The universal four-charge entropy equality remains unresolved.
