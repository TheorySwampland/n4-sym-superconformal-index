# Transported Bethe component and the remaining incidence

Date: 2026-10-28. Thirteenth analytic batch. Status: an all-rank transported wheel-cell zero, an explicit resonant rank-four completion, and a confined complete order-three soft packet under its stated two-mode hypotheses. The applicable primary formulas do not determine basic-grid incidence. The original supporting index remains unresolved. New derivations await independent review.

The physical wheel now has an exact assigned zero germ with every spectator equation retained. Its common continuation, including all normal, spectator, and refinement caps, has value zero through every rank. At rank four the physical resonant endpoint is evaluated directly: two coupled normal tubes cancel by a holomorphic divided difference.

A different local mechanism controls a complete three-root soft packet when the exact order-three common factor and inversion parity apply and no other soft mode is omitted. A fixed target contour confines the whole group and bounds its ordinary root and continuous-cap completion independently of the small standard eigenvalue.

These are statements about specified completed components. Neither assigns the basic grid coefficient $+1$ in the original gauge current or estimates the complete nonstandard exterior.

## The standard sum and its distinct incidence

The independent [physical-regulator theorem](soft-regulator-pressure.md) now controls the complete isolated standard sum on one legal all-rank family. It keeps
\[
|x|=e^{-\delta_N},\qquad |u|=|v|=\frac14,\qquad
|p|=|q|=\frac14e^{-\delta_N/2},\qquad xuv=pq,
\]
\[
\delta_N=\frac{2\log4}{2Q_N-1},\qquad
Q_N\asymp\log^2N,\quad Q_N\nmid N,
\]
and selects a common vanishing real phase shift of
\[
\alpha=\frac{\log(p/u)}{2\pi i},\qquad
x=a^2,\quad u=v=p/a,\quad p=q.
\]
Its complete nonbasic standard absolute sum has zero upper pressure, while the grouped standard sum has the basic rate $P_0>0.027$.

The [phase-continuity note](../tmp/bethe-phase-continuity.md) confirms that our complete numerator and basic-amplitude inputs allow every vanishing real phase sequence in this family. Growing horizontal labels use the phase-uniform product estimate; fixed labels use the uniform radial comparison and the convergent complete Fourier tail. In particular the selected shift $1/Q_N$ followed by a smaller real adjustment preserves both inputs. No derivative estimate requiring $Q_Ns_N\to0$ is needed.

The local normalization remains
\[
\mathcal B_H=(-1)^{N-1}\frac{\mathcal Z_H}
{\prod_{\chi\ne1}\Lambda_\chi},
\qquad \mathcal Z_H=\mathcal I_1^{N-1}\mathcal W_H.
\tag{1}
\]
If the original current assigns coefficient one to all basic quotient labelings, their sum is precisely the already evaluated $\mathcal B_N$. Equation (1) does not compute that coefficient.

## What the primary formula supplies

