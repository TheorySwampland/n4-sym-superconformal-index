# Regularity at the infinite Bethe boundary

Date: 2026-10-20. The physical corner current cannot be localized to a positive complete Bethe fiber using homology confined to the finite target: [the corner-incidence note](finite-beta-corner-fiber-incidence.md) exhibits an exact logarithmic test obstructing that claim. This note proves a complementary statement about the actual meromorphic form. On a resolution over the physical open one-period polyannulus, the twisted Bethe form has no polar divisor lying above a zero or pole of any Bethe multiplier, for a generic twist. The physical source can be singular there, but the Bethe denominator cancels its remaining pole after the coordinate Jacobian is included.

This makes tubes around those extra boundary divisors invisible to the physical form. After a generic transversality choice, the same conclusion applies to iterated residues involving both those boundary divisors and finite Bethe divisors. It does not yet construct the complete corner-current decomposition or identify its full-fiber incidence. No uniform large-rank estimate is inferred. The deductions await independent review.

## Physical region and form

Use the actual kernel, regulator, and multipliers in [the finite-target regularity note](finite-beta-finite-target-regularity.md):

$$
\Omega=\mathcal W\bigwedge_{i=1}^{N-1}d\log z_i,\qquad
A_i=\prod_{j\ne i}\mathcal R(z_i/z_j),\qquad
\prod_{i=1}^NA_i=1,\qquad z_N=1.
\tag{1}
$$

Here \(a=p/v\), \(t=a^2\), \(|p|=e^{-\beta}\), \(|a|=e^{-\delta/2}\), and \(\delta=\beta/N^2\). Keep the specified physical lift

$$
\mathfrak P=\{\,|p|<|z_i|<1,\quad i=1,\ldots,N-1\,\}.
\tag{2}
$$

For nonzero generic \(\boldsymbol\kappa\), the form is

$$
\Psi_{\boldsymbol\kappa}
=\frac{\Omega}{\prod_{i=1}^{N-1}(1-\kappa_iA_i)}.
\tag{3}
$$

Let \(\pi:Y\to\mathfrak P\) be a smooth modification resolving the multipliers. A prime divisor \(D\) above the zero or pole target means that at least one

$$
q_i=\nu(A_i),\qquad \nu=\operatorname{ord}_D,
\tag{4}
$$

is nonzero. For a generic twist, any multiplier of valuation zero has \(1-\kappa_iA_i\) of valuation zero at the generic point of \(D\). Thus

$$
\nu\bigl(\pi^*\Psi_{\boldsymbol\kappa}\bigr)
=\nu(\pi^*\Omega)+\sum_{i=1}^{N-1}q_i^-,
\qquad q_i^-=\max(-q_i,0).
\tag{5}
$$

Genericity here excludes twists for which a valuation-zero multiplier is identically equal to \(\kappa_i^{-1}\) along \(D\). If that occurs, \(D\) is itself part of a remaining finite Bethe denominator. The conclusion below does not remove that denominator.

## Unwrapped collision component

The local component construction of the finite-target note does not require \(q_i=0\). At the generic center, join ratios in

$$
\{1,a^{\pm1},a^{\pm2}\}\subset E=\mathbb C^*/p^{\mathbb Z}.
$$

Since \(a\) has exact elliptic order \(20N^2\), every connected component \(C\) of at most \(N\) particles has consistent integer levels \(k_i\) with span at most \(2(|C|-1)\). Choose canonical representatives

$$
\widehat z_i=b_C a^{k_i}e^{x_i},
\qquad
r_{ij}=\nu(x_i-x_j)>0
\quad(i,j\in C).
\tag{6}
$$

Pairs between components are units at the generic center. Let \(E_\ell\) be the sum of \(r_{ij}\) over pairs at level distance \(\ell\), summed over components. Let \(M\) be the maximum spanning forest weight for the ultrametric weights \(r_{ij}\). The full physical gamma product and the tree-coordinate differential estimate give

$$
\nu(\widehat{\mathcal W})=2E_0-E_2,
\qquad
\nu(\pi^*\Omega_0)\ge M-1,
\tag{7}
$$

