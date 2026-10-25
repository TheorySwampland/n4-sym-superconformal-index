# An explicit chain beside the local Morse disk

Date: 2026-10-25. The local Morse disk at the exact corrected array is connected to an explicit affine Takagi disk by a holomorphic isotopy inside the protected tube. The moving boundary stays in a common descending sublevel, and its signed flux is a controlled relative \(O_M(N^{-1})\) correction. A separate translation connects the affine disk to one centered at the optical approximate array. That translation preserves the full density but does not generally keep its boundary in the same descending sublevel.

These are local chain statements, conditional on the physical-path Bloch hypothesis already used to obtain the exact array. They do not identify an original-cycle intersection number. The deduction awaits separate independent review.

## Coordinate and normalization

Take the [exact corrected array](finite-beta-conditional-all-rank-critical-array-42.md) \(r_*\), its optical starting array \(r_0\), and \(w_*=r_*-r_0\). All are in the trace-zero section. Let \(d=N-1\), and let \(E:\mathbb C^d\to\{\sum_i r_i=0\}\) be the oriented real orthonormal embedding used in the [complete Hessian calculation](finite-beta-complete-particle-hessian-43.md). Write the pair action, on a coherent local logarithm, as
\[
A(r)=\sum_{i<j}\log W_{\delta_N}(p^{r_i-r_j}),
\qquad \nabla_r A=Nf_N,
\qquad H=E^T(NJ_*)E.
\tag{1}
\]
The full physical form in these coordinates is
\[
\Omega_N=\mu_N e^{A(r_*+Ez)}\,dz_1\cdots dz_d,
\qquad
\mu_N=\frac{(\tau I_1(\delta_N))^d}{N!\sqrt N},
\qquad \tau=\frac{\log p}{2\pi i}.
\tag{2}
\]
In particular the Weyl factor, determinant-one coordinate factor, original Cartan factor, and change from \(r\) to the physical additive coordinate are retained.

Take a Takagi factorization and its descending normalization,
\[
H=U\Sigma U^T,
\qquad
T=i\overline U\Sigma^{-1/2},
\qquad T^THT=-I.
\tag{3}
\]
The orientation is the image of the standard orientation on \(\mathbb R^d\); it is not reset by taking an absolute determinant. Thus
\[
(\det T)^2=\frac{(-1)^d}{\det H},
\qquad
\det T=i^d\overline{\det U}(\det\Sigma)^{-1/2}.
\tag{4}
\]

Put \(L=1+\log N\). The Hessian input and [local Morse chart](finite-beta-local-morse-period-43.md) give
\[
\|T\|\le C_MN^{-1/2},
\qquad K_N\le C_MN^{3/2}L^3,
\qquad \rho_N=c_MN^{-7/2}L^{-3}.
\tag{5}
\]
After choosing the fixed \(c_M\) small enough, the chart is defined on a fixed multiple of the complex radius \(\rho_N\). It has the form
\[
\Psi(y)=r_*+ETG(y),
\qquad
A(\Psi(y))=A(r_*)-\frac12y^Ty,
\tag{6}
\]
with
\[
G(0)=0,\quad DG(0)=I,\quad
|G(y)-y|\le C_MK_N|y|^2,
\quad \|DG(y)-I\|\le C_MK_N|y|.
\tag{7}
\]
In particular \(dK_N\rho_N=O_M(N^{-1})\). These chart and Hessian estimates are used as proved inputs here.

## Affine disk and holomorphic isotopy

Define the explicit affine disk and the Morse disk by
\[
D_{\rm aff}=\{r_*+ETx:x\in\mathbb R^d,\ |x|\le\rho_N\},
\qquad
D_{\rm Mor}=\{\Psi(x):x\in\mathbb R^d,\ |x|\le\rho_N\}.
\tag{8}
\]
Set
\[
\Phi_t(z)=z+t[G(z)-z],
\qquad
H(t,x)=r_*+ET\Phi_t(x),
\qquad 0\le t\le1.
\tag{9}
\]
On a complex ball of radius \(2\rho_N\), (7) gives \(\|D\Phi_t-I\|<1/2\). Integration along a segment shows
\[
|\Phi_t(z)-\Phi_t(w)-(z-w)|
\le C_MK_N\rho_N|z-w|.
\tag{10}
\]
Thus each \(\Phi_t\) is injective there and is a holomorphic diffeomorphism onto its image. Equations (5), (7), and the protected physical radius put every image disk and the whole homotopy inside the nonvanishing full-density tube. This is an actual ambient holomorphic isotopy on a neighborhood of the disk.

Taylor expansion in the affine normalized coordinate gives
\[
A(r_*+ETz)-A(r_*)
=-\frac12z^Tz+R_3(z),
\qquad |R_3(z)|\le C_MK_N|z|^3.
\tag{11}
\]
For real \(|x|=\rho_N\), substituting (7) into (11) proves the uniform boundary estimate
\[
\boxed{
\operatorname{Re}[A(H(t,x))-A(r_*)]
\le-\rho_N^2/3.
}
\tag{12}
\]
The same calculation bounds the imaginary part by \(C_MK_N\rho_N^3\). In particular the moving boundary does not cross the critical action level.

