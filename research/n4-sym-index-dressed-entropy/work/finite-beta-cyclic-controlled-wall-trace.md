# Complete trace in the controlled growing-wall region

Date: 2026-10-22. The two growing-wall regions with a controlled physical determinant also have a complete signed cyclic-packet trace bound. The small-nome geometry is uniform over all four nonidentity fifth-root flavor limits and all complex nome phases. The protected third-order nome factors may make an individual block exponentially small, but their complete product is already retained in the exact source normalization. Fixed normal jets cost only \(e^{CH}\) times a power of rank.

This extends the existing horizontal geometric argument to the actual reduced wall parameters and uses the full physical class, rather than only its restriction to the curve. It does not estimate the remaining general wall soft modes. The deduction awaits independent review.

## Statement

Keep the physical benchmark

\[
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
y=\operatorname{Im}\tau,\qquad \beta=2\pi y,
\qquad N=3k,\qquad \delta_k=\frac{\beta}{9k^2}.
\tag{1}
\]

For \(H_{k,s}=\langle(\tau+s)/k\rangle\), choose its shortest quotient period as

\[
\omega=\frac wk,\qquad w=m\tau+r,\qquad
r\equiv ms\pmod k,\qquad m>0,\qquad 5\mid m,
\]
\[
R=|w|^2,\qquad H=\frac{ky}{R}.
\tag{2}
\]

There are fixed constants \(c_0,C_0>0\) for which the following holds uniformly in either region:

* \(\log(R+2)\le c_0\sqrt{\log k}\).
* \(\operatorname{Re}w=0\) and \(H\ge C_0\log k\).

Let \(\mathcal C_{k,s}\) denote the complete cyclic three-packet proper group, including all particle labels in its physical orbit, the resolved zero and pole bases, and every branch of its pair-collision quotient. Then, for all sufficiently large \(k\),

\[
\boxed{
\left|\mathcal I_{3k}(\mathcal C_{k,s})\right|
\le \exp[O(k\log(k+1))].
}
\tag{3}
\]

In particular, every fixed wall cusp is covered. The constants in (3) do not depend on that fixed cusp; the stated growth regions are uniform. The conclusion is an upper bound. It does not assert a zero quadratic limit for a possibly vanishing signed trace.

Both regions eventually have \(H\ge C_0\log k\), after reducing \(c_0\) or increasing the rank threshold. For the first region this follows from \(R\le\exp(c_0\sqrt{\log k})\). Thus the deep wall chart used below covers the whole statement. Bounded-height wall groups already have their separate grouped theorem.

## Exact physical scalar and individual inverse allowance

Use the phase-preserving constants from [the uniform cyclic source](finite-beta-cyclic-source-height.md), and the exact complete-curve determinant:

\[
\mathcal W_{3k}|_C=K_{k,s}F(\lambda)^k,\qquad
\Delta_{k,s}|_C=C_{\perp,k,s}F(\lambda)^{k-1},
\qquad F(\lambda)=\frac{(\lambda+1)^2}{\lambda}.
\tag{4}
\]

In the actual additive center coordinates, partial residue gives the scalar

\[
B_{k,s}=\frac{kK_{k,s}}{C_{\perp,k,s}}.
\tag{5}
\]

The wall source action is exactly zero at quadratic order. [The growing-wall determinant theorem](finite-beta-cyclic-growing-wall-bound.md) therefore gives, in the two stated regions,

\[
\boxed{
\log|K_{k,s}|=O(k\log k),\qquad
\left|\log|C_{\perp,k,s}|\right|=O(k\log k),
\qquad \log|B_{k,s}|=O(k\log k).
}
\tag{6}
\]

More information from its proof is needed for the full normal class. Every nonprotected character has bounds \(k^{-C}\le|c_{k,n}|\le k^C\). At a protected character,

\[
c_{k,n}=\omega^{-3}P^3T(A,Z_n)[1+O(P)],\qquad
c|Z_n-1|^4\le|T(A,Z_n)|\le C|Z_n-1|^4,
\tag{7}
\]

where \(|P|=e^{-2\pi H}\) and \(|Z_n-1|\ge c/m\). The shortest-vector bound gives \(m\le C\sqrt k\), while \(k^{-C}\le|\omega|\le k^C\). Consequently every nonzero character obeys the sufficient uniform allowance

