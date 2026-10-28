# Signed torsion amplitude on the unit-root layer

Date: 2026-10-28. Tenth analytic batch. Status: evaluated complete reflected and torsion amplitudes on the stated layer, with exact collision-stratum results, awaiting independent review. The entry and ninth continuation were reread. The original coefficient-window entropy assertion remains unresolved.

The entire shifted \(Q\)-torsion channel of the single Gauss-law cokernel now has an explicit nonzero leading amplitude. For
\(x=e^{-z/N^2}\), with \(z\) in a fixed compact subset of \(\operatorname{Re}z>0\), it is

\[
\boxed{
D_N(x)\,\mathcal T_N(X)
=\frac{z}{N^2}
\left(e^{z\mathsf H}-1-z\mathsf H\right)
+O\!\left(\frac{\sqrt{\log(N+1)}}{N^{5/2}}\right).}
\tag{1}
\]

Here \(\mathcal T_N=x^{-1}\operatorname{sch}H_Q(\operatorname{tors}_{R_N}\mathscr C_N)\), \(D_N(x)=\prod_{r=2}^N(1-x^r)\), and \(\mathsf H\) is the complete boundary-source sum defined below. The error is uniform over every transverse phase at a fixed strict transverse radius. All physical source modes, both scalar-reference signs, and the full scalar denominator are retained.

On any compact set where the displayed leading coefficient is bounded away from zero, (1) proves eventual nonvanishing and raw pressure zero for this entire torsion channel. An explicit family has \(z>0\), \(u=v=t\), and \(p=-t\), with \(0<t<1\). This is the actual complex unit-root layer. It is not a full scalar-circle estimate or a microcanonical entropy bound.

There are complementary exact geometric results. The complete torsion complex is acyclic on the smooth discriminant locus of one double root, including all normal orders. This does not extend to two disjoint double-root clusters: an exact two-block coefficient is nonzero. A bounded-pole gluing theorem controls the actual image on all block charts of size at most three with zero local and Gaussian rate; its deeper kernel and the reflected quotient remain combined.

## Actual cokernel and source

The ninth-batch [single Gauss-law theorem](gauss-law-correction-entropy.md) uses the full principal-slice cochain algebra \(\mathscr B_N\) and

\[
\mathsf D_1Y=[\Phi,Y],\qquad
C_N=\ker\mathsf D_1,\qquad
\mathscr C_N=\mathscr B_N/\mathsf D_1\mathscr B_N.
\tag{2}
\]

The cokernel is a graded \(R_N=\mathbb C[P_2,\ldots,P_N]\)-module complex, not a quotient algebra. Its canonical torsion subcomplex is

\[
\mathscr T_N=\operatorname{tors}_{R_N}\mathscr C_N.
\tag{3}
\]

The exact original-source decomposition is

\[
\boxed{
\mathcal I_N
=\mathcal E_N^{(1)}+\mathcal S_N+\mathcal T_N,}
\tag{4}
\]

where

\[
\begin{aligned}
\mathcal E_N^{(1)}
&=\frac{1-x^{-1}}{D_N(x)}
\operatorname{PE}[(B_N-A_N)(\mathcal C-1)],\\
\mathcal S_N
&=\frac{x^{-1}\mathcal H_N(x^{-1};X)}{D_N(x)},\\
\mathcal T_N
&=x^{-1}\operatorname{sch}H_Q(\mathscr T_N),
\end{aligned}
\tag{5}
\]

and

\[
A_N(x)=\sum_{r=1}^{N-1}x^{-r},\qquad
B_N(x)=\sum_{r=2}^{N}x^r,\qquad
\mathcal C=\frac{(1-u)(1-v)}{(1-p)(1-q)},\quad q=xuv/p.
\tag{6}
\]

The scalar-reference polynomial is

\[
\mathcal H_N(s;X)
=D_N(s)\int_{SU(N)}dU\,
\operatorname{PE}[(s+g(X))\chi_{\rm adj}(U)],
\qquad g=f-x.
\tag{7}
\]

Only \(s\) is varied or reflected. The physical source \(g(X)\), including its \(x\)-dependence and the balance relation, is held fixed.

For its Adams modes, put

\[
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}.
\tag{8}
\]

Let \(q_0=uv/p\) and define

\[
h_m^\circ
=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q_0^m)},
\qquad
\mathsf H=\sum_{m\ge1}h_m^\circ,\qquad
\mathsf J=\sum_{m\ge1}(h_m^\circ)^2.
\tag{9}
\]

