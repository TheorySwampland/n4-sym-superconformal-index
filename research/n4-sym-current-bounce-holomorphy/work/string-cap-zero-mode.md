# Cap mode and exceptional ghost determinant

The all-NS Gram quotient admits an exact finite matrix reduction that retains the three compact \(c\) modes and the two compact \(\gamma\) modes. The exceptional-mode factor in this reduction has a two-sided exponential bound on the entire fixed-\(L\) elementary region. The remaining matrix has size \(n\), rank \(n-3\) or \(n-2\), and a uniform upper bound, but its positive determinant is not bounded below here.

This separates the small cap modes from the already controlled punctured nonzero spectrum. It gives a concrete sufficient remaining estimate: an exponential lower bound for the product of the positive eigenvalues of the even cap matrix would imply the desired upper bound for the full all-NS Gram quotient. A lower bound for the smallest eigenvalue alone is stronger than needed and is not uniform even in the cyclic example.

This Schur-product route is an alternative to the [cap Deligne comparison](string-cap-deligne.md) and [cap bound](string-gram-cap-bound.md), whose combined argument establishes the general exponential upper bound directly. The small modes below arise after adjoining the unpunctured \(T\) and \(T^{1/2}\) vacuum directions. They are distinct from the puncture-vanishing compact ghost complexes, which retain the gap used in the cap-bound route.

## Geometric convention

Use canonical cusp coordinates \(q_i\) and a fixed sufficiently small cusp radius \(r_0\). Their disks are disjoint and have identical hyperbolic metrics

\[
g_* =\frac{|dq_i|^2}{|q_i|^2\log^2|q_i|}.
\tag{1}
\]

All constants below depend on \(L,r_0\), and the fixed cutoff profile, never on \(n\). The core geometry from [the spectral estimate](string-spectral-factor.md) gives a connected truncated surface with uniform injectivity radius, area \(O(n)\), and a connected cover by \(O(n)\) fixed-radius embedded hyperbolic disks. No bounded-cuff pants decomposition is used.

Choose one radial function \(\chi_i=\chi(|q_i|)\), equal to one on \(|q_i|<r_0/2\) and zero outside \(|q_i|<r_0\). For \(a=1\) or \(a=1/2\), put

\[
E_a=K^{-a},\qquad
D_a=\bar\partial_{E_a}
\]

with the complete punctured \(L^2\) domain. The index data are

\[
\ker D_a=0,\qquad
\dim\operatorname{coker}D_a=n-d_a,
\qquad d_1=3,\quad d_{1/2}=2.
\tag{2}
\]

The negative-weight gap gives a bounded inverse on the range,

\[
K_a=(D_a^*D_a)^{-1}D_a^*,\qquad
\|K_a\|\leq g_a^{-1/2},\qquad g_a>0,
\tag{3}
\]

with \(g_a\) independent of topology. Its fixed scale is the one used in [the ghost measure note](string-ghost-measure.md); changing that scale changes only fixed constants here.

## Exact cap matrix

The local section \(e_{a,i}=(\partial_{q_i})^a\) is the single compact holomorphic vacuum mode excluded by the punctured \(L^2\) domain at the \(i\)-th NS puncture. Define

\[
A_a:\mathbb C^n\longrightarrow L^2(\Lambda^{0,1}E_a),
\qquad
A_a v=\sum_i v_i\bar\partial(\chi_i e_{a,i}).
\tag{4}
\]

The extensions \(\chi_i e_{a,i}\) themselves need not be in punctured \(L^2\), but their derivatives are smooth sections supported in the fixed annuli. The disjoint, isometric supports imply

\[
A_a^*A_a=\alpha_a I_n,
\qquad0<\alpha_a<\infty.
\tag{5}
\]

Normalize the fixed residue pairing once; this fixes the constant in (4) if a factor \(2\pi i\) is used in Serre duality.

Let \(Q_a=\operatorname{coker}D_a\), and let \(\Pi_a\) be its orthogonal projector. The exact finite cap matrix is

