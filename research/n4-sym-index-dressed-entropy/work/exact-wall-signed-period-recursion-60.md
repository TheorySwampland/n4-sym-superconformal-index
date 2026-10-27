# Exact-wall signed period recursion

Batch 60. This note closes the inner-face defect identified in the [two-site packet analysis](exact-wall-two-site-packet-period-defect-59.md). It gives a finite, terminating recursion for the complete signed original-cycle index at the canonical wall. The recursion retains the full pair interaction, Cartan factor, pole representatives, and every derivative residue. There is no residual boundary period. Its state size and Taylor-jet order grow with rank, and no uniform pressure estimate follows merely from its termination.

The [packet companion](exact-wall-packet-kernel-hierarchy-60.md) gives a particularly small initial difference module for the complete negative-site packet: degree at most three in each positive coordinate. The present construction also applies directly to the full index, without selecting that packet.

## Physical input

Keep the physical complex nome and complete pair weight from the [original-period note](exact-wall-original-period-58.md):

\[
 p=\exp\!\left(-\frac{4\pi\sqrt{17}}{1361}
                   -\frac{33\pi i}{1361}\right),\qquad
 q=-p^{50},\qquad x_1=x_2=x_3=-p^{17},\qquad R=p^{100},
 \tag{1}
\]

\[
 W(z)=
 \frac{[\theta(z;p)\theta(1/z;q)]^4}
 {\left[\prod_{r=0}^{33}
       \theta(p^rz;q)\theta(p^r/z;q)\right]^3},
 \qquad W(Rz)=W(z)=W(1/z).
 \tag{2}
\]

In a fundamental multiplicative annulus its poles are \(-p^a\), \(17\le a\le83\), of order three except for order two at \(a=50\). In particular, every individual physical pair pole has order at most three. Write

\[
 C=\frac{(p;p)_\infty^4}
 {(q;q)_\infty^2\prod_{r=1}^{33}\theta(p^r;q)^3},\qquad
 F_N(z)=\prod_{1\le i<j\le N}W(z_i/z_j),\qquad z_N=1.
 \tag{3}
\]

The exact index is

\[
 \mathcal I_{SU(N)}
 =\frac{C^{N-1}}{N!}
 \oint_{\mathcal C}F_N(z)\prod_{i=1}^{N-1}\frac{dz_i}{2\pi iz_i}.
 \tag{4}
\]

Choose \(P=|p|\), \(\epsilon_N=0<\epsilon_1<\cdots<\epsilon_{N-1}<1\), and \(C_i=\{|z_i|=P^{\epsilon_i}\}\). This is a pole-free deformation of the original torus. Set

\[
 \mathcal B_i=\{|R|P^{\epsilon_i}<|z_i|<P^{\epsilon_i}\},\qquad
 b=-p^2,\qquad X_i=\Phi_R(z_i/b),\qquad
 \Phi_R(v)=v\partial_v\log\theta(v;R).
 \tag{5}
\]

Thus \(b\) lies strictly inside every \(\mathcal B_i\), and \(T_iX_i=X_i-1\), where \(T_i\) sends \(z_i\) to \(Rz_i\). All contours below retain these distinct radii. No separate factor of (2) is integrated on its own.

## Finite difference primitive

Let \(P(z)\) be meromorphic near the closed annulus, with no boundary pole, and suppose

\[
 \Delta^{d+1}P=0,\qquad \Delta=T-1,\qquad TX=X-1.
 \tag{6}
\]

Define

\[
 \boxed{\displaystyle
 \mathfrak B_d[P]=\sum_{j=0}^{d}\binom{X}{j+1}\Delta^jP.
 }
 \tag{7}
\]

Pascal's identity gives the exact telescoping formula

\[
 (1-T)\mathfrak B_d[P]
 =P-\binom{X-1}{d+1}\Delta^{d+1}P=P.
 \tag{8}
\]

Indeed the coefficient of \(\Delta^jP\), for \(j\ge1\), is
\(\binom X{j+1}-\binom{X-1}{j+1}-\binom{X-1}j=0\).
Consequently,