These sums converge absolutely and uniformly on every fixed strict transverse torus. The square in \(\mathsf J\) is an ordinary complex square, not an absolute square.

## Domain and legal reflected contour

Fix a compact set \(Z\subset\{\operatorname{Re}z>0\}\), and a transverse radius \(0<t<1\). The variables obey

\[
x=e^{-z/N^2},\qquad
|u|=|v|=|p|=t,\qquad q=xuv/p.
\tag{10}
\]

Every statement below is uniform over \(z\in Z\) and every transverse phase. Uniformity also holds when \(t\) varies in a fixed compact subinterval of \((0,1)\).

For \(\sigma\in\{-1,+1\}\), set

\[
s_\sigma=e^{\sigma z/N^2}.
\tag{11}
\]

The \(\sigma=-1\) reference is the original scalar. The \(\sigma=+1\) reference is its reciprocal.

The [reflected-amplitude companion](reflected-covariant-asymptotic.md) evaluates both references on a legal nested gauge torus. Choose a fixed \(c>0\) with \(t e^{3c}<1\), and take gauge radii

\[
\rho_i=\exp\!\left[\frac{c}{N}
\left(i-\frac{N+1}{2}\right)\right].
\tag{12}
\]

For \(i<j\), their ratio is \(e^{-c(j-i)/N}\). Thus
\(|s_\sigma\rho_i/\rho_j|<1\) for all sufficiently large \(N\), for both signs in (11). The Borel kernel

\[
\mathcal R_{s_\sigma}(w)
=\prod_{i<j}\frac{1-w_i/w_j}{1-s_\sigma w_i/w_j}
\tag{13}
\]

is expanded in the correct positive-root cone on this contour. No reflected pole is crossed, and no ordinary unit-torus expansion is substituted for the reflected polynomial.

Let

\[
\mathscr A_N(w)
=\sum_{m\ge1}\frac{g_m}{m}
\left(p_m(w)p_{-m}(w)-1\right).
\tag{14}
\]

The normalized reference polynomial is the complete signed integral
\(\mathcal H_N(s_\sigma;X)=\mathbb E[\mathcal R_{s_\sigma}e^{\mathscr A_N}]\), with independent gauge angles and radii (12).

The companion proves

\[
\mathbb E\mathcal R_{s_\sigma}=1,\qquad
\|\mathcal R_{s_\sigma}-1\|_2
=O\!\left(\sqrt{\frac{\log(N+1)}N}\right),
\tag{15}
\]

using fractional Hölder weights on all pairs. It also proves

\[
\|\mathscr A_N\|_p=O(N^{-1})
\quad(p=2,4,6),\qquad
\|\mathscr A_N\|_\infty=O(1).
\tag{16}
\]

Every mode is included. The strict radial spread condition keeps the source absolutely convergent on the nested contour.

## Exact one-source moment

The linear source term needs more precision than (15) alone supplies. Let \(M_{N,m}(s)\) be the normalized scalar-reference moment of \(p_mp_{-m}\), without the traceless subtraction. The finite Hall–Littlewood norm and one-cycle expansion give

\[
M_{N,m}(s)
=\sum_{\substack{\lambda\vdash m\\\ell(\lambda)\le N}}
X_\lambda(s)^2
\frac{(s;s)_N}
{b_\lambda(s)(s;s)_{N-\ell(\lambda)}},
\tag{17}
\]

where

\[
X_\lambda(s)
=s^{n(\lambda)}
\prod_{j=1}^{\ell(\lambda)-1}(1-s^{-j}),
\qquad
b_\lambda(s)=\prod_{a\ge1}(s;s)_{m_a(\lambda)}.
\tag{18}
\]

The one-row term is \(S_N(s)=1+s+\cdots+s^{N-1}\). Every other term has a zero of order at least two at \(s=1\). In particular,

\[
M_{N,m}(1)=N,\qquad
M_{N,m}'(1)=\frac{N(N-1)}2
\tag{19}
\]

for every \(m\), independently of its value.

For completeness, the one-cycle coefficient (18) follows by differentiating the Hall–Littlewood Cauchy identity under the principal specialization
\[
Q_\lambda[(1-a)/(1-s)]
=s^{n(\lambda)}
\prod_{i=1}^{\ell(\lambda)}(1-a s^{1-i})
\]
at \(a=1\), then taking its homogeneous degree \(m\). The primary Hall–Littlewood source and normalization are recorded in the companion.

The estimate is uniform after summing all physical modes. For any fixed \(T<1\),

