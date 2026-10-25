# Audit of the endpoint-linear inverse

Date: 2026-10-25. This focused audit examines the new [endpoint-linear engine](finite-beta-linear-endpoint-continuation-39.py), the accepted cell [a000a](finite-beta-linear-endpoint-39/a000a.json), and the interval-gluing logic of the [cover driver](finite-beta-linear-endpoint-cover-39.py). It does not repeat the settled complete-product geometry calculation or run a force quadrature. The cover was still running when the mathematical audit began; its final cache-completion check is documented below.

No blocking error was found in the source normalization, preconditioned inverse argument, or the new use of the endpoint Cauchy allowance. The density conclusion needs a precise limitation: the certificate gives an analytic complex force-equilibrium density with nonzero square-root edge factors on the straight cut. It does not by itself certify a positive-mass CDF transport or its physical contour geometry.

## Linear normalization

For fixed \(b\), use the normalized force equation

\[
2(T_1+K_0)+\sum_{j\ge1}a_j(T_{2j+1}+K_j)-bg\sin(bx)=0.
\tag{1}
\]

The engine's coordinates are

\[
z_0=-b^2g,\qquad z_j=\rho^{2j}a_j\ (j\ge1),
\qquad \rho=1.08.
\tag{2}
\]

Thus its source column \(\sin(bx)/b\) has the correct sign and scaling, and the fixed right side is exactly \(-2(T_1+K_0)\). The coefficient \(a_0=2\) is not an unknown. The weighted output coefficient of \(T_{2i+1}\) is its ordinary coefficient multiplied by \(\rho^{2i}\); hence the density principal part is exactly the identity in columns \(j\ge1\). The source occupies column zero without an additional identity contribution. These conventions match the matrix and residual assembly.

The source majorant \(1.438\) is also valid after this change of variable: the imported tube bound controls \(|b\sin(bx)|\), and the same geometry has \(|b|>1\), so \(|\sin(bx)/b|\le|b\sin(bx)|\). This inequality should be retained in the written proof, since the source variable has changed.

## Inverse and remainder

The finite midpoint matrix is a specified dyadic matrix. Its interval inverse encloses the inverse \(P\) of that fixed matrix; extending \(P\) by the identity on the coefficient tail gives an invertible preconditioner. The engine measures column sums in the correct \(\ell^1\) coordinates.

The represented-column defect includes the actual finite preconditioned column and adds the bound for Fourier aliasing, omitted output coefficients, quadrature, and the complete analytic Fourier remainder of the grouped product. For every unrepresented density input, the principal identity cancels exactly against the tail identity of the preconditioner. The remaining defect is the compact-column bound, multiplied by \(\|P\oplus I\|\). It is therefore appropriate to take the maximum over the represented columns and the uniform input-tail bound.

For the endpoint rectangle of radius \(r_b\) around its center, let

\[
d_b=0.005-r_b>0.
\tag{3}
\]

Every point of that rectangle has a radius-\(d_b\) disk inside the already certified radius-0.005 disk around the center. The difference between the exact analytic operator and its finite sample/Fourier representation is a holomorphic operator-valued function on that larger disk, with the engine's uniform error bound. Cauchy's estimate therefore bounds its derivative by the same error divided by \(d_b\). This justifies the derivative error allowances `col_error / gap` and `residual_error / gap`.

The sampled derivative encloses the derivative on the whole endpoint rectangle. Taking the minimum of this derivative estimate and the separate analytic majorant is legitimate, since both are upper bounds. Integrating along the segment from the center to any endpoint in the rectangle gives the uniform defect

\[
Z=Z_{\mathrm{center}}+r_bD<1,
\qquad
\|\mathcal L_b^{-1}\|\le\frac{\|P\oplus I\|}{1-Z}.
\tag{4}
\]

The same argument applied to the fixed finite reference solution yields its uniform residual bound. Dividing that preconditioned residual by \(1-Z\) is the correct error bound for the exact solution of the linear equation. No nonlinear Newton remainder is needed at fixed \(b\).

For the audited cell, the recorded bounds are

