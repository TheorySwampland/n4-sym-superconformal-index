# Complete scalar-divisor pressure

Date: 2026-10-28. Eighth analytic batch. Status: finite-rank norm comparison for the complete derived scalar-divisor assembly, awaiting independent review. The entry, current report, and prior parity-module note were reread. No numerical study, report edit, or commit was performed.

The complete derived \(E\)-divisor channel has the same quadratic global coefficient pressure as its completed signed sum, uniformly over the scalar radius when the second scalar radius stays below one. The \(g\)-divisor channel has the same pressure under the subexponential scalar regulators specified below. At \(|x_2|=1/4\), taking absolute coefficient norms separately for the two already-completed channels costs at most the rank-independent factor \(7/3\). The channel for \(E=\operatorname{Tr}(X^2Y)\) alone has norm between \(3/5\) and \(5/3\) times that of the signed sum, uniformly over every legal scalar radius.

The result needs no removal of scalar torsion: the derived channels retain both multiplication kernel and cokernel. It applies to the actual macroscopic collision ideal and also directly to the original physical half-space \(a_1>a_3\). It is a quantitative constraint on global coefficient pressure, not a local-window or Gaussian recovery theorem. No new numerical entropy value is established.

## Exact acyclic sector

Use the full relative cohomology \(H_N\) and the actual collision/normal ideal \(M=\mathcal J_N\) of [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md). The choice \(M=H_N\) will also be allowed. The complete odd action \(\delta=-\iota_2\) from [collision-parity-module.md](collision-parity-module.md) has

\[
\delta\Psi_{12}=X,
\quad\delta\Psi_{23}=-Z,
\quad\delta F=2\Psi_{13},
\quad\delta X=\delta Y=\delta Z=\delta\lambda=0,
\qquad\delta^2=0.
\tag{1}
\]

It preserves both derivative orders, shifts the original charge by \(-e_2\), and acts on every coefficient of the generating fields. It is a chain action before cohomology and preserves \(M\).

The companion [scalar-divisor-spectral-bound.md](scalar-divisor-spectral-bound.md) supplies a second global odd action. In the same normalization, its generating-field formulas are

\[
\eta X=\Psi_{12},\quad
\eta Z=-\Psi_{23},\quad
\eta\Psi_{13}=F,\quad
\eta\lambda(z)=Y(0)-Y(z),
\tag{2}
\]

with zero action on \(Y,\Psi_{12},\Psi_{23},F\). The constant-current constraint is preserved because the last expression vanishes at \(z=0\). Directly on the generating fields,

\[
\{Q,\eta\}=-\operatorname{ad}_{Y(0)},
\qquad
\{\delta,\eta\}=h,
\qquad h=n_{\theta_1}+n_{\theta_3}.
\tag{3}
\]

The first operator vanishes on gauge-invariant cochains. For the second, the weights of \(X,Z,\Psi_{12},\Psi_{23}\) are one, those of \(\Psi_{13},F\) are two, and those of \(Y,\lambda\) are zero. This verifies (3) generator by generator. Both operators retain color indices, commute with Levi restriction, and preserve every off-block ideal power. They therefore preserve the actual collision/normal ideal.

Let

\[
M_+=\bigoplus_{h>0}M_h.
\tag{4}
\]

The fine grading is retained in (4), then collapsed to the original four charges when taking its character. The homotopy \(h^{-1}\eta\) is defined degree by degree and proves

\[
H(M_+,\delta)=0.
\tag{5}
\]

Every original charge has only finitely many fine sectors, so no infinite-degree inversion is involved. Put \(K=\ker(\delta|_{M_+})\). The decomposition

\[
m=\frac{\delta\eta m}{h}+\frac{\eta\delta m}{h}
\]

gives a direct sum of finite-graded supervector spaces

\[
M_+=K\oplus\eta K.
\]

The second summand has reversed parity and charge shifted by \(e_2\). Consequently, writing lower-case letters for complete signed characters,

\[
\boxed{m_+(X)=(1-x_2)k(X).}
\tag{6}
\]

This equality keeps all derivative sectors and all original quotient-charge identifications.

## Complete derived divisors

The closed even scalar classes

\[
g=\operatorname{Tr}X^2,
\qquad E=\operatorname{Tr}(X^2Y)
\tag{7}
\]

have weights \(x_1^2\) and \(x_1^2x_2\). They commute with \(\delta\), and their multiplication preserves \(M_+\) and \(K\), since they increase \(h\) by two.

For \(f=g,E\), form the actual two-term derived quotient

