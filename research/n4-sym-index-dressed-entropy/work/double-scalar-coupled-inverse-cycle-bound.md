# Coupled inverse cycle bound

Date: 2026-10-20. The rectangular inverse-cloud identity admits a bound for the unchanged, fully coupled holomorphic amplitude. For \(n\le k\) inverse coordinates and original roots, a common transverse BV cut, and normal color separation \(a=i\varepsilon\), its integrated norm has at most \(\lfloor n/2\rfloor\) powers of \(\log(1/\varepsilon)\). There is no inverse power of the color gap. A Cauchy representation separates the auxiliary variables only inside the proof; the resulting functional still acts on the original coupled source.

The hypotheses include a common guarded holomorphic tube for that source. They do not hold through an unremoved outgoing pole. The estimate is for a local original-root product chart; it does not supply the signed-core normalization, the Fourier reconstruction, or the outgoing square-family bound needed for the full physical current.

The exact density, cofactor identity, and normalization are those of [multi-inverse Cauchy period](double-scalar-multi-inverse-cauchy-period.md). The sharp two-coordinate calculation with a coupled source is [two-inverse clipped determinant](double-scalar-two-inverse-clipped-determinant.md).

## Source and current

Let \(I\subset\mathbb R\) be an interval of length \(\ell>0\), let \(1\le n\le k\), and put

$$
a=i\varepsilon,\qquad 0<\varepsilon<\rho/4.
\tag{1}
$$

Let \(\Omega\) contain the closed complex \(2\rho\)-neighborhood of \(I\). Assume that the full amplitude \(H(q;x)\) is symmetric in the \(n\) inverse coordinates, holomorphic in \(q\in\Omega^n\), and satisfies

$$
\sup_{\substack{x\in I^k\\q\in\Omega^n}}
|H(q;x)|\le M.
\tag{2}
$$

All other physical variables may be passive parameters, with the supremum taken uniformly over their prescribed domain. No factorization in the original roots or in those parameters is assumed. In particular, \(H\) retains the regular part of the inverse-inverse interaction, the full physical insertion, and every other holomorphic factor.

Let \(\nu:\mathbb R\to\mathbb R\) be the actual common angular winding function, of bounded variation, and set

$$
N_\nu=\|\nu\|_\infty,\qquad V_\nu=\operatorname{TV}(\nu).
\tag{3}
$$

The common radial guard means that both nodes \(x_i\pm i\varepsilon\) have this same angular clipping \(\nu(x_i)\). A radial selector distinguishing those two nodes is excluded.

Use precisely the normalized functional

$$
\mathcal S_{k,n}[H](x;i\varepsilon)
=\frac1{n!}
\sum_{\text{inverse-root pole tuples}}
\left(\prod_{b=1}^n\nu(\operatorname{Re}q_b)\right)
\operatorname{Res}_{q}
\left[
\frac{\Delta(x)^2\Delta(q)^2H(q;x)}
{\prod_{b,i}[(q_b-x_i)^2+\varepsilon^2]}
\,d^nq
\right].
\tag{4}
$$

Its complete-node prescription, polynomial cofactors, and tensor divided differences are unchanged from the exact identity. The original Fourier character can be kept outside (4). Since all \(x_i\) are real, the norm below is uniform in its real Fourier parameter.

## Bound

There is a numerical constant \(C\), independent of \(k,n,\varepsilon,\rho,\ell\), such that, with

$$
\mathcal B
=C\left(1+\frac{\ell}{\rho}\right)
\left(V_\nu+N_\nu\frac{\ell}{\rho}\right),
\qquad
\mathcal L_\varepsilon
=2+\log\left(1+\frac{\ell^2}{\varepsilon^2}\right),
\tag{5}
$$

one has

$$
\boxed{
\frac1{k!}\int_{I^k}
|\mathcal S_{k,n}[H](x;i\varepsilon)|\,d^kx
\le
\frac{\binom{k}{n}}{(k-n)!}\,
\ell^{(k-n)^2}\,
M\,\mathcal B^n
\mathcal L_\varepsilon^{\lfloor n/2\rfloor}.
}
\tag{6}
$$

