# Finite kernel for the RR polarization frame

**Correction:** this kernel remains the kernel of the explicitly stated CM/spin frame terms. It does not include the [same-chirality connection mode](same-chirality-connection.md), which changes oscillator sectors and cannot be reduced by selecting the original RR ket BB sector before acting. Use [rr-connection-mode.md](rr-connection-mode.md) for that new contribution.

The complete canonical RR center-of-mass frame calculation can be represented by finite matrix kernels at arbitrary timelike momentum. The construction below retains the fixed inverse-picture dual, radial weights, physical reflection and ambient Lorentz pairing. Its derivatives give the local scalar term and the component outside the chosen scalar packet without replacing the kinetic pairing by a raw ket norm.

The result concerns the specified raw center-of-mass and spin-transport operator. It is an exact computational representation, not a simplification of the full string background operator or a physical mass extraction.

## Finite coefficient space

For each chirality, the $B$ oscillator sector is a Lorentz vector times a $16$-component Weyl spinor. Its coefficient space has dimension $160$. The closed $B\otimes B$ coefficient space therefore has dimension $25600$. The scalar inverse-picture dual selects this sector of the image ket, and Lorentz-current zero modes preserve it.

Keep the invariant sesquilinear pairing $\mathsf B$ between the preimage and image coefficient spaces. It contains the vector Lorentz metric on each chiral side and the Dirac intertwiner between opposite spin chiralities. It is nondegenerate on the ambient spaces but is not a positive ambient norm. Let $I_0$ denote the two rest Dirac intertwiners from the $B\otimes B$ part of $G_0\widetilde G_0$, after stripping its fixed value at $p_*=(m,\mathbf0)$. The common rest coefficient representation is obtained by mapping the image back with $I_0^{-1}$.

In that representation write

\[
\mathsf B(v,I_0w)=v^\dagger G_0w.
\tag{1}
\]

The matrix $G_0$ retains the two vector Lorentz metrics; its restriction to the transverse rest coefficient space is positive. The rest gamma-traceless projector on each chiral spatial vector-spinor space is

\[
P_{ij}=\delta_{ij}-\frac19\gamma_i\gamma_j,
\qquad \operatorname{rank}P=128.
\tag{2}
\]

Let $P_{\rm phys}=P\otimes P$, embedded in the full ambient space. No $P_{\rm phys}$ is inserted between successive boosts or currents in the kernels below.

The current matrices in the common coefficient representation are $\widehat J^{MN}=I_0^{-1}J^{MN}_{\rm image}I_0$. Their vector action is the ordinary Lorentz-vector action. In the Clifford coefficient convention of the companion scripts, the chiral spin parts are

\[
\widehat J^{0i}_{\rm spin}=\frac12(\Gamma^{0i})^{\mathsf T},
\qquad
\widehat J^{ij}_{\rm spin}=-\frac12(\Gamma^{ij})^{\mathsf T}.
\tag{3}
\]

The transpose refers to ket coefficients. The boost sign differs from the unconverted Weyl current because of the rest Dirac intertwiner; spatial rotations commute with that intertwiner. These matrices obey the Lorentz algebra together with the vector matrices. The total current is the sum of the left and right chiral actions.

## Boost and physical reflection

Take $p^0>0$, $q=-p^2>0$, and $r=\sqrt q$. Set

\[
\eta_i(p)=\frac{p_i}{|\mathbf p|}\operatorname{arsinh}\frac{|\mathbf p|}{r},
\qquad
\rho(p)=\exp\left[-\eta_i(p)\widehat J^{0i}_{\rm tot}\right],
\tag{4}
\]

with its smooth value at $\mathbf p=0$. The minus sign is the covariant ket-coefficient convention established in [rr-directional-frame.md](rr-directional-frame.md). The matrix $\rho(p)$ is homogeneous of degree zero in $p$.

The reflected scalar in the rest coefficient space also depends on $p$. Its vector reflection is determined without choosing an arbitrary untwisting:

\[
\begin{aligned}
e_i^0(p)&=p_i/r,&
e_i^j(p)&=\delta_{ij}+\frac{p_ip_j}{r(p^0+r)},\\
\mathcal R_A(p)&=1-2\left(\Pi_A+\frac{p_Ap_A^\flat}{M_A^2}\right),&
M_A^2&=q+|\mathbf p_S|^2,\\
R_{\rm little}(p)_{ij}&=e_i(p)\cdot\mathcal R_A(p)e_j(p).
\end{aligned}
\tag{5}
\]

The spin lift is the continuous lift of this orthogonal involution that equals $\Gamma^{1234}$ at rest. It can equivalently be constructed as the Clifford product of an oriented orthonormal basis of its four-dimensional negative eigenspace. Changing that basis by an oriented rotation does not change the product. On any simply connected local momentum patch this fixes the sign continuously.

Let $\tau(p)$ be the normalized reflected entangled scalar in $\operatorname{Ran}P_{\rm phys}$, formed from the vector-spinor representation of $R_{\rm little}(p)$ and the projector (2). In a real orthonormal physical basis it is the vectorization of the corresponding reflection matrix divided by $\sqrt{128}$. Thus