\[
\mathbb D_f(K)=
\left[\Pi K\langle\operatorname{wt}f\rangle
\xrightarrow{\ f\ }K\right].
\tag{8}
\]

The notation means that an element of the first copy has its original charge increased by the charge of \(f\); \(\Pi\) reverses parity. The map is therefore odd and charge preserving. Both its homologies are retained:

\[
H_0=K/fK,
\qquad
H_1=\Pi\operatorname{Ann}_K(f)
\langle\operatorname{wt}f\rangle.
\tag{9}
\]

Each homology is annihilated by \(f\) itself. No regularity or reducedness of the scalar module is assumed. Every original charge piece is finite.

Let \(a_N(X)\) and \(d_N(X)\) be the complete Euler characters of \(\mathbb D_E(K)\) and \(\mathbb D_g(K)\), respectively. Then

\[
\boxed{
a_N=(1-x_1^2x_2)k,
\qquad d_N=(1-x_1^2)k,
\qquad m_+=a_N-x_2d_N.
}
\tag{10}
\]

Thus the full scalar-torsion contribution has already been included in the channels. Replacing either derived quotient by its ordinary cokernel would invalidate (10) whenever its multiplication kernel is nonzero.

## Original coefficient norm

For positive radii

\[
\varrho=(r,u,v,w),
\quad 0<r,u,v,w<1,
\quad\frac{ruv}{w}<1,
\tag{11}
\]

define the complete original four-charge coefficient norm

\[
\|F\|_{\varrho}
=\sum_{a\in\mathbb Z^4}|[X^a]F|\,
r^{a_1}u^{a_2}v^{a_3}w^{a_4}.
\tag{12}
\]

These are legal physical radii: the dependent angular radius is \(ruv/w\). For each finite rank, every norm below converges absolutely. Indeed, each involved space is a subspace, quotient, or fixed charge shift of the full classical cohomology, whose ordinary dimension is bounded by the complete free cochain algebra at the strict letter radii (11). The latter product converges because all basic scalar and derivative weights have modulus below one. This also handles negative fourth coordinates without changing the physical completion.

For a monomial \(z\) with positive physical grade and radius \(q<1\), one has

\[
\boxed{
(1-q)\|F\|_{\varrho}
\le\|(1-z)F\|_{\varrho}
\le(1+q)\|F\|_{\varrho}.}
\tag{13}
\]

The upper bound is the triangle inequality. For the lower bound, the inverse geometric series \((1-z)^{-1}=\sum_{j\ge0}z^j\) is coefficientwise well defined in the original positive grading and has norm \((1-q)^{-1}\). Applying it before taking the norm proves the inequality. Multiplication by a monomial has norm exactly its radius times \(\|F\|\).

Applying (13) to (6) and (10) gives the finite-rank estimates

\[
(1-u)\|k\|\le\|m_+\|\le(1+u)\|k\|,
\]
\[
(1-r^2u)\|k\|\le\|a_N\|\le(1+r^2u)\|k\|,
\]
\[
(1-r^2)\|k\|\le\|d_N\|\le(1+r^2)\|k\|.
\tag{14}
\]

All norms in (14) are at the same original radii (11). In particular,

\[
\boxed{
\frac{1-u}{1+u}\|m_+\|_{\varrho}
\le\|a_N\|_{\varrho}
\le\frac{1+u}{1-u}\|m_+\|_{\varrho}.}
\tag{15}
\]

The constants are uniform over every \(0<r<1\), all other legal radii, and gauge rank. The complete \(g\)-divisor channel satisfies

\[
\boxed{
\frac{1-r^2}{1+u}\|m_+\|_{\varrho}
\le\|d_N\|_{\varrho}
\le\frac{1+r^2}{1-u}\|m_+\|_{\varrho}.}
\tag{16}
\]

The scalar inverse cost in (16) is precisely the geometric factor \((1-r^2)^{-1}\); no occupation or cochain dimension majorant replaces a signed channel.

## Quantified completion

The total variation obtained after fully assembling each of the two derived channels obeys a stronger uniform statement:

\[
\boxed{
\|m_+\|_{\varrho}
\le\|a_N\|_{\varrho}+u\|d_N\|_{\varrho}
\le\frac{1+3u}{1-u}\|m_+\|_{\varrho}.}
\tag{17}
\]

The first inequality follows from the completed signed identity (10). The second follows directly from (14): its numerator before the final bound is \(1+u+2r^2u\le1+3u\).

At the radius \(u=1/4\), these constants are explicit:

\[
\boxed{
\frac35\|m_+\|\le\|a_N\|\le\frac53\|m_+\|,
\qquad
\|m_+\|\le\|a_N\|+\frac14\|d_N\|
\le\frac73\|m_+\|.}
\tag{18}
\]

Thus mutual cancellation between the two completed residual arrays cannot create an exponential loss in their complete original coefficient norm. Equation (17) does not take absolute values inside either derived channel, between its kernel and cokernel, or before gauge/cohomological assembly.

## Quadratic global pressure

For any sequence of legal radii, define

\[
\mathcal P_N(F;\varrho_N)
=\frac1{N^2}\log(1+\|F\|_{\varrho_N}).
\tag{19}
\]

If \(u_N\le u_*<1\), (15) and (17) imply

\[
\boxed{
\mathcal P_N(a_N;\varrho_N)-\mathcal P_N(m_+;\varrho_N)
\longrightarrow0,}
\tag{20}
\]

and the same statement holds for the norm \(\|a_N\|+u_N\|d_N\|\). This conclusion needs no restriction on how \(r_N\) approaches one. Its finite-rank logarithmic error is bounded by the logarithm of the corresponding constant in (15) or (17), divided by \(N^2\).

For the \(g\)-divisor channel individually, the sufficient additional condition is

\[
-\log(1-r_N^2)=o(N^2).
\tag{21}
\]

Then (16) gives

\[
\boxed{
\mathcal P_N(d_N;\varrho_N)-\mathcal P_N(m_+;\varrho_N)
\longrightarrow0.}
\tag{22}
\]

The channel \(-x_2d_N\) has the same pressure as well when additionally \(-\log u_N=o(N^2)\), in particular for fixed \(u_N=1/4\).

Both the old regulator \(r_N=e^{-\tau/N^2}\) and the current slow regulator

\[
r_N=e^{-1/\log(N+e)}
\tag{23}
\]

satisfy (21). In the latter case, the extra logarithmic distortion is only \(O(\log\log(N+e))\) before division by \(N^2\). Thus (20)–(22) hold on the actual slow scalar torus used in the small-charge test, with all transverse radii and original charge tails retained.

The fixed-degree divisor condition itself therefore supplies no reduction of the global quadratic coefficient pressure: the complete derived \(E\)-divisor channel has exactly that pressure, and the \(g\)-divisor channel does as well under (21). An upper estimate for either complete channel would still be a substantive estimate; no such new numerical estimate is obtained here.

## Physical asymmetric sector

The construction can be made directly on original charge sectors, avoiding any fine-grading projection in its final norm. Define

\[
M_>=\bigoplus_{a_1>a_3}M_a.
\tag{24}
\]

For a fine weight, the physical relation gives

\[
a_1=n_{\theta_1}+s,
\qquad a_3=n_{\theta_3}+s,
\qquad h=n_{\theta_1}+n_{\theta_3}\ge|a_1-a_3|.
\tag{25}
\]

Thus every fine component of (24) has \(h>0\). The operators \(\delta,\eta\) shift only \(a_2\) and preserve the half-space. Multiplication by \(g,E,O\) increases \(a_1-a_3\) by two, so it preserves this half-space as well. All steps (5)–(22) therefore apply with \(M_+\) replaced by \(M_>\) and \(K\) by its \(\delta\)-kernel.

For \(M=H_N\), the completed character is exactly

\[
m_>(X)=\sum_{a_1>a_3}c_N(a)X^a,
\qquad
\|m_>\|_{\varrho}
=\sum_{a_1>a_3}|c_N(a)|\varrho^a.
\tag{26}
\]

Hence the complete derived \(E\)-divisor channel built from this actual sector has exactly the global pressure of the original asymmetric coefficient array, with the rank-independent constants (15). This is directly applicable to both \((5,3,3,0)\) and \((1,544/3375,544/3375,0)\), whose sufficiently small coefficient windows lie in \(a_1>a_3\). For \(M=\mathcal J_N\), the same statement applies to the actual retained collision contribution in that half-space.

The full regular module \(M/\operatorname{Tor}_S M\) is distinct from its positive-fine sector. Its fine \(h=0\) part lies on \(a_1=a_3\) and is not evaluated by (5). This distinction matters for a global norm. Definition (24) removes that ambiguity when studying the asymmetric physical array. It does not discard that diagonal sector from a claim about the whole index.

## Ordinary residual as a special case

For \(\overline M=M/\operatorname{Tor}_S M\), the earlier regularity theorem makes \(g\) and \(E\) injective. Restricting to either eligible positive sector preserves injectivity.