\[
\boxed{
k^{-C}e^{-6\pi H}\le |c_{k,n}|\le k^C.
}
\tag{8}
\]

The product in (6) is much better than multiplying the lower bounds in (8). The protected set has only \(\gcd(k,m/5)-1\le m/5\) elements, and its total logarithmic nome cost is \(O(mH)=O(k)\). The exact product (6) is used for the zeroth-order source; (8) is used only in fixed-size block inverses and fixed-order derivatives.

## Actual horizontal flavor chart

Choose the reduced modulus \(Z\) with \(P=e^{2\pi iZ}\). The actual wall flavor is

\[
\boxed{
A=A_0e^\nu,\qquad
A_0=e^{-4\pi ia/5},\qquad
\nu=-\frac{\beta}{18kw},\qquad
\gcd(a,m)=1.
}
\tag{9}
\]

Since \(5\mid m\), \(A_0\) is always a primitive fifth root. The identity-root degeneration of a horizontal packet is absent here. Uniformly, \(|\nu|\le C/k\). The phase of \(P\) and the complex direction of \(\nu\) are not fixed or discarded.

The actual effective multiplier is

\[
\mathscr R(X)=
\frac{\theta(A^2X;P)\theta(X/A;P)^2}
{\theta(X/A^2;P)\theta(AX;P)^2},\qquad
\mathscr D=X\partial_X\log\mathscr R.
\tag{10}
\]

Its zero and pole divisor is \(2[A]+[A^{-2}]-2[A^{-1}]-[A^2]\). The physical logarithmic derivative is \(\omega^{-1}\mathscr D\). The four divisor points remain uniformly separated in a fixed annulus about the unit circle.

The nonidentity fifth-root part of [the horizontal whole-curve argument](finite-beta-horizontal-whole-curve-jet-bound.md) is analytic in \(A\) and the small complex nome. Its geometric estimates therefore extend to (9). The explicit formulas that make the extension quantitative are recorded next.

## Uniform branch and residual normal bound

At zero nome,

\[
\mathscr R_{0,A}(X)
=-\frac{(1-A^2X)(X-A)^2}{(X-A^2)(1-AX)^2}.
\tag{11}
\]

Besides the double zero and pole, its two critical points are the roots of

\[
AX^2+(A+1)^2X+A=0.
\tag{12}
\]

Their critical values are the two roots of

\[
Q_A(\lambda)
=4A(A^2+A+1)^3(\lambda-1)^2
-(A-1)^6(A+1)^2\lambda.
\tag{13}
\]

The discriminants and evaluations are

\[
\begin{aligned}
\operatorname{disc}_X(12)&=(A^2+1)(A^2+4A+1),\\
\operatorname{disc}_\lambda Q_A
&=(A-1)^6(A+1)^2(A^2+1)(A^2+4A+1)^3,\\
Q_A(1)&=-(A-1)^6(A+1)^2,\\
Q_A(-1)&=(A^2+1)(A^2+4A+1)^3.
\end{aligned}
\tag{14}
\]

All displayed nonzero factors are units on a fixed neighborhood of the four primitive fifth roots. The ordinary critical values therefore stay separated from one another and from \(0,\infty,1,-1\). Their actual theta perturbations are \(O(P)\), uniformly with every fixed number of derivatives.

For the two remaining ordinary critical points, put

\[
L_j(A)=\frac{(A^j-1)^3(A^j+1)}{A^{2j}}.
\]

The exact middle-annulus expansion gives

\[
\begin{aligned}
\mathscr R(\sqrt P\,Y)
&=1-L_1\sqrt P(Y-Y^{-1})+O(P),\\
\mathscr D(\sqrt P\,Y)
&=-L_1\sqrt P(Y+Y^{-1})
-L_2P(Y^2+Y^{-2})+O(|P|^{3/2}).
\end{aligned}
\tag{15}
\]

Here \(L_1\) and \(L_2/L_1=(A+1)^2(A^2+1)/A^2\) are bounded nonzero units. Local square-root choices only interchange labels. Thus

\[
X_\pm=\pm i\sqrt P+(L_2/L_1)P+O(|P|^{3/2}),\qquad
\lambda_{\rm neck,\pm}=1\mp2iL_1\sqrt P+O(P).
\tag{16}
\]