\[
\tau(p)^\dagger G_0\tau(p)=1.
\tag{6}
\]

Equation (5), rather than a momentum-independent reflection, is used in all derivatives. Both $\tau$ and $\rho$ are homogeneous of degree zero.

## Ket and fixed dual

The raw scalar polarization has radial degree one. The $B\otimes B$ ket receives two further powers from $G_0\widetilde G_0$; the canonical factor has degree minus two. The canonical ket therefore has radial degree one, while its canonical preimage dual has degree minus one. In the common coefficient representation their exact local expressions are

\[
\boxed{
u(p)=\frac rm\rho(p)\tau(p),
\qquad
v(p)=\frac mr\tau(p)^\dagger G_0\rho(p)^{-1}.}
\tag{7}
\]

Here $v$ is a functional, not the Euclidean adjoint of $u$. Its inverse transport follows from invariance of the original pairing $\mathsf B$ between the preimage and image representations. Equations (1) and (7) give $v(p)u(p)=1$. Replacing $v$ by $u^\dagger$ would lose both the radial inverse and the Lorentz/image transport.

For two independent momenta define the overlap and current kernels

\[
\boxed{
\begin{aligned}
K(p',p)
&=\frac r{r'}\tau(p')^\dagger G_0\rho(p')^{-1}\rho(p)\tau(p),\\
K^{MN}_J(p',p)
&=\frac r{r'}\tau(p')^\dagger G_0\rho(p')^{-1}
\widehat J^{MN}_{\rm tot}\rho(p)\tau(p).
\end{aligned}}
\tag{8}
\]

Differentiate the second argument while holding the first fixed, then set $p'=p$. This produces exactly

\[
\partial_PK|_{\rm diag}=v\partial_Pu,
\quad \partial_P\partial_QK|_{\rm diag}=v\partial_P\partial_Qu,
\quad \partial_QK_J^{MN}|_{\rm diag}=v\widehat J^{MN}_{\rm tot}\partial_Qu.
\tag{9}
\]

The distinction between differentiating the second argument and differentiating $K(p,p)=1$ is essential. The latter would erase the one-sided radial and directional overlaps being computed.

## Scalar and off-packet image

For the specified TT Hessian $H$, let

\[
A^{PQ}=\frac12H^{PQ}{}_{MN}p^Mp^N,
\qquad
B^Q=-H_P{}^Q{}_{MN}p^N\widehat J^{PM}_{\rm tot}.
\tag{10}
\]

The complete local frame term in its canonical quadratic-action frame is the explicit finite kernel

\[
\boxed{
Z_{\rm frame}(p)=
\left[A^{PQ}\partial_P\partial_QK(p',p)
-H_P{}^Q{}_{MN}p^N\partial_QK_J^{PM}(p',p)\right]_{p'=p}.}
\tag{11}
\]

No derivative acts on $A$ or $B$ in (11): they are already in the TT normal ordering of the raw operator. The principal and first-derivative coefficients of the scalar equation follow from the same kernel by the product rule.

One can retain the full ambient coefficient image instead of contracting it. Set

\[
Y(p)=A^{PQ}\partial_P\partial_Qu(p)+B^Q\partial_Qu(p).
\tag{12}
\]

The algebraic projector onto the transported physical RR coefficient space and its scalar subprojector are

\[
\Pi_{\rm phys}(p)=\rho(p)P_{\rm phys}\rho(p)^{-1},
\qquad
\Pi_R(p)=u(p)v(p)
=\rho(p)\tau(p)\tau(p)^\dagger G_0\rho(p)^{-1}.
\tag{13}
\]

Consequently

\[
\boxed{Y_{\rm off}(p)=[\Pi_{\rm phys}(p)-\Pi_R(p)]Y(p)}
\tag{14}
\]

is the component outside this scalar but inside the physical RR coefficient space, in the same canonical dual convention. It retains all intermediate temporal and gamma-trace components until the final projection. In an unnormalized basis, (13) is replaced by the usual basis matrix times inverse physical Gram times dual basis matrix; no inverse of the on-shell worldsheet $G_0$ is being used.

The unprojected $Y$ is also well-defined. The center-of-mass/spin piece alone need not be BRST closed, so neither it nor (14) is asserted to be a complete physical string source before the intrinsic and other background terms are added.

## Scope and next reduction

Equations (4)–(14) give a finite, differentiable kernel for the remaining momentum dependence and polarization image. They use no known Konishi dimension, wave equation or desired curvature coefficient. The matrix size is fixed at the first string level and has no rank dependence.

On the $p_S=0$ slice, product covariance allows a more compact tensor reduction of (9). The separate scalar-tensor calculation may use that reduction. The kernel here remains useful off that slice, where differentiating the moving reflection is unavoidable, and for obtaining the non-scalar image (14). Implementing and simplifying that general kernel, or matching it with the complete covariant scalar kinetic operator, remains further work. No new all-momentum numerical calculation is claimed in this note.
