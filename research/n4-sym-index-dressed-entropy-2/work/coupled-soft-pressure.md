# Coupled soft pressure and branch geometry

Date: 2026-10-28. Thirteenth analytic batch. Status: new regulator compatibility, exact nonlinear reduction, a completed order-three soft packet, nearby-branch theorem, and complete-residue obstruction, awaiting independent review. The exploration entry and twelfth continuation were read in full. No numerical scan or unchanged-proof review was used. The general coupled original-cycle current remains unresolved.

The previous hard-spectrum theorem is an input. This batch identifies additional structure of its retained soft equations and supplies the exact compatibility needed by the independent phase-selection theorem. The resulting selected regulator controls every isolated standard determinant. It does not complete the nonstandard continuous current.

The exact order-three common factor also permits a positive completion. When one order-three inverse pair is the entire soft set, a concrete equal-log-target packet includes all three nearby roots and has subquadratic cost, uniformly through their collision with the continuous branch. Its full gamma source and period-carry correction are retained. The packet's original global incidence is not assigned.

A separate, explicitly evaluated gradient countermodel explains why this conclusion cannot be inferred from a cubic alone. Its complete simple-root packet has positive quadratic pressure despite a fixed cubic, bounded coefficients, a bounded nonvanishing source, inversion symmetry, and only two soft variables. The countermodel is not a physical Bethe sequence and lacks the exact common factor used by the order-three theorem.

## Selected-regulator compatibility

Retain $L=\log4$, a prime $Q\asymp\log^2N$ with $Q>53$ and $Q\nmid N$, and

\[
\delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha_0=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\]

The new rational centre is

\[
\boxed{\alpha_* =\alpha_0+1/Q,
\qquad144Q\alpha_*=(-68Q+159)+72\tau.}
\tag{1}
\]

Its exact torsion order is $T=144Q$. The quotient flavour order $d$ satisfies $Q\mid d\mid T$, since the order-$N$ kernel cannot remove the $Q$-primary component. Thus $T/d\le144$.

The [saved compatibility proof](../tmp/coupled-regulator-interface.md) shows that the minimal-cover theorem uses only these torsion statements and the unchanged base torus. At (1), every transition label with $Y_H\le Y_*=576Q\log(N+e)$ therefore retains at most $T$ exceptional characters, and all other eigenvalues obey

\[
|\Lambda_{H,\chi}(\alpha_*)|
\ge c\sqrt{NY_H}e^{-E_N},
\qquad
E_N=C\{T^2Y_*+T\log(NTY_*+e)\}=O(\log^7N).
\tag{2}
\]

The same proof supplies one common flavour radius

\[
\boxed{r_N=cN^{-4}T^{-2}e^{-2E_N}}
\tag{3}
\]

on which every actual hard eigenvalue keeps at least half of its centre modulus. The quantitative input is the full physical-flavour derivative bound $|\partial_\alpha\Lambda|\le CN^3T^2$, obtained from the pole clearance $c/(NT)$. The retained soft set is frozen at the rational centre; the final tiny perturbation need not retain a small torsion order.

The independent [simultaneous selection theorem](soft-regulator-pressure.md) uses the actual pole residue of each retained eigenvalue as an elliptic function of flavour. It chooses one real $t_N\in[r_N/2,r_N]$, common to all labels, such that at $\widetilde\alpha_N=\alpha_*+t_N$,

\[
\boxed{
\max_H\log^+|\mathscr D_H(\widetilde\alpha_N)|^{-1}
\le C\left\{N\log^9(N+e)+\frac{N^2}{\log(N+e)}\right\}
=o(N^2).}
\tag{4}
\]

The transition contribution in (4) comes from multiplying at most $T$ flavour-divisor estimates per label, after preserving every hard factor by (3). Deep labels use their separate complete determinant anchor on a disk proportional to $r_N$. The numerator continuity and the complete standard-pressure conclusion are proved in that route. Equation (4) is not a bound at the old unshifted rational regulator and does not identify the original-cycle incidence of the standard sum.

## Exact nonlinear quotient

Let $C\subset\widehat H$ be a subgroup of characters and let $K=C^\perp\subset H$. A displacement constant on each coset of $K$ is an invariant subspace of the full Bethe map. If

\[
L_0+K=\omega_K(\mathbb Z+\tau_K\mathbb Z),\qquad
\beta_K=\alpha/\omega_K,
\]

the exact theta norm identity gives

