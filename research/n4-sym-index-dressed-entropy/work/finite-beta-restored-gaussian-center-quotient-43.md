# Restored Gaussian source and the central quotient

Date: 2026-10-25. Batch 43. Restoring the complete finite Gaussian head removes the extra global \(SU(N)\) trace-sheet requirement from the unrestricted-\(U(N)\) route to the full physical index. At every positive physical regulator the two full indices differ by one explicit nonzero abelian factor. This statement does not identify their conditional integrals at a fixed source.

For a first-mode head, the source angle can also be integrated exactly. The full \(SU(N)\) index becomes a one-dimensional Gaussian integral of the same unrestricted conditional circle used by the [large real-source anchor](finite-beta-large-real-source-anchor-42.md). Its contour can be rotated to the positive real source axis in the physical collar. Thus no separate global conditional \(SU(N)\) theorem is necessary for this route. Continuation of the conditional asymptotic, outer stationarity, and the signed complementary outer integral remain unresolved requirements.

The formulas below retain the Cartan, scalar determinant, and pair-diagonal factors. They are analytic deductions with no new numerical calculation; separate independent review remains pending.

## Physical normalization

Use the same parameters as the anchor:

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
q_\delta=e^{2\pi i/5-\delta},\qquad
v_\delta=p\,e^{4\pi i/5+\delta/2},
\qquad \delta_N=\frac{\beta}{N^2}.
\tag{1}
\]

Write \(q=q_\delta\), \(v=v_\delta\), and

\[
c_m=\frac{1-q^m}{m}
\left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right],
\qquad
a_m=\frac{q^m}{m}+c_m,
\qquad C=\sum_{m\ge1}c_m.
\tag{2}
\]

All \(c_m\) already contain the factor \(1/m\). At \(0<\delta<\beta\), both sums in \(\sum a_m\) converge absolutely. The exact one-slot Cartan factor is

\[
\boxed{\quad
\kappa_\delta
=\exp\!\left(\sum_{m\ge1}a_m\right)
=\frac{e^C}{1-q}
=(p;p)_\infty^2
\Gamma(q;p,p)\Gamma(v;p,p)^2.
\quad}
\tag{3}
\]

The last equality is the physical gamma-product normalization, using \(qv^2=p^2\); it is also recorded in the [complete pair representation](finite-beta-cyclotomic-color-duality-obstruction-30.md). Let \(dU,dV\) be probability Haar measures on \(U(N),SU(N)\), and put \(P_m(U)=\operatorname{Tr}U^m\). The two full integrals are

\[
\begin{aligned}
I_N^U
&=\int_{U(N)}
\exp\!\left(\sum_{m\ge1}a_mP_mP_{-m}\right)dU,\\
I_N^{SU}
&=\int_{SU(N)}
\exp\!\left(\sum_{m\ge1}a_m(P_mP_{-m}-1)\right)dV.
\end{aligned}
\tag{4}
\]

Every \(P_mP_{-m}\) is invariant under a common rotation of all eigenvalues. The quotient
\((S^1\times SU(N))/\mathbb Z_N\simeq U(N)\), with probability Haar measures, therefore gives

\[
\boxed{\qquad I_N^{SU}=\kappa_\delta^{-1}I_N^U.\qquad}
\tag{5}
\]

There is no additional \(N\) in (5). The finite covering multiplicity is already included in the pushforward of normalized Haar measure.

For completeness, the unordered physical pair weight is

\[
G_\delta(x)=
\frac{\Gamma(qx;p,p)\Gamma(q/x;p,p)
\Gamma(vx;p,p)^2\Gamma(v/x;p,p)^2}
{\Gamma(x;p,p)\Gamma(1/x;p,p)}.
\tag{6}
\]

With \(d\theta/(2\pi)\) on each torus coordinate, (4) is equivalently the pair-only integral with Cartan power \(\kappa_\delta^N\) for \(U(N)\), and \(\kappa_\delta^{N-1}\) for \(SU(N)\), in both cases with \(1/N!\). The normalized pair-only torus integrals agree. The extra power of \(\kappa_\delta\), rather than a different pair integral, is the full-group difference.

