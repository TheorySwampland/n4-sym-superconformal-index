# A nonzero local Morse period at the exact arrays

Date: 2026-10-25. Conditional on the exact-path Bloch hypothesis of the [all-rank critical-array theorem](finite-beta-conditional-all-rank-critical-array-42.md), every sufficiently large rank has an explicit local real \((N-1)\)-dimensional chain through its exact critical configuration. The complete physical action is exactly a descending quadratic on this chain. Its signed integral is nonzero, and the logarithm of its normalization relative to the exact critical value is \(O_M(N\log N)\).

The chain is contained in a polynomially small protected neighborhood of the actual configuration and uses the original regulator \(\delta_N=\beta/N^2\). Its normalization includes the full pair product, scalar Cartan factor, Weyl factor, and determinant-one coordinate Jacobian. This is a local period theorem. It does not identify the chain's coefficient in the original compact integration cycle or control the complementary integral. The new deductions await independent review.

## Exact density and trace coordinate

Put \(d=N-1\), and retain the original parameters

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
p=e^{2\pi i\tau},\qquad
\delta_N=\frac\beta{N^2}.
\tag{1}
\]

The [complete physical pair factor](finite-beta-affine-pair-normal-form.md) is

\[
W_\delta(z)=
\frac{\Gamma_e(tz;p,p)\Gamma_e(t/z;p,p)
\Gamma_e(vz;p,p)^2\Gamma_e(v/z;p,p)^2}
{\Gamma_e(z;p,p)\Gamma_e(z^{-1};p,p)}.
\tag{2}
\]

Here \(t=e^{-\delta}e^{2\pi i/5}\), \(v=e^{-(\beta-\delta/2)}e^{3\pi i/5}\). Define the full scalar factor

\[
I_1(\delta)=(p;p)_\infty^2
\Gamma_e(t;p,p)\Gamma_e(v;p,p)^2.
\tag{3}
\]

The determinant-one density is exactly

\[
\frac{I_1(\delta_N)^d}{N!}
\prod_{i<j}W_{\delta_N}(z_i/z_j)
\bigwedge_{a=1}^d\frac{dz_a}{2\pi i z_a},
\qquad z_N=(z_1\cdots z_d)^{-1}.
\tag{4}
\]

These are the normalizations of the [complete product integral](finite-beta-product-cycle-fredholm-completion-29.md), equations (5)–(7), and the modular density in [the affine pair form](finite-beta-affine-pair-normal-form.md), equation (25).

Let \(r_*=r_{M,N}^*\) be the exact trace-zero critical array. Choose a real orthonormal embedding

\[
E:\mathbb C^d\longrightarrow
\mathcal V_N:=\{r\in\mathbb C^N:\textstyle\sum_i r_i=0\},
\qquad E^TE=E^*E=I_d.
\tag{5}
\]

Orient \(E\) so that its first \(d\) row minor is positive. Orthogonality to \(N^{-1/2}\mathbf1\) gives

\[
\det E_{1:d,:}=N^{-1/2}.
\tag{6}
\]

Indeed all maximal cofactors have this modulus by appending the unit normal to the orthonormal frame. With \(r=r_*+Ex\) and \(z_i=p^{r_i}\), equation (4) becomes

\[
\boxed{
\mu_N e^{A_N(r_*+Ex)}\,dx_1\cdots dx_d,
\qquad
\mu_N=\frac{[\tau I_1(\delta_N)]^d}{N!\sqrt N},
\qquad
A_N(r)=\sum_{i<j}\log W_{\delta_N}(p^{r_i-r_j}).
}
\tag{7}
\]

The logarithms are chosen on the local protected ball. Their exponent is the exact original pair product. In particular every pair scalar in the affine form remains in \(A_N\); none is discarded as a source-independent constant.

The scalar factor causes no additional singular limit. The [regular-source identity](finite-beta-coupled-regular-source.md) and [thermal normalization](finite-beta-thermal-source-gauge-30.md) give