where \(\Omega_0=\bigwedge d\log z_i\). These statements retain all physical gamma factors. In particular, canonical distance-two pairs have simple scalar poles, same-level pairs have double vector zeros, and canonical distance-one pairs are regular.

Without imposing any Bethe balance, set

$$
C=M+2E_0-E_2.
\tag{8}
$$

For each integer threshold \(h\ge1\), let \(\mathcal P_h\) be the classes of the relation \(r_{ij}\ge h\). If \(n_k(S)\) is the occupancy of level \(k\) in one class, then

$$
C=\sum_{h\ge1}\sum_{S\in\mathcal P_h}
\left(Q_2(S)-1\right),
\tag{9}
$$
$$
Q_2(S)=\sum_k n_k(S)^2-\sum_k n_k(S)n_{k+2}(S)
=\frac12\sum_k\bigl(n_{k+2}(S)-n_k(S)\bigr)^2.
\tag{10}
$$

The even and odd subsequences contribute separately. Every nonempty integral occupancy has \(Q_2(S)\ge1\). Consequently,

$$
C\ge0.
\tag{11}
$$

Equality in \(Q_2(S)\ge1\) holds precisely when \(S\) has one particle on each level of a single step-two interval, such as \(k_0,k_0+2,\ldots,k_0+2L\), and no particle of the other parity.

## The physical lift fixes the sign of the correction

The representatives (6) need not equal the actual representatives in (2). Write

$$
z_i=p^{m_i}\widehat z_i.
\tag{12}
$$

The level span has radial width

$$
\frac{\delta}{2}\bigl(\max k_i-\min k_i\bigr)
\le\delta(N-1)<\beta.
\tag{13}
$$

Because all actual \(z_i\) lie in the same open radial strip of width \(\beta\), the integers \(m_i\) in one component have at most two values, and they decrease as the level increases. For a component not containing the fixed vertex, a common change of \(b_C\) puts them in the form

$$
m_i=
\begin{cases}
1,&i\in L_C,\\
0,&i\in H_C,
\end{cases}
\tag{14}
$$

where \(L_C\) is a lower level segment and \(H_C\) the complementary upper segment. Either segment may be empty. Equal levels have equal \(m_i\), since two representatives separated by one full period cannot both lie in the open annulus.

For a component containing \(z_N=1\), take \(k_N=0\), \(b_C=1\), and \(m_N=0\). The physical lift instead fixes the cut explicitly: \(m_i=1\) for \(k_i<0\) and \(m_i=0\) for \(k_i>0\). No other particle at level zero lies strictly inside (2), so this still has the form (14), with the fixed vertex in the upper segment.

Exact period transport gives

$$
\Omega=\left(\prod_{i=1}^{N-1}A_i^{m_i}\right)\widehat\Omega.
\tag{15}
$$

Within every component, the pair contributions to \(\sum_iq_i\) cancel, including the fixed vertex when present. Therefore the extra valuation supplied by (5) and (15) is

$$
\begin{aligned}
B_C
&=\sum_{\substack{i\in C\\i\ne N}}q_i^-
+\sum_{i\in L_C}q_i\\
&=\sum_{i\in L_C}q_i^+
+\sum_{\substack{i\in H_C\\i\ne N}}q_i^-
\ge0,
\qquad q_i^+=\max(q_i,0).
\end{aligned}
\tag{16}
$$

The equality is immediate by canceling \(q_i^-\) against the negative part of \(q_i\) in the lower segment. For components without the fixed vertex, it also shows that changing the common representative does not alter the expression. Put \(B=\sum_CB_C\). Equations (5), (7), and (15) give

$$
\nu\bigl(\pi^*\Psi_{\boldsymbol\kappa}\bigr)\ge C+B-1.
\tag{17}
$$

## Excluding the remaining logarithmic pole

If \(C\ge1\), (17) already gives the required nonnegative order. Suppose \(C=0\) and at least one component is nontrivial. At threshold one, this whole component is a class, so it is a distinct step-two chain by (9)--(10).

Let \(i_-\) and \(i_+\) be its lowest and highest vertices. Since there are no distance-one pairs in this component, the multiplier divisor gives