## Exact finite-head restoration

Fix \(M<\infty\), independently of \(N\), and retain every higher physical mode. Define

\[
\begin{aligned}
Z^U_{N,M}(u,w)
=\int_{U(N)}\exp\bigg\{&
\sum_{m\ge1}\frac{q^m}{m}P_mP_{-m}
+\sum_{m>M}c_mP_mP_{-m}\\
&+N\sum_{m\le M}(u_mP_m+w_mP_{-m})
\bigg\}\,dU.
\end{aligned}
\tag{7}
\]

Choose arbitrary fixed \(d_m\ne0\), and define the normalized Gaussian functional

\[
\mathcal G_{N,M}[F]
=\left(\frac{N^2}{\pi}\right)^M
\int_{\mathbb C^M}
e^{-N^2\sum_{m\le M}|h_m|^2}
F\!\left(
u_m=\frac{c_m}{d_m}h_m,\,
w_m=d_m\overline h_m
\right)\prod_{m\le M}d^2h_m.
\tag{8}
\]

The elementary identity for each mode is

\[
\frac{N^2}{\pi}\int_{\mathbb C}e^{-N^2|h|^2}
e^{N[(c/d)hA+d\overline hB]}\,d^2h
=e^{cAB}.
\tag{9}
\]

It holds for arbitrary complex \(A,B,c\), including \(c=0\); this choice of coordinates requires no square-root branch or division by \(c\). At fixed \(N,\delta>0\), the compact gauge density has finite variation and \(|P_{\pm m}|\le N\). Thus the joint absolute integrand is bounded by a finite constant times a Gaussian with a linear exponential factor. Ordinary Fubini proves

\[
\boxed{\qquad
I_N^{SU}
=\kappa_\delta^{-1}\,
\mathcal G_{N,M}[Z^U_{N,M}].
\qquad}
\tag{10}
\]

The coefficients and regulator in every term of (7)–(10) are the same. A finite head is exposed, and its complete complement remains inside the pair product. The exact identity requires no all-mode stationary recentering.

To match the determinant normalization used by batch 42, put

\[
\begin{aligned}
\mathcal J^U_{N,M}(u,w)
=\frac1{N!}\int_{\mathbb T^N}
&\det\!\left[\frac1{1-qz_i/z_j}\right]\\
&\times\exp\!\left[
\sum_{m>M}c_mP_mP_{-m}
+N\sum_{m\le M}(u_mP_m+w_mP_{-m})
\right]\prod_i\frac{dz_i}{2\pi iz_i}.
\end{aligned}
\tag{11}
\]

The Cauchy identity gives, exactly,

\[
Z^U_{N,M}=q^{-N(N-1)/2}\mathcal J^U_{N,M}.
\tag{12}
\]

Indeed, the determinant is \(q^{N(N-1)/2}\) times the Haar Vandermonde pair product divided by \(\prod_{i,j}(1-qz_i/z_j)\). Its diagonal already contains \((1-q)^{-N}\). The retained regular exponent in (11) contains

\[
\sum_{m>M}c_mP_mP_{-m}
=N C_{>M}
+\sum_{i<j}\sum_{m>M}c_m
\left[(z_i/z_j)^m+(z_j/z_i)^m\right],
\quad C_{>M}=\sum_{m>M}c_m.
\tag{13}
\]

Thus \(e^{NC_{>M}}\), the pair-diagonal multiplier, must remain in the conditional integral. For \(M=1,u_1=w_1=g\), (11) is precisely \(\mathcal J_{N,g}(\mathbb T)\) of the large-source note, including its \(e^{Nh_\delta}\).

Combining these normalizations yields the useful full identity

\[
\boxed{\qquad
I_N^{SU}
=\kappa_{\delta_N}^{-1}
q_{\delta_N}^{-N(N-1)/2}
\mathcal G_{N,M}[\mathcal J^U_{N,M}].
\qquad}
\tag{14}
\]

