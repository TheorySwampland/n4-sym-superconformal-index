# Koszul descent of the physical source

Subsequent result: [the global physical Koszul trace](finite-beta-global-koszul-trace.md) identifies the canonical trace constructed here with the original compact index for the actual balanced equal-nome family. It uses a globally regular cleared source complex; the source-descent derivation below retains its original local scope.

Date: 2026-10-20. The physical source need not become a scalar holomorphic top form on a neighborhood of the untwisted Bethe fiber. Nevertheless, its precise period transition admits an explicit scalar descent after tensoring with the Koszul complex of the untwisted Bethe equations. A smooth period coordinate supplies the descent; changing this coordinate changes the result by an explicit chain homotopy. Proper pushforward of the resulting Dolbeault current defines a canonical scalar at the special fiber, including a fiber with positive dimension.

This construction addresses source gluing. It does not identify that scalar with the original compact index or determine the incidence coefficients of a decomposition into local residues. Polar target strata remain relevant to that comparison. The deductions below await independent review.

## Physical setting

Put \(d=N-1\), \(E=\mathbb C/(\mathbb Z+\tau\mathbb Z)\), and \(p=e^{2\pi i\tau}\). In quotient coordinates \(z_i=e^{2\pi i u_i}\), \(z_N=1\), retain the complete physical source

$$
\Omega=\prod_{i<j}W(z_i/z_j)\,
\bigwedge_{i=1}^{d}d\log z_i,
\qquad
A_i=\prod_{j\ne i}\mathcal R(z_i/z_j).
\tag{1}
$$

The notation and physical specialization are those of [the finite-target regularity theorem](finite-beta-finite-target-regularity.md). Its period identity is

$$
\Omega(u+\tau n+m)=A(u)^n\Omega(u),
\qquad
A(u+\tau n+m)=A(u),
\qquad n,m\in\mathbb Z^d.
\tag{2}
$$

Let \(\pi:X\to E^d\) be a smooth resolution of the meromorphic map \(A\), and write

$$
F=(\widetilde A_1,\ldots,\widetilde A_d):
X\longrightarrow(\mathbb P^1)^d.
\tag{3}
$$

Choose a small polydisk \(U\subset(\mathbb C^*)^d\) about \(\mathbf1\), and put \(X_U=F^{-1}(U)\). The map \(F:X_U\to U\) is proper. By finite-target regularity, every local period representative of \(\pi^*\Omega\) is holomorphic on \(X_U\). Their transitions are the analytic units \(A^n\). They therefore define a holomorphic top form with values in the corresponding line bundle \(L\).

Only this local regularity and the exact transition (2) enter the construction. In particular, no scalar trivialization of \(L\) on \(X_U\) is assumed.

Set

$$
f_i=1-\widetilde A_i,\qquad
\ell_i=\log\widetilde A_i,\qquad
g_i=\frac{\ell_i}{f_i}.
\tag{4}
$$

The logarithm is the branch vanishing at \(A_i=1\). Thus \(g_i\) extends holomorphically across \(f_i=0\), with value \(-1\). Let \(K(f)\) be the Koszul complex with generators \(e_i\) of degree \(-1\) and differential

$$
\delta e_i=f_i.
\tag{5}
$$

On its Dolbeault resolution, use total differential

$$
D=\bar\partial+(-1)^q\delta
\tag{6}
$$

on a term of Dolbeault degree \(q\). The total degree is the sum of Dolbeault and Koszul degrees. In products, a Koszul generator anticommutes with a Dolbeault one-form.

## Explicit descent

Choose smooth real functions on the period cover with

$$
\rho_i(u+\tau n+m)=\rho_i(u)+n_i.
\tag{7}
$$

For example, \(\rho_i=\operatorname{Im}u_i/\operatorname{Im}\tau\) works. Their differentials \(\bar\partial\rho_i\) descend to \(E^d\) and pull back smoothly to \(X\). Define

$$
M=\exp\!\left(-\sum_i\rho_i\ell_i\right)\pi^*\Omega,
\qquad
\Theta=-\sum_i g_i\,(\bar\partial\rho_i)e_i.
\tag{8}
$$