\[
\boxed{
S_a=A_a^*\Pi_a A_a
=\alpha_aI_n-A_a^*D_a(D_a^*D_a)^{-1}D_a^*A_a.}
\tag{6}
\]

It is positive semidefinite and satisfies \(S_a\leq\alpha_aI_n\). The map \(\Pi_aA_a\) is the connecting map in

\[
0\longrightarrow H^0(E_a)\xrightarrow{E^{\rm ev}_a}\mathbb C^n
\longrightarrow H^1(E_a(-D))\longrightarrow0.
\tag{7}
\]

Here \(E_a\) in \(H^0(E_a)\) denotes the compactified sphere bundle; \(D_a\) continues to denote the punctured analytic operator. Consequently

\[
\ker S_a=\operatorname{im}E^{\rm ev}_a,
\qquad \operatorname{rank}S_a=n-d_a.
\tag{8}
\]

The kernel statement can also be seen directly. If \(v\) is a compact holomorphic section, then

\[
w=v-\sum_i v(q_i=0)\chi_i e_{a,i}
\]

vanishes to first order at every puncture, belongs to the punctured \(L^2\) domain, and satisfies \(D_aw=-A_aE^{\rm ev}_av\). Conversely, a vanishing connecting class permits precisely such a holomorphic compact extension. Thus (8) includes the actual three and two exceptional sphere modes, with their local-coordinate values.

Let \(R_a\) be the residue matrix of a zero-mode basis of the Serre dual space, and let \(G_a\) be its \(L^2\) Gram matrix. The residue theorem and the definition of the connecting map give

\[
S_a=\overline{R_a}\,G_a^{-T}R_a^T
\tag{9}
\]

in a convention with bilinear Serre pairing. Equivalently one can conjugate (9); its spectrum is unchanged. In particular,