The \(1/k!\) in (6) is included only when it is already the original-root normalization; the raw integral is the displayed right side multiplied by \(k!\). The \(1/n!\) has already been included in (4). No additional factorial is inserted by the bound.

For \(k=n\), (6) becomes particularly simple:

$$
\boxed{
\frac1{n!}\int_{I^n}
|\mathcal S_{n,n}[H]|\,d^nx
\le
M\,\mathcal B^n
\mathcal L_\varepsilon^{\lfloor n/2\rfloor}.
}
\tag{7}
$$

For \(n=1\), the logarithmic factor is absent, consistently with the one-inverse BV theorem. For \(n=2\), one logarithm is allowed, and the explicit two-cycle shows that it cannot in general be removed. The constant-amplitude balanced determinant has a sharper factorial bound; (7) is the coupled-source estimate.

## Cauchy representation

Take a contour \(\mathcal C\subset\Omega\) enclosing the \(\rho/2\)-neighborhood of \(I\), at distance at least \(c\rho\) from every node and every joining segment, with

$$
\operatorname{length}(\mathcal C)\le C(\ell+\rho).
\tag{8}
$$

Multivariable Cauchy gives, for the same \(H\),

$$
H(q;x)
=\frac1{(2\pi i)^n}
\int_{\mathcal C^n}
H(\zeta;x)
\prod_{b=1}^n\frac{d\zeta_b}{\zeta_b-q_b}.
\tag{9}
$$

This is a representation of its actual values, not a replacement by a product source. In a term of the exact tensor divided-difference identity, the \(b\)-th inverse coordinate now acts on

$$
h_b(q)=\frac1{\zeta_b-q},
\qquad
\|h_b\|_\infty\le\frac C\rho,
\qquad
\|h_b'\|_\infty\le\frac C{\rho^2}.
\tag{10}
$$

The coupled factor \(H(\zeta;x)\) is bounded only after this identity has been used. It remains allowed to depend arbitrarily on all original roots.

For one edge \(i\to j\), the resulting moment is

$$
D_b(x_i,x_j)
=
\frac{\nu(x_i)h_b(x_i+i\varepsilon)
-\nu(x_j)h_b(x_j-i\varepsilon)}
{x_i-x_j+2i\varepsilon}.
\tag{11}
$$

Splitting its numerator gives the pointwise bound

$$
|D_b(x,y)|
\le
\frac{CN_\nu}{\rho^2}
+\frac C\rho E_\varepsilon(x,y),
\qquad
E_\varepsilon(x,y)
=\frac{|\nu(x)-\nu(y)|}
{\sqrt{(x-y)^2+4\varepsilon^2}}.
\tag{12}
$$

For a self-edge, the second term is zero and

$$
|D_b(x,x)|\le \frac{CN_\nu}{\rho^2}.
\tag{13}
$$

Thus a self-edge does not consume a logarithm.

## Path and cycle estimate

View \(E_\varepsilon\) as a nonnegative symmetric integral kernel on \(L^2(I)\). A BV representative has the Stieltjes decomposition

$$
\nu(x)-\nu(y)
=\int_{\mathbb R}
\left(\mathbf1_{x>c}-\mathbf1_{y>c}\right)d\nu(c).
\tag{14}
$$

For a single cut \(c\), the kernel is supported on opposite sides of \(c\). In the coordinates \(s=x-c>0\), \(t=c-y>0\), its nonzero block is

$$
\frac1{\sqrt{(s+t)^2+4\varepsilon^2}}
\le\frac1{s+t}.
\tag{15}
$$

The weighted Schur test with weight \(s^{-1/2}\), using
\(\int_0^\infty t^{-1/2}(s+t)^{-1}dt=\pi s^{-1/2}\), gives operator norm at most \(\pi\). Direct integration of the square of (15) gives a Hilbert–Schmidt norm squared at most
\(C\log(1+\ell^2/\varepsilon^2)\). Integrating (14) against the total variation measure therefore yields

$$
\|E_\varepsilon\|_{\mathrm{op}}\le\pi V_\nu,
\qquad
\|E_\varepsilon\|_{\mathrm{HS}}^2
\le CV_\nu^2\mathcal L_\varepsilon.
\tag{16}
$$

Let \(A_\varepsilon\) be the symmetric majorant on the right side of (12), and put