\[
\boxed{
\sum_{m\ge1}T^m
|M_{N,m}(s_\sigma)-S_N(s_\sigma)|
=O(N^{-2}).}
\tag{20}
\]

The proof groups partitions by their length. The length-\(\ell\) sum is bounded by a constant multiple of
\[
C_T^\ell N^\ell |s_\sigma-1|^{2\ell-2}
\frac{((\ell-1)!)^2}{\ell!},
\qquad 2\le\ell\le N.
\]
Successive terms have ratio \(O(N^{-2})\), uniformly in that range. This controls the complete tail rather than a fixed finite set of modes.

Put \(G=\sum_m g_m/m\). Equations (8)–(10) give

\[
G=\frac{z\mathsf H}{N^2}+O(N^{-4}).
\tag{21}
\]

The exact linear-source contribution is consequently

\[
\begin{aligned}
\mathbb E[\mathcal R_{s_\sigma}\mathscr A_N]
&=(S_N(s_\sigma)-1)G+O(N^{-4})\\
&=\frac{z\mathsf H}{N}
+\frac{-z\mathsf H+\sigma z^2\mathsf H/2}{N^2}
+O(N^{-3}).
\end{aligned}
\tag{22}
\]

## Complete second-order amplitude

The zero-weight torus moments in the quadratic source are independent of the nested radii. The independent-angle calculation gives exactly

\[
\mathbb E[\mathscr A_N^2]
=(N-1)^2G^2
+(N^2-N)\sum_{m\ge1}(g_m/m)^2.
\tag{23}
\]

This uses the full \(SU(N)\) subtraction in (14). Different positive modes have zero covariance; equal modes have covariance \(N^2-N\).

By (15)–(16),

\[
\mathbb E[(\mathcal R_{s_\sigma}-1)\mathscr A_N^2]
=O\!\left(\frac{\sqrt{\log(N+1)}}{N^{5/2}}\right).
\tag{24}
\]

The cubic exponential remainder is \(O(N^{-3})\), using the \(L^6\) bound and the uniform supremum bound in (16). Combining (21)–(24) therefore proves

\[
\boxed{
\mathcal H_N(s_\sigma;X)
=1+\frac{z\mathsf H}{N}
+\frac{-z\mathsf H+
\tfrac12z^2(\mathsf H^2+\mathsf J+\sigma\mathsf H)}
{N^2}
+O\!\left(\frac{\sqrt{\log(N+1)}}{N^{5/2}}\right).}
\tag{25}
\]

This is a complete signed amplitude for both reference signs. The physical source was not reflected or replaced by absolute values.

For \(\sigma=-1\), (25) is \(D_N(x)\mathcal I_N\). For \(\sigma=+1\), multiplication by \(x^{-1}\) gives \(D_N(x)\mathcal S_N\). In particular the reflected quotient is eventually nonzero throughout every fixed compact layer and has raw pressure zero there.

## Complete torsion amplitude

The remaining auxiliary factor in (5) has

\[
B_N(x^m)-A_N(x^m)=-mz+O_{Z,m}(N^{-2}).
\tag{26}
\]

Its complete mode sum is uniformly summable. Therefore

\[
\operatorname{PE}[(B_N-A_N)(\mathcal C-1)]
=e^{z\mathsf H}[1+O(N^{-2})],
\tag{27}
\]

and

\[
D_N(x)\mathcal E_N^{(1)}
=-\frac{z e^{z\mathsf H}}{N^2}+O(N^{-4}).
\tag{28}
\]

Substitute the two signs of (25) and (28) into the exact original identity (4). The order-one and order-\(N^{-1}\) terms cancel, as do the quadratic terms \(\mathsf H^2+\mathsf J\). The remaining term is precisely (1).

This derivation evaluates the actual canonical \(R_N\)-torsion channel after the full \(Q\)-differential. It is not the torsion of a linearized packet, an unprojected local Euler factor, or a separately chosen scalar residue.

For an explicit nonvanishing margin, let a compact phase/parameter set satisfy

\[
\left|z(e^{z\mathsf H}-1-z\mathsf H)\right|\ge\eta>0.
\tag{29}
\]

Then (1) gives eventual nonvanishing uniformly on that set. Since
\(\log|D_N(x)|=O_Z(N\log N)\), its raw \(N^2\) pressure is zero. The original and reflected channels themselves have the larger normalized leading term one, so the complete torsion is polynomially smaller on this layer.

The margin is nonempty. For \(z>0\) real, \(u=v=t\), and \(p=-t\),