\[
 \boxed{\displaystyle
 \oint_C P(z)\frac{dz}{2\pi iz}
 =\oint_{\partial\mathcal B}\mathfrak B_d[P](z)\frac{dz}{2\pi iz}
 =\sum_{a\in\mathcal B}
   \operatorname{Res}_{z=a}
   \left[\mathfrak B_d[P](z)\frac{dz}{z}\right].
 }
 \tag{9}
\]

The first equality is obtained by changing variables \(z\mapsto Rz\) on the inner circle. Equation (8), rather than an assumed periodicity of \(P\), is what makes the two boundary values agree with the original circle integral. Thus (9) has no omitted inner-face integral.

For an elliptic coefficient \(E\), the equivalent monomial rule is

\[
 \mathfrak B[E X^r]
 =E\,\frac{B_{r+1}(X+1)-B_{r+1}(1)}{r+1},
 \tag{10}
\]

where \(B_j\) is the ordinary Bernoulli polynomial. The subtraction fixes the primitive to vanish at \(X=0\); an elliptic additive constant has zero annular boundary integral. For example, \(1,X,X^2\) map to \(X\), \(X(X+1)/2\), and \(X(X+1)(2X+1)/6\).

## Closed state space

Let

\[
 G=\{\pm p^a:0\le a<100\}\quad\text{in}\quad
 \mathbb C^*/R^{\mathbb Z}.
 \tag{11}
\]

This is a group of 200 distinct points. The complete pair divisor and the anchor belong to this group. For a surviving coordinate set \(S\), let \(\mathcal E_S\) be the ring of meromorphic functions elliptic in each \(z_i\), with poles supported on

\[
 z_i=gz_j\quad(i,j\in S, i\ne j),\qquad
 z_i=g\quad(i\in S),\qquad g\in G,
 \tag{12}
\]

including their \(R\)-translates. Inversions of functions with unrelated zeros are not performed.

After \(k\) eliminations the state has the form

\[
 \Psi_k(z_S)=
 \sum_{|\alpha|\le k}E_{k,\alpha}(z_S)
              \prod_{i\in S}X_i^{\alpha_i},
 \qquad E_{k,\alpha}\in\mathcal E_S,
 \qquad |S|=N-1-k.
 \tag{13}
\]

There is only one nonperiodic kernel generator per surviving coordinate. In fact

\[
 \Phi_R(gz_i/b)-X_i\ \text{is elliptic in }z_i,
 \qquad (z_i\partial_{z_i})^r\Phi_R(gz_i/b)
 \ \text{is elliptic for }r\ge1.
 \tag{14}
\]

The polynomial representation is unique: if such a polynomial vanishes, applying independent integer powers of the \(T_i\) makes it a polynomial vanishing at every integer lattice translate of \((X_i)\), so every elliptic coefficient vanishes. In particular \(\Delta_i^{k+1}\Psi_k=0\). The number of available kernel monomials at this stage is at most

\[
 \binom{|S|+k}{k}=\binom{N-1}{k}.
 \tag{15}
\]

These monomials do not include the coefficient-jet data. They are not a rank-independent transfer matrix.

To prove closure, first apply (7) in a coordinate \(i\in S\). Each difference lowers total kernel degree by at least one, while its binomial multiplier has degree \(j+1\). Thus the primitive has total degree at most \(k+1\). Its new poles are kernel poles in (12).

Take a residue at a moving pole \(z_i=gz_j\). Elliptic coefficients and their logarithmic derivatives remain elliptic in every surviving variable: changing \(z_j\) to \(Rz_j\) changes both substituted arguments by one period. Kernel evaluations become \(\Phi_R(gz_j/b)\), and (14) converts them to \(X_j\) plus an elliptic coefficient. Higher kernel derivatives are already elliptic. A fixed-site residue does the same with constants. Differences, differentiation, substitution, and ordinary residue therefore preserve (12)--(13), with total degree at most \(k+1\). No new pole location is created outside the group \(G\).