$$
\gamma=C\left(\frac{N_\nu\ell}{\rho^2}
+\frac{V_\nu}{\rho}\right).
\tag{17}
$$

The constant-kernel part has rank one. Consequently

$$
\|A_\varepsilon\|_{\mathrm{op}}\le\gamma,
\qquad
\|A_\varepsilon\|_{\mathrm{HS}}^2
\le\gamma^2\mathcal L_\varepsilon.
\tag{18}
$$

A path of \(j\) edges, integrated over its \(j+1\) root variables, is bounded by

$$
\langle 1,A_\varepsilon^j1\rangle
\le\ell\,\gamma^j.
\tag{19}
$$

A cycle of \(j\ge2\) edges is bounded by

$$
\operatorname{tr}(A_\varepsilon^j)
\le
\|A_\varepsilon\|_{\mathrm{op}}^{j-2}
\|A_\varepsilon\|_{\mathrm{HS}}^2
\le\gamma^j\mathcal L_\varepsilon.
\tag{20}
$$

The trace integral is nonnegative because the kernel is nonnegative. Its bound also follows from the singular values, so no positive-semidefinite assertion about \(A_\varepsilon\) is required. A self-cycle instead has the bound \(\ell CN_\nu/\rho^2\le\gamma\) from (13).

Each term in the exact rectangular identity has \(n\) edges and \(k\) vertices, with at most one incoming and one outgoing edge per vertex. If there are \(p\) nontrivial paths, their vertex count exceeds their edge count by \(p\); the remaining isolated vertices contribute exactly the compensating powers of \(\ell\). Equations (19)–(20) therefore give

$$
\int_{I^k}\prod_{\text{edges}}|D_b|\,d^kx
\le
\ell^{k-n}\gamma^n
\mathcal L_\varepsilon^{\lfloor n/2\rfloor}.
\tag{21}
$$

Only cycles of length at least two contribute to the logarithmic exponent. Their number is at most \(\lfloor n/2\rfloor\).

Finally, the two Vandermonde cofactors obey

$$
|c_Ic_J|\le
\ell^{(k-n)(k-n-1)}.
\tag{22}
$$

There are \(\binom{k}{n}^2\) choices of \(I,J\) and \(n!\) determinant permutations. The contour lengths in (9) supply at most \([C(\ell+\rho)]^n\), whose product with \(\gamma^n\) is bounded by \(\mathcal B^n\). Combining (21)–(22), then dividing by the existing \(k!\), gives (6), since

$$
\frac{\binom{k}{n}^2n!}{k!}
=\frac{\binom{k}{n}}{(k-n)!}.
\tag{23}
$$

## Physical scope

The proof never differentiates an original-root coordinate. The original real-FI character therefore introduces no Fourier power. The BV function in (14) is the complete actual winding function; signed angular endpoints and their translated partners are retained in it. The common radial guard remains a separate assumption. No artificial endpoint is removed from the original-root product chart.

When the physical local factorization has the form (4), the estimate applies directly with its full \(H\). In particular, a bounded guarded positive period can remain inside \(H\), and the regular inverse-inverse factors remain coupled throughout. The source cost is its actual norm on \(\Omega^n\).

This does not prove that this norm has the required large-\(N\) signed-core size. If many original roots are included in \(k\), taking their absolute integral in (6) is not a substitute for the retained signed-core estimate. Conversely, exposing only a few roots requires clearance from inverse poles supplied by every unexposed root. Those physical conditions must be verified before using (6) in a global decomposition.

The result also does not cover \(n>k\), a radial cut separating the two colors, a general complex approach to color confluence, or an outgoing divisor inside \(\Omega\). The exact rectangular identity covers \(n>k\), but its single-denominator evaluations require a separate estimate. The surviving square branches remain in the outgoing subset current.

For a normal regulator bounded below by a fixed inverse power of \(N\), the logarithmic factor in (6) contributes \(O(n\log\log N)\) to the logarithm of the norm. For a regulator tending to zero without that restriction, the two-cycle shows a genuine divergence. The established progress is the coupled-source path/cycle bound under its actual guarded-chart hypotheses, not a regulator-uniform theorem for the complete physical deformation.