The [ordinary-source audit](../tmp/ordinary-bethe-incidence.md) checks the passage from the exact corner current to ordinary inverse-Jacobian residues in Benini–Milan. [Benini–Rizi, Section 4](https://arxiv.org/html/2102.03638#S4), identifies the earlier isolation assumption and the need to modify it for continuous solutions.

The [generalized-source audit](../tmp/generalized-bethe-incidence.md) checks [Cabo-Bizet–Li, Sections 2.2–2.3 and Appendix B](https://arxiv.org/html/2411.12018v2#S2). That formula retains contour-dependent integers. Its isolated formula gives an available $I/H$ choice; it does not derive that choice from the original contour. The paper obtains relations by independent index matching.

Thus the new standard isolation and clearance inputs establish the local residues, but do not close the original-incidence step. A separate pointwise pole hypothesis also fails literally at the physical wheel, as the calculation below shows.

## Exact pole-hypothesis obstruction

Use $z_N=1$ and the physical wheel
\[
z_1=a^2e^s,\qquad z_2=ae^w.
\]
At a regular spectator patch, the exact local divisors are
\[
A_1\sim\frac{(s-w)^2}{s},\qquad
A_2\sim\frac{w^2}{(s-w)^2},\qquad
\mathcal W\sim\frac1s,
\tag{2}
\]
with all other factors holomorphic units. For any integer product of the multipliers,
\[
\frac{\mathcal W}{A_1^{n_1}A_2^{n_2}}
\sim s^{n_1-1}(s-w)^{-2(n_1-n_2)}w^{-2n_2}.
\tag{3}
\]
Holomorphy along the three distinct prime divisors requires
\[
n_1\ge1,\qquad n_2\ge n_1,\qquad n_2\le0,
\tag{4}
\]
which is impossible. Generic spectators extend this obstruction to every $N\ge3$. Any integer period basis produces another multiplier monomial; any period lift only shifts the exponents. Neither operation removes (4). The same contradiction holds for split flavors, with simple rather than double adjacent zeros.

This distinguishes full local-germ regularity from generic cancellation along a physical polar divisor. If the primary pole condition is interpreted only generically, the unresolved wheel prescription remains necessary; it cannot be supplied by standard-root clearance.

There is nevertheless a useful exact clearing in adjacent coordinates:
\[
w_k=z_k/z_{k+1},\qquad Q_k=\prod_{i\le k}A_i.
\]
Both the coordinate and operator changes have determinant one. On $|p|<|w_k|<1$,
\[
|p|^{j-i}<|z_i/z_j|<1,\qquad
\prod_kQ_k=\prod_{i<j}R(z_i/z_j)^{j-i}.
\tag{5}
\]
The actual scalar and double-flavor descendant poles have orders at most $j-i$ and $2(j-i)$. The unreduced theta-denominator product therefore makes the complete numerator holomorphic on this skew cell, including all intersections. This preserves ordinary-root normalization and every descendant. Dividing by the multiplier product instead still has the wheel obstruction (3).

## An actual transported wheel cell at every rank

The [transported-wheel calculation](../tmp/transported-wheel-cell.md) resolves the local current rather than assuming its pole hypothesis. With every spectator $\mathbf y$ retained, its exact normal carrier is
\[
\Psi_{\boldsymbol\kappa}=
\frac{H(s,w,\mathbf y)(s-w)^2\,ds\,dw\,d\mu_y}
{[s-\kappa_1a_1(s,w,\mathbf y)(s-w)^2]
 [(s-w)^2-\kappa_2a_2(s,w,\mathbf y)w^2]
 \prod_{j\ge3}[1-\kappa_jc_j(s,w,\mathbf y)]}.
\tag{6}
\]
The source $H$ is holomorphic and contains the full original gamma product after its single scalar pole is factored. The remaining displayed coefficient functions are holomorphic units on the chosen regular spectator patch. No spectator equation is solved.

Cut the actual first two annular fillings by
\[
|s|<MR^2,\qquad |w|<R,
\]
and retain a compact spectator piece from the same original face refinement. The normal boundary is an assigned product cell, with its original face coefficient. Its exact change of variables
\[
s=w^2v,\qquad ds\wedge dw=w^2\,dv\wedge dw
\tag{7}
\]
maps that boundary to $|v|=M$, $|w|=R$. The exceptional powers in (6) cancel completely:
\[
\frac{H(w^2v,w,\mathbf y)(1-wv)^2\,dv\,dw\,d\mu_y}
{[v-\kappa_1a_1(1-wv)^2]
 [(1-wv)^2-\kappa_2a_2]
 \prod_{j\ge3}(1-\kappa_jc_j)}.
\tag{8}
\]
For a sufficiently small common twist polydisk, all denominators stay nonzero on $|v|=M$, $|w|\le R$ and the spectator chain. The expression is holomorphic in $w$, so the complete cell has zero analytic germ.

Consequently every common continuation of that entire assigned packet, with every normal, spectator, and refinement-boundary cap retained, has value
\[
\boxed{\mathcal J^{\rm transported}_{\rm wheel}=0.}
\tag{9}
\]
Physical resonance does not permit separate summand limits, but it does not change the zero of the combined continuation. A finite family of such assigned cells has exactly zero total value through all integer ranks. Its radius may depend on rank and spectator clearance; no radius estimate is needed to bound an identically zero value.

This does not cover spectator contacts outside the regular patch or the exterior of the chosen continuation. A complete arbitrary-rank geometric limit of every tube is not constructed. The proved object is the common analytically continued value of the whole assigned original-cell packet. The rank-four calculation below gives an explicit coupled endpoint representative.

## The resonant rank-four endpoint

At rank four the regular physical spectator is $z_3=a\xi$ with $\xi$ a nonidentity two-torsion point. This forces the physical resonance that prevented the previous nonresonant-ideal argument from applying.

Retain all three equations and use local coordinates
\[
z_1=a^2e^s,\qquad z_2=ae^w,\qquad z_3=a\xi e^v.
\]
The [rank-four calculation](../tmp/ordinary-bethe-incidence.md) assigns the actual product cell
\[
|s|=MR^2,\qquad |w|=R,\qquad |v|=KR,\qquad K\gg M,
\]
inside the three original annular fillings. Its first contour takes the unique $F_1$ normal root $s=h(w,v)=O(w^2)$. The exact remaining form is
\[
\frac{\mathcal H(w,v)}{q(w,v)q_3(w,v)}\,dw\,dv,
\tag{10}
\]
with the full second and third equations present.

Each of $q,q_3$ has one simple $v$-root, denoted $r_2(w),r_3(w)$. Their physical derivatives are nonzero because two actual degree-three elliptic maps have simple fibers at the three nonidentity half-periods. The assigned $v$-circle encloses both roots. Their sum is the exact divided difference
\[
\boxed{
\frac{\mathcal V(w,r_2(w))-\mathcal V(w,r_3(w))}
{r_2(w)-r_3(w)}\,dw.}
\tag{11}
\]
It is holomorphic even at every coupled root meeting and at $w=0$. The final tangent-circle integral is zero.

For a generic one-parameter twist, the two separate tube values are explicit opposite residues, with the full source unit retained. At their exceptional collision the grouped formula (11) remains valid. No rank-three branch factorization or frozen-spectator approximation is assumed. All seven other period cells, all original proper faces, and every exterior transport term remain.

## A confined complete order-three soft group

The [transported soft-triple lemma](../tmp/transported-soft-triple.md) supplies a quantitative component bound beyond exact wheel zeros. Suppose the actual full local reduction has only one inverse order-three soft pair and
\[
G_1=C\,L_1,\qquad G_2=C\,L_2,
\]
where $L$ is a biholomorphism. Put $x=L_1,y=L_2$ and include its Jacobian and the complete hard density in $H(x,y)$. The [physical parity companion](../tmp/coupled-order-three-parity.md) verifies the exact involution
\[
(x,y)\mapsto(-y,-x),\qquad C\mapsto C,\quad H\mapsto H,
\tag{12}
\]
on its stated compact-shape chart for the canonical full-source density. The actual gamma numerator has period carries: $\mathcal Z(Ss)=\mathcal Z(s)e^{-L(G(s))}$ with $L(G(Ss))=-L(G(s))$. Multiplication by $e^{-L(G)/2}$ makes the density exactly invariant. On a full target fiber, restoring the original numerator multiplies the whole group by the known constant $e^{L(\eta)/2}$, bounded in the stated target disk and equal to one at the physical endpoint. Off-shell gamma ellipticity is not assumed.

Choose equal logarithmic targets $\eta_1=\eta_2=\eta$. Every ordinary target root satisfies $x=y=t$ and
\[
P_\eta(t)=t c(t)-\eta=0,\qquad c(t)=C(t,t).
\]
Both $c(t)$ and $h(t)=H(t,t)$ are even. Write $c(t)=\lambda+bt^2+O(t^4)$. If a fixed chart circle $|t|=r$ has
\[
|\lambda|\le |b|r^2/8,\qquad
|O(t^4)|\le |b|r^2/8,\qquad
|\eta|\le |b|r^3/4,
\tag{13}
\]
Rouché's theorem confines exactly three target roots inside it. No root is omitted or allowed to escape through this boundary.

The complete fiber group has the exact fixed-boundary representative
\[
\boxed{
\mathscr R(\eta)=
\oint_{|t|=r}\frac{h(t)}
{c(t)[t c(t)-\eta]}\frac{dt}{2\pi i},\qquad
|\mathscr R(\eta)|
\le\frac{8\,\sup|h|}{3|b|^2r^4}.}
\tag{14}
\]
To derive it, the ordinary group is initially
$\eta^{-1}\oint t h(t)/[t c(t)-\eta]\,dt/(2\pi i)$.
The extra term is $\eta^{-1}\oint h/c\,dt$, which vanishes by evenness. The boundary gaps in (13) then prove (14), including all degenerate target values and the physical limit.

At $\eta=0$, the contour contains the standard term and the two selected continuous-cap terms. For $c=\lambda+bt^2$ and constant $h_0$, they are respectively
\[
\frac{h_0}{\lambda^2},\qquad
-\frac{h_0}{2\lambda^2},\qquad
-\frac{h_0}{2\lambda^2},
\]
and cancel exactly. A general physical numerator need not give zero, but the entire completion has the uniform bound (14).

The physical coefficient and hard-density estimates in the coupled-soft route make $|b|^{-1}$ polynomial and permit $r=e^{-\operatorname{polylog}N}$, with full source cost $|\mathcal Z_H|e^{o(N^2)}$. Thus the specified complete nonbasic triple has zero upper pressure under these hypotheses. If additional actual soft modes remain, their equations and current cannot be omitted. The target path and complete three-root group are specified; the original global coefficient of that group is still not assigned.

## Remaining original value

The all-standard isolated pressure is now controlled on a common physical regulator. The primary theorem check does not turn it into an original-index statement: the basic contour coefficient and the complementary nonstandard, continuous, scalar-contact, and face current remain.

The new actual completions are the transported wheel family (9), the coupled physical rank-four cell (11), and the confined soft group (14) under its explicit two-mode conditions. The former area-averaged spatial-cell bound is not used as tracked-residue control; all of its transport-cap discrepancy remains.

Every physical scalar contact and previously completed auxiliary packet keeps its proved scope. No contour residue is assigned a positive original incidence merely because its local Jacobian is nonzero. No full supporting-index lower bound, original four-charge entropy equality, or counterexample follows from the evaluated components alone.