More explicitly, a moving residue \(i\to j\) can transfer at most \(d_i+1\) kernel powers to coordinate \(j\), where \(d_i\) is the current degree in \(X_i\). Hence \(d'_j\le d_j+d_i+1\). A fixed-site residue removes coordinate \(i\). This explains why the packet's initial bound \(d_i\le3\) need not survive later fusions, even though total degree remains bounded by (13).

## Exact transition and incidence

For \(i\in S\), include a fixed root labelled \(N\), with \(z_N=1\) and \(\epsilon_N=0\). For every \(j\in(S\setminus\{i\})\cup\{N\}\) and every \(g=\eta p^a\in G\), \(\eta\in\{1,-1\}\), \(0\le a<100\), define

\[
 \ell_{ij}(a)=
 \begin{cases}
 1,&a=0\ \text{and}\ \epsilon_j<\epsilon_i,\\
 0,&\text{otherwise},
 \end{cases}
 \qquad
 \rho_{ijg}=R^{\ell_{ij}(a)}gz_j.
 \tag{16}
\]

Then \(\rho_{ijg}\) is the unique representative of that pole class inside \(\mathcal B_i\). Indeed its radial exponent is \(a+100\ell_{ij}(a)+\epsilon_j\), strictly between \(\epsilon_i\) and \(100+\epsilon_i\). Distinct spectator radii ensure that representatives from different spectators do not collide on the remaining product contour. Every candidate is included once, with ordinary positive annular residue coefficient. Candidates at which the primitive is regular contribute zero.

Choose an elimination order, for example \(i=k+1\). Define the linear transition

\[
 \boxed{\displaystyle
 \Psi_0=F_N,\qquad
 \Psi_{k+1}=
 \sum_{j\in(S\setminus\{i\})\cup\{N\}}\ \sum_{g\in G}
 \operatorname{Res}_{z_i=\rho_{ijg}}
 \left[
   \sum_{r=0}^{k}\binom{X_i}{r+1}
             \Delta_i^r\Psi_k\,\frac{dz_i}{z_i}
 \right].
 }
 \tag{17}
\]

The labels in (16) are retained in the meromorphic continuation of each transition output. They are not recomputed by translating a surviving contour. This convention is essential for the difference operators at the next step.

Equations (9) and (13) imply inductively

\[
 \oint_{\prod_{i\in S}C_i}\Psi_k
       \prod_{i\in S}\frac{dz_i}{2\pi iz_i}
 =\oint_{\mathcal C}F_N
       \prod_{i=1}^{N-1}\frac{dz_i}{2\pi iz_i},
 \qquad
 \boxed{\mathcal I_{SU(N)}=\frac{C^{N-1}}{N!}\Psi_{N-1}.}
 \tag{18}
\]

Thus the final state is a scalar and there is no nonlocal boundary term. All signs and all cancellations occur within the finite transitions (17). The formula includes anchor residues and every torsion pole generated by previous contractions, not only the original 67 pole levels.

Each step with \(s=|S|\) has at most \(200s\) candidate residues. If the polynomial and derivative operations within a transition are left unexpanded, there are at most

\[
 200^{N-1}(N-1)!
 \tag{19}
\]

residue-slot paths. This bound does not count the monomials or derivative terms inside a path. It does show that the number of geometric residue choices grows as \(\exp[O(N\log N)]\), while their complex weights can have \(\exp[O(N^2)]\) magnitude and can cancel.

## First correction in full rank

The first transition uses only \(X_iF_N\). Denote its output by \(P_i\), and for a surviving coordinate \(j\) define the complete moving-pole current

\[
 A_{ij}=
 \sum_{a=17}^{83}
 \operatorname{Res}_{z_i=-p^az_j}
 \left[F_N(z)\frac{dz_i}{z_i}\right].
 \tag{20}
\]

The anchor residue and the other spectator-pole residues are elliptic in \(z_j\). In (20), changing \(z_j\) to \(Rz_j\) and the local residue variable \(z_i\) to \(Rz_i\) leaves the full pair product and measure unchanged, while \(X_i\) decreases by one. Consequently

\[
 \Delta_jP_i=-A_{ij},\qquad
 \Delta_jA_{ij}=0,
 \qquad
 \mathfrak B_j[P_i]=X_jP_i-\binom{X_j}{2}A_{ij}.
 \tag{21}
\]

This is the first nontrivial correction to repeatedly applying the elliptic degree-zero rule. At rank three, summing the fixed torsion-site residues of the last expression in (21), then multiplying by \(C^2/6\), already gives the complete index. The quadratic kernel term is precisely what removes the would-be inner-face remainder. Also \(\sum_{j\ne i}A_{ij}=0\), with the fixed root included, by the ordinary residue theorem for the elliptic one-variable function \(F_N\). This is a signed relation among complete pole currents, not a positive residue estimate.

## Rank-dependent jet budget

There is a finite local Taylor budget behind (17); the growing derivative data must be retained. Each residue path can be lifted before its earlier contractions to an iterated residue of the original physical pair product multiplied by a polynomial in undifferentiated kernels of total degree at most \(N-1\). To see this, a shift of a surviving root lifts to a simultaneous \(R\)-shift of its contracted component. Every physical pair is invariant, while each kernel in that component shifts by an integer. Differences therefore lower the polynomial degree before the next primitive raises it by one. This proves the lifted degree assertion inductively, without discarding derivative terms created by a previous residue.

At the end of a path every original variable is at a point of \(G\). In local logarithmic coordinates, each physical pair factor has at most a cubic pole on one linear difference, and each undifferentiated kernel has at most a simple pole. Thus the total local denominator degree is bounded by

\[
 B_N=3\binom N2+(N-1).
 \tag{22}
\]

An \((N-1)\)-variable iterated logarithmic residue selects total homogeneous degree \(-(N-1)\). After the local linear pole factors are removed, it therefore depends only on the regular Taylor coefficients through total degree

\[
 \boxed{B_N-(N-1)=3\binom N2.}
 \tag{23}
\]

Vanishing physical pair factors and lower-order poles can reduce this budget. Equation (23) is an upper bound on the original regular Taylor jet needed for a complete path; it is not a count of derivative operations in a naively expanded implementation. Sequential differentiation can revisit a coefficient many times. The coefficient functions in (13) can be stored by elliptic partial fractions and their bounded jets on (12), but neither their pole orders nor their number are uniformly bounded in \(N\).

For a concrete finite scalar data set, expand \(W(ge^t)\) and \(\Phi_R(ge^t)\) at every \(g\in G\), after removing their local pole powers. Retaining regular coefficients through (23) is sufficient for every final path. Kernel arguments shifted by an additional power of \(R\) change only their constant coefficient. Thus (17) is an exact arithmetic recurrence in these finitely many torsion-point Taylor tables and the Cartan constant, with rational binomial coefficients and the explicit representative shifts (16). The tables have \(O(N^2)\) entries at each of 200 sites; products, contraction forests, and kernel multi-indices supply the larger rank-dependent state. No unrestricted contour-valued state remains at the end.

## Pressure interface

Let \(\Phi=-\pi i\Delta^3/(\sigma\tau)\) be the exact gravitational scalar of the [modular wall factorization](exact-wall-modular-factorization-58.md), with \(\operatorname{Re}\Phi=9.154574540844759\ldots\). The complete transformed period is now given by the exact scalar recursion

\[
 \boxed{\displaystyle
 \mathcal J_N
 =e^{-(N^2-1)\Phi}\frac{C^{N-1}}{N!}\Psi_{N-1}.}
 \tag{24}
\]

This closes the earlier period defect and supplies a finite signed transfer structure for every rank. It does not bound \(\Psi_{N-1}\), establish nonvanishing, or control the cancellations required by the [certified saturated-family excess](exact-wall-fusion-pressure-59.md). The 200-site closure, the kernel count (15), and the jet budget (23) describe precisely what an asymptotic argument must still control. A useful next step would be a norm or cancellation identity for the complete transitions (17), rather than an estimate for another isolated positive-magnitude branch.
