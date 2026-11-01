# Chessboard energy source

There is an exact finite-regulator pressure transfer for a factorized nonlinear temperature source. An affine block-energy source instead leaves the crossing bonds unchanged, and centering that source in the vacuum exposes a boundary-energy cost. The derivation below makes both statements explicit in a quantum scalar lattice. Neither statement supplies the continuum affine-source estimate required in [real-source-moment.md](real-source-moment.md). The complementary [two-oscillator obstruction](local-energy-chessboard-obstruction.md) tests the physical affine half-bond source directly.

## Finite matrix reflection lemma

Let the Hilbert space across a spatial reflection be $\mathcal K\otimes\overline{\mathcal K}$. For Hermitian $A,B$ and a finite collection of Hermitian $C_\alpha,D_\alpha$, set

\[
H(A,B;C,D)
=A\otimes I+I\otimes\overline B
-\sum_\alpha C_\alpha\otimes\overline{D_\alpha}.
\]

Then

\[
\boxed{
\left|\operatorname{Tr}e^{-\beta H(A,B;C,D)}\right|^2
\leq
\operatorname{Tr}e^{-\beta H(A,A;C,C)}
\operatorname{Tr}e^{-\beta H(B,B;D,D)}.
}
\tag{1}
\]

The proof is a direct Duhamel expansion in the cross interactions. For each ordered list $\boldsymbol\alpha=(\alpha_1,\ldots,\alpha_n)$ and time simplex $0<s_1<\cdots<s_n<\beta$, the expanded trace is

\[
u_{A,C}(\boldsymbol\alpha,\mathbf s)
\overline{u_{B,D}(\boldsymbol\alpha,\mathbf s)},
\]

where

\[
u_{A,C}
=\operatorname{Tr}_{\mathcal K}
\left(e^{-(\beta-s_n)A}C_{\alpha_n}
e^{-(s_n-s_{n-1})A}\cdots C_{\alpha_1}e^{-s_1A}\right).
\]