\[
\boxed{\det{}'S_a=\frac{\det(R_a^*R_a)}{\det G_a}.}
\tag{10}
\]

This is a matrix identity, not a determinant gluing asymptotic.

## Scalar section with the exceptional mode retained

For \(a=1\), write \(S_c=S_1\), \(E_c=E^{\rm ev}_1\), and \(G_b=G_1\). For \(a=1/2\), write \(S_\gamma=S_{1/2}\), \(E_\gamma=E^{\rm ev}_{1/2}\), and \(G_\beta=G_{1/2}\).

The exact-sequence identity in [the normalization comparison](string-critical-normalization.md) can be evaluated using an orthogonal complement of the evaluation space. If \(J_a=\det[E_a,U_a]\) and \(B_a=U_a^TR_a\), then

\[
\left|\frac{J_a}{\det B_a}\right|^2
=\frac{\det(E_a^*E_a)}{\det(R_a^*R_a)}.
\tag{11}
\]

For example, choose \(U_a=\overline{R_a}(R_a^T\overline{R_a})^{-1}\). The relations \(E_a^TR_a=0\) and \(U_a^TR_a=I\) make (11) immediate by orthogonal block determinants. Basis invariance then gives it for every allowed lift.

Combining (10)–(11) yields the exact scalar formula

\[
\boxed{
\mathfrak G_n
=\mathcal E_n\,\frac{\det{}'S_\gamma}{\det{}'S_c},
\qquad
\mathcal E_n:=\frac{\det(E_c^*E_c)}{\det(E_\gamma^*E_\gamma)}.}
\tag{12}
\]

All matrices in (12) use the same cusp-coordinate fibers and the sphere bases \((1,z,z^2)\partial_z\) and \((1,z)(\partial_z)^{1/2}\). This is the scalar section of the existing comparison, with the \(c\) and \(\gamma\) compact zero determinants explicit. It does not identify a bare nonzero determinant with that section.

Changing from canonical cusp coordinates to the prescribed graft coordinates costs at most \(e^{C_Ln}\), by the derivative bound proved in the preceding normalization note. Thus it is enough to estimate (12) in the canonical cusp frames.

## Bound for the exceptional factor

On the entire fixed-\(L\) elementary region,

\[
\boxed{e^{-C_Ln}\leq\mathcal E_n\leq e^{C_Ln}.}
\tag{13}
\]

The proof uses only fixed-rank jet transport and the negative-weight gap. It does not require a small-eigenvalue bound for the capped operator.

Choose a base point in the thick truncated surface and an embedded hyperbolic chart \(\zeta\) of fixed radius there. Let \(f(\zeta)=z\) be the compact sphere coordinate in this chart. The two global half-vector sections have local coefficients

\[
u_1=(f')^{-1/2},\qquad u_2=f(f')^{-1/2}.
\]

They obey

\[
u''+\tfrac12S(f)u=0,
\qquad u_1u_2'-u_1'u_2=1.
\tag{14}
\]

A change of their basis by a matrix in \(\operatorname{SL}(2,\mathbb C)\) makes their value/first-derivative jet matrix equal to the identity at the base point. The \(c\) basis is the symmetric square of this basis. Since \(\det\operatorname{Sym}^2 M=(\det M)^3=1\), neither determinant in \(\mathcal E_n\) changes under this simultaneous normalization.

The compact sphere coordinate is meromorphically univalent on each embedded chart. The Kraus–Nehari estimate bounds its Schwarzian on a smaller concentric disk by a constant depending only on the chart radius. One may postcompose \(f\) by a Möbius map whose pole lies outside the chart image to use the holomorphic version of the estimate; the Schwarzian is unchanged. This is the necessary Schwarzian bound in [Nehari, *The Schwarzian derivative and schlicht functions*](https://doi.org/10.1090/S0002-9904-1949-09241-8).

The linear ODE (14) therefore transports the two-dimensional jet norm by a bounded factor across each chart. Transitions between overlapping hyperbolic charts are Möbius transformations on fixed compact subdisks and have bounded jet transition factors. A connected net with \(O(n)\) vertices supplies a path with \(O(n)\) steps from the base point to each cusp reference circle. Hence

\[
\sup_{|q_i|=r_0/2}|u_j(q_i)|\leq e^{C_Ln}.
\tag{15}
\]

The conversion from a hyperbolic chart to the \(q_i\) frame on that fixed circle is universal. Cauchy's integral formula on the compactified cusp disk bounds \(u_j(0)\) by (15). The symmetric-square \(c\) coefficients obey the same form of bound. Since there are \(n\) evaluation rows but only two or three columns,

\[
E_\gamma^*E_\gamma\leq e^{C_Ln}I_2,
\qquad E_c^*E_c\leq e^{C_Ln}I_3.
\tag{16}
\]

For the lower bound, replace the metric inside each \(|q_i|<r_0\) by one fixed smooth cap metric matching the hyperbolic metric near its boundary. Call the resulting compact sphere metric \(g_{\rm cap}\). Its local densities are bounded above by a fixed multiple of the cusp density, so every punctured \(L^2\) section has capped norm at most a fixed multiple of its punctured norm.

For a compact holomorphic section \(v\), apply (3) to the section \(w\) used after (8). Since \(D_aw=-A_aE_av\),

\[
\|w\|_{L^2(g_*)}\leq C_L|E_av|,
\qquad
\|v\|_{L^2(g_{\rm cap})}\leq C_L|E_av|.
\tag{17}
\]

The second inequality follows by adding the disjoint cutoff sections; their capped norms are fixed. A local holomorphic \(L^2\)-to-jet estimate on the base disk gives the reverse control of the normalized coefficient vector by \(\|v\|_{L^2(g_{\rm cap})}\). For half-vectors the value/first-derivative jet matrix is the identity. For their symmetric squares the value/first/second-derivative jet matrix has uniformly bounded inverse: at the base point its diagonal entries are \(1,1,2\), with the only additional coefficient controlled by \(S(f)\). Therefore

\[
E_\gamma^*E_\gamma\geq c_LI_2,
\qquad E_c^*E_c\geq c_LI_3.
\tag{18}
\]

Equations (16)–(18), in fixed dimension, prove (13). This bound includes possible very large changes of the global sphere coordinate along a long chain of thick geometry: their logarithmic cost is at most the \(O(n)\) number of local chart transfers.

## Quantitative finite extension

There is an exact operator interpretation of the positive eigenvalues in (12). Adjoin the forbidden vacuum values as a finite-dimensional domain summand and define

\[
\widetilde D_a:\operatorname{Dom}(D_a)\oplus\mathbb C^n
\longrightarrow L^2(\Lambda^{0,1}E_a),
\qquad
\widetilde D_a(u,v)=D_au+A_av.
\tag{19}
\]

Equip the domain Hilbert space with the product \(L^2\oplus\ell^2\) norm. Define the triangular map

\[
T_a(u,v)=(u+K_aA_av,v).
\]

Equations (3) and (5) bound \(T_a,T_a^{-1}\) uniformly. Orthogonal decomposition of the target into \(\operatorname{ran}D_a\oplus Q_a\) gives

\[
\widetilde D_aT_a^{-1}=D_a\oplus(\Pi_aA_a).
\tag{20}
\]

Thus \(\widetilde D_a\) is surjective, its kernel has dimension \(d_a\), and its low positive singular values are, up to fixed factors, the square roots of the positive eigenvalues of \(S_a\). More precisely, the min-max principle applied to the uniformly bounded congruence in (20) compares \(\widetilde D_a^*\widetilde D_a\) with \(D_a^*D_a\oplus S_a\). Below a fixed fraction of the punctured gap, the only possible spectrum comes from the \(n-d_a\) cap eigenvalues of \(S_a\).

This finite extension is a cohomological cap model. It is not an assertion that its nonzero spectral determinant equals that of an arbitrary smooth capped metric. Replacing a full smooth cap by this model also involves its fixed local nonzero modes and the corresponding analytic gluing normalization. Equations (6), (10), and (12) already identify the scalar zero-mode section without that additional spectral assertion.

The local source construction implies only

\[
0<\lambda_j(S_a)\leq\alpha_a,
\qquad1\leq j\leq n-d_a.
\tag{21}
\]

It does not imply a uniform positive lower endpoint. The already computed cyclic family makes this failure quantitative. Using its residue matrices and diagonal Gram estimates, without repeating that calculation, one obtains

\[
\lambda_k(S_c)\asymp
\left(\frac{\min(k+1,n-3-k)}n\right)^3,
\]

\[
\lambda_k(S_\gamma)\asymp
\left(\frac{\min(k+1,n-2-k)}n\right)^2
\tag{22}
\]

in the respective ranges \(0\leq k\leq n-4\) and \(0\leq k\leq n-3\). Indeed, the squared residue-column norms are respectively \(\asymp n^{-3}\) and \(\asymp n^{-2}\), and (10) divides these by the corresponding diagonal moments. Their products remain \(e^{O(n)}\), but their smallest positive eigenvalues tend to zero. A cap proof that assumes all modes outside the fixed three/two-dimensional kernels have a uniform gap would therefore be false.

## Remaining determinant product

The exact unresolved factor is now

\[
\frac{\det{}'S_\gamma}{\det{}'S_c}.
\tag{23}
\]

The exceptional ratio is controlled by (13), and the punctured nonzero spectral ratio is controlled in [the spectral determinant note](string-spectral-factor.md). Since \(S_\gamma\leq\alpha_\gamma I_n\), the sufficient estimate

\[
\boxed{\det{}'S_c\geq e^{-C_Ln}}
\tag{24}
\]

would already imply an exponential **upper** bound for \(\mathfrak G_n\). A paired estimate of (23) could succeed even if (24) fails, so (24) is sufficient rather than necessary. A two-sided bound would additionally require control in the other direction.

The \(O(n)\)-cell construction proves bounded local sources and fixed-rank transport, but does not by itself prove (24). A valid continuation of this route must control a product of positive eigenvalues of the explicit Schur matrix (6), for example through a determinant inequality preserving its global holomorphic kernel. Merely combining the punctured gap with \(O(n)\) local cap factors omits precisely these eigenvalues. The new established statements are the exact reduction (12), the general exceptional-mode bound (13), and the spectral identification (19)–(22); no full general Gram theorem or SYM continuation result is claimed.