An alternative pair-only check makes the head diagonal explicit. Define
\(C_{\le M}=\sum_{m\le M}c_m\) and
\[
G_\delta^{>M}(x)
=G_\delta(x)
\exp\!\left[-\sum_{m\le M}c_m(x^m+x^{-m})\right].
\]
Then

\[
\begin{aligned}
I_N^{SU}
=\kappa_\delta^{N-1}e^{-NC_{\le M}}\,
\mathcal G_{N,M}\bigg[
\frac1{N!}\int_{\mathbb T^N}
\prod_{i<j}G_\delta^{>M}(z_i/z_j)\\
\times e^{N\sum_{m\le M}(u_mP_m+w_mP_{-m})}
\prod_i\frac{dz_i}{2\pi iz_i}
\bigg].
\end{aligned}
\tag{15}
\]

Gaussian restoration produces \(e^{NC_{\le M}}\) in addition to the removed pair interaction; the explicit factor in (15) cancels it. Formulas (14) and (15) are identical conventions, not two possible normalizations.

## Why fixed sources do not give the same identity

At fixed \(u,w\), the head in (7) is not invariant under common eigenvalue rotation. Hence replacing its \(U(N)\) integral by a conditional \(SU(N)\) integral is invalid. The exact group decomposition instead says

\[
Z^U_{N,M}(u,w)
=\int_0^{2\pi}
Z^{SU,\mathrm{raw}}_{N,M}
\left(e^{im\alpha}u_m,e^{-im\alpha}w_m\right)
\frac{d\alpha}{2\pi},
\tag{16}
\]

where the raw \(SU(N)\) integral uses exactly the exponent in (7), with no adjoint \(-1\) subtraction. This is an average over source orientations, not a value at one orientation. A fixed-source \(SU(N)\) integral can retain total charges divisible by \(N\); the \(U(N)\) average retains only zero total charge.

The Gaussian measure in (8) is invariant under \(h_m\mapsto e^{im\alpha}h_m\). Integrating (16) against the complete head therefore makes its \(\alpha\)-integral equal to one and restores (10). Equivalently, the full joint density is invariant under

\[
z_i\mapsto e^{i\alpha}z_i,\qquad
u_m\mapsto e^{-im\alpha}u_m,\qquad
w_m\mapsto e^{im\alpha}w_m.
\tag{17}
\]

The determinant-one slice intersects each such orbit \(N\) times. Any local saddle decomposition must account for this finite covering consistently; no additional multiplicity can be appended to the exact scalar factor (5).

## Exact radial quotient for one head mode

For \(M=1\), unrestricted common-rotation invariance has a stronger consequence. The entire fixed-rank conditional function satisfies

\[
\mathcal J^U_{N,1}(u,w)=F_N(uw),
\qquad
\mathcal J_{N,g}(\mathbb T)=F_N(g^2),
\tag{18}
\]

for an entire \(F_N\). To see this, expand the source exponential. Rotation kills every \(u^kw^\ell\) coefficient with \(k\ne\ell\). The remaining series is entire in \(uw\): its absolute coefficients are bounded by a fixed finite gauge-variation constant times \(N^{4k}/(k!)^2\).

Since \(u w=c_1|h|^2\) on the original Gaussian cycle, polar integration in (8) is exact:

\[
\mathcal G_{N,1}[\mathcal J^U_{N,1}]
=N^2\int_0^\infty e^{-N^2y}F_N(c_1y)\,dy.
\tag{19}
\]

If \(c_1\ne0\), choose either square root consistently and use the ray from zero to infinity in that direction. With \(g=\sqrt{c_1y}\), (14) becomes

\[
\boxed{\quad
I_N^{SU}
=\kappa_{\delta_N}^{-1}
q_{\delta_N}^{-N(N-1)/2}
\frac{2N^2}{c_1}
\int_{\sqrt{c_1}\mathbb R_+}
g\,e^{-N^2g^2/c_1}
\mathcal J_{N,g}(\mathbb T)\,dg.
\quad}
\tag{20}
\]

Choosing the opposite square root gives the same integral, because the conditional function is even in \(g\).

At fixed \(N,\delta>0\), the original compact gauge integral gives

