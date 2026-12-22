# Thermal sewing and the cost of removing the conformal phase

There is an obstruction specific to the prescribed angle and to thermal traces of the four-dimensional theory. Even allowing full complex conformal changes of frame before taking positive segment estimates, the normalized trace norm of the transport around the circle grows without bound in the flat limit at **each fixed rank**. The optimal leading ratio of the available real heat width to the physical width is $1/\sqrt2$. This concerns a norm estimate on the empty circle. It gives no lower bound on the continued two-point function and does not decide [#117](../input/problem.md).

The calculation also identifies cancellation that survives for the empty circle and for finite energy shifts. A separate local argument excludes replacing the empty transport by a positive functional on an entire double cone under the field-net assumptions below. The gap is to keep the cancellation for the full light insertion. This is distinct from the [older heavy-state estimate][heavy], which fixes the heavy state and takes absolute values in a mixed conformal channel.

## Scope of the estimate

Use $s=\beta/R$, $q=e^{-s}$, $r=q^{z_b}$ with the real logarithm of $q$. The radial Hamiltonian $D$ has vacuum energy zero. At fixed $N$ let $Z(s)=\operatorname{Tr}e^{-sD}$ be the ordinary, positive sphere partition function. A constant Casimir energy cancels in normalized expectations. The Gibbs prescription uses $Z(s)<\infty$ at every $s>0$.

Use the compact conformal picture in which the real boundary of interest is $U(2)$, the time-axis point is $I$, and Euclidean evolution is $X\mapsto qX$. Concretely the cylinder with coordinates $(t,n)\in\mathbb R\times S^3$ projects to $X=e^{it}n$ with $n\in SU(2)$. Reversing the sign of the real-time parameter changes this convention harmlessly. The complex group acts on matrix graphs by
$$
X\longmapsto (A X+B)(C X+D_0)^{-1}
\quad\text{for}\quad
g=\begin{pmatrix}A&B\\ C&D_0\end{pmatrix}\in SL_4(\mathbb C).
$$
Here $D_0$ denotes a matrix block, distinct from the Hamiltonian. With $J=\operatorname{diag}(I,-I)$, the graph $(Xv,v)$ is negative definite for $J$ precisely on the matrix ball $\mathbb B=\{X:\|X\|_{\rm op}<1\}$, and totally null precisely on $U(2)$. The real group $SU(2,2)$ acts by automorphisms. A strict forward map sends the closed ball into $\mathbb B$. Real group factors may be inserted between such maps.

We test the following class of estimates.

* The uninserted transport $T$ is conjugate to $X\mapsto q X$ by a complex conformal transformation $g$. The insertion coordinates in the frame at the first cut are $U=g(I)\in U(2)$ and $Y=g(r I)$. The lift starts with the specified positive real separation. The transport from the second insertion to the first frame is forward, hence $Y\in\overline{\mathbb B}$. This last condition is necessary, and suffices for the obstruction. It allows intermediate real unitaries and any subdivision of forward segments. Replacing $r$ by $q r$, or taking a different thermal ordering, changes this test.
* We assume the standard multiplicative positive-energy implementation $\Gamma$ of the segments being used. Real factors act unitarily and the diagonal positive factors act by the exponentials of their cylinder generators. The argument below only needs these properties on the displayed factorizations. A central unitary from the cover does not affect norms. For the empty trace identity we choose the lift from the ordinary Gibbs trace. This is a test of a proposed method, without assuming that a finite-volume continuation converges to the prescribed continuation of the flat germ.

The two independent diagonal heat widths of $T$ up to left and right real factors are denoted by $d_1,d_2$. With
$$
b_s=\frac{|r|-1}{|r-1|},\qquad
d_*(s)=2\operatorname{arsinh}\left(\sqrt{1-b_s^2}\sinh(s/2)\right),
$$
the result at the first insertion cut is
$$
\begin{aligned}
d_j&\le d_*(s),\qquad \lim_{s\downarrow0}d_*(s)/s=1/\sqrt2,\\
\frac{\|\Gamma(T)\|_1}{Z(s)}
&\ge \frac{Z(d_*(s))}{Z(s)}
\xrightarrow[s\downarrow0]{}\infty .
\end{aligned}
\tag{1}
$$
The last step uses a protected vacuum subsector of the actual SYM spectrum. In particular a Hölder estimate which replaces the transport by $\prod_j\|\Gamma(T_j)\|_{p_j}$ for $T=\prod_j T_j$ and $\sum 1/p_j=1$ incurs at least this loss, before estimating the insertions. The result allows a bound that exploits correlations of the insertions with the transport, or cancellations before taking norms.

## Matrix-ball proof

We first put the attracting fixed point of the strict transport at zero by a real change of frame. For completeness a strict self-map has a fixed point inside by Brouwer. In the graph picture the derivative at an invariant two-plane $V$ is the action of $T$ on $\operatorname{Hom}(V,\mathbb C^4/V)$. If $V$ were not the attracting plane, this derivative would have an eigenvalue of modulus $1$ or larger, since $T$ is conjugate to $\operatorname{diag}(\sqrt q I,I/\sqrt q)$. Such a derivative is impossible. Move the plane to zero by a $J$-orthonormal basis change and apply the scalar Schwarz lemma to matrix coefficients of the strict self-map on each complex line through zero. Its image lies in a ball of radius strictly below one. Thus the moved plane is exactly $g(0)$.

In this frame $g$ is block lower triangular. Direct multiplication with the diagonal dilation gives for any complex $a\ne0$
$$
T_a(X)=g\big(a\,g^{-1}(X)\big)
=aX[I+(a-1) B X]^{-1},\qquad B=C A^{-1},
\tag{2}
$$
where $C,A$ are the lower-left and upper-left blocks of this $g$, and $T=T_q$. We have $\|B\|<1$. Indeed choose a top singular pair $Bx=\sigma y$ and a unitary $V$ with $Vy=x$. If $(1-q)\sigma\ge1$ the denominator at $tV$ is singular for some $0<t\le1$, violating the closed-ball condition. Otherwise $\|T_q(V)\|\ge q/[1-(1-q)\sigma]$, proving the claim.

Since $Y=T_r(U)$ has norm at most one, for every unit vector $v$
$$
|r|\le\|[I+(r-1)BU]v\|\le 1+|r-1|\,\|BUv\|.
$$
Consequently **both** singular values $\sigma_1,\sigma_2$ of $B$ are at least $b_s$. This uses the placement of the actual second insertion. At the selected endpoint $r=\exp((1-i)s/2)$, so $b_s\to1/\sqrt2$.

Left and right unitary coordinate rotations diagonalize $B$ by its singular value decomposition. They act by real conformal maps because the block rotations can be given a common scalar phase to have determinant one. The resulting four-by-four representative of $T$ decouples into two $J_1=\operatorname{diag}(1,-1)$ planes. On each of them it is
$$
M_\sigma=q^{-1/2}
\begin{pmatrix}q&0\\-(1-q)\sigma&1\end{pmatrix}.
$$
Writing $M^\sharp=J_1 M^*J_1$, the determinant of $M^\sharp M$ is one and its trace equals $2+4(1-\sigma^2)\sinh^2(s/2)$. Its two eigenvalues are $e^{-d},e^d$ with
$$
d=2\operatorname{arsinh}\left(\sqrt{1-\sigma^2}\sinh(s/2)\right).
$$
The distinct eigenspaces are $J_1$-orthogonal, with positive and negative signs respectively by continuity from $\sigma=0$. Diagonalizing with a $J_1$-orthonormal eigenbasis then puts $M$ between left and right $SU(1,1)$ factors with middle factor $\operatorname{diag}(e^{-d/2},e^{d/2})$. This proves the width formula.

On the two-plane product the middle map acts by $X\mapsto L X L$ for $L=\operatorname{diag}(e^{-d_1/2},e^{-d_2/2})$. The common exponent gives cylinder energy, and the difference gives a spatial rotation generator $J_{\rm rot}$. Indeed at imaginary widths of opposite sign the diagonal entries of $n\in SU(2)$ rotate by opposite phases and the other entries are fixed. Thus
$$
\|\Gamma(T)\|_1
=\operatorname{Tr}\exp\left[-\tfrac12(d_1+d_2)D-\tfrac12(d_1-d_2)J_{\rm rot}\right]
\ge Z\left(\tfrac12(d_1+d_2)\right).
$$
Here rotation eigenvalues occur in opposite pairs at each fixed energy by an $SO(4)$ rotation, and $\cosh x\ge1$. Even when a trace is assigned its extended positive value the inequality holds. This proves the first two estimates in (1).

### Moving the cut

The leading obstruction also persists for the empty transport at **any** other cut of this positive factorization. Write $T=M P$, so the other cycle is $T'=P M$. A real change of frame at the intermediate cut sends $P(0)$ to zero, making $P,M$ fix zero separately. Then $T,T'$ have the form (2) with parameters $B,B'$. Write
$$
M=\begin{pmatrix}A&0\\D_0 C&D_0\end{pmatrix}.
$$
The two derivatives at zero are contractions by the Schwarz lemma, and their product is $qI$. Thus the least expansion of $X\mapsto A X D_0^{-1}$ in operator norm is at least $q$. Testing rank-one matrices gives $\sigma_{\min}(A)/\|D_0\|\ge q$. For a unitary $V$ the contraction property of $M(V)$ now implies $\|(I+C V)v\|\ge q\|v\|$. The same argument holds by continuity for real factors. Since $I+t C V$ cannot be singular on $0\le t\le1$, choosing $V$ to match a highest singular pair with negative sign gives $\|C\|\le1-q$. From $M T'=T M$ we obtain $B'=D_0^{-1} B A-C$, hence
$$
\sigma_{\min}(B')\ge q b_s-(1-q).
$$
This has the same small-$s$ limit.

### Sharpness of the leading width

Scalar frames already approach the geometric optimum. Let $z=\gamma(4\theta/(3\pi))=r_b e^{i\theta}$ and choose
$$
\sqrt2-1<\alpha<1,\qquad
t=\alpha\tan(\theta/2),\qquad
b=\frac{t^2+it}{1+t^2}.
$$
Take $g(X)=X[(1-b)I+bX]^{-1}$ so $U=I$ and $B=bI$. For every point on the arc,
$$
\Re[(1-b)z]=\frac{r_b[\alpha+(1-\alpha)\cos\theta]}{1+t^2}>0,\qquad
\Re[(1-b)(1-z)]>0.
$$
Both inequalities have strictly positive minima on the arc at fixed $\alpha$. Therefore for all sufficiently small $s$ the functions $T_{q^z}(I)$ and $T_{q^{z-1}}(I)$ have scalar modulus below and above one respectively. There is a real $u\in(0,1)$ with $V=T_{q^{z-u}}(I)$ unitary. In fact the logarithm of the modulus is strictly increasing in $u$ because its derivative is $s\Re(1-b)+O(s^2)$ uniformly. This gives a continuous split $T_q=T_{q^u} T_{q^{1-u}}$ into strict forward maps with the second point $T_{q^u}(V)$. At $\theta=0$ it is the original split. At the endpoint $d_j/s\to (1+t^2)^{-1/2}$, which tends to $1/\sqrt2$ as $\alpha\downarrow\sqrt2-1$. This establishes sharpness in the geometry of the estimate. No uniform matrix-element bound follows from it.

## A fixed-rank lower bound requiring no plasma equation of state

Use the established Schur-sector result of [Beem et al., arXiv:1312.5344v3, (3.1), (3.6), §5.3 around (5.56)][schur]. In the $\mathcal N=2$ description of $SU(N)$ $\mathcal N=4$ SYM, the $SU(2)_F$ currents form an affine algebra at level $-(N^2-1)/2$. We use only a Cartan current, and no conjectural identification of the full chiral algebra. The cohomology classes of weight $h$ have Schur representatives with
$$
h=\tfrac12(E+j_1+j_2),\qquad E\le2h,
$$
where $E$ is the four-dimensional scaling dimension. These are vacuum spectrum statements, independent of the choice of antiperiodic thermal fermions.

For modes of this Cartan current, $[J_m,J_n]=k m\delta_{m+n,0}$ with $k\ne0$. All vectors $\prod_{n\ge1} J_{-n}^{m_n}|0\rangle$ with finitely supported multiplicities are linearly independent. At fixed weight, acting by the matching positive modes extracts the chosen coefficient times the nonzero product of the Heisenberg factors and the factorials. The sign of the two-dimensional level does not matter. Each weight space embeds as a vector space into a space of actual states of energy at most $2h$, and distinct weights use disjoint joint quantum numbers. Therefore
$$
Z(s)\ge\prod_{n\ge1}(1-e^{-2sn})^{-1},\qquad
f(s)=\log Z(s)\ge \frac{1}{e^{2s}-1}.
\tag{3}
$$
The Gibbs trace counts all states with positive weight. No signed index is substituted for it.

Convexity and monotonicity of $f$ imply for fixed $s_0>s>0$
$$
-s f'(s)\ \ge\ \frac{s(f(s)-f(s_0))}{s_0-s}.
$$
The limit inferior as $s\downarrow0$ is at least $1/(2s_0)$ for every $s_0>0$. Consequently $-s f'(s)\to\infty$. For any fixed $a<1$, $a>0$, this gives
$$
f(as)-f(s)\ge (1-a)(-s f'(s))\longrightarrow\infty,
$$
which proves the divergence in (1). This argument does not need the stronger usual positive thermal energy-density asymptotic.

## What cancels in the trace

In the frame (2) let $K_B$ generate the lower unipotent matrices with lower-left block $tB$. On the finite-energy domain it satisfies $[D,K_B]=-K_B$. The lower triangular factorization and its action are
$$
T_q=\begin{pmatrix}\sqrt q I&0\\0&I/\sqrt q\end{pmatrix}
       \begin{pmatrix}I&0\\-(1-q)B&I\end{pmatrix},
\qquad
\Gamma(T_q)=q^D\exp[-(1-q)K_B].
\tag{4}
$$
Only the action on energy eigenvectors is meant by the product on the right. The lowering exponential there is a finite sum. In a holomorphic semigroup realization this identity follows by Taylor expansion in $B$ at zero on finite-energy vectors, then continuation along the strict segment $\lambda B$, $0\le\lambda\le1$. No boundedness of the unipotent factor separately is used.

On the ordinary lift the diagonal of (4) is exactly $q^D$, hence $\operatorname{Tr}\Gamma(T_q)=Z(s)$. The cost (1) is entirely absent in this signed trace. More generally let $P_E$ denote the exact eigenspace projector at energy $E$, and for a finite-energy matrix $X$ set $X_m=\sum_E P_{E+m} X P_E$. Directly on the trace diagonal,
$$
\frac{\operatorname{Tr}\Gamma(T_q)X}{Z(s)}
=\sum_{m\in\mathbb Z_{\ge0}}
 \frac{[-(1-q)]^m}{m!}\langle K_B^m X_m\rangle_s
=\sum_{m\in\mathbb Z_{\ge0}}
 \frac{(-1)^m}{m!}\langle\operatorname{ad}_{K_B}^m X_m\rangle_s ,
\tag{5}
$$
where $\langle A\rangle_s=\operatorname{Tr}(q^D A)/Z(s)$. Only nonnegative integer energy shifts contribute, even when the spectrum is not integral. The second equality follows by expanding the commutators and cyclically moving each rightmost $K_B$ past the trace using $K_B q^D=q q^D K_B$. All the sums for this claim are finite. For general bounded $X$ with trace-class transport, (5) still gives an identity with the limit taken over matrices $\mathbf 1_{D\le L}X\mathbf 1_{D\le L}$, in that order.

Thus the normalization cancels exactly for a diagonal test regardless of the singular width. There is no justification here for taking the infinite sum of absolute commutator moments in (5) for the two local insertions. Factoring the transport to leave such a test $X$ can itself require inverse heat evolution. For the specified finite-rank sequence one must retain cancellation and control the actual thermodynamic limit before continuing the flat germ.

## A local obstruction to replacing the phase by a positive state

The empty transport cannot in general be converted into a positive functional even by restricting attention to an arbitrarily small local patch. The following argument needs more than the two-point assumptions of the problem. It uses the usual positive-energy conformal field representation on the cylinder with a unique state of energy zero, local covariance, and vacuum cyclicity in a spacelike separated open region. We spell out the hypotheses to separate the conclusion from a claim about a single scalar matrix element.

Take $B\ne0$ and $\|B\|<1$ in (2). Let
$$
F_B(X)=\operatorname{Tr}[\Gamma(T_q)X]/Z(s),\qquad
\rho(X)=\operatorname{Tr}(q^D X)/Z(s).
$$
Assume the finite-energy vectors carry the conformal Lie algebra action and (4) holds there. Let $\alpha_g$ denote the real connected covering conformal group action. Suppose an open double cone contains a smaller region with a bounded Hermitian bosonic observable $Y$ of nonzero vacuum variance. Then **$F_B$ is not Hermitian on that double cone's algebra**. In fact it is enough to test the Hermitian real and imaginary parts of all small conformal transforms of $Y\alpha_t(Y)$ for $t$ in an arbitrarily short real-time interval about zero. One may take a nontrivial spectral projection of a real local smearing of the cubic whenever the smearing has a self-adjoint affiliated realization and nonzero vacuum variance. This rules out a universal state or positive-channel replacement on those tests. It leaves open bounds that are specific to the prescribed observable, as well as signed representations.

### Energy estimates and analyticity

Here are details justifying the relevant trace manipulations. The lowering operators satisfy
$$
[D,K_C]=-K_C,\qquad [K_I,K_I^\dagger]=2D .
$$
These follow from the block matrices, with the Lie algebra adjoint given by $A\mapsto J A^*J$. On the energy eigenspace $E$,
$$
\|K_I P_E\|^2
=\|K_I^\dagger P_{E-1}\|^2
\le\|K_I P_{E-1}\|^2+2(E-1)
\le E^2\qquad(E\ge1),
$$
where missing eigenspaces are zero and the induction starts with $K_I P_E=0$ below energy one. Compact rotations conjugate $K_I$ to $K_V$ for each $V\in U(2)$. The unit ball of complex two-by-two matrices is the convex hull of unitaries by singular value decomposition. Hence
$$
\|K_C P_E\|\le\|C\| E .
\tag{6}
$$
Raising operators have the corresponding bound at $E+1$. The compact generators obey linear energy bounds as well. For a rank-one partial isometry $V$ put $H_V=[K_V,K_V^\dagger]/2$. It commutes with $D$ and $[H_V,K_V]=-K_V$. In a simultaneous eigenvector, repeatedly lower by $K_V$ to the last nonzero vector. There $2H_V$ has nonnegative expectation by the commutator relation. Thus $H_V\ge0$, and $H_V\le D$ since complementary partial isometries give $H_V+H_{V^\perp}=D$. The matrices $\operatorname{diag}(V^*V,-VV^*)/2$ span the compact Hermitian generators. This proves the stated linear bounds.

Set $a=(1-q)\|B\|$. The $(E,E+m)$ block of (4) has trace norm bounded by
$$
\dim(P_E)\, e^{-sE}\, a^m \binom{E+m}{m},\qquad m=0,1,\ldots ,
$$
by (6). In particular, for sufficiently small $\epsilon>0$,
$$
\|e^{\epsilon D}\Gamma(T_q)e^{\epsilon D}\|_1
\le\frac{Z(s-2\epsilon+\log(1-ae^\epsilon))}{1-ae^\epsilon}<\infty .
\tag{7}
$$
This follows by summing the binomial series, using $a<1-q$. The expression denotes the trace-class matrix on the energy decomposition. Thus (5) also converges absolutely for bounded $X$ when terms with a fixed shift are evaluated on the full thermal spectrum. Its majorant (7) is not uniform in the flat limit.

For a real Lie generator $A$ in a bounded coordinate neighborhood, its representation $dU(A)$ changes energy by at most one with at most three shifts. The bounds above give
$$
\|dU(A)^m P_E\|
\le (C\|A\|)^m (E+1)\cdots(E+m)
$$
for a fixed coordinate norm and constant $C$. One may use the linear operator bound on the energy subspace below $E+j$ at step $j+1$, absorbing the three shifts in $C$. The power series for $U(\exp A)e^{-\epsilon D}$ converges in operator norm near zero by the same binomial summation, first on finite-energy vectors and then on the whole space. This proves real analyticity everywhere by translation. Using (7) to sandwich the trace-class matrix, $g\mapsto F_B(\alpha_g X)$ is real analytic for every bounded $X$, even if $g\mapsto\alpha_g X$ fails to be norm continuous. The same reasoning applies to $\rho$.

### A real orbit forces thermal conformal invariance on that orbit

For $X=X^\dagger$ suppose $F_B(\alpha_g X)$ is real near the identity. It is then real throughout the connected group. For $W=\alpha_g X$ the time orbit $F_B(\alpha_t W)$ has a Fourier expansion with only nonnegative integer frequencies, since the shift $m$ in (5) contributes $e^{imt}$. Reality forces all strictly positive modes to vanish. In particular
$$
0=(1-q)\operatorname{Tr}(q^D K_B W)
=\operatorname{Tr}([q^D,K_B]W).
\tag{8}
$$
These expressions are trace-class pairings and do not require $W$ to preserve any generator domain.

Use (8) also for compact rotations of $W$ and invariance of $q^D$ under these rotations. The compact orbit of $B\ne0$ spans all matrices over $\mathbb C$, since one may multiply it on the left and right by arbitrary unitaries. Consequently (8) holds for every $K_C$, and by taking adjoints it holds for the raising generators as well. Compact generators already commute with $q^D$. Thus all Lie derivatives of $g\mapsto\rho(\alpha_g X)$ vanish at every $g$, by differentiating the density rather than the test. We obtain
$$
\rho(\alpha_g X)=\rho(X)\qquad\text{for all real }g.
\tag{9}
$$

### Shrinking a patch and using detailed balance

For an observable $X$ in a bounded Minkowski patch, real dilations $\delta_u$ shrinking that patch to a point give
$$
\alpha_{\delta_u}(X)\ \longrightarrow\
\langle\Omega,X\Omega\rangle I
\quad\text{weakly as }u\to+\infty .
\tag{10}
$$
One proof uses the time-axis Möbius subgroup. Its boosts $U(\delta_u)$ converge weakly to the vacuum projection. Indeed, up to compact rotations the boost has matrix with diagonal $\cosh(u/2)$ and off-diagonal $\sinh(u/2)$. Its upper-diagonal-lower factorization gives on finite-energy matrix elements
$$
U(\delta_u)=
\exp(-v K_I^\dagger)\,c^{-2D}\,\exp(v K_I),
\qquad c=\cosh(u/2),\quad v=\tanh(u/2).
$$
Only finite lowering series occur on the bra and ket. This matrix-element identity follows initially near $u=0$ from the Lie algebra and the convergent series above, then for real $u$ by real analyticity. The middle factor leaves just energy zero in the limit, and both generators annihilate the vacuum. Density and unitarity give weak convergence. For operators $A,C$ in a fixed region spacelike to the shrinking patch, locality gives
$$
\langle A\Omega,\alpha_{\delta_u}(X) C\Omega\rangle
=\langle C^\dagger A\Omega,U(\delta_u)X\Omega\rangle
$$
for large $u$. Cyclicity and boundedness now give (10). Such a shrinking subgroup is obtained by a fixed real change of frame if the original patch is elsewhere. A trace-class state passes to this limit on uniformly bounded operators.

Apply (9) and (10) to the real and imaginary Hermitian parts of $X=Y\alpha_t(Y)$ for every small $t$. The test and its small transforms lie in the original double cone. If $F_B$ were Hermitian there, it would follow that
$$
\rho(Y\alpha_t(Y))=\langle\Omega,Y\alpha_t(Y)\Omega\rangle
$$
on that time interval. Both sides are continuous boundary values of holomorphic functions for $0<\Im t<s$, as follows directly from boundedness and the positive spectral sums. Reflection of the zero difference and the identity theorem extend equality to all real $t$. The vacuum spectral measure is supported in nonnegative frequencies. The positive Gibbs measure has detailed balance $d\mu(-\omega)=e^{-s\omega}d\mu(\omega)$, as is seen by interchanging the two energy indices. Equality therefore leaves only frequency zero. This contradicts the nonzero variance of $Y$ in the unique vacuum, proving the local obstruction.

## Flat contours without Weyl rescaling

There is a separate geometric obstruction to moving the two points directly on one flat allowable integration contour. Suppose a lift of the contour is a smooth $F:\mathbb R^4\to\mathbb C^4$ with $F(x+e_0)=F(x)+e_0$ and $F(x)-x$ bounded, so the period is one. Suppose the unrescaled pullback of the complex Euclidean metric is [Kontsevich–Segal allowable][ks]. We use only openness and the fact that no nonzero real tangent has squared length in $(-\infty,0]$. Then
$$
(F(x)-F(y))^2\notin(-\infty,0]\qquad(x\ne y).
\tag{11}
$$
Indeed for any complex orthogonal matrix $Q$, $\Re(QF)$ is a local diffeomorphism. Its differential cannot send a nonzero vector to zero, since that would make $Q\,dF$ on this vector purely imaginary. It is proper because $\Re(Q)$ is invertible by the same argument on real Euclidean vectors, and the remaining displacement is bounded. It is therefore a covering of $\mathbb R^4$ and injective. A difference of negative real square could be sent by some $Q$ to a purely imaginary vector by extending a non-isotropic vector to a complex orthonormal basis. This contradicts injectivity. A nonzero null difference could be made of negative real square by an arbitrarily small smooth periodic perturbation of $F$ near one of the two points. They are distinct modulo the period, and the differential of the complex square at that difference is surjective. The perturbation preserves allowability by openness on its compact support modulo the period. This proves (11).

In particular the squared separation cannot follow the required lift through the negative real axis. Equation (11) does not exclude Weyl-rescaled radial contours, deformations outside this class, or an intrinsically signed analytic continuation. The positive result of (5) and the norm loss of (1) concern a different, conformal sewing construction.

[heavy]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/heavy-state-bound.md
[schur]: https://arxiv.org/pdf/1312.5344v3#page=53
[ks]: https://arxiv.org/abs/2105.10161v1