\[
I_1(\delta)=\frac{e^{G_\delta}}{1-t},
\qquad
G_\delta=\sum_{m\ge1}\frac{g_m(\delta)}m,
\tag{8}
\]

with a uniformly exponentially convergent complete series near \(0\le\delta\le\beta/4\). Since \(\Re(1-t)>0\), use \(\log I_1=G_\delta-\operatorname{Log}(1-t)\). Equivalently, the gamma zero and pole locations show that neither argument in (3) meets a divisor on that compact interval. Therefore

\[
0<c\le|I_1(\delta)|\le C,
\qquad
\log|I_1(\delta_N)|=\log|I_1(0)|+O(N^{-2}),
\qquad
\log|\mu_N|=-N\log N+O(N).
\tag{9}
\]

There is no additional \(U(1)\) volume or covering factor in (7).

## Finite-rank analytic bounds

Write \(L=1+\log N\). The exact-array guard, the complete pair derivatives, and the weighted inverse supply fixed-stage constants \(b_M,c_M,C_M>0\) such that the action is holomorphic on

\[
\|r-r_*\|_2<b_M/(NL)
\quad\text{inside }\mathcal V_N,
\tag{10}
\]

and its trace Hessian

\[
H_N=E^T D^2A_N(r_*)E
=N E^T J_N(r_*)E
\tag{11}
\]

obeys

\[
\boxed{
c_MN\le\sigma_{min}(H_N)
\le\sigma_{max}(H_N)\le C_MN^2L^2,
\qquad
\sup_{(10)}\|D^3A_N\|\le C_MN^3L^3.
}
\tag{12}
\]

The identity in (11) follows from \(\nabla A_N=N F_N\), with the original normalized physical force. The third-derivative bound follows from the inverse-cube pair guard and weighted Cauchy–Schwarz on two displacement increments; a pair-count factor \(N^2\) is not inserted. The companion [complete particle Hessian theorem](finite-beta-complete-particle-hessian-43.md) records these bounds and the sharper determinant estimate

\[
\boxed{\log|\det H_N|=(2N-1)\log N+O_M(N).}
\tag{13}
\]

Only the polynomial bounds (12) are needed for nonvanishing and an \(O_M(N\log N)\) normalization. Formula (13) gives the more explicit volume expansion below.

The guarded ball in (10) has no zero or pole of any full pair factor. It is simply connected, so a holomorphic logarithm exists there. This is the finite-rank logarithm used throughout; no boundary contact prescription replaces it.

## Quantitative Morse chart

Take a Takagi factorization of the complex symmetric matrix \(H_N\):

\[
H_N=U_N\Sigma_NU_N^T,
\qquad U_N^*U_N=I,
\qquad \Sigma_N>0.
\]

Fix its choices once, and put

\[
\boxed{
T_N=i\overline{U_N}\Sigma_N^{-1/2},
\qquad T_N^TH_NT_N=-I_d.
}
\tag{14}
\]

Then

\[
\|T_N\|\le C_MN^{-1/2},
\qquad \|T_N^{-1}\|\le C_MNL,
\qquad
|\det T_N|=|\det H_N|^{-1/2},
\qquad
(\det T_N)^2=\frac{(-1)^d}{\det H_N}.
\tag{15}
\]

The sign choice of \(\det T_N\) is exactly an orientation choice of the real chain; it is not omitted from its period.

For \(z\) in the normalized complex ball, define

\[
B_N(z)=-2\int_0^1(1-t)
T_N^T\,E^TD^2A_N(r_*+tET_Nz)E\,T_N\,dt.
\tag{16}
\]

Stationarity and Taylor's integral formula give the exact identity

\[
A_N(r_*+ET_Nz)-A_N(r_*)
=-\frac12 z^TB_N(z)z,
\qquad B_N(0)=I_d.
\tag{17}
\]

Every \(B_N(z)\) is symmetric. Set

\[
K_N=\|T_N\|^3\sup_{(10)}\|D^3A_N\|
\le C_MN^{3/2}L^3.
\tag{18}
\]