Let \(\mathcal U=\Psi(B_{2\rho_N}^{\mathbb C})\), with harmless fixed shrinking if necessary, and put
\[
\mathcal U_-=
\{r\in\mathcal U:
\operatorname{Re}[A(r)-A(r_*)]\le-\rho_N^2/4\}.
\tag{13}
\]
Both disks lie in \(\mathcal U\); (12) puts their entire side homotopy in \(\mathcal U_-\). Hence
\[
\boxed{
[D_{\rm aff}]=[D_{\rm Mor}]
\quad\text{in }H_d(\mathcal U,\mathcal U_-;\mathbb Z).
}
\tag{14}
\]
This is the oriented local descending generator. In Morse coordinates, writing \(y=x+iv\), the sublevel condition is \(|x|^2-|v|^2\ge\rho_N^2/2\). Shrinking \(v\) to zero preserves that condition and the ball, and retracts the sublevel onto a real annulus. Thus the relative degree-\(d\) group is \(\mathbb Z\), represented by the real Morse disk. No global gradient trajectory is needed for (14).

## Side current and signed normalization

Let \(\Sigma\) be the side current with the orientation induced as part of the boundary of the homotopy, so that
\[
\partial H=D_{\rm Mor}-D_{\rm aff}+\Sigma.
\tag{15}
\]
The exact holomorphic Stokes relation is
\[
\boxed{
\int_{D_{\rm Mor}}\Omega_N-
\int_{D_{\rm aff}}\Omega_N
=-\int_\Sigma\Omega_N.
}
\tag{16}
\]
Relative homology at a finite sublevel does not permit the side current to be omitted from an integral identity.

Define the positive truncated Gaussian volume
\[
Z_d(\rho)=\int_{|x|\le\rho}e^{-|x|^2/2}\,d^dx,
\qquad
\mathcal I_N^{(0)}=\mu_Ne^{A(r_*)}\det T\,Z_d(\rho_N).
\tag{17}
\]
On the affine disk, (11) gives directly
\[
\int_{D_{\rm aff}}\Omega_N
=\mathcal I_N^{(0)}
[1+O_M(K_N\rho_N^3)].
\tag{18}
\]
On the Morse disk, \(\det DG=1+O_M(dK_N\rho_N)\), giving the already established period
\[
\int_{D_{\rm Mor}}\Omega_N
=\mathcal I_N^{(0)}[1+O_M(N^{-1})].
\tag{19}
\]
Both signed integrals are nonzero for large \(N\), with the same explicitly chosen leading phase.

There is also a direct side bound. In normalized coordinates, the side velocity is \(G(x)-x=O_M(K_N\rho_N^2)\), while every tangential differential differs from the identity by \(O_M(K_N\rho_N)\). Since the sphere area is \(d\rho_N^{-1}\operatorname{Vol}(B_{\rho_N}^{\mathbb R})\), (12) yields
\[
\boxed{
\left|\int_\Sigma\Omega_N\right|
\le C_MdK_N\rho_N\,|\mathcal I_N^{(0)}|
=O_M(N^{-1})|\mathcal I_N^{(0)}|.
}
\tag{20}
\]
The small factor comes from the small isotopy displacement and its Jacobian. The sublevel decrease \(\rho_N^2/4\) itself tends to zero and supplies no large-rank exponential suppression.

The normalization remains that of a small disk. Explicitly,
\[
e^{-\rho^2/2}\frac{\pi^{d/2}\rho^d}{\Gamma(d/2+1)}
\le Z_d(\rho)\le
\frac{\pi^{d/2}\rho^d}{\Gamma(d/2+1)}.
\tag{21}
\]
Together with the complete determinant estimate, this gives
\[
\log\left|\frac{\mathcal I_N^{(0)}}{e^{A(r_*)}}\right|
=-6N\log N-3N\log L+O_M(N).
\tag{22}
\]
The displayed coefficient depends on the chosen polynomial radius. Neither (17) nor (22) replaces the disk by an entire Gaussian plane or asserts the normalization of a complete descending thimble.

## Protected translation from the optical array

Let \(\varepsilon_N=Y_N(f_N(r_0))\to0\), and use the fixed base weights \(a_i=Ng_i\). The Newton theorem gives \(X_N(w_*)\le C_M\varepsilon_N\) and \(\|w_*\|_\infty\le C_M\varepsilon_N/\sqrt N\). The endpoint mesh also satisfies
\[
\sum_i|a_i|^{-2}\le C_MN.
\tag{23}
\]
This follows by summing the integrable squared logarithmic endpoint weight; the finite phase catalog affects only \(C_M\). Consequently
\[
\left\|\frac{w_{*,i}}{a_i}\right\|_2
\le C_MX_N(w_*).
\tag{24}
\]

