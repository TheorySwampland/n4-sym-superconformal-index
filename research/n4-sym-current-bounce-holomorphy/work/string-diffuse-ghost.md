# Diffuse ghost Schur determinant

The component \(bc\) and \(\beta\gamma\) action with overlapping smooth gravitini has an exponentially bounded relative internal Gaussian in the same compact-cap heat prescription as [the diffuse matter determinant](string-diffuse-gaussian.md). Its relative Schur operator has order minus two, because the apparent order-minus-one term contains \(\chi^2=0\). Its principal angular average vanishes, and its generally nonzero finite heat trace is retained.

The result includes frozen full-rank antighost constraints. Their exact zero-mode determinants remain part of the body density, while their changes to the Green operators give controlled finite-rank trace terms. The finite-dimensional Schur formula requires the reciprocal version of Sylvester's identity for odd matrices; using the commuting version would give the wrong sign and determinant power.

This is a relative **internal ghost Gaussian** estimate for the specified smooth-cap realization and regulator. The [finite-prescription comparison](string-finite-prescription.md) transfers it to its stated fixed local conformal/Hadamard prescription class, keeping the same covariance and projector. The [boundary estimate](string-diffuse-ghost-boundary.md) treats the weighted external state. Neither result supplies a global supermoduli integration cycle.

## Component sign

