# Regularity over the finite Bethe target

Date: 2026-10-20. This note proves a local all-rank regularity statement for the actual physical elliptic-gamma source. On any smooth resolution of the Bethe map, the pulled-back source has no polar divisor in the region where every Bethe multiplier is finite and nonzero. This includes overlapping scalar clusters and repeated eigenvalues. The proof uses the complete physical kernel, finite Bethe-value balance, and an integer inequality for the collision hierarchy. It supersedes the isolated-cluster restriction in [the physical base-resolution note](finite-beta-physical-base-resolution.md).

The conclusion concerns local representatives of the physical source. Their period transitions are analytic units over the finite target, but they need not glue to one scalar top form. Accordingly, this result removes local source poles as an obstruction to a complete proper trace; it does not construct the physical contour group, trivialize its source, establish the actual incidence multiplicity, or bound the resulting trace uniformly in rank. The deductions await independent review.

## Physical datum

Keep the physical specialization and notation of [the base-resolution note](finite-beta-physical-base-resolution.md):

$$
p=e^{-\beta-i\pi/5},\qquad
a=e^{-4\pi i/5-\delta/2},\qquad
t=a^2,\qquad v=p/a,
\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta=\frac{\beta}{N^2}.
\tag{1}
$$

All elliptic-gamma nomes are \(p\). With \(z_N=1\), let

$$
W(x)=
\frac{\Gamma(tx)\Gamma(t/x)\Gamma(vx)^2\Gamma(v/x)^2}
{\Gamma(x)\Gamma(1/x)},
\qquad
\Omega=\prod_{i<j}W(z_i/z_j)
\bigwedge_{i=1}^{N-1}d\log z_i,
\tag{2}
$$
$$
A_i=\prod_{j\ne i}\mathcal R(z_i/z_j),
\qquad
W(px)=\mathcal R(x)W(x).
\tag{3}
$$

The multiplier is elliptic and satisfies

$$
\mathcal R(x^{-1})=\mathcal R(x)^{-1},
\qquad
(\mathcal R)=2[a]+[a^{-2}]-2[a^{-1}]-[a^2]
\quad\text{on }E=\mathbb C^*/p^{\mathbb Z}.
\tag{4}
$$

In particular, \(\prod_i A_i=1\); requiring the \(N-1\) independent multipliers to be units also makes the omitted multiplier a unit.

The exact order of \(a\) in \(E\) is

$$
H=20N^2.
\tag{5}
$$

Indeed, \(a^m=p^n\) first gives \(m=2N^2n\) from the absolute values. The phase then requires

$$
(8N^2-1)n\equiv0\pmod {10}.
$$

Since \(\gcd(8N^2-1,10)=1\), the least positive solution is \(n=10\), \(m=20N^2\).

For integer \(r\) with \(|r|\le 2(N-1)\), the exact local orders in the representatives \(a^r e^\xi\) are

$$
\operatorname{ord}_{\xi=0}\mathcal R(a^r e^\xi)=
\begin{cases}
2,&r=1,\\
-2,&r=-1,\\
-1,&r=2,\\
1,&r=-2,\\
0,&\text{otherwise},
\end{cases}
\tag{6}
$$
$$
\operatorname{ord}_{\xi=0}W(a^r e^\xi)=
\begin{cases}
2,&r=0,\\
-1,&r=\pm2,\\
0,&\text{otherwise}.
\end{cases}
\tag{7}
$$

All leading coefficients are nonzero. Equation (6) is (4). To check (7) directly in the full gamma product, its four types of arguments are \(a^{r+2}\), \(a^{2-r}\), \(p a^{r-1}\), and \(p a^{-r-1}\), together with the two denominator arguments \(a^{\pm r}\). A gamma zero or pole requires an integral power of \(p\). In the stated range, (5) allows this only when the displayed exponent of \(a\) is zero. The chiral arguments then give a simple pole at \(r=\pm2\); the \(p\)-arguments at \(r=\pm1\) are regular; the two denominator factors give a double vector zero at \(r=0\). Thus no descendant divisor has been discarded.

## Valuative statement

Let \(X\) be a local smooth chart of the gauge quotient of \(E^N\) by common translation, equivalently a local chart with one eigenvalue fixed. Let \(\pi:Y\to X\) be a smooth modification resolving the meromorphic Bethe map. Work over the open region

$$
Y^\times=\{y\in Y:\widetilde A_i=\pi^*A_i
\text{ are holomorphic and nonzero for all }i\}.
\tag{8}
$$

For any chosen local period representative of (2),