The segment \(r_s=r_0+s w_*\) lies in the convex protected strain tube. On its coherent logarithm, the exact endpoint equation gives
\[
f_N(r_s)
=(1-s)f_N(r_0)+Q_N(sw_*)-sQ_N(w_*).
\tag{25}
\]
The proved nonlinear estimate, (24), and \(\nabla A=Nf\) therefore imply
\[
\boxed{
|A(r_s)-A(r_0)|\le C_MN\varepsilon_N^2,
\qquad 0\le s\le1.
}
\tag{26}
\]
This transports the optical-array logarithm uniquely to the exact array, without a hidden pair winding. Its effect on the normalized action is \(O_M(\varepsilon_N^2/N)\).

The explicit translated disks
\[
\widehat D_s=\{r_s+ETx:x\in\mathbb R^d,\ |x|\le\rho_N\}
\tag{27}
\]
and their translation homotopy remain in the same protected tube. Indeed \(X_N(ETz)\le C_M\sqrt N L|z|\), which is negligible at the radius in (5). The Hessian upper bound and (25) show uniformly on these disks that
\[
|A(r_s+ETx)-A(r_s)|
\le C_M\left[
\sqrt N L\varepsilon_N\rho_N+NL^2\rho_N^2
\right]=:\delta_N^{\rm patch}\longrightarrow0.
\tag{28}
\]
Thus every member has the signed local integral
\[
\int_{\widehat D_s}\Omega_N
=\mu_Ne^{A(r_s)}\det T\,
\operatorname{Vol}(B_{\rho_N}^{\mathbb R})
[1+O_M(\delta_N^{\rm patch})].
\tag{29}
\]
The error in (29) multiplies the displayed leading factor. This makes the nearby explicit chain concrete at the optical starting array as well as at the critical point.

Unlike (9), translation need not preserve the common descending boundary sublevel (13). The whitened center shift \(T^{-1}E^Tw_*\) need not be smaller than \(\rho_N\), and (26) can be much larger than \(\rho_N^2\). Its side current must be retained in the exact Stokes identity. A direct bound, relative to \(|\mathcal I_N^{(0)}|\), is
\[
C_M\exp(C_MN\varepsilon_N^2)
\frac{d\,\|T^{-1}E^Tw_*\|}{\rho_N}.
\tag{30}
\]
The ratio in front of the exponential is at most polynomial at this fixed stage, but need not tend to zero. Thus translation preserves the leading \(N^2\) action rate and produces legitimate local chains, while allowing a complementary side current of that same leading rate.

## What an original local tangent would require

Suppose a candidate local chain through the critical point has tangent parametrization \(r=r_*+EPx\), where \(P\) is complex invertible and \(x\in\mathbb R^d\). In whitened coordinates put \(C=T^{-1}P\). Its strict quadratic descent condition is
\[
\boxed{
\operatorname{Re}(C^TC)>0
\quad\Longleftrightarrow\quad
\operatorname{Re}(P^THP)<0.
}
\tag{31}
\]
This is stronger than nondegeneracy of the complex Hessian. If \(C=A+iB\), with real matrices \(A,B\), then the left condition is \(A^TA-B^TB>0\). In that case \(A\) is invertible, and \(A+i(1-t)B\) remains strictly descending. It connects the plane to the real Morse plane with the orientation sign \(\operatorname{sgn}\det A\); a sufficiently small disk gives the corresponding relative chain deformation. Without (31), an arbitrary invertible complex tangent can be rotated inside the protected tube, but its moving boundary can cross the critical level. Already in one complex dimension, the ascending imaginary axis must cross a null quadratic direction when rotated to the descending real axis.

For a translate of the original real additive-coordinate tangent plane, the quadratic test would be \(\operatorname{Re}(\tau^{-2}H)<0\). The Bloch assumption proves complex invertibility and does not supply this real-sign condition. Moreover the corrected complex array is not shown to lie on that original plane. Passing to an ordered chamber changes the domain and orientation bookkeeping, but does not turn an ascending tangent direction into a descending one.

If a separately constructed physical representative contains a regular local patch near \(r_0\), the protected local homotopies can replace a smaller patch by the explicit disk while retaining the induced side current. The resulting closed current is homologous only after that side current and the original complement are included. Their signed contribution is not bounded by (20), because the reference-to-critical translation and any tangent rotation are different homotopies from the small affine-to-Morse isotopy.

Finally, the [coarse density homotopy](finite-beta-coarse-density-homotopy-43.md) fixes a branch from the positive rigid-tilt prescription to the coarse configuration. A pairwise optical branch assignment and the Newton transport (26) then specify a legitimate local physical exponential. Neither that branch assignment nor a protected path of centers establishes a homotopy of the full product or ordered-real integration cycle. The missing input is a global chain connection with its connectors, divisor avoidance, orientation, and complementary signed current retained. No incidence or dominance conclusion is made here.