The bounds

\[
\|B_N(z)-I\|\le K_N\|z\|,
\qquad \|DB_N(z)\|\le K_N
\tag{19}
\]

hold whenever the connecting segment remains in (10).

Use the principal matrix square root, defined by its convergent power series near \(I\), and set

\[
\Psi_N(z)=B_N(z)^{1/2}z.
\tag{20}
\]

Symmetry of the square root implies
\(z^TB_N(z)z=\Psi_N(z)^T\Psi_N(z)\). The square-root series and its derivative give dimension-independent bounds

\[
\|\Psi_N(z)-z\|\le C K_N\|z\|^2,
\qquad
\|D\Psi_N(z)-I\|\le C K_N\|z\|.
\tag{21}
\]

Choose a fixed sufficiently small stage constant \(\rho_M>0\), and define

\[
\boxed{\rho_N=\rho_M N^{-7/2}L^{-3}.}
\tag{22}
\]

It can be chosen from (10), (12), and (18) so that on \(\|z\|<4\rho_N\),

\[
4\|T_N\|\rho_N<b_M/(NL),
\qquad
\|D\Psi_N-I\|\le\frac1{100d^2}.
\tag{23}
\]

For example first impose the explicit sufficient bound
\(\rho_N\le c\min\{b_M/(NL\|T_N\|),[d^2(1+K_N)]^{-1},1\}\), then decrease \(\rho_M\) using (12), (18). This exposes the dependence on the fixed-stage condition constants.

The map \(\Psi_N\) is injective there by its derivative bound. For \(\|y\|<2\rho_N\), the equation
\(z=y-[\Psi_N(z)-z]\) is a contraction on \(\|z\|<3\rho_N\). It defines a holomorphic inverse \(G_N\), with

\[
\boxed{
G_N(0)=0,\quad DG_N(0)=I,
\qquad
\|G_N(y)-y\|\le C K_N\|y\|^2,
\qquad
\|DG_N(y)-I\|\le C K_N\|y\|
\le C_MN^{-2}.
}
\tag{24}
\]

Thus the explicit holomorphic chart

\[
\boxed{\mathfrak m_N(y)=r_*+ET_NG_N(y)}
\tag{25}
\]

satisfies the exact Morse identity

\[
\boxed{
A_N(\mathfrak m_N(y))
=A_N(r_*)-\frac12\sum_{a=1}^d y_a^2.
}
\tag{26}
\]

Its image has outer physical radius \(C_MN^{-4}L^{-3}\), and the holomorphic chart image contains a trace ball of radius \(c_MN^{-9/2}L^{-4}\). These follow from (15), (22), and the near-identity inverse bounds. Its derivative condition number is at most \(C_M\sqrt N L\). In particular the chart radii and conditioning remain polynomial in rank at fixed stage.

## Signed local period and phase

Let

\[
\mathcal C_{M,N}
=\{\mathfrak m_N(y):y\in\mathbb R^d,\ \|y\|\le\rho_N\},
\tag{27}
\]

with the orientation induced by the chosen real \(y\)-coordinates. This is an embedded middle-dimensional chain on the exact trace sheet. It stays in the protected full-product domain. Its multiplicative image \(z_i=p^{r_i}\) is also injective on this neighborhood.

The Jacobian has a controlled complex phase. From (24), the principal matrix logarithm gives

\[
|\log\det DG_N(y)|
\le 2d\|DG_N(y)-I\|
\le C_M/N.
\tag{28}
\]

Consequently \(\det DG_N(y)=1+O_M(N^{-1})\), uniformly on the real ball. Define the positive finite Gaussian volume

\[
Z_d(\rho)=\int_{\|y\|\le\rho}e^{-\|y\|^2/2}\,d^dy>0.
\tag{29}
\]

Pulling the exact physical density (7) back by (25), with (26), proves