\[
|\mathcal J_{N,g}(\mathbb T)|
\le K_{N,\delta}e^{2N^2|g|},
\qquad K_{N,\delta}<\infty.
\tag{21}
\]

If \(\operatorname{Re}c_1>0\), the sector between the principal ray \(\sqrt{c_1}\mathbb R_+\) and \(\mathbb R_+\) has
\(\operatorname{Re}(g^2/c_1)\ge\eta|g|^2\) for some \(\eta>0\). The integrand in (20) is entire, the large connecting arc vanishes by (21), and the small arc at zero vanishes because of its \(g\,dg\) factor. Therefore

\[
\boxed{\quad
I_N^{SU}
=\kappa_{\delta_N}^{-1}
q_{\delta_N}^{-N(N-1)/2}
\frac{2N^2}{c_1}
\int_0^\infty
g\,e^{-N^2g^2/c_1}
\mathcal J_{N,g}(\mathbb T)\,dg.
\quad}
\tag{22}
\]

The previously established [physical head collar](finite-beta-physical-head-domain-32.md) has \(\operatorname{Re}c_1>0\) and contains every \(\delta_N\) for \(N\ge2\). Thus (22) applies to the physical sequence. It is an exact finite-rank contour rotation of the full conditional function; no saddle approximation, logarithm branch, or zero-free continuation is used to justify it.

The square variable \(y\) in (19) also handles the endpoint \(g=0\) without a coordinate singularity. For a limiting conditional pressure \(p(g)\), wherever it and its derivative are justified, the radial saddle equation away from zero is

\[
\frac{d}{dg}\left[p(g)-\frac{g^2}{c_1}\right]
=2\mu_1(g)-\frac{2g}{c_1}
=-\frac{2R(g)}{c_1},
\qquad R(g)=g-c_1\mu_1(g).
\tag{23}
\]

The prefactor \(g\) in (22) is an amplitude, not part of this leading \(N^2\) stationarity equation.

## Rotation mode at a stationary source

The odd zero mode of the restored model is already removed by the radial quotient. Its relation to the batch-41 trace calculation can nevertheless be stated exactly.

Write the first-mode potential as \(2g\cos\theta+2h\sin\theta\), so \(u=g-ih,w=g+ih\) and the Gaussian penalty is \((g^2+h^2)/c_1\). The joint symmetry (17) is

\[
\theta_i\mapsto\theta_i+\alpha,\qquad
(g,h)\mapsto
(g\cos\alpha-h\sin\alpha,\,
g\sin\alpha+h\cos\alpha).
\tag{24}
\]

At an even conditional equilibrium, use the notation of the [odd Ward identity](finite-beta-terminal-odd-ward-41.md). Let \(H_{\rm o}\) be its invertible odd conditional Hessian, \(s\) the sine moment covector, \(t\) the angular trace covector, and \(y_{\rm tr}\) the infinitesimal translated density. The Ward formulas are

\[
H_{\rm o}y_{\rm tr}=2gs,\qquad
t^Ty_{\rm tr}=1,\qquad s^Ty_{\rm tr}=\mu_1.
\tag{25}
\]

The combined odd/source Hessian of the negative action is

\[
B_{\rm o}=
\begin{pmatrix}
H_{\rm o}&-2s\\
-2s^T&2/c_1
\end{pmatrix},
\qquad
B_{\rm o}\binom{y_{\rm tr}}g
=\binom0{2R/c_1}.
\tag{26}
\]

At a nonzero root \(R=0\), the unrestricted sine Schur coefficient vanishes:

\[
S_{\rm o}^{\rm free}
=\frac2{c_1}-4s^TH_{\rm o}^{-1}s
=\frac{2R}{c_1g}=0.
\tag{27}
\]

This is the exact restored rotation symmetry. Since \(H_{\rm o}\) is invertible, (26) also proves
\(\ker B_{\rm o}=\operatorname{span}\{(y_{\rm tr},g)\}\). A full stationary point is consequently a critical orbit before the common rotation is removed.