Use the component convention in [D'Hoker–Phong, equations (2.16)–(2.17)](https://arxiv.org/html/hep-th/0110283), also recorded in [the finite odd-slice note](string-finite-odd-slice.md#finite-component-action):

\[
I_{\rm gh}-I_{\rm gh}^0=-\int\chi S_{\rm gh},
\qquad
S_{\rm gh}=\tfrac12b\gamma-\tfrac32\beta\partial c
-(\partial\beta)c.
\tag{1}
\]

The common integration normalization is absorbed in the definition of \(\chi\). Put odd coefficients to the left except that \(b\) is placed first in its kinetic row. Since \(\chi b=-b\chi\), integration by parts gives

\[
I_{\rm gh}
=bD_cc+\beta D_\gamma\gamma
+bU\gamma-\beta V_0c,
\qquad
U=\tfrac12M_\chi,
\quad V_0=M_{\partial\chi}-\tfrac12M_\chi\partial.
\tag{2}
\]

For example, the last two terms in (1) contribute
\(\tfrac32\beta\chi\partial c-\beta(\partial\chi)c-\beta\chi\partial c
=\tfrac12\beta\chi\partial c-\beta(\partial\chi)c\).
The action has no quadratic ghost seagull. Covariant derivatives and fixed connection coefficients replace \(\partial\) in bundle frames; they do not change the argument below.

## Frozen constraint and body scalar

The body negative-weight Dolbeault operators have no kernel, but their cokernels have dimensions \(m=n-3\) and \(r=n-2\) in the all-NS sphere case. Their Serre-dual zero spaces are represented by isometric maps \(Q_b,Q_\beta\). Let the frozen even antighost insertions be \(\prod_a\ell_a(b)\), and let the frozen odd constraints be \(\prod_\alpha\delta(L_\alpha\beta)\). Assume

\[
B_b:=\ell Q_b\quad\hbox{and}\quad B_\beta:=LQ_\beta
\quad\hbox{are invertible}.
\tag{3}
\]

Write \(b=Q_bb_0+b_\perp\). The shift

\[
b_0'=b_0+B_b^{-1}\ell b_\perp
\]

makes the insertion \(\det B_b\prod_a b'_{0,a}\). Its saturation kills every term of the interaction containing a remaining \(b_0'\). Thus the fluctuating antighost is exactly

\[
b_{\rm eff}=S_bb_\perp,
\qquad S_b=1-Q_bB_b^{-1}\ell.
\tag{4}
\]

Similarly, the commuting delta constraints set

\[
\beta_0=-B_\beta^{-1}L\beta_\perp,
\qquad
\beta_{\rm eff}=S_\beta\beta_\perp,
\quad S_\beta=1-Q_\beta B_\beta^{-1}L,
\tag{5}
\]

and contribute \((\det B_\beta)^{-1}\). These reductions are exact before expanding in odd parameters.

Consequently the relevant inverse kernels are the **constrained** ones,

\[
G_c=G_c^{\perp}S_b^T,
\qquad G_\gamma=G_\gamma^{\perp}S_\beta^T,
\tag{6}
\]

with the transpose determined by the bilinear action pairing. In the Hilbert/Serre identification used in [the ghost-boundary construction](string-ghost-boundary.md#uniform-localization-of-the-zero-mode-constraint), this is the familiar \(G_F=G(1-FQ^\dagger)\), where \(Q^\dagger F=1\). These are right inverses from the antighost source spaces to \(c\) and \(\gamma\); switching the order of the fermionic kernel \(\langle cb\rangle\) to \(\langle bc\rangle\) adds the usual transpose and minus sign.

The body determinant and zero-mode scalar are retained. In one chirality they are the prescribed nonzero determinant quotient times \(\det B_b/\det B_\beta\), including the selected zero-mode Gram normalization. In a diagonal nonchiral pairing the corresponding factor is

\[
Z_0=\frac{D_c}{D_\gamma}
\left|\frac{\det B_b}{\det B_\beta}\right|^2
\tag{7}
\]

when the zero bases are orthonormal. The intrinsic \(b\)-top form carries its established Weil–Petersson interpretation. Equations (4)–(6) do not add a second odd-dependent zero-mode determinant: the constraints are the frozen constraints of this very slice.

## Exact relative Schur factor

First work at a compatible finite cutoff after the constraint reduction, so both body matrices are square and invertible. For the ordered action

\[
I=bAc+\beta D\gamma+bU\gamma+\beta Vc
\]

with odd matrices \(U,V\), completing the fermionic square gives the commuting Schur matrix \(D-VA^{-1}U\). Completing the commuting square gives the fermionic Schur matrix \(A-UD^{-1}V\). Therefore

\[
\frac Z{Z_0}
=\det(1-A^{-1}UD^{-1}V)
=\det(1-D^{-1}VA^{-1}U)^{-1}.
\tag{8}
\]

The two determinants are reciprocal because

\[
\operatorname{Tr}(AB)^j=-\operatorname{Tr}(BA)^j
\tag{9}
\]

when \(A,B\) are odd rectangular matrices. Moving the initial odd factor through the remaining \(2j-1\) odd factors proves (9). The one-mode check is \(1-uv/(ad)=(1-vu/(ad))^{-1}\).

For the actual action (2), \(V=-V_0\). Define

\[
\boxed{
B_\chi=G_cUG_\gamma V_0,
\qquad
R_\chi:=\frac{Z(\chi)}{Z(0)}=\det(1+B_\chi).}
\tag{10}
\]

The alternative finite matrix expression is
\(R_\chi=\det(1+G_\gamma V_0G_cU)^{-1}\).
Every coefficient of \(B_\chi\) is even, of odd-parameter degree at least two. Thus the logarithmic determinant is a finite polynomial in odd degree. In particular \(R_\chi(0)=1\), while \(Z(0)=Z_0\) is the separately retained body scalar (7).

Frozen constraints do not mean that the deformed cokernel is frozen. In combined graded notation, let \(D\) be the body operator and let \(F\) be the fixed complement with
\(DG=1-FQ^\dagger\), \(GD=1\), \(Q^\dagger F=1\), and \(GF=0\). For the actual component perturbation \(\mathcal V_\chi\), the inverse of the augmented operator \((D+\mathcal V_\chi,F)\) is

\[
G_\chi=(1+G\mathcal V_\chi)^{-1}G,
\qquad
Q_\chi^\dagger=Q^\dagger-Q^\dagger\mathcal V_\chi G_\chi,
\]

\[
(D+\mathcal V_\chi)G_\chi=1-FQ_\chi^\dagger,
\quad G_\chi(D+\mathcal V_\chi)=1,
\quad Q_\chi^\dagger F=1.
\tag{10a}
\]

Thus the moving cokernel row is retained exactly. Equations (8)–(10) are the scalar Schur reduction of this augmented system. Its external-kernel transport is addressed separately in [the diffuse ghost boundary estimate](string-diffuse-ghost-boundary.md).

## Geometric operator datum

Use the uniformly controlled capped realization of [the Gram bound](string-gram-cap-bound.md), with area \(V\leq C_Ln\), fixed positive injectivity radius, and uniformly bounded metric and bundle derivatives to a fixed sufficient order. The ghosts use the smooth divisor-twisted bundles of that construction. Their negative-weight Dolbeault gaps are uniform; no mass gap for a target-space field is involved.

The cap metric is auxiliary. Carry the physical antighost functionals \(\ell,L\) and the holomorphic puncture orders into this realization, rather than reconstructing unrelated constraints from a new metric. In any holomorphic zero-mode basis the projector is the basis-independent product of those functionals with their pairing-matrix inverse. Changing the Gram metric changes the two normalized factors, but not that product. The resulting physical constrained kernel is therefore the same sphere kernel: a difference with the same source projector and puncture orders would be a holomorphic section of the negative puncture bundle, which has no kernel. The established cap/core norm comparison bounds the transported constraint maps. This step changes the analytic norm and trace regulator, not the covariance by an arbitrary smooth summand.

Take the odd profiles in the controlled core, extended by zero through the caps,

\[
\chi(x)=\sum_{\alpha=1}^{r}\eta^\alpha f_\alpha(x),
\qquad
\sup_x\sum_\alpha|\nabla^\nu f_\alpha(x)|^2
\leq C_{L,s}^2,
\quad |\nu|\leq s,
\tag{11}
\]

where \(s\) is one fixed sufficiently large derivative order. The intrinsic core-cutoff frame has this type of collective estimate. The constraints in (3) use its uniformly bounded duals, so their oblique projections and fixed-order Sobolev norms are bounded independently of valence.

Represent the \(\eta^\alpha\) as creation operators on \(\mathcal E=\Lambda\mathbb C^r\). Their CAR norm implies

\[
\|\nabla^\nu\chi(x)\|_{\mathcal E\to\mathcal E}
\leq C_{L,s}.
\tag{12}
\]

Apply a fixed rescaling \(\eta\mapsto\varepsilon\eta\). All constants below are independent of the dimension \(2^r\); the profiles and derivatives in (12) then have norm \(O(\varepsilon)\). Uniform elliptic regularity and the ghost gaps give fixed-order Sobolev bounds for the inverses in (6).

## Principal cancellation

Naive order counting assigns order minus one to (10), because \(V_0\) contains one derivative. That leading symbol vanishes. In a flat scalar frame,

\[
\begin{split}
B_\chi={}&\tfrac12G_cM_\chi G_\gamma M_{\partial\chi}
-\tfrac14G_cM_\chi[G_\gamma,M_\chi]\partial,
\end{split}
\tag{13}
\]

since \(\chi(x)^2=0\), including for overlapping profiles. The first term has order minus two. The commutator in the second has order minus two, so the full second term also has order minus two. With body zero projectors, the elementary inverse-commutator formula includes their finite-rank terms; they are retained below.

In covariant bundle frames, local elliptic parametrices give the same cancellation of the common principal symbol. Connection terms proportional to \(\chi^2\) vanish. The result is the uniform pair of estimates

\[
\boxed{
B_\chi:H^{-2}\to L^2,\qquad
B_\chi^\dagger:H^{-2}\to L^2,
\quad
\|B_\chi\|_{-2\to0}+\|B_\chi^\dagger\|_{-2\to0}
\leq C_L\varepsilon^2.}
\tag{14}
\]

The adjoint is used only for the positive auxiliary bound; it does not change the Grassmann multiplication in the action.

The principal trace term is also explicit. Adopt the flat Fourier convention \(D_c(k)=D_\gamma(k)=\overline k\), \(\partial(k)=k\). The identity \([G,M_\chi]=-GM_{\overline\partial\chi}G\), modulo the retained body projections, gives the homogeneous degree-minus-two symbol

\[
b_{-2}(x,k)
=\frac{\chi\,\partial\chi}{2\overline k^2}
+\frac{k\,\chi\,\overline\partial\chi}{4\overline k^3}.
\tag{15}
\]

Common derivative-normalization phases change only the fixed coefficients. The two angular harmonics are two and four. Thus

\[
\int_{|k|=1}b_{-2}(x,k)\,d\theta=0.
\tag{16}
\]

This is an actual component-ghost cancellation, not an appeal to the total critical central charge.

## Finite-rank constraint contribution

The change from an orthogonal to a frozen oblique inverse is finite rank, of width at most \(m\) or \(r\). Its factors have uniformly bounded Sobolev norms. When inserted in (10), the difference from the orthogonal Schur operator is a sum of terms factoring through these finite-dimensional coefficient spaces.

An odd multiplication can enlarge the ordinary worldsheet range of such a term; counting that range separately would be wasteful. Instead retain its coefficient-space factorization. For \(A:\mathbb C^q\otimes\mathcal E\to H\otimes\mathcal E\) and \(C:H\otimes\mathcal E\to\mathbb C^q\otimes\mathcal E\), operator Cauchy–Schwarz gives

\[
\|\operatorname{Tr}_{\rm ws}(AC)\|
\leq q\,\|A\|\,\|C\|,
\tag{17}
\]

with the graded cyclic sign retained if both factors are odd. The derivative in \(V_0\) is absorbed by the Sobolev regularity of the finite-rank factor. Since \(q\leq m+r=O(n)\), the constraint correction to the linear trace is bounded by \(C_Ln\varepsilon^2\). It is an ordinary finite trace, generally nonzero. The same factorization or the smoothing estimates handle the higher powers.

## Heat finite trace and determinant bound

Let \(\mathcal L=1+\nabla^\dagger\nabla\) be one fixed positive scalar-principal-symbol bundle Laplacian in this capped convention. Define

\[
\tau_{\mathcal L}(B_\chi)
=\operatorname{FP}_{t\downarrow0}
\operatorname{Tr}_{\rm ws}(B_\chi e^{-t\mathcal L}).
\tag{18}
\]

The trace is over worldsheet modes only, leaving an operator on \(\mathcal E\). To estimate it, use a bounded-overlap atlas of \(O_L(V)\) fixed-size charts. Subtract (15) in each chart. The remaining operator has order minus three with uniform symbol and Sobolev bounds \(O(\varepsilon^2)\), and hence an absolutely bounded trace \(C_LV\varepsilon^2\). The leading local heat integral of (15) vanishes by (16); lower heat and chart terms have the same summable bound as an order-minus-three remainder. Include the finite traces in (17). It follows that

\[
\boxed{\|\tau_{\mathcal L}(B_\chi)\|
\leq C_Ln\varepsilon^2.}
\tag{19}
\]

This does not set the finite trace to zero. The source-dependent contact information carried by it remains in the relative determinant.

For completeness, the trace-class tail can be bounded without tracing over \(2^r\) exterior states. Let \(P_j\) be dyadic worldsheet bands of \(\mathcal L\), with frequencies comparable to \(2^j\). Uniform heat bounds and (14) give

\[
\operatorname{rank}P_j\leq C_LV2^{2j},\qquad
\|B_\chi P_j\|+\|P_jB_\chi\|
\leq C_L\varepsilon^2 2^{-2j}.
\tag{20}
\]

In an orthonormal worldsheet basis define the complete square sums

\[
\|B\|_{2,c}^2=\left\|\sum_{i,j}B_{ij}^\dagger B_{ij}\right\|,
\qquad
\|B\|_{2,r}^2=\left\|\sum_{i,j}B_{ij}B_{ij}^\dagger\right\|.
\]

Summing (20) proves

\[
\|B_\chi\|\leq C_L\varepsilon^2,
\qquad
\|B_\chi\|_{2,c}^2+\|B_\chi\|_{2,r}^2
\leq C_Ln\varepsilon^4.
\tag{21}
\]

Operator Cauchy–Schwarz then gives, for \(j\geq2\),

\[
\|\operatorname{Tr}_{\rm ws}B_\chi^j\|
\leq\|B_\chi\|_{2,c}\|B_\chi\|_{2,r}
\|B_\chi\|^{j-2}.
\tag{22}
\]

Define the relative determinant by the Schur-first heat prescription

\[
\log R_{\chi,\mathcal L}
=\tau_{\mathcal L}(B_\chi)
+\sum_{j\geq2}\frac{(-1)^{j+1}}j
\operatorname{Tr}_{\rm ws}B_\chi^j.
\tag{23}
\]

Choose \(\varepsilon\) once so that \(C_L\varepsilon^2<1/2\). Equations (19)–(22) yield

\[
\|\log R_{\chi,\mathcal L}\|\leq C_Ln,
\qquad
\|R_{\chi,\mathcal L}^{\pm1}\|\leq e^{C_Ln}.
\tag{24}
\]

The Grassmann logarithm terminates, while the small norm estimate supplies a bound uniform in its degree. Acting on the exterior vacuum bounds the coefficient \(\ell^2\) norm. Restoring the odd variables and summing absolute coefficients gives the actual all-degree estimate

\[
\boxed{
\sum_I\left|[\eta_I]R_{\chi,\mathcal L}\right|
\leq e^{C_Ln}2^{r/2}\max(1,\varepsilon^{-1})^r
\leq A_L^n.}
\tag{25}
\]

The independent other chirality changes only the fixed exponential constant. Multiplication by its body scalar and the zero-mode density means multiplication by the already prescribed factors such as (7), not a second determinant of the odd-deformed ghost operator.

## Scope of the regulator

Equation (8), with its reciprocal odd Sylvester identity, is exact for a compatible finite block regulator. Equation (23) fixes a specific continuum prescription after forming the c-Schur operator. An independently heat-regularized \(\gamma\)-Schur expression or a simultaneous component-field cutoff must be compared before declaring its finite normalization identical. A finite local difference is not deleted by (16). The bound (25) retains \(\tau_{\mathcal L}\) and remains valid under any explicitly controlled change of finite local term with norm \(O(n)\).

The [quantitative finite-prescription comparison](string-finite-prescription.md) supplies that control for its fixed local Hadamard/angular/OPE class: conformal heat-weight changes leave the trace unchanged, and an allowed finite local correction has operator norm \(O_L(n)\). Its exponential and inverse have coefficient bounds \(A_L^n\). The comparison keeps the actual constrained covariance, projector, and low-mode split fixed, so it is not permission to change those data or an unspecified BV extension.

The body ghost determinant and saturation are the fixed reference factors throughout; the deformed cokernel moves according to (10a). The result estimates the odd-dependent internal factor of the actual component action in the frozen constraint slice. It does not by itself bound arbitrary external ghost states, transport in the local-coordinate bundle, moving-frame even shifts, or the global integration cycle. Those questions remain distinct from the relative determinant estimate proved here.