\[
\boxed{
\mathcal I_{M,N}^{\rm Morse}
=\mu_N e^{A_N(r_*)}\det T_N\,
Z_d(\rho_N)\,[1+\epsilon_{M,N}],
\qquad |\epsilon_{M,N}|\le C_M/N.
}
\tag{30}
\]

In particular this signed integral is nonzero at every sufficiently large integer rank. The argument does not replace it by an integral of the absolute value: after the one fixed phase \(\mu_Ne^{A_N(r_*)}\det T_N\) is removed, the entire integrand has relative complex error \(O_M(N^{-1})\) against the positive weight in (29).

Its phase is correspondingly explicit, modulo the chosen orientation:

\[
\arg\mathcal I_{M,N}^{\rm Morse}
=\Im A_N(r_*)+d\arg[\tau I_1(\delta_N)]
+\arg\det T_N+O_M(N^{-1})
\pmod{2\pi}.
\tag{31}
\]

The local logarithm branch changes \(\Im A_N(r_*)\) only by an integer multiple of \(2\pi\), leaving (30) unchanged.

## Logarithmic normalization

The volume in (29) obeys

\[
e^{-\rho^2/2}\frac{\pi^{d/2}\rho^d}{\Gamma(d/2+1)}
\le Z_d(\rho)
\le\frac{\pi^{d/2}\rho^d}{\Gamma(d/2+1)}.
\tag{32}
\]

Thus (9), (12), (15), (22), and Stirling's formula already imply

\[
\boxed{
\log|\mathcal I_{M,N}^{\rm Morse}|-
\Re A_N(r_*)=O_M(N\log N).
}
\tag{33}
\]

Using the sharper determinant estimate (13) gives, for this particular radius choice,

\[
\boxed{
\log|\mathcal I_{M,N}^{\rm Morse}|-
\Re A_N(r_*)
=-6N\log N-3N\log(1+\log N)+O_M(N).
}
\tag{34}
\]

The coefficient \(-6\) is a consequence of the selected small-ball radius. It is not claimed to be the normalization of a complete Gaussian thimble. The relevant conclusion is that this explicit signed local chain loses only \(o(N^2)\) in the logarithm relative to the exact critical value.

If the exact-path spectral hypothesis holds at an unbounded sequence of stages, the previous slow all-rank diagonal may be enlarged to absorb the fixed-stage constants in (10), (12), (18), and (28). Requiring their logarithms, and \(|\log\rho_M|\), to grow more slowly than \(\log N\) preserves polynomial radii and (33). This is an additional choice of rank thresholds, not a stage-uniform numerical estimate.

## Chain connection and remaining scope

The companion [local-chain isotopy](finite-beta-local-morse-chain-isotopy-43.md) connects (27) to the explicit affine Takagi disk

\[
\{r_*+ET_Ny:y\in\mathbb R^d,\ \|y\|\le\rho_N\}
\tag{35}
\]

inside the same protected domain. It retains the moving boundary and its side current. The affine disk itself also has a nonzero period by Taylor's formula: its action differs from \(A_N(r_*)-\|y\|^2/2\) by \(O_M(K_N\rho_N^3)\), uniformly on the disk. Thus (30) is connected to an actual local particle chain, rather than only to a formal Gaussian expression.

Neither chain is asserted to be a summand of the original compact physical cycle. A finite-level local relative class does not make its boundary current vanish, and it does not exclude cancellation with other physical chains. Establishing that incidence and controlling the remaining signed integral remain separate tasks. The result here is the quantitative nonzero local period (30), with its complete physical normalization and exact finite-rank trace constraint.

The [complete critical-action estimate](finite-beta-complete-critical-action-43.md) supplies the corresponding leading value: its coarse action differs from \(S_\delta\) by \(O(M^{-3})\), its optical discretization has normalized error \(O_M((1+\log N)^2/\sqrt N)\), and the exact Newton correction changes the unnormalized action by \(O_M(N\epsilon_N^2)\). Together with (33), this gives the benchmark quadratic modulus rate for these local signed periods under the same admissible slow-stage choice, without an original-cycle incidence conclusion.