There is a useful distinction between quotient nondegeneracy and sequential trace elimination. At \(R=0\), the bilinear form \(B_{\rm o}\) restricted to
\[
\{(y,h):t^Ty=0\}
\]
is boundedly nondegenerate even without assuming \(C_{tt}:=2t^TH_{\rm o}^{-1}t\ne0\). Indeed, a restricted null vector must satisfy

\[
H_{\rm o}y-2hs=\lambda t,\qquad
-2s^Ty+\frac{2h}{c_1}=0,\qquad t^Ty=0.
\tag{28}
\]

Pairing the first equation with \(y_{\rm tr}\), and using the second together with \(g=c_1\mu_1\), gives \(\lambda=0\). Invertibility of \(H_{\rm o}\) then gives \(y=(h/g)y_{\rm tr}\), and the trace condition forces \(h=y=0\). Surjectivity with a bounded inverse follows by the same elimination for arbitrary right-hand sides: the second equation fixes \(\lambda\) through the nonzero coefficient \(s^TH_{\rm o}^{-1}t=1/(2g)\), and the trace equation then fixes \(h\).

When \(C_{tt}\ne0\), one may additionally eliminate the trace-fixed inner Hessian first. The familiar fixed-trace sine coefficient is then

\[
S_{\rm o}^{\rm tr}
=S_{\rm o}^{\rm free}+\frac2{g^2C_{tt}}
=\frac2{g^2C_{tt}}
\quad\text{at }R=0.
\tag{29}
\]

Thus a nonzero \(C_{tt}\) is needed for that sequential factorization, but it is not an extra intrinsic requirement for the joint quotient at a nonzero root with invertible \(H_{\rm o}\). These statements are conditional on those root and inverse hypotheses; the old terminal response certificate concerned a nonstationary source and does not establish them at a new root.

## Consequence for the physical cycle

The bounded regular coefficients in (2) extend to a small collar of \(\delta=0\), while \(q_0\ne1\). Consequently \(\kappa_\delta\) is nonzero and bounded above and below there. Along the physical sequence,

\[
\log|\kappa_{\delta_N}|=O(1),\qquad
\log\left|q_{\delta_N}^{-N(N-1)/2}\right|
=\frac{\beta(N-1)}{2N}=O(1).
\tag{30}
\]

The conversion therefore preserves any proved signed full-integral asymptotic and its leading \(N^2\) rate. It also preserves actual nonvanishing. The individual factors \(\kappa^{N-1}\) in a pair-only convention are already included in (14); they must not be multiplied in a second time.

The regulator remains \(\delta_N>0\) throughout the exact global identities. Continuation of \(\kappa_\delta\), or local force data, to \(\delta=0\) does not authorize integrating the unregulated global pair product through its scalar pole divisors. Likewise, when fugacity coefficients are subsequently extracted, the complete analytic factor \(\kappa^{-1}\) remains inside that extraction; a numerical division of an isolated coefficient would not be (5).

The scope of the batch-42 anchor is now sharper:

* It identifies the signed unrestricted conditional circle with its core at each sufficiently large fixed real \(g\), and on a sufficiently small complex source neighborhood. Formula (22) uses exactly that conditional circle inside a full \(SU(N)\) representation.
* It does not supply a conditional \(SU(N)\) trace-sheet estimate at the same fixed source. Such an estimate is unnecessary if the proof continues through (14) or (22).
* Its source threshold is fixed before \(N\to\infty\). Applying the pointwise anchor uniformly over an unbounded outer interval would require an additional uniform estimate.
* The large real source is not a physical outer root. A nonzero analytic anchor, even with a legal exact outer contour representation, does not identify the coefficient of a continued saddle or prevent cancellation in the remaining outer integral.
* The common rotation can be integrated exactly by (19), or removed as a quotient of the joint saddle. A vanishing unrestricted sine Schur coefficient at a true root is therefore expected and does not obstruct the radial method.

For this route, the remaining global task is a signed steepest-descent analysis of the restored \(U(N)\) Gaussian integral, equivalently the radial integral (22) for one head mode, with the complete conditional bath and original regulator. Once that is established, the original \(SU(N)\) result follows from the exact factor (14), without a second global conditional trace projection.