\[
h_m^\circ=
\begin{cases}
4t^m/(1+t^m)^2,&m\text{ odd},\\
0,&m\text{ even},
\end{cases}
\qquad \mathsf H>0.
\tag{30}
\]

Hence \(z(e^{z\mathsf H}-1-z\mathsf H)>0\). Compact neighborhoods of this family provide explicit open nonvanishing sets.

More quantitatively, if \(z\in[z_-,z_+]\subset(0,\infty)\) and \(t\in[t_-,t_+]\subset(0,1)\), the leading factor is at least
\[
\frac{z_-^3}{2}
\left[\frac{4t_-}{(1+t_-)^2}\right]^2>0.
\]
This gives a uniform margin in (29), which persists on a sufficiently small open neighborhood of these phases.

The companion separately bounds the reflected quotient's upper pressure by zero on a wider scalar arc of width \(O(1/N)\). That statement is only an upper bound for that channel. Formula (1), its leading coefficient, and its nonvanishing conclusion are asserted only on the compact \(x=e^{-z/N^2}\) layer.

## Simple collision and the two-block obstruction

The [torsion-stratum companion](cokernel-torsion-asymptotic.md) proves that \(H_Q(\mathscr T_N)\) vanishes on the scalar-base locus with distinct roots or exactly one double root and every other root simple.

The proof retains the full internal complex. On a coprime spectral-factorization chart, the off-block contraction is \(R_N\)-linear and \(\mathsf D_1\)-equivariant, including its finite nonlinear perturbation. It descends to the ordinary cokernel and its canonical torsion. The remaining nonabelian factor is the complete \(SL_2\) principal-slice complex, whose single-operator cokernel is free in every physical adjoint-built packet. Thus its horizontal torsion is zero. Flat descent retains every normal order.

The same vanishing does **not** extend to arbitrary disjoint double-root clusters. For two \(SL_2\) blocks with distinct centers, write \(K_i\) for the original block Euler series and \(B_i\) for its full unprojected slice series. Individual rank-two torsion vanishes, but the torsion for the sum operator on the product has the exact Euler factor

\[
\boxed{
x(1-x)(K_1-B_1)(K_2-B_2).}
\tag{31}
\]

On the complete two-scalar face,
\([u](K_i-B_i)=-x^{-1}\). Consequently its \(u^2\) coefficient is

\[
\boxed{x^{-1}-1.}
\tag{32}
\]

At the double-nilpotent locus the cross-resultant is a nonzero power of the relative center difference. Keeping the two centers distinct does not remove this nonzero contribution. The abelian center factor tensors freely and does not cancel it.

A triple-root contribution is also nonzero: at \(SL_3\), the same complete physical face has
\[
[u^2]\operatorname{sch}H_Q(\mathscr T_3)
=x^{-2}-x^{-1}.
\tag{33}
\]
Thus both codimension-two alternatives in the discriminant singular locus are genuine. Neither is removed by the simple-collision theorem.

## Exact quadratic torsion at every rank

There is a closed all-rank version of (33). On the complete two-scalar face \(v^0p^0\), the physical source is \(g=(1-x)u\). The absence of derivatives here is forced by the original charges: \(v^0\) forbids every \(q\)-letter, and then \(p^0\) forbids every \(p\)-derivative. Direct degree-two Hall–Littlewood calculation gives

\[
\boxed{
[u^2]\operatorname{sch}H_Q(\mathscr T_N)
=
x^{4-2N}
\frac{(1-x^{N-1})^2(1-x^{N-2})(1-x^N)}
{(1-x^2)D_N(x)}.}
\tag{34}
\]

Here is a finite derivation. Put \(S_N(s)=1+\cdots+s^{N-1}\). The normalized scalar-reference moments of \(p_1^2p_{-1}^2\) and \(p_2p_{-2}\) are

\[
\begin{aligned}
M_{11}(s)&=S_N(s)+(1+s)S_N(s)S_{N-1}(s),\\
M_2(s)&=S_N(s)+\frac{(1-s)^2}{1+s}S_N(s)S_{N-1}(s).
\end{aligned}
\tag{35}
\]

These follow from \(p_1^2=P_{(2)}+(1+s)P_{(1,1)}\) and
\(p_2=P_{(2)}-(1-s)P_{(1,1)}\), together with the two finite Hall–Littlewood norms.