These expansions and their derivatives are uniform for all nome phases. The six branch values, including zero and infinity, have least spherical separation at least

\[
\boxed{c\sqrt{|P|}=c e^{-\pi H}.}
\tag{17}
\]

They account for all ramification of the degree-three elliptic map. In particular, no triple fiber or nearby companion merger enters this deep wall chart. A fixed multiplier neighborhood of \(-1\) remains free of ramification.

The actual residual Bethe normal coefficient has a lower bound of the same exponential type. At \(X=1\),

\[
\mathscr D(1)
=-\frac{A^2+4A+1}{A^2-1}+O(P),
\tag{18}
\]

which is bounded away from zero. Factoring the divisor of \(\mathscr D\) into its four theta zeros and four poles, with (18) fixing its scalar, gives a lower bound \(e^{-CH}\) outside disks of radius \(e^{-CH}\) about its critical points. The derivative and second-derivative bounds in (14)–(16) make each sufficiently small critical disk a degree-two map neighborhood. Three inverse points of one fiber cannot all lie in a single such disk. Nor can they occupy distinct critical disks with different critical values, by (17). Hence at least one inverse point has \(|\mathscr D|\ge e^{-CH}\).

The residual rank-three Jacobian determines its three edge derivatives by fixed linear operations, as in the horizontal argument. Choosing its corresponding nonzero entry supplies a genuine normal coordinate. This proves inverse normal and coordinate-transition bounds \(k^C e^{CH}\), including the ordinary projection branch points. It does not invert a projection derivative at its own branch point.

## Physical base and collision chart

Let \(E(P)=(P;P)_\infty\). The actual double-zero and simple-pole coefficients are

\[
c_0=-\frac{A\theta(A^3;P)E(P)^4}
{\theta(A;P)\theta(A^2;P)^2},\qquad
c_t=-\frac{\theta(A^4;P)\theta(A;P)^2}
{E(P)^2\theta(A^3;P)^2}.
\tag{19}
\]

Both and their inverses are bounded in (9), as is \(g=c_0c_t\). Use the actual weighted physical base coordinates of [base extension](finite-beta-packet-base-extension.md), with effective displacement \(\zeta\) and normalized exceptional coordinate \(\eta\):

\[
w^{\rm phys}=\omega\zeta,\qquad
\xi^{\rm phys}=(g/\omega)\eta.
\tag{20}
\]

The extreme multiplier tends to \(\eta^{-1}\), so the residual normal derivative at \(\eta=1\) is a nonzero unit. The complete nonzero Fourier block has the exact scaled determinant

\[
\boxed{
\det\widetilde L_{k,n}^{\rm base}=\omega^3c_t c_{k,n}.
}
\tag{21}
\]

Equations (8), (19), and fixed-size adjugates bound its inverse by \(k^Ce^{CH}\). All apparent scalar poles have already been removed by the actual blowup and its canonical Jacobian. The source comparison to (5) leaves only the one residual factor \(\omega^2c_t\), up to bounded units and explicit frame constants; it does not leave a factor \(g^{\pm k}\).

At the pair collision, (18) gives

\[
F_0(1)=\omega^{-1}\mathscr D(1),\qquad
k^{-C}\le|F_0(1)|\le k^C.
\tag{22}
\]

The complete square quotient therefore has

\[
\det\overline J_{k,n}=-2F_0(1)^2c_{k,n}.
\tag{23}
\]

This is the all-mode quotient from [the full collision calculation](finite-beta-packet-collision-full-mode.md). No separate invertibility of an even block is needed. The target, vector-square cancellation, and all labeled collision branches remain in the quotient. The actual off-curve block is \(M_n-LP_{\rm o}\), as in [the normal-jet identity](finite-beta-packet-quotient-normal-jet.md); \(L\) is set to zero only after differentiation. The explicit finite comparison factor between the two elimination routes has logarithm \(O(k)\).

## Full source jet and period

On the complement of these base and collision cores, the branch and normal bounds provide collar radii at least \(k^{-C}e^{-CH}\). In the normalized quotient coordinates, the remaining physical divisors have that clearance. Passing to the original fixed elliptic curve loses only a polynomial factor through \(\omega\). At a physical base, other-triple torsion distances are at least an inverse power of \(k\); the actual flavor has denominator \(180k^2\), and the removed self-triple factors are explicit. Thus every fixed-order logarithmic derivative of a regular physical theta or gamma unit has bound \(k^{C_J}e^{C_JH}\).

