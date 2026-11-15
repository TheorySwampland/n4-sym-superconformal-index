# All-spin continuation by a finite-angle current source

The complete current trace admits a reconstruction in which the second-discontinuity primitive is replaced by a finite angular integral on its logarithmic cover. The formula includes every spin. It preserves the twist-four lightcone boundary term and is uniformly regular as twist approaches four from either side. A strict gap above four is therefore unnecessary for this representation.

A coupling-dependent but rank-uniform \(L^1\) bound on the finite-\(N\) source along these arcs would prove the required planar continuation directly by normal families. This route does not require constructing a local planar trace first. It still requires control of the prescribed transported sheets and the two remaining endpoints of the outer integral.

Two actual current constraints support the criterion. A fixed physical double-stress mixing block converges in this arc norm even when its finite-\(N\) twists approach four from below. The scalar-superprimary current Wilson coefficient has the exact factor \((\Delta-4)(\Delta-2)\), supplying a source zero at the borderline twist. Neither result presently bounds the complete source.

## Complete angular source

Let \(g_N(z,\bar z)\) be the finite-\(N\), vacuum-normalized Euclidean current trace. Subtract the explicit identity and protected stress blocks when using the formula below: their twist-zero and twist-two lightcone distributions are to be retained separately with their already determined causal transforms. One may also separate the finite spin-four double-stress block, provided its exact finite-\(N\) mixing block is retained before taking the limit. No infinite set of omitted spin values is introduced.

For the remaining local germ, put \(p=z\bar z\) and

\[
\Psi_p(w)=(w-p/w)g_N(w,p/w).
\]

Use the zero-cutoff version of [the complete angular projector](kms-angular-projection.md):

\[
A_0(p,z)=\frac1{2\pi i}\oint_{|w|=R}
\Psi_p(w)\frac{z}{w(w-z)}\,dw,
\qquad |p|/r_0<R<r_0,\quad |z|<R.
\tag{1}
\]

Initially \(r_0<1\) lies within the local OPE domain. The Cauchy kernel selects all nonnegative even spins. Define the complete source

\[
\boxed{
\mathcal B_N(p,z):=p\partial_zA_0(p,z)
=\frac{p}{2\pi i}\oint
\frac{(w-p/w)g_N(w,p/w)}{(w-z)^2}\,dw.}
\tag{2}
\]

The derivative holds \(p\) fixed. The last equality uses
\(\partial_z[z/(w(w-z))]=(w-z)^{-2}\).

If the trace germ is expanded in conformal-primary thermal coefficients, (2) gives

\[
\mathcal B_N(p,z)
=\sum_{\Delta,J\ {m even}}
(J+1)T_{N;\Delta,J}\,
p^{(\Delta-J-4)/2}z^J.
\tag{3}
\]

Equation (2), rather than any decomposition into fixed-twist families, defines the source. Moving trajectories, finite-rank mixing, and cancellations among families are retained. A higher spin cutoff can be used, but then its omitted infinite dimension sector needs a separate estimate; choosing zero avoids that issue.

## Finite-angle replacement of the primitive

Write \(a=(\tau-4)/2\), where \(\tau=\Delta-J\). For a monomial \(A_0=T p^{a-1}z^{J+1}\), the primitive of the two half-turn branches is

\[
\frac{\sin\pi a}{a}\,Tq^az^{J+1}.
\tag{4}
\]

Instead of estimating two radial integrals separately, parametrize the finite arc

\[
p=q e^{i\theta},\qquad -\pi\leq\theta\leq\pi,
\tag{5}
\]

on the logarithmic cover. The endpoints are the lower and upper half-turn values at the same geometric point \(-q\). Then

\[
\frac1{2i}\int_{(5)}A_0(p,z)\,dp
=\frac12\int_{-\pi}^{\pi}pA_0(p,z)\,d\theta,
\tag{6}
\]