$$
q_{i_-}=r_{i_-,i_-+2}>0,
\qquad
q_{i_+}=-r_{i_+-2,i_+}<0.
\tag{18}
$$

For any lower/upper cut, at least one endpoint contributes to (16). If the lowest endpoint belongs to the lower segment, its positive charge contributes. Otherwise all vertices belong to the upper segment, and the highest negative charge contributes. If that highest vertex were the fixed vertex, every other vertex would have negative level and hence belong to the lower segment, so the supposedly empty lower segment could not occur. Thus

$$
B\ge1.
\tag{19}
$$

Together with (17), this proves

$$
\boxed{\nu\bigl(\pi^*\Psi_{\boldsymbol\kappa}\bigr)\ge0}
\tag{20}
$$

for every divisor of the specified type. If all components are singletons, both the source and all multipliers are units at the generic center, so there is no zero/pole target divisor to consider.

This proof relies on the physical annulus through the monotone lift cut in (14). Arbitrary independent period representatives need not satisfy the same inequality.

## Mixed boundary flag at a generic twist

The local statement extends beyond tubes avoiding every finite Bethe divisor. Resolve the meromorphic map globally on the compact elliptic quotient and take an additional modification making the union \(B\) of all zero/pole target divisors a normal-crossing divisor. Restrict this fixed resolution back to the physical lift (2). It has finitely many smooth boundary strata.

For each stratum \(S\) and each subset \(J\) of multiplier coordinates finite and nonzero on \(S\), consider

$$
f_J:S\longrightarrow(\mathbb C^*)^J,
\qquad f_J=(A_j)_{j\in J}.
\tag{21}
$$