The adjoint-square and Adams-adjoint covariant polynomials are
\[
K_{\rm adj^2}=M_{11}-2S_N+1,\qquad
K_{\psi^2{\rm adj}}=M_2-1.
\]
Thus the complete \(u^2\) source polynomial is
\[
\frac12(1-x)^2K_{\rm adj^2}(s)
+\frac12(1-x^2)K_{\psi^2{\rm adj}}(s).
\]
Insert this polynomial and its reflected value into the exact torsion decomposition (4)–(7). The principal compensated adjoint character in the auxiliary term is \(S_N(x)S_N(x^{-1})-1\). Simplification gives (34).

The result vanishes for \(N=2\) and is nonzero for every \(N\ge3\). For \(N\ge4\), it simplifies to

\[
x^{4-2N}
\frac{1-x^{N-1}}
{(1-x^2)\prod_{j=2}^{N-3}(1-x^j)}.
\tag{36}
\]

This finite transverse packet has zero quadratic local rate, even when its scalar charge is quadratic; its partition denominator has only subquadratic prefix growth. It is not a macroscopic-transverse-charge lower bound.

There is also a consistency check on the complete amplitude: with \(x=e^{-z/N^2}\), formula (34) gives
\[
D_N(x)\,x^{-1}[u^2]\operatorname{sch}H_Q(\mathscr T_N)
=\frac{z^3}{2N^2}+o(N^{-2}),
\]
which is the \(u^2\) coefficient of (1) on this face. The derivation of (1) did not rely on that fixed-packet check.

## Bounded-pole gluing and its scope

The torsion companion additionally constructs an actual common image on the scalar factorization charts whose block sizes are at most three. The map is defined before taking a localized Euler sum.

The Chinese-remainder change of companion basis has determinant equal, up to sign, to the cross-resultant. At fixed transverse degree \(D\), a cochain restriction has denominator at most that resultant to power \(D\). Clearing this prescribed denominator leaves a polynomial in only \(N-1\) scalar-base variables, with degree \(O(N^2D+|a_1|)\). Its dimension cost at quadratic original charges is \(\exp[O(N\log N)]\), despite that large polynomial degree. The internal full-source alphabet has \(O(N)\) colors.

The resulting common image has dimension

\[
\exp[O(N^{5/3}+N\log N)]
\tag{37}
\]

in every fixed quadratic original window, and zero complete Gaussian rate. Its kernel is the part of \(H_Q(\mathscr T_N)\) supported where a scalar root has multiplicity at least four. All nilpotent thickness and normal orders remain in this detection statement.

The nonzero triple and two-double contributions in (32)–(34) are compatible with (37): a zero \(N^2\) rate does not mean that the contribution vanishes. The replacement of the original rate carrier retains the reflected quotient **together with** this deeper torsion kernel; no separate rate for either is inferred.

This is distinct from the ninth-batch local-freeness result for the individual full Gauss-law degrees. That earlier theorem concerns horizontal cochain modules before \(Q\) and all \(N-1\) Gauss operators. Equations (31)–(37) concern the canonical torsion of the single-operator cokernel after the original differential. Horizontal freeness of the separate full-Gauss-law modules does not imply the vanishing of (32).

## Remaining entropy problem

The tenth batch evaluates a complete signed channel: (1) is the first nonzero asymptotic of the actual shifted \(Q\)-torsion, uniform on the compact complex unit-root layer. The reflected quotient is also evaluated there. The scalar denominator is retained throughout; its unbounded positive scalar expansion has not been removed by a degree-support assertion.

These results do not cover fixed nonzero scalar phases or their full original coefficient integral. The reflected quotient and deeper torsion may have different exponential sizes and cancel outside the evaluated layer. The benchmark and small-density coefficient-window rates remain unresolved.

## Source and scope

* [reflected-covariant-asymptotic.md](reflected-covariant-asymptotic.md) proves the legal nested-contour bound, complete source moments, both reference signs, second-order expansion, and the wider reflected-only upper-pressure arc.
* [cokernel-torsion-asymptotic.md](cokernel-torsion-asymptotic.md) proves simple-collision acyclicity, the two codimension-two nonzero tests, bounded-pole image gluing, and the distinction from ninth-batch freeness.
* [gauss-law-correction-entropy.md](gauss-law-correction-entropy.md) supplies the actual cokernel decomposition, physical parity convention, and original completion.
* The complete torsion leading coefficient in (1) follows from the two-sign expansion and the exact decomposition, with no unprojected factor substituted for the torsion. Equations (34)–(36) give the new all-rank quadratic packet calculation.

No unchanged proof or certificate was rerun. A short symbolic simplification was used only for the finite rational identity (34); no numerical entropy search was performed. The new conclusions await independent review.