\[
Z<0.032001388,\qquad
\|\mathcal L_b^{-1}\|<2.563204,
\qquad
\|z(b)-z_{\mathrm{ref}}\|_1<0.077486989.
\tag{5}
\]

The complete input tail is included in these quantities. The last bound is deliberately much larger than the center correction; it covers the whole cell.

## Exact density conclusion

The conversion from the weighted coefficient error to a density sup norm is correct:

\[
\sup_{[-1,1]}|A-A_{\mathrm{ref}}|
\le\left[\sup_{j\ge1}\frac{2j+1}{\rho^{2j}}\right]
\sum_{j\ge1}|a_j-a_j^{\mathrm{ref}}|\rho^{2j}.
\tag{6}
\]

The source component in the total unknown norm only makes this estimate more conservative. The finite grid is extended to the full real interval using the valid bound

\[
\sup_{[-1,1]}|U_n'|=\frac{n(n+1)(n+2)}3.
\tag{7}
\]

Evenness covers the negative half of the interval. The audited cell consequently gives

\[
\inf_{x\in[-1,1]}|A_b(x)|>1.26288113,
\qquad |A_b(1)|>1.27917642,
\tag{8}
\]

and also the stronger cell-specific real-part bound \(\operatorname{Re}A_b(x)>1.08104611\). The weighted coefficient space makes \(A_b\) holomorphic on the interior of \(E_{1.08}\). Thus the complex measure

\[
d\mu_b(x)=\frac{\sqrt{1-x^2}}\pi A_b(x)\,dx,
\qquad \theta=bx,
\tag{9}
\]

is normalized, solves the exact complete force equation, and has nonzero leading square-root factors at both endpoints. Its complex Euler--Lagrange identity follows by integrating the force on the connected straight cut, with the already selected pair branches.

These facts establish a regular analytic density factor for a complex straight-cut force equilibrium. They do **not** establish that (9) is a positive measure on that cut or that it can be moved to the required positive-mass contour. In particular, nonvanishing of \(A_b\) on the real parameter interval gives only local invertibility of its cumulative mass map away from the endpoints. Even positivity of \(\operatorname{Re}A_b\) makes the CDF image of that real interval injective but does not show that the real mass segment lies in a single controlled inverse-image domain.

A positive-mass CDF transport requires an additional global domain statement: the inverse branch must cover the entire mass segment, remain injective with nonvanishing derivative after the endpoint normalization, and preserve full product-divisor clearance on its deformed contour. The current density lower bound does not supply those assertions. It also says nothing about real energy coercivity, which can fail while the complex force equation remains regular.

## Cover and identification

If the driver finishes with its stated adjacency checks, each accepted cell gives an invertible linear operator on an open neighborhood of its rectangle. The exact solutions agree on overlaps by uniqueness of the normalized linear equation. They therefore glue to one holomorphic complex force-equilibrium family. A finite cover makes its strict inverse and real-cut density bounds uniform.

The family can be identified with the batch-36 certified branch at the latter's exact endpoint \(b_*\), not by silently setting the decimal \(b_0\) equal to \(b_*\). The batch-36 correction bound places \(b_*\) inside the first cell's endpoint padding, and its stronger \(\rho=1.2\) coefficient space embeds in the present \(\rho=1.08\) space. At that endpoint, uniqueness of the linear normalized equation identifies the two densities and the source \(g_0\). The source at the literal decimal endpoint \(b_0\) can differ slightly from \(g_0\).

The initial driver reused cached cells without checking their stored parameters and provenance. This concern was addressed during the audit: the current driver checks the center, half-width, padding, geometry hash, numeric settings, and the run summary's engine hash before accepting cached data. The audited `a000a` file matches its claimed interval \([0,0.005]\). The active run began with an empty cell directory and its engine remained unchanged. After the numerical cover completed, the author ran the final cache-only replay: all 200 contiguous accepted cells passed the added guards, and all 96 cells supplied by the optional reverse producer matched their publication hashes. This completion check did not rerun the force calculations.

The strongest conclusion supported by the new inverse logic is an exact holomorphic continuation of normalized complex straight-cut force equilibria over every successfully covered endpoint interval. Positive-mass transport, an actual outer stationary point, and the signed physical-cycle contribution remain separate requirements.