The two transformations in (2) and (7) cancel exactly, so \(M\) is a globally defined scalar smooth \((d,0)\)-form on \(X_U\). Also \(\Theta\) is global and has total degree zero. Its exponential is a finite sum, terminating at Koszul degree \(-d\).

The required descended cocycle is

$$
\boxed{\alpha_\rho=M\exp\Theta.}
\tag{9}
$$

Indeed,

$$
\bar\partial M
=-\left(\sum_i\ell_i\bar\partial\rho_i\right)M,
\qquad
D\Theta=\sum_i\ell_i\bar\partial\rho_i.
\tag{10}
$$

The sign in the second identity follows from the factor \((-1)^q\) in (6), because \((\bar\partial\rho_i)e_i\) has Dolbeault degree one. Equations (10) give

$$
\boxed{D\alpha_\rho=0.}
\tag{11}
$$

Equivalently, multiplication by the factor in (9) gives a chain isomorphism, in smooth Dolbeault resolutions,

$$
L\otimes K(f)\ \simeq\ K(f).
\tag{12}
$$

This is a derived descent along the untwisted equations. It does not trivialize the holomorphic bundle \(L\) before tensoring with \(K(f)\).

On the classical fiber \(Z=F^{-1}(\mathbf1)\), the degree-zero component \(M|_Z\) equals \(\Omega|_Z\). The higher components in (9) retain the information needed when \(K(f)\) has negative cohomology, as can occur for a positive-dimensional fiber.

## Independence of the smooth choice