and \(\tfrac12\int_{-\pi}^{\pi}e^{ia\theta}d\theta=\sin(\pi a)/a\). In particular, the multiplier is entire at \(a=0\), with value \(\pi\).

For \(\operatorname{Re}a>0\), contour deformation proves equality with the original difference of primitives starting at zero: the shrinking inner arc vanishes. For \(a=0\), that inner endpoint cannot be discarded. Formula (6) retains exactly its nonzero lightcone contribution. Equivalently, first multiply by \(p^\varepsilon\), establish the equality in the integrable region, and analytically continue the block weight to \(\varepsilon=0\). This regularizes an auxiliary distributional transform; it does not redefine the physical current or its normalization.

Logarithmic blocks are included by differentiating in \(a\). Their \(\log p\) is evaluated with the continuous logarithm along (5). In particular, replacing the values on the arc by a single principal branch would give an incorrect answer.

## Exact all-spin retarded formula

Put

\[
q(u,t)=4u^2t(1-t),\qquad z(u,t)=2iut,
\qquad 0<t<1.
\]

The reconstructed remainder of the positive-time integrated retarded current is

\[
\boxed{
R_N^{\rm rem}(u)
=-\frac{2\pi u}{3}
\int_0^1dt\int_{-\pi}^{\pi}d\theta\,
\mathcal B_N\bigl(q(u,t)e^{i\theta},z(u,t)\bigr).}
\tag{7}
\]

The factor \(1/3\) is the exact current-trace reduction. The branch is anchored at small positive real \(u\) in the original local germ. Use \(\log q=\log4+2\log u+\log[t(1-t)]\), with the right-half-plane logarithm of \(u\), and then add \(i\theta\). The projected trace and its angular contour are transported continuously from that germ. For the target tube the \(u\)-path is the one obtained from the fixed Wightman corridor by \(u=z_{\rm W}-i/2\). The finite arc in (5) is exactly the difference of the prescribed lower and upper half-turn branches, not a choice of a new sheet.

For completeness, the block check supplies an analytic proof of the constants. Inserting (3) into (7) gives

\[
-\frac{4\pi}{3}(J+1)i^J2^{J+2a}
\frac{\sin\pi a}{a}
B(J+a+1,a+1)\,T\,u^{J+2a+1}.
\]

Using \(\Gamma(a+1)=a\Gamma(a)\) and \(\tau=2a+4\), this is precisely

\[
\frac13T W_{J+\tau,J}u^{J+\tau-3}.
\tag{8}
\]

The outer beta integral is ordinary integrable for \(\operatorname{Re}\tau>2\), not just for \(\tau>4\). At \(\tau=4\), (8) has the exact nonzero value derived in [the twist-gap note](current-twist-gap.md). Pure higher even-twist powers can have zero angular average, while logarithmic derivatives survive; thus the formula retains the resonant mechanism required by the classical benchmark.

The identity and protected stress lie at or below the remaining beta endpoint and must be added with their distributional transforms. They are not recovered by setting an identically zero angular average into a divergent outer integral. At an interacting simple \(\mathcal N=4\) point, every long superprimary has twist strictly above two, and superdescendants cannot lower that twist. The protected thermal exceptions are the explicit blocks already separated. This is an actual representation-theoretic reason that (7) is adapted to the current, rather than a new assumption of a string-scale gap.

Agreement with the complete physical germ requires the local OPE and its initial summation to be justified at finite \(N\), as in the earlier reconstruction. No termwise passage to the planar limit is used in the criterion next.

## Finite-\(N\) source criterion for the planar continuation

Fix a common retarded domain \(D\) in the right half-plane containing the translated upper part of one permitted \(\Omega_\epsilon\), together with a connected neighborhood of the initial positive-time germ. Suppose, for every fixed finite \(\lambda\) in the strong tail:

* The transported finite-\(N\) sources in (7) exist on \(D\) and are holomorphic in \(u\) for almost every \((t,\theta)\), with the stated initial-germ and sheet identification.
* For each \(K\Subset D\), there is an integrable majorant, independent of sufficiently large \(N\),
    \[
    \sup_{u\in K}
    |\mathcal B_{N,\lambda}(q(u,t)e^{i\theta},z(u,t))|
    \leq H_{K,\lambda}(t,\theta),
    \qquad H_{K,\lambda}\in L^1.
    \tag{9}
    \]
* The explicitly separated finite blocks have locally bounded continuations and the boundary identities required for the finite-\(N\) KMS gluing.

Then (7) gives a locally bounded family of retarded continuations on \(D\). The exact KMS identity glues them to the corresponding \(C_{N,\lambda}\) on the Wightman domain. The stipulated locally uniform physical-strip planar limit identifies every normal-family subsequential limit, by the identity theorem, with one and the same extension of \(C_\lambda\). Hence this criterion proves the target conclusion whenever its common domain contains the requested tube.

In particular, no convergence of \(g_N\) or \(\mathcal B_N\) as local planar functions is required. Uniform domination of the integrated sources and the known integrated strip limit suffice. The norms \(\|H_{K,\lambda}\|_1\) may diverge arbitrarily as \(\lambda\to\infty\), as the proposition allows.

The exact stronger condition removed by (7) is separate absolute integrability of the two radial primitives \(\partial_zA_0\sim p^{a-1}\) near \(p=0\). That estimate costs \(1/a\) and excludes \(a=0\). The arc uses \(\mathcal B=p\partial_zA_0\sim p^a\), retains the finite \(\sin(\pi a)/a\), and has no independent inner radial endpoint. Only \(t\to0,1\) remain. For example,

\[
|\mathcal B_{N,\lambda}|\leq
C_{K,\lambda}t^{-b_\lambda}(1-t)^{-c_\lambda}
(\text{an integrable remainder}),
\qquad b_\lambda,c_\lambda<1,
\tag{10}
\]

would suffice, with the powers uniform in \(N\). They need not have a coupling-independent strict margin. Deteriorating endpoint exponents can increase the norm without shrinking \(D\). This distinguishes the common geometric domain actually requested from an unnecessary uniform Hölder exponent.

## Actual near-four mixing block in the arc norm

The trace selection from [current twist gap](current-twist-gap.md) gives, in a fixed physical twist-four double-trace block,

\[
f_N^{\rm tr}=N^{-2}f_2+O(N^{-4}),
\qquad B_N=N^2b_{-2}+b_0+O(N^{-2}),
\]

\[
\mathsf D_N=(J+4)\mathbf1+N^{-2}\Gamma+O(N^{-4}).
\]

Its contribution to the complete source has the form

\[
(J+1)z^J B_N p^{M_N}f_N^{\rm tr},
\qquad M_N=\Gamma/(2N^2)+O(N^{-4}).
\tag{11}
\]

On the arc, \(|\operatorname{Im}\log p|\) is bounded on every \(u\)-compact, while its real part differs from \(\log[t(1-t)]\) by a bounded quantity. The elementary identity \(e^X-1=\int_0^1e^{sX}Xds\) gives, for any fixed \(0<\eta<1\) and sufficiently large \(N\),

\[
\boxed{
\|p^{M_N}-\mathbf1\|
\leq C_KN^{-2}
\bigl(1+|\log[t(1-t)]|\bigr)
[t(1-t)]^{-\eta}.}
\tag{12}
\]

This is integrable in \((t,\theta)\). It proves convergence of the whole block in the arc \(L^1\) norm, uniformly on \(u\)-compacts, at order \(N^{-2}\). Eigenvalues of \(\Gamma\) may have either sign: no finite-\(N\) gap above four is needed.

Only the \(J=4\) factorized double-stress direction has \(b_{-2}\neq0\). Its limit is the finite \(u^5\) term. Every other fixed twist-four block has vanishing planar source in this norm. Thus endpoint/planar interchange is now established within each such block under its local genus expansion, rather than merely pointwise at \(p\neq0\). Summing unbounded spin and dimension still needs the source tightness in (9).