$$
\boxed{\pi^*\Omega\text{ is holomorphic on }Y^\times.}
\tag{9}
$$

It is enough to prove that no prime divisor \(D\subset Y^\times\) has negative order in \(\pi^*\Omega\). Put \(\nu=\operatorname{ord}_D\), normalized to have integer values. By (8),

$$
\nu(A_i)=0\qquad\text{for every }i.
\tag{10}
$$

The proof below applies to every such divisorial valuation, independently of the chosen resolution.

## Unwrapping the singular component

At a generic point of the center of \(\nu\), join two eigenvalues when their ratio on \(E\) is one of

$$
1,\quad a,\quad a^{-1},\quad a^2,\quad a^{-2}.
\tag{11}
$$

A connected component \(C\) has at most \(N\) vertices. Label every oriented edge by its exponent \(0,\pm1,\pm2\). A simple cycle has at most \(N\) edges, so the absolute value of its exponent sum is at most \(2N<H\). Its sum is zero modulo \(H\), hence zero as an integer. Thus the edge labels consistently lift to integer levels \(k_i\), unique up to common translation within \(C\), with

$$
\max_{i\in C}k_i-\min_{i\in C}k_i\le2(|C|-1).
\tag{12}
$$

Choose period representatives near the center such that

$$
z_i=b_C a^{k_i}e^{x_i},
\tag{13}
$$

where one \(x_i\) in each component is zero and the remaining \(x_i\) are local relative coordinates vanishing along the center. All differences within \(C\) have positive integer valuations

$$
r_{ij}=\nu(x_i-x_j)\ge1.
\tag{14}
$$

Every pair between distinct components has unit \(W\)- and \(\mathcal R\)-factor at the generic center. Within a component, (6)--(7) apply by (12).

Changing from the original representatives to (13) does not affect the source valuation. The exact period transport is

$$
\Omega\longmapsto\left(\prod_{i=1}^{N-1}A_i^{m_i}\right)\Omega,
\qquad m_i\in\mathbb Z,
\tag{15}
$$

and its multiplier has valuation zero by (10). Thus the convenient unwrapped representative computes the order of the actual physical source.

## Balance of adjacent and separated contact

For each component, define

$$
E_\ell=\sum_{\substack{i<j\\ |k_i-k_j|=\ell}}r_{ij},
\qquad \ell=0,1,2,
\tag{16}
$$

and then sum these quantities over components. The notation \(E_0\) includes only pairs of distinct particles occupying the same level.

Equation (6) gives, for each vertex,

$$
0=\nu(A_i)
=2\sum_{k_j=k_i-1}r_{ij}
-2\sum_{k_j=k_i+1}r_{ij}
-\sum_{k_j=k_i-2}r_{ij}
+\sum_{k_j=k_i+2}r_{ij}.
\tag{17}
$$

Multiply by \(k_i\) and sum over the vertices of a component. Every adjacent pair contributes \(2r_{ij}\), and every distance-two pair contributes \(-2r_{ij}\). Therefore

$$
\boxed{E_1=E_2.}
\tag{18}
$$

The scalar part of the full source has the exact valuation

$$
\nu\left(\prod_{i<j}W(z_i/z_j)\right)
=2E_0-E_2=2E_0-E_1.
\tag{19}
$$

This equality uses finite nonzero Bethe values. It need not hold on an unrestricted exceptional divisor.

## Differential gain from the collision hierarchy

The numbers \(r_{ij}\) satisfy the ultrametric inequality

$$
r_{ij}\ge\min(r_{i\ell},r_{\ell j}).
\tag{20}
$$

For each integer \(h\ge1\), declare \(i\sim_h j\) when \(r_{ij}\ge h\), also declaring every vertex equivalent to itself. Equation (20) makes this an equivalence relation. Its classes \(S\) form a nested collision hierarchy; eventually every class is a singleton.

Choose a maximum-weight spanning tree in each component, with edge weight \(r_{ij}\), and let \(M\) be the total tree weight. The elementary threshold formula for a maximum spanning tree is

$$
M=\sum_{h\ge1}\sum_{S\in\mathcal P_h}(|S|-1),
\tag{21}
$$

where \(\mathcal P_h\) is the collection of threshold classes over all components. One proof constructs the tree by decreasing edge weight: at threshold \(h\), it contains exactly \(|S|-1\) edges of weight at least \(h\) inside every class \(S\).

The tree differences \(x_i-x_j\), together with the component centers and the remaining gauge coordinates, form independent local coordinates. Let

$$
\Omega_0=\bigwedge_{i=1}^{N-1}d\log z_i.
$$

