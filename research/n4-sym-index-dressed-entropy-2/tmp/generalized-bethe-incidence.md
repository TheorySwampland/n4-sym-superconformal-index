# Generalized Bethe incidence and the physical wheel

Date: 2026-10-28. Thirteenth analytic batch. Status: primary-source applicability finding and a new exact obstruction to the stated pointwise pole hypothesis, awaiting independent review. The exploration entry and twelfth continuation were read in full.

The generalized formula does not determine the original-contour coefficient of the basic root from isolation, clearance, and location inside a period cell. A separate global hypothesis also needs care: at a physical balanced wheel, no integer product of Bethe multipliers makes the original gamma numerator holomorphic after division. This obstruction persists under integer period changes and period lifts. A triangular period basis does give a useful holomorphic cleared numerator on a larger skew cell, but that is a different statement and does not assign the basic incidence.

## Primary-source finding

The checked current version is [Cabo-Bizet–Li, arXiv:2411.12018v2](https://arxiv.org/html/2411.12018v2), revised 25 November 2025. Sections 2.1–2.3 assume meromorphic \(I\), commensurate nomes, an integer period matrix with nonzero determinant, shift-invariant discontinuities, and Property 2.2:
\[
I/\prod_j\mathcal Q_j
\quad\text{is regular at each physical pole in the period cell}.
\tag{1}
\]
Property 2.3 describes translated exterior poles. Observation 2.1, equation (25), retains residue labels \(\mathfrak m_z\). Equations (28)–(30) provide \(I/H\) for an available residue choice, without assigning that choice from the original contour. Text after (27), and Section 3.3 after (132), obtains relations by comparison with an independently computed index. Appendix B, equation (283), gives \(\mathfrak m_z=n_+-n_-\) and identifies \(n_+=1\) as the topological choice used in the main calculation. Section 4 adds a root classification, not an incidence computation. The rank-three check imposes index matching in (265) and retains integer freedom in (266).

The conclusions below are direct applications and calculations for the present physical kernel, rather than additional assertions attributed to that paper.

## Basic local datum

Use the rational supporting phase and prime regulator from [the standard spectrum](tall-standard-spectrum.md):

\[
L=\log4,\qquad \delta=\frac{2L}{2Q-1},
\qquad Q>5,\quad Q\nmid N,
\]
\[
p=q=e^{-2\pi i5/24}4^{-2Q/(2Q-1)},\qquad
x=e^{-\delta}e^{2\pi i/18},\qquad
u=v=\frac14e^{2\pi i19/72}.
\tag{2}
\]

Put \(a=p/u\), so \(x=a^2\). The order of \(a\) on \(E=\mathbb C^*/p^{\mathbb Z}\) is \(144Q\). Let \(z_N=1\), retain the complete pair product \(\mathcal W\), and define

\[
W(pz)=R(z)W(z),\qquad
A_i=\prod_{j\ne i}R(z_i/z_j).
\tag{3}
\]

The multiplier is elliptic, \(R(z^{-1})=R(z)^{-1}\), and every \(A_i\) is unchanged by every independent nome shift. Thus commensurability, meromorphicity, and the shift-invariance input hold exactly.

Choose the basic labeling

\[
z_i=p^{(N-i)/N},\qquad 1\le i<N.
\tag{4}
\]

The established arithmetic theorem makes its reduced Jacobian nonzero. The torsion-order separation excludes every gamma or theta contact at (4), so its complete numerator is finite and nonzero. It lies strictly inside the usual one-period quotient cell.

These facts determine a nonzero local Grothendieck residue in Bethe coordinates. They do not determine which multiple of its local torus occurs in the transported original gauge current. In particular, the determinant factor, Weyl multiplicity, and quotient-to-determinant-one conversion in the pinned [physical closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md), equation (27), remain normalization data. They are not a computation of that integer.

## Failure in the rectangular basis

Internal pair factors cancel in the exact identity

\[
\boxed{\prod_{i=1}^{N-1}A_i
=\prod_{i=1}^{N-1}R(z_i).}
\tag{5}
\]

For \(N\ge3\), take a generic physical contact between two moving vertices,

\[
z_i=xz_j.
\tag{6}
\]

Such points occur inside the one-period polyannulus because \(|p|<|x|<1\). Choose the remaining holonomies generically. The full pair numerator has a simple pole on (6), whereas the right side of (5) is finite and nonzero there. Therefore \(\mathcal W/\prod_iA_i\) is not regular at that physical pole.

The outward-shift convention in the primary source changes the discontinuities to their inverses and inverts the corresponding holonomy representatives. It does not restore a missing moving-pair divisor in the product. Thus standard-root clearance does not verify (1) in this coordinate basis.

## A triangular domain and its exact clearing

There is a useful improvement of generic divisor absorption. Introduce adjacent coordinates and cumulative operators

\[
w_k=\frac{z_k}{z_{k+1}},\qquad
z_i=\prod_{k=i}^{N-1}w_k,\qquad
Q_k=\prod_{i=1}^{k}A_i,
\quad1\le k<N.
\tag{7}
\]

Both transformations are triangular with determinant one. The original gauge torus is still \(|w_k|=1\), the root equations \(Q_k=1\) are equivalent to \(A_i=1\), and at an ordinary root the logarithmic Jacobian determinant is unchanged. In particular, no additional local multiplicity appears at the basic grid. Equation (4) becomes \(w_k=p^{1/N}\).

Shifting \(w_k\) by \(p\) shifts exactly \(z_1,\ldots,z_k\). Pair cancellation gives

\[
Q_k=\prod_{i\le k<j}R(z_i/z_j),
\qquad
\boxed{\prod_{k=1}^{N-1}Q_k
=\prod_{i<j}R(z_i/z_j)^{j-i}.}
\tag{8}
\]

On the skew period cell

\[
|p|<|w_k|<1,
\tag{9}
\]

every ordered pair ratio satisfies

\[
|p|^{j-i}<|z_i/z_j|<1,\qquad i<j.
\tag{10}
\]

Let \(d=j-i\). The physical scalar descendants in this band are \(z_i/z_j=x p^h\), \(0\le h\le d-1\), of order at most \(h+1\). The equal-flavor descendants \(z_i/z_j=u p^h\) have order at most \(2(h+1)\). These multiplicities follow directly from the two equal nomes in the complete elliptic-gamma product. Vector factors have no pole.

Write the unreduced pair multiplier as \(R=B_{\rm pair}/C_{\rm pair}\), with

\[
C_{\rm pair}(z)=\theta(x/z;p)\theta(u/z;p)^2
\tag{11}
\]

and the corresponding exact theta numerator, including its monomial unit. Set

\[
C_k=\prod_{i\le k<j}C_{\rm pair}(z_i/z_j),
\qquad B_k=\prod_{i\le k<j}B_{\rm pair}(z_i/z_j).
\]

At each scalar or flavor descendant, the denominator product

\[
\prod_k C_k
=\prod_{i<j}C_{\rm pair}(z_i/z_j)^{j-i}
\tag{12}
\]

vanishes to order at least \(d\) or \(2d\), respectively. Thus

\[
\boxed{\mathcal P_{\rm skew}
=\mathcal W\prod_k C_k
\quad\text{is holomorphic throughout the skew cell}.}
\tag{13}
\]

This includes intersections: locally factor the finite collection of physical polar divisors from the normally convergent gamma products. Equation (12) contains each complete required pole factor. Multiplication introduces no new pole.

The corresponding exact twisted form has denominators \(C_k-\kappa_kB_k\). Equation (13) is genuine full-source clearing, including the descendants absent from a rectangular single-period ratio band. It does not assert regularity of \(\mathcal W/\prod_kQ_k\), because dividing by multiplier numerators can introduce poles at their zeros.

## No integer product clears the physical wheel as a germ

The obstruction is already exact at rank three. At the actual physical contact use

\[
z_1=a^2e^\xi,\qquad z_2=ae^\eta,\qquad z_3=1.
\tag{14}
\]

The complete multiplier has a simple pole at \(a^2\) and a double zero at \(a\). The complete pair numerator has a simple pole from \(z_1/z_3=a^2\), while the other two pair factors are finite and nonzero. Consequently, as equalities up to holomorphic units,

\[
A_1\sim\frac{(\xi-\eta)^2}{\xi},
\qquad
A_2\sim\frac{\eta^2}{(\xi-\eta)^2},
\qquad
\mathcal W\sim\frac1{\xi}.
\tag{15}
\]

These are exact local divisor statements. They are not claims based only on the first term of a formal expansion.

For arbitrary integers \(s_1,s_2\),

\[
\boxed{
\frac{\mathcal W}{A_1^{s_1}A_2^{s_2}}
\sim
\xi^{s_1-1}
(\xi-\eta)^{-2(s_1-s_2)}
\eta^{-2s_2}.}
\tag{16}
\]

The germs \(\xi\), \(\xi-\eta\), and \(\eta\) define three distinct prime divisors. Holomorphy requires

\[
s_1\ge1,\qquad s_2\ge s_1,\qquad s_2\le0,
\tag{17}
\]

which is impossible.

Every product of generalized Bethe discontinuities arising from an integer period matrix is an integer monomial in the \(A_i\). Moreover, a period lift changes \(\mathcal W\) by another such monomial. It merely replaces \(s_i\) in (16) by \(s_i-k_i\), so the contradiction is unchanged. Therefore

\[
\boxed{\text{No integer period-product or period lift makes (1)
hold as a holomorphic germ at this wheel.}}
\tag{18}
\]

The domain qualification matters: this is an obstruction for any chosen cell containing the wheel or its representative. A basis that places it on a cell face still requires its actual face treatment; the local germ has not become regular.

The triangular cell (9) contains the point in its interior: its two rank-three adjacent coordinates are both \(a\), with \(|p|<|a|<1\). Here \(Q_1=A_1\), \(Q_2=A_1A_2\), so

\[
\frac{\mathcal W}{Q_1Q_2}
\sim\frac{\xi}{\eta^2(\xi-\eta)^2}.
\tag{19}
\]

Generic physical-pole orders are absorbed, but the full germ is singular. In contrast, the natural unreduced denominators of \(Q_1,Q_2\) both have local factor \(\xi\), and their cleared numerator has local factor \(\xi\), consistent with (13).

The same obstruction exists for every \(N\ge3\). Add spectators that avoid all contact divisors. Their multipliers and every added pair factor are units near (14), so only the two exponents in (16) matter. These spectators need not solve Bethe equations: (1) is a condition at every physical pole. Generic spectators ordered between the modulus of \(a\) and one put this embedded wheel inside (9).

The contradiction also persists when the equal flavors are split. With \(a_2=p/u\), \(a_3=p/v\), \(x=a_2a_3\), use \((z_1,z_2,z_N)=(x,a_2,1)\). The last two valuations in (15) then have multiplicity one rather than two, and (17) is unchanged. Thus doubled-flavor confluence is not essential.

## Remaining incidence

There are two separate issues.

First, interpreting (1) literally as regularity of the full local meromorphic germ is stronger than generic cancellation along physical polar components. The physical wheel violates that literal condition for every integer product. If a weaker generic-divisor interpretation is intended, the triangular calculation establishes useful absorption, but the wheel and its continued face current still need a separate prescription.

Second, even a verified holomorphic clearing and a nonzero basic Jacobian do not compute the integer carried by the original contour in the local Bethe coordinates. The isolated residue is well defined; its coefficient in the completed global current still requires a geometric transport or another independently justified incidence calculation.

The new result is the exact all-integer-product obstruction (16)–(18), together with the skew-cell clearing (13) and its unchanged ordinary-root normalization. It does not assign the basic coefficient, discard any proper face, or alter the proved standard numerator and determinant estimates.