## Exact scalar-superprimary source zero

There is also a source zero fixed by supersymmetry, independent of thermal supersymmetry. Choose the \(\mathcal N=1\) flavor-current multiplet associated with the specified generator, whose fourth SU(4) weight is zero. In canonical free notation its real scalar bottom is

\[
L^T=\sum_{a,i}t_i:Z_i^{a\dagger}Z_i^a:,
\qquad(t_1,t_2,t_3)=(1/2,-1/2,0).
\]

Set \(\ell=L^T/\sqrt{C_J}\), using the same normalization as \(j_\mu\). The exact protected normalization is \(\langle\ell(x)\ell(0)\rangle=1/[12(x^2)^2]\), consistent with \(C_J=12C_L\).

Let \(\mathcal O\) be a scalar superconformal primary and define its vacuum scalar-bottom Wilson coefficient by

\[
\ell(x)\ell(0)\supset
c_{\ell\ell\mathcal O}(x^2)^{(\Delta-4)/2}\mathcal O(0).
\tag{13}
\]

To extract this coefficient, use the normalized superprimary bra at radial infinity and the vacuum ket. Superprimary annihilation by \(S,\bar S,K\), together with radial adjoints, implies that the bra is annihilated by \(Q,\bar Q,P\); the vacuum ket is annihilated by the same generators. The resulting matrix element is translation invariant and obeys the unbroken current-multiplet Ward relation at separated points. It follows that the current coefficient is obtained by

\[
\langle\mathcal O|j_\mu(x)j_\nu(0)|0\rangle
=(\delta_{\mu\nu}\partial^2-\partial_\mu\partial_\nu)
\langle\mathcal O|\ell(x)\ell(0)|0\rangle.
\tag{14}
\]

