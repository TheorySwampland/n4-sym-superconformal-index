# A geometric bound for the classical midpoint

The dimension-three scalar on the neutral classical black brane admits a useful dimension lift. Its boundary two-point function is a positive Schrödinger Green function on $\mathbb R^3$ times a smooth compact five-manifold, evaluated on a distinguished circle. This gives an upper bound on the full separated Euclidean correlator, including all Matsubara modes and spatial momenta. It strengthens the classical screening benchmark in [charged-screening.md](charged-screening.md), but does not supply a finite-rank SYM estimate or a bound after the prescribed continuation.

## Scalar conjugation

Set the AdS and horizon radii to one. The Euclidean black-brane metric and period are

\[
g=z^{-2}\left[f(z)d\tau^2+\frac{dz^2}{f(z)}+d\mathbf x^2\right],
\qquad f(z)=1-z^4,\qquad 0<z<1,\qquad \tau\sim\tau+\pi.
\]

Use the dimension-three KK scalar in the standard quantization, with mass squared $-3$. This is the same two-derivative classical scalar identification used in [charged-screening.md](charged-screening.md). Write

\[
\phi=z^3\psi.
\]

Integration by parts in its quadratic action gives, up to the endpoint term,

\[
\begin{aligned}
\int\sqrt g\left[(\nabla\phi)^2-3\phi^2\right]
={}&\int d^3x\,d\tau\,dz\,z^3
\left[
f(\partial_z\psi)^2+
f^{-1}(\partial_\tau\psi)^2+
|\nabla_{\mathbf x}\psi|^2+
9z^2\psi^2
\right]\\
&+\left[3z^2f\psi^2\right]_{z=0}^{z=1}.
\end{aligned}
\tag{1}
\]

The boundary term vanishes for normalizable regular fields. At the differential-operator level,

\[
(-\Delta_g-3)(z^3\psi)=z^5\mathcal L\psi,
\]

\[
\mathcal L=
-z^{-3}\partial_z(z^3f\partial_z)
-f^{-1}\partial_\tau^2-\Delta_{\mathbf x}+9z^2.
\tag{2}
\]

The positive $9z^2$ potential is exact within this classical scalar problem; it is not a thermal-mass approximation.

## Smooth compact dimension lift

Introduce an auxiliary unit three-sphere and the five-dimensional metric

\[
ds_{M}^{2}=\frac{dz^2}{1-z^4}+(1-z^4)d\tau^2+z^2d\Omega_3^2.
\tag{3}
\]

The measure is $z^3\,dz\,d\tau\,d\Omega_3$. On functions independent of $\Omega_3$, equation (2) is the restriction of

\[
\mathscr L=-\Delta_{\mathbb R^3\times M}+V,\qquad V=9z^2.
\tag{4}
\]

The apparent endpoints of (3) are smooth degeneration loci. At $z=0$, the three-sphere collapses as the angular sphere of $\mathbb R^4$ and the $\tau$ circle remains. All metric corrections there are smooth functions of $z^2$. At $z=1$, put $\rho=\sqrt{1-z}$; the normal metric is $d\rho^2+4\rho^2d\tau^2+O(\rho^2)d\rho^2+O(\rho^4)d\tau^2$. The period $\pi$ makes $2\tau$ a regular polar angle. The resulting compact manifold has the topology of the join $S^1*S^3=S^5$, with no boundary.

Its volume is

\[
\operatorname{Vol}(M)=\pi\,\operatorname{Vol}(S^3)\int_0^1z^3dz
=\frac{\pi^3}{2}.
\tag{5}
\]

The geometry also has nonnegative sectional curvature. With proper radial coordinate $d\ell=dz/\sqrt f$, set $a(\ell)=\sqrt f$ and $b(\ell)=z$. The warped-product formulas give

\[
K_{\ell\tau}=6z^2,\qquad
K_{\ell A}=K_{\tau A}=2z^2,\qquad
K_{AB}=z^2\quad(A\ne B).
\tag{6}
\]

Here $A,B$ are orthogonal directions on the three-sphere. In particular $\operatorname{Ric}_M\geq0$. A convenient diameter upper bound is