At a general point of \(D\), write a tree coordinate as \(s^{r_{ij}}u_{ij}\), where \(s=0\) defines \(D\) and \(u_{ij}\) is a unit. Its differential is

$$
s^{r_{ij}}\left(r_{ij}u_{ij}\frac{ds}{s}+du_{ij}\right).
$$

At most one factor \(ds/s\) survives in the wedge product. All other original coordinate differentials pull back holomorphically. Consequently,

$$
\boxed{\nu(\pi^*\Omega_0)\ge M-1.}
\tag{22}
$$

This direct coordinate argument is the only discrepancy estimate needed.

For a threshold class \(S\), let \(n_k(S)\) count its particles on level \(k\), and set

$$
Q(S)=\sum_k n_k(S)^2-\sum_k n_k(S)n_{k+1}(S)
=\frac12\sum_k\bigl(n_{k+1}(S)-n_k(S)\bigr)^2.
\tag{23}
$$

The sequence is finite, nonnegative, integral, and nonzero. Hence

$$
Q(S)\ge1.
\tag{24}
$$

Equality holds precisely when there is one particle on each level of one consecutive integer interval and no other particle in \(S\). Indeed, equality in (23) permits exactly two nonzero jumps, both of magnitude one.

Expanding every pair weight into its integer thresholds gives

$$
\begin{aligned}
M+2E_0-E_1
&=\sum_{h\ge1}\sum_{S\in\mathcal P_h}
\left[
|S|-1+2\sum_k\binom{n_k(S)}2
-\sum_kn_k(S)n_{k+1}(S)
\right]\\
&=\sum_{h\ge1}\sum_{S\in\mathcal P_h}\bigl(Q(S)-1\bigr)
\ge0.
\end{aligned}
\tag{25}
$$

Singleton classes contribute zero, so all displayed sums are finite.

## Strictness forced by the endpoint equation

Suppose at least one component contains two or more particles. In this case,

$$
\boxed{M+2E_0-E_1\ge1.}
\tag{26}
$$

To prove this, suppose instead that the integer in (25) is zero. Every threshold class must then satisfy \(Q(S)=1\). At threshold one, the entire chosen component is one class by (14), so its occupancy consists of distinct consecutive levels, which may be labeled \(0,1,\ldots,L\), with \(L\ge1\).

If \(L=1\), the lowest vertex equation in (17) is \(-2r_{01}=0\), impossible. If \(L\ge2\), that equation is

$$
r_{02}=2r_{01}>r_{01}.
\tag{27}
$$

At threshold \(h=r_{01}+1\), vertices zero and two belong to the same class, whereas vertex one does not. Such a class has a missing intermediate level, contradicting the consecutive-interval equality case of (24). This proves (26).

Combining (18), (19), (22), and (26) now yields

$$
\nu(\pi^*\Omega)
\ge M-1+2E_0-E_2
=M+2E_0-E_1-1
\ge0.
\tag{28}
$$

If every component is a singleton, all factors in (2) are units at the generic center. Then the original source is already holomorphic there, and its pullback under a holomorphic modification is holomorphic. This covers the remaining case and proves (9).

## Consequence and boundary

The strict inequality is the key point. The elementary occupancy bound alone would permit a simple logarithmic pole. Finite Bethe-value balance excludes its equality case. Repeated vertices, missing levels, and disconnected level intervals already make the occupancy inequality strict; distinct consecutive chains are handled by the lowest endpoint equation. No classification of all possible finite-value collision patterns is required.

The theorem is local on the resolved region over \((\mathbb C^*)^{N-1}\). Since a meromorphic top form on a smooth complex space can have poles only along divisors, the divisorial statement gives holomorphy at intersections as well.

For a complete proper, generically finite Bethe group carrying one scalar holomorphic source, [the trace argument in the base-resolution note](finite-beta-physical-base-resolution.md) therefore eliminates every negative Laurent power in a multivariable twist trace. This includes higher even powers that inversion pairing alone does not remove.

Three global tasks remain separate:

* Construct the complete proper group selected by the original compact gauge current, including its cap contribution and incidence multiplicity.
* Glue or trivialize the quasiperiodic physical source on that group, or construct a proper lifted group on which it is already one scalar form. Equation (15) proves regularity under transitions, not global scalar descent.
* Obtain quantitative estimates for the resulting holomorphic trace as \(N\) grows. Holomorphy at each finite rank supplies no such estimate by itself.

The [compact twist-average identity](finite-beta-compact-twist-average.md) controls a different object directly on the original contour. Equating that compact average to a selected transported analytic branch still requires the global current construction; the local regularity theorem does not silently make that identification.