This use of supersymmetry concerns a vacuum Wilson coefficient. The ordinary thermal mean is multiplied in only afterward. The conserved-current super-OPE constraints are discussed in [Fortin–Intriligator–Stergiou, Section 4](https://arxiv.org/abs/1107.1721).

Acting on \(r^{\Delta-4}\) gives the exact scalar tensor and trace coefficients

\[
\boxed{
a_{JJ\mathcal O}=(\Delta-4)(\Delta-3)c_{\ell\ell\mathcal O},
\qquad
t_{JJ\mathcal O}=3(\Delta-4)(\Delta-2)c_{\ell\ell\mathcal O}.}
\tag{15}
\]

The first coefficient is defined in the scalar-current tensor convention of [current OPE](current-ope.md); the full differentiated tensor is regular even when that convention is singular at \(\Delta=3\). Multiplication by \(b_\mathcal O\beta^{-\Delta}\) produces the thermal coefficient. The identity gives \(a_{JJ}=12c_{\ell\ell}=1\). As one algebraic consistency check, \(t_{JJ}/a_{JJ}=3(\Delta-2)/(\Delta-3)\); the free Konishi scalar-bottom thermal product is \(c_{\ell\ell K}b_K=\pi^2/18\), so \(\Delta_K=2+\gamma_K\) gives \(T_K=-(\pi^2/3)\gamma_K+\cdots=-\lambda/4+\cdots\), matching [current modular remainder](current-modular-remainder.md).

For \(\Delta=4+\varepsilon\), the traced scalar source therefore contains an explicit factor \(\varepsilon\). If \(c_{\ell\ell\mathcal O}b_\mathcal O\) has a controlled norm near this point, a distribution of exact dimensions accumulating at four is naturally controlled with the weight \(|\varepsilon|\), rather than by an unweighted bound divided by \(|\varepsilon|\). Thermal enhancement or a singular choice of mixing basis can still obstruct that norm. Equation (15) alone does not bound it.

A representation-theoretic extension is available under the standard unique component reconstruction for two stress multiplets and one long multiplet, as organized by [the stress-multiplet Ward construction](https://arxiv.org/html/1504.07904) and [the superblock decomposition](https://arxiv.org/html/1612.02363). Its component couplings are determined by the bottom OPE coefficient and universal component functions. At superprimary twist four, the generalized-free bottom coefficient is nonzero at every allowed even spin, while the full traced twist-four source vector vanishes. This is an interior long representation, so an analytic orthonormal component basis has no shortening pole. Under this reconstruction, each twist-preserving component function has a local factor \(\tau_{\rm super}-4\). This is a kinematic reduction to pursue for the complete source, not an established uniform bound on all component functions or thermal coefficients. It does not cover a twist-raising descendant whose conformal twist reaches four through shortening of a superprimary at twist two, and no whole-multiplet decoupling is asserted.

The zero does not discard the finite double-stress contribution. In a mixing block with \(\mathsf\tau_N=4\mathbf1+\Gamma/N^2+\cdots\), its operator factor can act on the bottom source while the thermal output has size \(N^2\). The product can tend to a nonzero \(b_{-2}K_0\Gamma f_{\rm bottom,0}\), with the component map \(K_0\) kept in its correct order. This is compatible with the finite term in (11)–(12); setting the dimension equal to four before pairing would lose it.

## Weaker spectral alternative and its quantifier

Equation (7) changes the useful spectral threshold from four to two. A source-weighted sum in a near-two band can be controlled, for example, by a bound proportional to

\[
\sum_{\mathcal O}\frac{\text{appropriate complete-source norm of }\mathcal O}{\tau_\mathcal O-2},
\tag{16}
\]

because \(\int_0^1(1-t)^{(\tau-4)/2}dt=2/(\tau-2)\). Formula (16) is not inferred from unsigned vacuum OPE data; it only identifies the possible remaining endpoint weight. Direct control of (9) can retain cancellations that (16) discards.

This weaker threshold admits a legitimate use of full-spectrum Nachtmann monotonicity. At finite \(N\), choose a Hermitian component of the protected scalar \(\mathcal O_2\). Its reflection-positive self-OPE sees every singlet long superprimary that can contribute to the current multiplet. [The generalized Nachtmann theorem](https://arxiv.org/abs/2002.12390) bounds the full minimal even-spin twist monotonically, without subtracting double traces. A positive lower margin above two at spin four controls the superprimary spins \(J\geq4\); the spin-zero and spin-two long sectors can be treated by their separate lowest dimensions. Superdescendants cannot decrease twist.

With a discrete finite-\(N\) sphere spectrum and no conserved spin-four current, those minima at finite rank are strictly above their long unitarity thresholds. What is not automatic is retention of a positive margin as \(N\to\infty\), or the source-weighted alternative (16). One must apply the positivity argument before that limit: the strictly disconnected planar scalar four-point function loses single-trace residues suppressed by \(1/N\), so it cannot by itself bound those invisible states.

For the target it would suffice to retain a positive \(\delta_\lambda\) at each fixed finite coupling, with the required source norm, on the same arc geometry. It is unnecessary to prove a common \(\delta>0\) for all large couplings. Similarly, no global single-trace gap above four is a prerequisite of this route. A bound on the complete finite-\(N\) arc source is the direct requirement.

## Remaining input

The finite-angle representation is an exact reconstruction of the initial current germ, with all spins and the twist-four distribution retained. Its rank-uniform source criterion would transfer directly to the given planar observable. Fixed mixing blocks and the exact scalar Ward factor show that approaching twist four is not, by itself, an obstruction to that criterion.

The unresolved work is to prove (9), or a weaker uniformly integrable form with equivalent normal-family control, for the complete transported finite-\(N\) trace. It must control escaped spin/dimension weight and the two outer endpoints while retaining the selected branch. The earlier principal-branch KMS bounds do not automatically do so. The holomorphy proposition remains undecided; these derivations have not received a separately commissioned independent review.