\[
D_*=\frac{\pi}{2}+2\int_0^1\frac{dz}{\sqrt{1-z^4}}<\infty:
\tag{7}
\]

one can travel from either point to the collapsed-sphere circle and then along its shortest arc. No rank-dependent geometric constant occurs in (3)–(7).

## Boundary kernel and normalization

Let $\mathscr G$ be the Green kernel of (4), with the Riemannian volume measure, and let $y_\tau\in M$ be the point on the $z=0$ circle at coordinate $\tau$. A source at this degeneration locus is invariant under the auxiliary $SO(4)$ rotations, so only the angular singlet sector contributes.

To check the relation to the original bulk propagator, let $G_{\mathcal L}$ be the Green kernel of (2) with measure $z^3\,dz\,d\tau\,d^3x$. Then

\[
G_{\mathrm{bulk}}(z,x;z',x')
=z^3z'^3G_{\mathcal L}(z,x;z',x').
\tag{8}
\]

Indeed, (2) turns its source into $z^5$ times the coordinate delta function, as required by the original AdS volume measure. Angular integration gives
$G_{\mathcal L}(0,x;0,x')=\operatorname{Vol}(S^3)\mathscr G((\mathbf x,y_\tau),(\mathbf x',y_{\tau'}))$.
The standard-quantization boundary extrapolate is therefore a constant multiple of this eight-dimensional kernel.

That constant is fixed without a thermal normalization. Near coincident points of a smooth eight-manifold,

\[
\mathscr G(X,X')\sim
\frac{\Gamma(3)}{4\pi^4\,d(X,X')^6}
=\frac1{2\pi^4d(X,X')^6}.
\]

The induced metric on the $z=0$ circle and the three $\mathbf x$ directions is the flat boundary metric. Matching the required vacuum coefficient $|x|^{-6}$ yields the exact classical relation

\[
\boxed{
G_{\mathrm{cl}}(\tau,\mathbf x)
=2\pi^4\,\mathscr G\bigl((\mathbf x,y_\tau),(\mathbf0,y_0)\bigr).
}
\tag{9}
\]

As a normalization check, replacing $f$ by one and allowing $z\in[0,\infty)$ gives the flat lift $S^1_\beta\times\mathbb R^7$. Equation (9) then gives the thermal generalized-free image sum
$\sum_{n\in\mathbb Z}[(\tau+n\beta)^2+|\mathbf x|^2]^{-3}$.
This check is distinct from the free elementary-field cubic, whose thermal correlator is a cube of a scalar image sum.

## All-mode heat-kernel estimate

Since $V\geq0$, scalar heat-kernel domination gives $0<K_{M,V}\leq K_M$. Product separation in the three flat spatial directions gives

\[
\mathscr G\bigl((\mathbf x,y),(\mathbf0,y')\bigr)
=\int_0^\infty
(4\pi s)^{-3/2}e^{-|\mathbf x|^2/(4s)}
K_{M,V}(s;y,y')\,ds.
\tag{10}
\]

This integral contains all radial eigenfunctions, all Matsubara modes, and the complete spatial momentum integral. It is not a static-channel or lowest-pole approximation.

For a complete manifold with nonnegative Ricci curvature, [Li and Yau, *On the parabolic kernel of the Schrödinger operator*, Corollary 3.1](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6384-11511_2006_Article_BF02399203.pdf) bound the heat kernel by an inverse ball volume times a Gaussian in geodesic distance. Their volume comparison argument, (5), and (7) give a fixed finite constant $C_0$ such that

\[
K_{M,V}(s;y,y')
\leq C_0s^{-5/2}
\exp\left[-\frac{d_M(y,y')^2}{5s}\right],
\qquad0<s\leq1.
\tag{11}
\]

For example, the ball volume is bounded below by
$\operatorname{Vol}(M)(\sqrt s/D_*)^5$ in this range. The harmless denominator $5$ in (11) follows by weakening a bound with $4+\epsilon<5$. For $s\geq1$, the semigroup property and the diagonal estimate at $s=1$ give

\[
K_{M,V}(s;y,y')\leq C_0
\tag{12}
\]

after increasing the same constant. No spectral-gap assumption is needed for this last bound.

There is an explicit separation estimate for the distinguished circle. For any phase $\theta$, the smooth function

\[
F_\theta(z,\tau)=\sqrt{1-z^4}\cos(2\tau-\theta)
\]

satisfies

\[
|\nabla F_\theta|^2
=4z^6\cos^2(2\tau-\theta)+4\sin^2(2\tau-\theta)\leq4.
\]

Optimizing its difference between $y_\tau$ and $y_0$ over $\theta$ gives

\[
d_M(y_\tau,y_0)\geq|\sin\tau|.
\tag{13}
\]

In particular the Euclidean midpoint points are at distance at least one.

At zero spatial separation, combine (9)–(13) and use
$\int_0^\infty s^{-4}e^{-a/s}ds=2a^{-3}$. For $0<\tau<\pi$,

\[
\boxed{
0<G_{\mathrm{cl}}(\tau,\mathbf0)
\leq \frac{2\pi^4 C_0}{(4\pi)^{3/2}}
\left[\frac{250}{\sin^6\tau}+2\right].
}
\tag{14}
\]

The large-$s$ integral is finite because the three noncompact spatial directions contribute $s^{-3/2}$. The earlier classical screening gap can sharpen this tail but is not needed to prove (14).

Restoring the arbitrary thermal period by conformal scaling gives

\[
\beta^6G_{\mathrm{cl},\beta}(\beta/2,\mathbf0)
=\pi^6G_{\mathrm{cl},\pi}(\pi/2,\mathbf0)
\leq C_{\mathrm{cl}}<\infty.
\tag{15}
\]

Thus the normalized classical midpoint is controlled by a full kernel estimate, not merely by locating a screening pole. The constant has not been optimized.

## Fixed integer dimension

The same construction is not restricted algebraically to dimension three. For a minimally coupled scalar with integer $\Delta\geq2$ and mass squared $\Delta(\Delta-4)$, the substitution $\phi=z^\Delta\psi$ gives radial measure $z^{2\Delta-3}$ and potential $\Delta^2z^2$. Replace the auxiliary three-sphere by $S^{2\Delta-3}$ in (3). The compact factor then has dimension $2\Delta-1$, and the full lifted space has dimension $2\Delta+2$. Its sectional curvatures retain the nonnegative values in (6).

The normalized boundary kernel is

\[
G_{\mathrm{cl},\Delta}(\tau,\mathbf x)
=\frac{4\pi^{\Delta+1}}{\Gamma(\Delta)}
\mathscr G_{\Delta}\bigl((\mathbf x,y_\tau),(\mathbf0,y_0)\bigr).
\tag{16}
\]

The small-time integral is now
$\int_0^\infty s^{-\Delta-1}e^{-a/s}ds=\Gamma(\Delta)a^{-\Delta}$.
Consequently the real separated-point bound has the form
$C_\Delta[1+|\sin\tau|^{-2\Delta}]$.
This is a fixed-$\Delta$ statement. Its constants are not asserted to be uniform when the external dimension grows, and no extra finite-rank conclusion is obtained by this extension.

## Scope of the result

This is an exact estimate for the two-derivative classical scalar problem with its vacuum normalization. It contains no $N$ because that normalized classical problem contains no residual rank parameter. It does not show that the exact SYM midpoint differs from this answer by a uniformly small amount along $\lambda_N=\sqrt N$.

The dimension lift relies on the specific second-order scalar operator and black-brane metric. A controlled family of smooth, uniformly bounded Euclidean effective operators could inherit comparable heat-kernel estimates, but such a reduction with uniform normalization and remainders has not been proved for the full string theory or finite-rank gauge theory. Higher-derivative truncations cannot simply be declared positive Schrödinger operators.

Nor may (11) be continued as a positive estimate to $z_b$. It uses a real Riemannian distance between real Euclidean points and a positive heat kernel. Complexifying the boundary time removes those hypotheses; even the short-time Gaussian need no longer decay. The selected classical correlator still has its bounce singularity. Equation (14) supplies the physical midpoint leg only within the classical baseline, and leaves both the exact finite-rank transfer and the branch-sensitive bound open.