Both odd actions descend to this quotient. Stability under \(\delta\) follows from \(\delta S=0\). For \(\eta\), if \(S^rh=0\), apply \(\eta\) and multiply by \(S\) to obtain
\(S^{r+1}\eta h=-r(\eta S)S^rh=0\).
Thus the scalar-torsion submodule is \(\eta\)-stable even though \(\eta S\) need not vanish. The fine grading is preserved because \(S\) is homogeneous, so the positive-fine quotient still has the contracting homotopy (3).

The higher homologies in (9) consequently vanish, and

\[
\mathbb D_g(K)\simeq K/gK,
\qquad
\mathbb D_E(K)\simeq K/EK.
\tag{27}
\]

Acyclicity gives \(\delta\overline M_+=K\). The map induced by \(\delta\) identifies the earlier residual

\[
C=\overline M_+/(K\oplus OK)
\cong\Pi(K/gK)\langle e_2\rangle.
\tag{28}
\]

Thus its character is \(-x_2d_N\), and (17) is exactly a norm bound on the completed pair \(K/EK+C\). The complete derived formulation (8) is stronger: it applies to total \(M_+\), before any \(S\)-torsion is discarded, and retains all multiplication-kernel corrections.

## Charge-linear kernel thickness

The even locally nilpotent derivation \(\nabla\) of [collision-parity-module.md](collision-parity-module.md) gives one further quantitative constraint on the higher derived term. It obeys

\[
[\delta,\nabla]=0,\qquad
\nabla E=W,\qquad \nabla W=0,
\qquad W=\operatorname{Tr}X^4-\frac{(\operatorname{Tr}X^2)^2}{N}.
\tag{29}
\]

It preserves the eligible sectors used above. Its polynomial matrix transformations commute with Levi restriction. Replacing an off-block entry by a matrix product leaves at least one off-block factor in every resulting path, so all normal ideal powers remain preserved. Finally, \(\nabla\) lowers the fine \(\theta_2\)-degree by one, raises \(h\) by two, and raises \(a_1-a_3\) by two. Thus it preserves \(M_+\), \(M_>\), and their \(\delta\)-kernels.

Let \(k\in\operatorname{Ann}_K(E)\) have fine \(\theta_2\)-degree \(n_2\). Nonnegative fine degrees give \(\nabla^{n_2+1}k=0\). Differentiating \(Ek=0\) and using (29) yields

\[
E\nabla^rk=-rW\nabla^{r-1}k,
\qquad
E^r\nabla^rk=(-1)^rr!W^rk.
\]

At \(r=n_2+1\), this proves

\[
\boxed{W^{n_2+1}k=0.}
\tag{30}
\]

The higher homology in (9) is shifted by the charge of \(E\). At original charge \(a\), its underlying fine degree therefore has \(n_2+1\le a_2\). Consequently the entire higher homology at that charge is killed by \(W^{a_2}\); it is absent when \(a_2=0\). This is a uniform charge-linear thickness bound, retaining both derivative orders. Since \(W\) has weight \(x_1^4\), its maximal clearing shift is \(4a_2e_1\), which is macroscopic when \(a_2\asymp N^2\). It supplies neither a local-window transfer nor a bound on the number of kernel generators, and hence does not alone improve the quadratic entropy cap.

## Prefix consequence and local limitation

The same identities give a coarse microcanonical constraint on full physical-grade prefixes. For \(\|F\|_{\le L}=\sum_{j(a)\le L}|[X^a]F|\), multiplication by \(1-z\) costs at most two, while its geometric inverse costs at most \(1+\lfloor L/j(z)\rfloor\). The shifts \(x_2,x_1^2,x_1^2x_2\) have physical grades \(2,4,6\). Therefore the three complete arrays in (10) have prefix norms within polynomial factors in \(L\) of one another. Their quadratic prefix pressures agree for \(L=KN^2\).

Neither this prefix statement nor (20) implies equality of local coefficient-window rates. A geometric inverse may transport information over an order-\(N^2\) interval of scalar or electric charge. Finite differences can also erase a locally constant coefficient plateau while leaving its boundary. Likewise, no equality of fully localized Gaussian norms is inferred from these multiplier identities.

The evaluated result is the global, finite-rank comparison (15)–(18). It removes an exponential cancellation ambiguity between the two complete derived-divisor channels. The unresolved problem is the signed pressure inside either complete channel, including its kernel–cokernel cancellation and the original gauge/cohomology signs. No new equality region or interior counterexample follows yet.