All simplex weights are positive. Cauchy–Schwarz in the direct sum over lists and simplex integrals gives (1). The finite-matrix series converges absolutely. This is the reflection trace mechanism underlying the [Dyson–Lieb–Simon method](https://doi.org/10.1007/BF01106729); here the explicit expansion also permits the cross operators to depend on the source in their own half.

Nearest-neighbor models on a periodic hypercubic lattice admit repeated applications of (1). For definiteness take lattice lengths and block lengths compatible with dyadic reflection. Reflecting one block repeatedly disseminates its data throughout the torus. No assumption of commutation between the on-site and interaction operators is used.

## Affine source with an explicit crossing remainder

Consider the massive quantum scalar lattice

\[
H=\sum_x\frac{p_x^2+m^2q_x^2}{2}
+\frac J2\sum_{\langle xy\rangle}(q_x-q_y)^2,
\qquad m>0,\quad J\geq0.
\tag{2}
\]

For a strictly finite-matrix model, take $q$ real symmetric and $p$ purely imaginary Hermitian, and define all squares from those matrices. The proof does not require canonical commutation relations. Oscillator matrix truncations are one possible choice, but passage to the unbounded oscillator requires convergence of the chosen truncations and their partition functions. A fixed finite spatial lattice with $m>0$ also has the usual trace-class oscillator realization.

Partition the lattice into $M$ congruent disjoint blocks. Let $H_B$ contain the on-site terms in $B$ and only bonds with both endpoints in $B$. Thus

\[
H=\sum_B H_B+H_\partial,
\qquad
H_\partial=\frac J2\sum_{\substack{\langle xy\rangle\\x,y\text{ in different blocks}}}
(q_x-q_y)^2\geq0.
\tag{3}
\]

The affine local source is

\[
F_B(t)=\frac{\operatorname{Tr}e^{-\beta(H-tH_B)}}{\operatorname{Tr}e^{-\beta H}}.
\]

It changes only the half-Hamiltonian in (1); the crossing operators remain those of the original Hamiltonian. Dissemination consequently gives

\[
\boxed{
F_B(t)\leq
\left[
\frac{\operatorname{Tr}e^{-\beta[(1-t)\sum_BH_B+H_\partial]}}
{\operatorname{Tr}e^{-\beta H}}
\right]^{1/M}.
}
\tag{4}
\]

The source has not scaled the crossing bonds. For $0\leq t<1$,

\[
(1-t)\sum_BH_B+H_\partial
=(1-t)H+tH_\partial\geq(1-t)H.
\]

Monotonicity of the eigenvalues under an operator inequality therefore implies the one-sided comparison

\[
F_B(t)\leq
\left[\frac{Z((1-t)\beta)}{Z(\beta)}\right]^{1/M}.
\tag{5}
\]

No analogous step follows for $t<0$ from $H_\partial\geq0$; the operator inequality reverses. Equation (5) is already useful at a fixed regulator, but its vacuum normalization matters.

Let $E_0=\langle H\rangle_0$ and $e_B=\langle H_B\rangle_0$ in a translation-invariant vacuum, and define $\widetilde Z(\beta)=e^{\beta E_0}Z(\beta)$. Centering the actual block source in that vacuum gives

\[
\begin{aligned}
\log\frac{\operatorname{Tr}e^{-\beta[H-t(H_B-e_B)]}}{Z(\beta)}
&\leq\frac1M\log\frac{\widetilde Z((1-t)\beta)}{\widetilde Z(\beta)}
+\frac{\beta t}{M}\langle H_\partial\rangle_0.
\end{aligned}
\tag{6}
\]

Indeed $E_0=M e_B+\langle H_\partial\rangle_0$. Subtracting $E_0/M$ instead would cancel the final term, but would leave the observable with vacuum mean $-\langle H_\partial\rangle_0/M$. It would not be the vacuum-centered local energy. The final term in (6) is a genuine seam contribution; it cannot be deleted when taking a continuum limit.

For a spatial lattice spacing $a$ in three dimensions, a block of fixed physical size has $O(\operatorname{Area}(\partial B)/a^2)$ crossing bonds. The zero-point energy of a cutoff bond is of order $a^{-1}$ per free scalar. Thus the natural sharp-block seam scale is $\operatorname{Area}(\partial B)/a^3$, with a coefficient depending on the discretization. This power count is not needed for (6), whose finite-regulator remainder is exact. A smooth physical lapse source has a different ultraviolet analysis and is not represented by this sharp Neumann block.

## A source that does disseminate homogeneously

Write the same Hamiltonian as

\[
H=\sum_x h_x-J\sum_{\langle xy\rangle}q_xq_y,
\qquad
h_x=\frac{p_x^2+m^2q_x^2}{2}+\frac{Jz}{2}q_x^2,
\tag{7}
\]

where $z$ is the coordination number. For positive site parameters $a_x$, define

\[
\boxed{
H(\mathbf a)=\sum_x a_x h_x
-J\sum_{\langle xy\rangle}\sqrt{a_xa_y}\,q_xq_y.
}
\tag{8}
\]

Equivalently,

\[
H(\mathbf a)=\sum_xa_x\frac{p_x^2+m^2q_x^2}{2}
+\frac J2\sum_{\langle xy\rangle}
(\sqrt{a_x}q_x-\sqrt{a_y}q_y)^2.
\]

This is stable for every positive $\mathbf a$. A bond crossing a reflection plane factors exactly as

\[
-J\sqrt{a_xa_y}\,q_xq_y
=-(\sqrt{Ja_x}\,q_x)\,(\sqrt{Ja_y}\,q_y).
\tag{9}
\]

Hence (1) reflects the parameter array and produces exactly the same family (8), including the crossing bonds. Repeated site dissemination yields

\[
\boxed{
Z(\mathbf a)\leq
\prod_{x\in\Lambda} Z(a_x\beta)^{1/|\Lambda|}.
}
\tag{10}
\]

Here $Z(a\beta)$ on the right is the partition function of the original homogeneous Hamiltonian at inverse temperature $a\beta$, since $H(a\mathbf1)=aH$. The constant configuration case is equality. More generally, a block chessboard estimate first produces periodic reflected source patterns; the site estimate is available because the model is reflection positive at every nearest-neighbor bond plane.

Linear vacuum subtraction preserves this inequality. Set

\[
\widetilde H(\mathbf a)
=H(\mathbf a)-\frac{E_0}{|\Lambda|}\sum_xa_x,
\qquad
\widetilde Z(\mathbf a)=\operatorname{Tr}e^{-\beta\widetilde H(\mathbf a)}.
\]

Then

\[
\log\frac{\widetilde Z(\mathbf a)}{\widetilde Z(\mathbf1)}
\leq\frac1{|\Lambda|}\sum_x
\log\frac{\widetilde Z(a_x\beta)}{\widetilde Z(\beta)}.
\tag{11}
\]

For $a_x=1-t$ on a block $B$ and $a_x=1$ elsewhere,

\[
\boxed{
\log\frac{\widetilde Z(\mathbf a(t))}{\widetilde Z(\mathbf1)}
\leq\frac{|B|}{|\Lambda|}
\log\frac{\widetilde Z((1-t)\beta)}{\widetilde Z(\beta)},
\qquad t<1.
}
\tag{12}
\]

This exact finite-regulator inequality removes the exterior volume and transfers a homogeneous thermal-pressure bound to the nonlinear source. It holds on both sides of $t=0$. For independent scalar species the logarithms add, so the constant grows linearly in the number of species. A continuum conclusion still requires an actual limit of the source functional.

The zero-temperature consequence is

\[
E_0(\mathbf a)\geq\frac{E_0}{|\Lambda|}\sum_xa_x.
\tag{13}
\]

For the untruncated harmonic model this can also be checked directly. If $K$ is the homogeneous potential matrix and $D=\operatorname{diag}(a_x)$, the squared normal-mode frequencies are the eigenvalues of $DKD$. Consequently

\[
E_0(\mathbf a)=\frac12\operatorname{Tr}\sqrt{DKD}
=\frac12\|K^{1/2}D\|_1.
\]

The trace norm is convex in $D$. Translation-averaging $D$ to $(|\Lambda|^{-1}\sum_xa_x)I$ proves (13). Thus the favorable background behavior in (11) is a property of the nonlinear source itself.

## The contact term is indispensable

For the block source in (12), a crossing bond has coefficient $-J\sqrt{1-t}$. Expanding gives

\[
H(\mathbf a(t))
=H-tX_B+\frac{t^2}{2}Y_B+O(t^3),
\]

\[
X_B=\sum_{x\in B}h_x
-J\sum_{\langle xy\rangle\subset B}q_xq_y
-\frac J2\sum_{\langle xy\rangle\in\partial B}q_xq_y,
\qquad
Y_B=\frac J4\sum_{\langle xy\rangle\in\partial B}q_xq_y.
\tag{14}
\]

If $W(t)=\log Z(\mathbf a(t))$, then

\[
W''(0)=\beta^2\langle\delta X_B;\delta X_B\rangle_{\mathrm{KM}}
-\beta\langle Y_B\rangle.
\tag{15}
\]

The first term is the affine Duhamel susceptibility; the second is a source contact term. Removing it changes the problem. The actual energy source assigning half of the full positive gradient bond to each endpoint differs from $X_B$ by

\[
X_B-X_B^{\mathrm{physical}}
=\frac J4\sum_{\substack{\langle xy\rangle\in\partial B\\x\in B}}
(q_x^2-q_y^2).
\tag{16}
\]

For a general smooth parameter $a_x=1-tf_x$, the corresponding first-derivative difference is

\[
X_f-X_f^{\mathrm{physical}}
=-\frac J4\sum_x(\Delta_{\mathrm{lat}}f)_xq_x^2.
\tag{17}
\]

After the standard scalar continuum scaling, this is the improvement term $-\frac14\int(\Delta f)\phi^2$. It is not the four-dimensional conformal scalar coefficient $-\frac16\int(\Delta f)\phi^2$. Thus even the linear tangent of this regulator source must not be silently identified with the desired conformal stress tensor.

The positive trace in (12) is not in general a positive-measure moment-generating function in $t$. This failure can be proved in the same two-oscillator model as the [affine obstruction](local-energy-chessboard-obstruction.md). Write

\[
H=\frac12(p_1^2+p_2^2)+\frac{a^2}{2}(q_1^2+q_2^2)
+\frac\kappa2(q_1-q_2)^2,
\qquad b=\sqrt{a^2+2\kappa}>a.
\]

The normal modes $q_\pm=(q_1\pm q_2)/\sqrt2$ have frequencies $a,b$, respectively. Apply (8) with site parameters $(1-t,1)$ and $J=\kappa$. Its tangent is

\[
X=\frac H2+D_g,
\qquad
D_g=\frac12\left[p_+p_-+\frac{a^2+b^2}{2}q_+q_-\right],
\qquad
D_g|0,0\rangle=d_g|1,1\rangle,
\]

\[
d_g=\frac{(a-b)^2}{8\sqrt{ab}}.
\tag{18}
\]

The contact operator is $Y=\kappa q_1q_2/4$, with

\[
\langle Y\rangle_0
=\frac{(b-a)^2(a+b)}{32ab}.
\]

Second-order ground-state perturbation theory therefore gives

\[
\boxed{
E_0''(0)=\langle Y\rangle_0-\frac{2d_g^2}{a+b}
=\frac{(b-a)^2}{8(a+b)}>0.
}
\tag{19}
\]

For the normalized source partition function, any linear centering leaves its logarithmic curvature unchanged. At low temperature this curvature is

\[
\boxed{
W_g''(0)=-\beta\frac{(b-a)^2}{8(a+b)}+o(\beta)<0
}
\tag{20}
\]

for sufficiently large finite $\beta$. Every normalized scalar positive-measure MGF has nonnegative logarithmic curvature, equal to its variance. Thus this geometric-mean source has no such MGF representation in this regime. Strict negativity persists in sufficiently large finite oscillator matrix cutoffs by convergence at the fixed two-site regulator. BMV does not apply because the Hamiltonian pencil is nonlinear. The contact term that permits the pressure transfer therefore does not provide the positive Duhamel measure used in [real-source-moment.md](real-source-moment.md).

The arithmetic coefficient of a genuinely affine half-bond source makes the distinction especially transparent. Across a plane its scalar interaction coefficient would be $(a_L+a_R)/2$, whereas the factorization in (9) requires $\sqrt{a_La_R}$. The $2\times2$ cross-coefficient matrix with diagonal entries $a_L,a_R$ and this arithmetic off-diagonal entry has determinant

\[
a_La_R-\left(\frac{a_L+a_R}{2}\right)^2
=-\frac{(a_L-a_R)^2}{4}.
\tag{21}
\]

It is outside the positive cross-coupling cone unless the two lapses agree. Ordinary real-temperature reflection positivity cannot be invoked to replace one coefficient by the other.

## Gauge and fermion scope

The proof used an ordinary tensor-product Hilbert space and a positive cross decomposition $-\sum_\alpha C_\alpha\otimes\overline{D_\alpha}$ whose factors are functions of their own half-source. These are concrete hypotheses, not consequences of positivity of the full Gibbs trace.

For gauge theory, the physical trace is more precisely

\[
Z=\operatorname{Tr}_{\mathrm{kin}}(P_Ge^{-\beta H}),
\qquad
P_G=\int\prod_x dg_x\,U(\{g_x\}).
\]

Gauss transformations at a cut act on links crossing that cut. The projection does not have the factorized form used in the proof of (1). A link Hilbert space split, boundary gauge integration, and a positive reflection kernel must be supplied before applying that proof. Moreover, a gauge-covariant scalar bond contains $\operatorname{tr}(\phi_xU_{xy}\phi_yU_{xy}^{\dagger})$; a magnetic plaquette can cross the cut in more than one link. Neither is the single real product in (9) without additional representation data. Euclidean Wilson reflection positivity can address suitable gauge actions, but it is not an identity between the physical affine Hamiltonian source and (8).

For fermions the local algebra is graded. A crossing hopping term has the form $\psi_x^{\dagger}U_{xy}\psi_y+\mathrm{h.c.}$ and uses odd factors on each side. Its reflection signs must be included in a graded positive cone; treating those factors as commuting scalar coordinates would invalidate the Duhamel factorization above. Yukawa terms entirely within one half can be included in its $A$, but their reflection conjugation must match the chosen fermion representation, and their scaling must agree with the intended source. No decomposition implementing all these conditions for a regulator of the actual $\mathcal N=4$ SYM sequence has been established here.

## Consequence

The completed result is the finite-regulator theorem (12), together with the explicit affine remainder (6). They isolate two possible continuation tasks. One could construct the SYM counterpart of the nonlinear reflection-positive source and control its contact terms, or one could retain an affine local energy source and prove a separate boundary and vacuum estimate. The homogeneous pressure bound alone does neither. The desired positive-measure continuum source theorem and its transfer to exact thermal OPE packets remain open.