Let \(\rho'_i=\rho_i+\sigma_i\), where each \(\sigma_i\) is a global smooth function on \(X_U\), and interpolate by \(\rho(t)=\rho+t\sigma\). Put

$$
\Psi=-\sum_i\sigma_i g_i e_i.
\tag{13}
$$

Directly from (8),

$$
\begin{aligned}
\frac{d}{dt}\alpha_{\rho(t)}
&=\left(
-\sum_i\sigma_i\ell_i
-\sum_i g_i(\bar\partial\sigma_i)e_i
\right)\alpha_{\rho(t)}\\
&=(D\Psi)\alpha_{\rho(t)}
=D\!\left(\Psi\alpha_{\rho(t)}\right).
\end{aligned}
\tag{14}
$$

Consequently

$$
\boxed{
\alpha_{\rho'}-\alpha_\rho
=D\!\left(\int_0^1\Psi\alpha_{\rho(t)}\,dt\right).
}
\tag{15}
$$

Thus

$$
[\alpha]\in
\mathbb H^0\!\left(X_U,K_{X_U}\otimes K(f)\right)
\tag{16}
$$

is independent of the smooth period coordinate. The same argument applies to the chain isomorphism (12). Shrinking \(U\) preserves this class. The logarithm is fixed by its value zero at the special target, so no logarithm choice remains after \(U\) has been chosen sufficiently small.

The construction is also unchanged by further smooth resolution. If \(r:X'\to X\) is such a modification, the cocycle on \(X'\) is \(r^*\alpha\), and \(r_*r^*\alpha=\alpha\) as currents. This identity follows by testing against compactly supported smooth forms and changing variables on the complement of the exceptional set, which has measure zero. A common resolution compares two resolutions.

## Canonical proper trace

One can define the trace directly with Dolbeault currents, without evaluating a singular inverse Jacobian term by term. Since \(F\) is proper, pushforward is defined for every component of \(\alpha\). It preserves the bidegree \((d,q)\), commutes with \(\bar\partial\), and satisfies the projection formula for the functions \(f_i\). Hence

$$
D(F_*\alpha)=F_*(D\alpha)=0.
\tag{17}
$$

On the target, \(1-a_1,\ldots,1-a_d\) is a regular coordinate sequence. The target Koszul complex therefore resolves the structure sheaf of the single point \(\mathbf1\). The Dolbeault complex of currents is a resolution of the holomorphic canonical sheaf. It follows that

$$
\mathbb H^0\!\left(U,K_U\otimes K(1-a)\right)
\simeq K_U|_{\mathbf1}.
\tag{18}
$$

The class \([F_*\alpha]\) consequently defines a canonical scalar \(\mathfrak T_N\) after dividing by the target frame

$$
\varpi=\bigwedge_{i=1}^d d\log a_i:
\qquad
\boxed{[F_*\alpha]=\mathfrak T_N\,\varpi|_{\mathbf1}.}
\tag{19}
$$

This is the Dolbeault-current realization of the proper duality trace. The current pushforward and current version of the Dolbeault resolution used in this construction are described in [Demailly, *Complex Analytic and Differential Geometry*, Chapter I and Chapter IV §6](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf). The explicit formulas (8)--(15) supply the source descent needed here. They are not consequences of merely declaring the source line bundle trivial at its classical fiber.

Equation (19) is a cohomology class, not a prescription to take the pointwise value of the possibly singular degree-zero current \(F_*M\). The higher components of \(F_*\alpha\) are part of the definition.

## Isolated-fiber calibration

If the special fiber is finite, choose mutually disjoint small coordinate neighborhoods of its points. The smooth period coordinates may be changed to constants on those neighborhoods. This modification is allowed by (15). After shrinking \(U\), properness puts \(X_U\) inside their union. There \(\Theta=0\), and \(M\) is a holomorphic top form differing from the chosen local source by a target character equal to one at \(\mathbf1\).

The trace therefore becomes the ordinary complete local trace. At a simple point \(x\), write

$$
\Omega=W_x(u)\,du_1\wedge\cdots\wedge du_d,
\qquad
J_x=\det\!\left(\frac{\partial\log A_i}{\partial u_j}\right).
\tag{20}
$$

Then

$$
\boxed{
\mathfrak T_N
=\sum_{x\in F^{-1}(\mathbf1)}
\frac{W_x}{J_x},
}
\tag{21}
$$

with the usual grouped Grothendieck residue at an isolated multiple point. The numerator coordinates in (20) are the same as those used in the determinant; no extra logarithmic normalization is implicit.

The scalar in (21) is independent of the period lift because \(A^n=1\) on the special fiber. At rank two, it is exactly the three-sheet trace at \(a=1\) in [the twisted-trace note](finite-beta-rank-two-twisted-trace.md). That note separately proves its physical contour identity and its normalization relative to the index.

For a positive-dimensional fiber, (19) remains defined even though (21) does not. It is inappropriate to replace (19) by the sum of only the ordinary isolated solutions or to infer the value of its continuous-fiber term from the dimension of that fiber.

## Remaining physical comparison

This result separates three questions.

* The source has no local pole over a finite nonzero Bethe target, by finite-target regularity.
* Its exact period transitions have the canonical Koszul descent (9), even when nearby holomorphic scalar descent is obstructed.
* Equality between the proper scalar (19) and the current selected by the original gauge cycle still needs a contour identity that retains the polar target strata and fixes their contributions.

The third statement has not been proved at general rank. In particular, the unweighted form \(\bigwedge_i d\log(1-A_i)\) can detect polar-target cycles that disappear after pairing with the physical source. Conversely, local regularity over \(U\) gives no right to erase those cycles before that pairing is justified. The rank-two identity is an example in which the physical source absorbs the relevant poles and a complete positive trace does give the answer; it does not establish that outcome in higher dimension.

The useful new object is therefore the canonical special-fiber trace \(\mathfrak T_N\), together with an explicit finite formula for its descent cocycle. Neither a bound uniform in \(N\) nor an equality \(\mathcal I_N=\text{normalization}\times\mathfrak T_N\) is claimed here.

[The seam comparison](finite-beta-koszul-seam-comparison.md) gives the exact physical coefficient in the sharp-cut limit, fixes the sign and normalization of a compactly supported trace representative, and writes the remaining physical comparison as an explicit collar current. [The continuous-fiber adjunction note](finite-beta-continuous-koszul-adjunction.md) identifies the extra cohomology group for a smooth isolated curve under its stated normal-rank hypothesis.