Choose a generic target \((\kappa_j^{-1})_j\) which is a regular value of every such partial map whenever its fiber is nonempty. This can be done simultaneously: there are finitely many strata and subsets; a nondominant partial map has a proper algebraic image closure, while a dominant partial map from a smooth characteristic-zero stratum is smooth over a nonempty open subset of its target. This is the standard target form of generic smoothness, for example [Vakil, Classes 51--52, Theorem 3.3](https://math.stanford.edu/~vakil/0506-216/216class5152.pdf). Equivalently, one can use simultaneous regular values for this finite family. Include the open stratum in this condition.

It follows that the finite Bethe divisors

$$
D_j=\{1-\kappa_jA_j=0\}
\tag{22}
$$

meet one another and every boundary stratum transversely whenever they meet at all. In local coordinates their equations, together with those of the boundary components, are coordinate equations. By (20), the form has no negative power in any boundary coordinate. Its only denominators are the simple \(D_j\) coordinates. Thus, locally,

$$
\pi^*\Psi_{\boldsymbol\kappa}
=
H(x,y,w)\,
\frac{dx_1\wedge\cdots\wedge dx_r
\wedge dy_1\wedge\cdots\wedge dy_s\wedge dw}
{y_1\cdots y_s},
\tag{23}
$$

where \(x_\ell=0\) are boundary components, \(y_j=0\) are the finite Bethe divisors present, and \(H\) is holomorphic. The form may vanish in boundary directions; no nonvanishing assertion is needed.

Every iterated residue containing a boundary normal residue is consequently zero. Taking residues in any subset of the \(y_j\) first does not change this conclusion: the resulting form is still holomorphic in every remaining \(x_\ell\). This supplies the mixed-flag statement that generic divisorial regularity alone would not justify.

There is also a direct relative formulation. Put

$$
M=Y_{\mathfrak P}\setminus\bigcup_jD_j,
\qquad
M^\circ=M\setminus B.
\tag{24}
$$

The actual lifted form is a single-valued closed holomorphic \(d\)-form on \(M\). Hence its period on \(M^\circ\) annihilates

$$
\boxed{
\ker\!\left[H_d(M^\circ)\longrightarrow H_d(M)\right].
}
\tag{25}
$$

Indeed, a cycle in this kernel bounds a chain in \(M\), across which the form is holomorphic, and Stokes' theorem applies. Thus any zero/pole boundary correction known to belong to this relative kernel has exactly zero physical integral. This statement does not assert that every extra cycle in a proposed localization belongs to that kernel.

## Closed period seam

The valuation proof also applies to centers on the closed physical polyannulus

$$
\overline{\mathfrak P}
=\{\,|p|\le |z_i|\le1\,\}.
\tag{26}
$$

The only change in the lift analysis is that particles at the same integer level may occupy opposite boundary representatives. The shifts still take two adjacent values, normalized to \(0,1\), because the canonical radial span is strictly less than \(\beta\). Formula (16) remains nonnegative term by term, whether or not equal-level particles choose the same shift. If \(C=0\), every relevant component has distinct step-two levels, so there are no such ties and the original monotone-cut endpoint argument still proves \(B\ge1\). For a component containing the fixed vertex, other level-zero particles may now occur at an endpoint, but their multiplicity makes \(C>0\); when \(C=0\), the previous fixed-endpoint argument is unchanged. Thus (20) holds for these boundary centers as a statement about local meromorphic germs.

This gives an exact consequence for a period seam. Let \(S\subseteq[d]\), take \(|z_i|=1\) for \(i\in S\), and let all complementary coordinates lie in the closed annulus. Write \(T_i^*\) for pullback under \(z_i\mapsto pz_i\). Since the multipliers are period invariant,

$$
\boxed{
\left[\prod_{i\in S}(1-T_i^*)\right]\Psi_{\boldsymbol\kappa}
=
\frac{\Omega\prod_{i\in S}(1-A_i)}
{\prod_{j=1}^d(1-\kappa_jA_j)}.
}
\tag{27}
$$

Every vertex of this finite difference lies in (26). Its terms therefore have no zero/pole target component, subject to the generic-twist qualification already stated.

At the untwisted denominator, \(f_i=1-A_i\), the algebraic identity specializes to

$$
\boxed{
\left[\prod_{i\in S}(1-T_i^*)\right]\Psi_{\mathbf1}
=\frac{\Omega}{\prod_{j\notin S}f_j}.
}
\tag{28}
$$

The sign changes by \((-1)^{|S|}\) if the finite difference is instead defined using \(T_i^*-1\). Thus the meromorphic coefficients obtained by dividing an \(S\)-seam source by only the complementary Bethe denominators are exactly finite differences of the full Bethe form. Removing denominators on a seam is not an uncontrolled pole estimate: the finite vertex identity supplies the corresponding boundary regularity whenever the full vertex forms satisfy it.

At \(\boldsymbol\kappa=\mathbf1\), a boundary divisor on which a valuation-zero multiplier is identically one is still a finite Bethe component, as noted after (5). Equations (27)--(28) do not discard this special-target issue. A limiting current or a Koszul residue construction must retain it. The identities establish the seam coefficient and its zero/pole boundary control; they do not by themselves identify a global Čech current with a particular canonical source class.

## What this removes from the current problem

On a smooth resolution over (2), the generic twisted form acquires no polar component merely because some multiplier tends to zero or infinity. Over the finite target, [the previous regularity theorem](finite-beta-finite-target-regularity.md) makes the source holomorphic. Taken together, the two results leave only actual zeros of the resolved factors \(1-\kappa_iA_i\) as polar components of the twisted form.

In particular, a sufficiently small normal-circle tube over a compact cycle in a zero/pole target divisor has zero integral of \(\Psi_{\boldsymbol\kappa}\), provided its supporting neighborhood avoids the remaining Bethe divisors. One can fill the normal circles inside that neighborhood because the physical form is holomorphic across the divisor. The nonzero logarithmic charge detected in [the corner-incidence note](finite-beta-corner-fiber-incidence.md) is therefore compatible with a zero physical integral on such a tube.

The remaining issue is a global chain statement. Equations (23)--(25) remove the mixed normal-residue obstruction at a generic twist, but they do not prove that the corner current differs from the desired complete Bethe fiber by a class in the indicated kernel. Partial Bethe-divisor periods and other surviving classes in \(H_d(M)\) remain possible. Equations (26)--(28) control the actual closed period seams, but a compatible global current and its special-target continuation still have to be constructed. These are the additional steps needed to turn the form regularity into a physical Bethe localization theorem with the original incidence and cap contribution.