\[
\prod_{k\in K}R_\alpha(t+k;\tau)
=R_{\beta_K}(t/\omega_K;\tau_K).
\tag{5}
\]

The within-coset product excluding the self-factor equals one. Hence the complete rank-$N$ row on this subspace is exactly the rank-$|C|$ row on $E_\tau/K$, with no small analytic prefactor. The original gamma numerator is still the full rank-$N$ numerator.

Uniqueness in hard elimination preserves this invariant subspace. The [subgroup companion](../tmp/coupled-cluster-boundary.md) proves that hard characters outside $C$ vanish identically on its reduced graph. This is a nonlinear identity, rather than a Fourier approximation to the Jacobian.

Small soft cardinality does not make $|C|$ small. A faithful character and its inverse generate all of a cyclic order-$N$ group. Such character orders occur on compact quotient geometry: for $N=M^2+1$, the cyclic label $H_{1,N,M}$ has a modularly reduced quotient tending to $-1/\tau_\infty$. This is a statement about available character orders, not an assertion that that faithful pair is physically soft.

## Actual order-three common factor

Take a character of order three and pass to the intermediate torus $E_0=E_\tau/\ker\chi$. Its normalized multiplier is the exact degree-three map

\[
R_\beta(u)=-\frac{Y_u-(sX_u+b)}{Y_u+(sX_u+b)},
\quad X_u=\wp(u),\quad Y_u=\wp'(u),
\]
\[
s=\frac{\wp''(\beta)}{\wp'(\beta)},\qquad
b=\wp'(\beta)-s\wp(\beta).
\tag{6}
\]

Its fibers are intersections of the elliptic cubic with a pencil of lines, and each fiber has Abel sum zero. For three roots, use cyclic differences

\[
x=t+a,\qquad y=t+c,\qquad z=t-a-c,
\qquad3t=0.
\]

The complete equations are $R(x)=R(y)=R(z)$. Write the common chord of the three points as $Y=m(a,c)X+n(a,c)$ and put

\[
C(a,c)=s\,n(a,c)-b\,m(a,c).
\]

The [elliptic-jet proof](../tmp/coupled-elliptic-jet.md) gives the exact physical factorization

\[
\boxed{(1-A_1,1-A_2)=C(a,c)\,L(a,c),}
\tag{7}
\]

where $L$ is a local biholomorphism at the standard point. To state its local scale, put

\[
e=\wp(t),\quad Y=\wp'(t),\quad B=se+b,
\quad D=Y^2-B^2,\quad K(t)=\partial_t\log R_\beta(t).
\]

At a regular standard configuration,

\[
\det DL(0)=12Y^2/D^2\ne0,
\]
\[
\boxed{
C(a,c)=\mu-2YB(a^2+ac+c^2)+O(3),
\qquad \mu=-\frac{D K(t)}{2Y}.}
\tag{8}
\]

There is no linear term in (8), for any flavour. At a regular spectral zero $K(t)=0$, one has $B\ne0$ and

\[
K'(t)=0,\qquad K''(t)=24Y^2B/D\ne0.
\tag{9}
\]

Thus the retained quadratic character jet also vanishes automatically. The nonzero cubic is a common quadratic factor times a linear vector. The complete local ideal is analytically equivalent to

\[
\boxed{(uv)(u,v).}
\tag{10}
\]

The local zero set therefore contains a genuine continuous component. It is not an isolated singularity whose finite multiplicity is controlled by the cubic norm. The equivalence of ideals in (10) does not preserve independent constant targets or specify a residue cycle.

For example, the auxiliary elliptic curve $y^2+3xy-3y=x^3$, with $t=(0,0)$ and flavour $(3,3)$, has $R(t)=1/3$, $K(t)=K'(t)=0$, and $K''(t)=48$. Its actual cubic map is

\[
(F_1,F_2)=-8(a^2+ac+c^2)(2a+c,c-a)+O(4).
\tag{11}
\]

The common factor is exact throughout the regular chart. This is an auxiliary regular spectral-zero example, not a zero at the specified prime regulator.

## Quantitative nearby continuous branch

The order-three reduction embeds into the full rank-$N$ system by moving the three cosets of $\ker\chi$ together. Every output character outside $\langle\chi\rangle$ vanishes identically there. If the inverse pair is the only soft set, the hard-elimination graph is exactly zero on this subspace. Additional soft modes may be retained with zero coordinates along the same embedded branch.

On a fixed compact quotient family, the intermediate degree-three cover is also compact. For a torsion flavour of order at most $T$, the complete estimates in the elliptic-jet companion give

\[
|s|\le C_KT,\quad |b|\le C_KT^3,\quad
|D|\le C_KT^6,
\qquad \max(|s|,|b|)\ge c_K.
\]

If $|K(t)|\le c_KT^{-6}$, the relation $MB-sY^2=DK(t)/2$ forces $|B|\ge c_K$. The quadratic common factor in (8) is therefore controlled. Rouché's theorem on a one-dimensional slice gives the actual branch-distance estimate

\[
\boxed{
\frac{|\Lambda_\chi|}{\sqrt N}\le c_KT^{-12}
\quad\Longrightarrow\quad
\operatorname{dist}_{\rm gauge}(u_H,\{C=0\})
\le C_KT^3\sqrt{\frac{|\Lambda_\chi|}{\sqrt N}}.}
\tag{12}
\]

The distance uses the full unitary gauge norm, and the differential and coset multiplicities are retained. Thus a hypothetical order-three eigenvalue with quadratic-small modulus would place a nonstandard continuous branch inside the inherited $e^{-\operatorname{polylog}N}$ hard-elimination patch. No such bad sequence at the original regulator is asserted.

The existence of a continuous $SU(3)$ Bethe family is established background; see [Benini–Rizi, Section 4.1](https://arxiv.org/html/2102.03638#S4.SS1). The new statements are the exact common factor at a standard spectral zero, its all-rank coset embedding, and the quantitative distance (12). The complete continuous current and its original incidence are not determined by that background result.

## Completed order-three soft packet

Assume that the quotient shape is in a fixed compact set and that the intrinsic soft set is exactly one inverse pair $\{\chi,\chi^{-1}\}$ of order three. All other characters remain in the actual hard determinant. The exact invariant reduction (5) then makes the hard graph zero on this two-dimensional subspace, while its full hard residue density remains present.

Use unnormalized order-three wave coordinates $(A,B)$ on the intermediate curve and logarithmic Fourier equations. The [physical parity companion](../tmp/coupled-order-three-parity.md) proves

\[
G=C\,L,\qquad DL(0)=q_0 I,
\qquad q_0=-6Y/D.
\tag{12a}
\]

The common chord factor $C$ is invariant under permutation of the three difference points. Under the actual inversion of the full root configuration, the soft coordinates transform as $S(A,B)=(-B,-A)$, and both $G$ and $L$ are equivariant. Thus in the coordinates $(x,y)=L(A,B)$,

\[
c(t):=C(L^{-1}(t,t))
=\mu+c_2t^2+c_4t^4+\cdots
\tag{12b}
\]

is even. When the order-three eigenvalue is in the small regime of (12), the exact quadratic coefficient and sufficient bounds are

\[
c_2=-\frac{B D^2}{2Y},\qquad
c_KT^{-6}\le|c_2|\le C_KT^{15}.
\tag{12c}
\]

These bounds use the fixed divisor of $D$ and torsion clearance, rather than an assumed nonzero limiting coefficient.

### Full source with period carry

The raw gamma numerator is not elliptic off the Bethe locus. Its parity therefore needs an explicit correction. Let $h+h_{-h}=n_h+\ell_h\tau$ be the period carry for the chosen standard lifts. Direct gamma quasi-periodicity gives

\[
\mathcal Z(u+\tau k)=\mathcal Z(u)\prod_i A_i(u)^{k_i}.
\]

The carry vector satisfies $\ell_h=\ell_{-h}$. With local logarithms vanishing at the standard root, put

\[
\mathcal L(G)=\sum_h\ell_h\log A_h.
\]

Inversion and relabeling give

\[
\mathcal Z(Su)=\mathcal Z(u)e^{-\mathcal L(G(u))},
\qquad \mathcal L(G(Su))=-\mathcal L(G(u)).
\]

Consequently the exact canonical source

\[
\boxed{\mathcal Z_{\rm can}(u)
=\mathcal Z(u)e^{-\mathcal L(G(u))/2}}
\tag{12d}
\]

is invariant. This is a holomorphic unit correction on the actual pole-free chart. The hard determinant is invariant by conjugacy of its Jacobian, and the Jacobian of the $L$ chart has the same symmetry. The complete transformed canonical density $h(t,t)$ is therefore even.

On a fixed logarithmic target fiber, $\mathcal L(G)$ is a linear function of the target and is constant across all its roots. Restoring the original numerator multiplies the complete packet by the known factor $e^{\mathcal L(\eta)/2}$. This factor is bounded on the targets below and tends to one at the physical target. Thus the parity argument does not replace the physical gamma numerator by an unrelated source.

### Three-root contour and actual bound

Set the hard logarithmic target to zero and both soft targets to the same $\eta\ne0$. In the $L$ coordinates the equations are

\[
C(x,y)x=\eta,
\qquad C(x,y)y=\eta.
\]

Every ordinary root has $x=y=t$, and its complete scalar equation is

\[
P_\eta(t)=t c(t)-\eta=0.
\tag{12e}
\]

The exact Jacobian on this line is $c(t)P_\eta'(t)$. The [transported-triple lemma](../tmp/transported-soft-triple.md) therefore expresses the sum over every enclosed root as

\[
\mathfrak R_{H,\eta}^{\rm can}
=\frac1\eta\oint_{|t|=r}\frac{t h(t)}{P_\eta(t)}\frac{dt}{2\pi i}
=\boxed{\oint_{|t|=r}
\frac{h(t)}{c(t)[t c(t)-\eta]}\frac{dt}{2\pi i}.}
\tag{12f}
\]

The equality uses the exact vanishing $\oint h(t)/c(t)\,dt=0$ for an even meromorphic integrand. It includes the cancellation of the small-Jacobian terms; it is not a bound on a selected standard residue.

Let $E=C_K\{T^2+T\log(NT+e)\}$ and let $r_{\rm hard}$ be the inherited hard-elimination radius. A sufficient explicit choice is

\[
r=c_K\min\{T^{-70},T^{-6}r_{\rm hard}\}.
\tag{12g}
\]

The physical parity proof gives an inverse $L$ chart on this disk, quartic remainder at most $C_KT^{127}|t|^4$, and full transformed density bound

\[
\sup|h|\le C_KN^{-1}T^{12}|\mathcal Z_H|e^{C_KNE}.
\]

If $|\mu|\le|c_2|r^2/8$ and $|\eta|\le|c_2|r^3/4$, Rouché's theorem gives exactly three roots inside the circle and no escape along this target family. The contour in (12f) then gives

\[
\boxed{
|\mathfrak R_{H,\eta}|
\le C_KN^{-1}T^{24}r^{-4}|\mathcal Z_H|e^{C_KNE}.}
\tag{12h}
\]

The original numerator has been restored using (12d). The completed physical-target value exists by analytic continuation of the fixed contour to $\eta=0$. At $\mu=0$ it is explicitly

\[
c_2^{-2}\left[
h_4-2\frac{c_4}{c_2}h_2+
\left(3\frac{c_4^2}{c_2^2}-2\frac{c_6}{c_2}\right)h_0
\right].
\tag{12i}
\]

All full-source jets are retained. In the special case $h=h_0$ and $c(t)=\mu+c_2t^2$, the isolated standard term $h_0/\mu^2$ and the two transported branch terms $-h_0/(2\mu^2)$ cancel exactly.

There is also a controlled regime when $|\mu|>|c_2|r^2/8$. The relation between $\mu$ and the actual eigenvalue gives $|\Lambda_\chi|/\sqrt N\ge c_KT^{-12}r^2$. Both soft inverse factors are then bounded directly, and the isolated standard residue satisfies the same right side as (12h). Thus every compact label with precisely this order-three soft pair has either a controlled isolated standard packet or the controlled complete three-root packet above.

For polylogarithmic $T$, the logarithm of every factor multiplying $|\mathcal Z_H|$ in (12h) is $o(N^2)$. The inherited full numerator theorem therefore gives zero upper quadratic absolute pressure for the sum of these chosen complete packets over all nonbasic compact labels in this class, through every integer rank. If other soft characters occur, their equations must remain; (12h) cannot be multiplied over inverse pairs or assigned to the whole coupled system.

The packet is defined by the concrete equal-log-target path, with all three roots and their limiting branch pieces included. Its coefficient in the original global gauge cycle is not established here. The independent original-cycle route retains that incidence and the rest of the continuous branch.

## Symmetry and high restoring degree

The actual logarithmic Bethe map is a gradient of an $H$-invariant holomorphic potential. Exact hard elimination preserves this property. For a sole inverse soft pair of character order $d>4$, its effective potential satisfies

\[
W_{\rm eff}(a,b)=\Psi(ab)+O((|a|+|b|)^d).
\tag{13}
\]

Indeed invariance under $(a,b)\mapsto(\zeta a,\zeta^{-1}b)$ permits a monomial $a^pb^q$ only if $p-q\equiv0\pmod d$. Below degree $d$ this means $p=q$.

Consequently the retained equations begin as

\[
(a\Psi'(ab),b\Psi'(ab))+O((|a|+|b|)^{d-1}).
\tag{14}
\]

Even a nonzero cubic shares a factor. Along a coordinate axis, the first nonlinear transverse restoring term may have degree $d-1$. On a holomorphic chart of radius $R$ with map bound $M_R$, Cauchy's estimate gives the actual necessary boundary restriction

\[
\min_{\|s\|=r}\|G_s(s)\|
\le |\lambda_\chi|r+
\frac{C M_R(r/R)^{d-1}}{1-r/R}.
\tag{15}
\]

This obstructs a cubic-size target ball inferred from a cubic coefficient alone. The degree itself is not fatal to the pressure budget: $d\le N$, a polylogarithmic soft dimension, and a chart with polylogarithmic logarithmic radius still cost only $N\operatorname{polylog}N=o(N^2)$. The coefficient of the first genuine restoring term remains essential.

## Evaluated complete-cluster countermodel

The [complete-boundary companion](../tmp/coupled-cluster-boundary.md) evaluates that coefficient issue exactly. For $d\ge5$ take

\[
W_{\lambda,\epsilon}
=\lambda ab+\tfrac12a^2b^2+\frac\epsilon d(a^d+b^d),
\]
\[
g_1=\partial_bW=a(\lambda+ab)+\epsilon b^{d-1},
\qquad g_2=\partial_aW=b(\lambda+ab)+\epsilon a^{d-1}.
\tag{16}
\]

The cubic coefficient is one, all coefficients are bounded for $|\lambda|,|\epsilon|\le1$, and $\epsilon$ is not a common factor of the map.

At $\lambda=0$, the origin is the complete zero packet in the unit bidisc. All other $d(d-4)$ roots lie outside it. For $d\ge9$, the entire unit numerator $H=e^{a^d}$ satisfies $e^{-1}\le|H|\le e$ there, yet

\[
\boxed{\operatorname{Res}_{0}\frac{H\,da\wedge db}{g_1g_2}=-1/\epsilon.}
\tag{17}
\]

The calculation includes the full multiple root. The local algebra has $a^d=b^d=-(ab)^2/\epsilon$ and $(ab)^4=0$, so the source reduces exactly to $1+a^d$. The complete nonzero-root residues sum to $1/\epsilon$, while global Euler–Jacobi vanishing fixes (17).

The same behavior persists with every root simple. For $0<|\lambda|,|\epsilon|\le10^{-2}$, the half bidisc contains exactly $2d+1$ simple common roots. With the bounded unit source $H=1+a^d$, their complete signed packet obeys

\[
\boxed{
\frac9{10|\epsilon|}\le
\left|\mathfrak R_{\rm in}[H]\right|
\le\frac{11}{10|\epsilon|}.}
\tag{18}
\]

Taking $d=N\ge9$ and $\lambda=\epsilon=e^{-N^2}$ gives exact quadratic pressure one. This includes all inner roots, so the growth is not an omitted-root or transport-cap artifact. For even $d\ge10$, replacing the source by $1+(a^d+b^d)/2$ preserves the same residue and also preserves the actual inversion symmetry $(a,b)\mapsto(-b,-a)$.

The example can be rescaled into an $e^{-\operatorname{polylog}N}$ patch and supplemented by nondegenerate hard Fourier directions without changing its quadratic pressure. Original-coordinate row derivatives can then remain uniformly nonzero. Thus the generic combination of hard control, few soft variables, a fixed cubic, a bounded unit source, polynomial degree, and complete local root inclusion does not imply a subquadratic residue bound.

This countermodel does not have the physical elliptic pair representation. In particular it need not possess the exact common analytic factor in (7). Its purpose is to rule out that proposed structural sufficiency argument, not to supply a counterexample to the physical entropy problem.

## Current boundary

The selected regulator controls all isolated standard determinants by (4), with full numerator transport and the complete standard sum handled in the regulator route. The coupled calculations above address a different issue: the branch and nonlinear current that would have to be completed if one instead tried to bypass small Jacobians by a local cluster argument.

At the old fixed regulator, the spectral distance factors remain unestimated by these nonlinear results alone. At the newly selected regulator, original-cycle incidence and the continuous, nonstandard, and contact complement still remain. No result here evaluates the original four-charge coefficient windows or decides the universal entropy equality.