Use the exact source value (4)–(5) to normalize the eliminated class. Its normal logarithmic derivative is a sum,

\[
\partial\log S^{\rm red}
=\partial\log U
-\sum_{n=1}^{k-1}
\operatorname{tr}(\overline M_n^{-1}\partial\overline M_n),
\tag{24}
\]

where \(U\) is the complete regularized physical numerator, and the matrices are chosen in the appropriate ordinary, base, or collision chart. Fixed further derivatives contain only fixed-length products of inverses and derivatives of one block at a time. The number of summands is polynomial in \(k\). At a source zero, use its undivided holomorphic jet.

Together with (8), (17)–(23), this gives, for every fixed \(J\),

\[
\boxed{
\|\text{actual reduced source jet through order }J\|
\le |B_{k,s}|\exp[C_JH+C_Jk\log(k+1)].
}
\tag{25}
\]

The exact determinant product in (5) is not estimated again in (24). This is why the protected modes contribute \(e^{C_JH}\), not \(e^{C_JkH}\), to fixed derivatives. Taking \(J\ge6\) covers source order four and target order five for the transported physical pair quotient.

The two quotient periods have original integer coefficients of size \(O(k)\). Their actual source characters are the corresponding integer powers of the effective Bethe characters, as in [the all-height nonwall class transport](finite-beta-cyclic-nonwall-proper-trace.md). These characters are one on the curve. Shrink the normal collar by an additional power of \(k\) so that each integer exponent times its logarithmic target displacement is bounded. The source seam units and their fixed derivatives then have the same bound as (25), without raising an exponential upper bound to a rank-sized power.

The logarithmic target unit \(\prod_i\ell_i/(1-e^{\ell_i})\), its normal derivatives, and the period-flattening homotopy are retained exactly. In collision cores the quotient source is holomorphic; on their transition annuli the finite map is unramified on the entire thinner normal support. Hence the same full-class construction transports the complete physical cocycle through the bases, collision quotient, and ordinary chart overlaps. Equality of source restrictions alone is not used as a substitute for this operation.

## Fixed-dimensional pairing and union

After regular-factor elimination, the remaining ambient surface and Koszul complex have dimension two. The normal coefficient above supplies a compact collar whose width is at least \(k^{-C}e^{-CH}\). The explicit contraction

\[
s=\frac{\overline f_1e_1+\overline f_2e_2}{|f_1|^2+|f_2|^2},
\qquad \mathcal H=s-s\bar\partial s
\tag{26}
\]

and the localized representative \(\chi\alpha+(\bar\partial\chi)\mathcal H\alpha\) retain the entire transported class. Chart count, collar derivatives, and normalized area have logarithm \(O(H+\log k)\). Only a fixed number of factors and derivatives is needed in this residual pairing. Equation (25) therefore yields

\[
|\mathfrak T_{k,s}|\le |B_{k,s}|\exp[O(H+k\log(k+1))].
\tag{27}
\]

The original fixed lattice has a positive shortest nonzero length, so \(H\le Ck\). Combining (6) and (27), then restoring the exact physical normalization and full orbit, proves (3). Their logarithmic cost is \(O(k\log k)\), as in the existing complete packet trace.

These deep wall groups require no companion merger. By [the group-disjointness argument](finite-beta-cyclic-merged-group-disjointness.md), they are disjoint from each other, from the established nonwall groups, and from every companion added in a fixed bounded-height region. A shared configuration would have a larger translation stabilizer and would force an actual triple effective fiber, already excluded. There are at most \(k\) slopes. Hence the union of the groups in (3), every nonwall group, and every wall group below a fixed height has the same upper bound \(\exp[O(k\log(k+1))]\), with the fixed-height constant allowed to enter its implicit constant.

The unresolved cyclic region consists of the remaining growing-height wall groups. Uniform qualitative nonvanishing and a sublinear soft-character decomposition do not yet bound their complete trace. Nor does the enlarged cyclic union exhaust unrelated continuous or isolated Bethe structures.
