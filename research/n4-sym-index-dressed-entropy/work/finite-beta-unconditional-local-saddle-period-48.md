# A nonzero local saddle period for the exact pure-band array

Date: 2026-10-27. The unconditional exact critical arrays from [batch 47](finite-beta-consecutive-grid-critical-array-47.md) admit an actual middle-dimensional local descending disk for the complete physical action at every sufficiently large integer rank. Its signed period is nonzero, retains the full determinant and every seam mode, and has the triangular quadratic action rate after a sufficiently slow stage diagonal:

\[
\boxed{
 \mathcal I_N^{\mathrm{loc}}
 =\exp\!\left[N^2S_0+o(N^2)\right],
 \qquad
 S_0=\frac{\pi\sqrt{15}}{10}+\frac{7\pi i}{10}.
}
\tag{1}
\]

The complex expression uses the critical-action sheet already fixed in batch 47 and the explicitly specified logarithm of the local normalization below. In particular its branch-independent modulus statement is
\(N^{-2}\log|\mathcal I_N^{\mathrm{loc}}|\to\pi\sqrt{15}/10\).

This establishes a local period, not a nonzero global Lefschetz coefficient or a surviving contribution to the original compact integral. The disk has a specified nonempty boundary. No complementary chain or its period is discarded. The new deductions await separate independent review.

## Complete physical form

Set \(d=N-1\), \(L=1+\log N\), and retain

\[
 \tau=-\frac1{10}+\frac{i}{2\sqrt{15}},
 \qquad p=e^{2\pi i\tau},
 \qquad \delta_N=\frac{\pi}{\sqrt{15}\,N^2}.
\tag{2}
\]

Use the full pair factor and scalar factor of [the physical local-period normalization](finite-beta-local-morse-period-43.md):

\[
\begin{aligned}
 W_\delta(z)&=
 \frac{\Gamma_e(tz;p,p)\Gamma_e(t/z;p,p)
       \Gamma_e(vz;p,p)^2\Gamma_e(v/z;p,p)^2}
      {\Gamma_e(z;p,p)\Gamma_e(z^{-1};p,p)},\\
 I_1(\delta)&=(p;p)_\infty^2
       \Gamma_e(t;p,p)\Gamma_e(v;p,p)^2,\\
 t&=e^{-\delta}e^{2\pi i/5},
 \qquad
 v=e^{-(\pi/\sqrt{15}-\delta/2)}e^{3\pi i/5}.
\end{aligned}
\tag{3}
\]

Let \(r_*=r_{M,N}^*\) be the trace-zero exact critical array from batch 47. All sufficiently large stages \(M\) are available; there is no remaining optical Bloch or seam-period determinant hypothesis. Choose a real orthonormal trace embedding

\[
 E:\mathbb C^d\longrightarrow
 \mathcal V_N=\{r\in\mathbb C^N:\textstyle\sum_i r_i=0\},
 \qquad E^TE=E^*E=I_d,
 \qquad \det E_{1:d,:}=N^{-1/2}>0.
\tag{4}
\]

Write
\[
 A_N(r)=\sum_{i<j}\log W_{\delta_N}(p^{r_i-r_j}).
\tag{5}
\]
Its value at \(r_*\) is fixed by the continued contact sheet in [the complete action theorem](finite-beta-positive-band-action-limit-46.md), as applied to the consecutive-grid arrays in batch 47. Extend this value to the protected simply connected neighborhood below. In the independent coordinates \(z_1,\ldots,z_d\), with \(z_N=(z_1\cdots z_d)^{-1}\), the original physical top form is

\[
 \Omega_N=
 \frac{I_1(\delta_N)^d}{N!}
 \prod_{i<j}W_{\delta_N}(z_i/z_j)
 \bigwedge_{a=1}^d\frac{dz_a}{2\pi i z_a}.
\tag{6}
\]

Under \(r=r_*+Ex\), \(z_i=p^{r_i}\), it is exactly

\[
\boxed{
 \Omega_N=\mu_N e^{A_N(r_*+Ex)}\,dx_1\cdots dx_d,
 \qquad
 \mu_N=\frac{[\tau I_1(\delta_N)]^d}{N!\sqrt N}.
}
\tag{7}
\]

The factor \(N^{-1/2}\) is the trace-coordinate minor in (4), not a mode deleted from a determinant. The complete Cartan factor is bounded and bounded away from zero as \(\delta\to0\), so

\[
 \log|\mu_N|=-N\log N+O(N).
\tag{8}
\]

Every pair scalar in (3) remains in (5); all physical source modes remain in both the action and its derivatives.

## Polynomial control including the seam

The new [pure-band Hessian bound](finite-beta-pure-band-hessian-bound-48.md) specializes the full particle estimate to the now-established exact arrays. At each fixed sufficiently large stage there are positive constants \(b_M,c_M,C_M\), independent of rank, such that the local action is holomorphic on

\[
 \|r-r_*\|_2<\frac{b_M}{NL}
 \quad\text{in }\mathcal V_N.
\tag{9}
\]

This ball avoids every vector zero and every chiral zero or pole. Its radius comes from the actual logarithmic seam gap, not from a bulk minimum-spacing assumption. With

\[
 H_N=E^TD^2A_N(r_*)E
     =N E^TJ_N(r_*)E,
\tag{10}
\]

the same theorem gives

\[
\boxed{
 c_MN\le\sigma_{\min}(H_N),\qquad
 \|H_N\|\le C_MN^2L^2,\qquad
 \sup_{(9)}\|D^3A_N\|\le C_MN^3L^3,
}
\tag{11}
\]

after decreasing \(b_M\) by a fixed factor if necessary. It also proves the sharper full determinant estimate

\[
\boxed{
 \log|\det H_N|=(2N-1)\log N+O_M(N).
}
\tag{12}
\]

In particular the logarithmic tips do not create an \(N\log\log N\) loss in the determinant. Their row weights have an integrable logarithm, and they are retained in the estimate rather than removed by a seam Schur determinant. The only omitted direction is exact common translation, already removed by the physical trace constraint.

## Exact descending coordinate

Take a Takagi factorization \(H_N=U_N\Sigma_NU_N^T\), with \(U_N\) unitary and \(\Sigma_N\) positive diagonal, and fix

\[
 T_N=i\overline U_N\Sigma_N^{-1/2}.
\tag{13}
\]

Then

\[
\begin{gathered}
 T_N^TH_NT_N=-I_d,\qquad
 \|T_N\|\le C_MN^{-1/2},\qquad
 \|T_N^{-1}\|\le C_MNL,\\
 |\det T_N|=|\det H_N|^{-1/2},\qquad
 (\det T_N)^2=(-1)^d/\det H_N.
\end{gathered}
\tag{14}
\]

These are singular-value bounds on a complex symmetric Hessian. They do not assume that its ordinary eigenvalues are real or that its real part is definite.

For complex \(z\) whose image and connecting segment stay in (9), define the symmetric analytic matrix

\[
 B_N(z)=-2\int_0^1(1-s)
 T_N^TE^TD^2A_N(r_*+sET_Nz)ET_N\,ds.
\tag{15}
\]

Exact stationarity and Taylor's formula imply

\[
 A_N(r_*+ET_Nz)-A_N(r_*)
   =-\tfrac12z^TB_N(z)z,\qquad B_N(0)=I_d.
\tag{16}
\]

For
\[
 K_N=\|T_N\|^3\sup_{(9)}\|D^3A_N\|
       \le C_MN^{3/2}L^3
\tag{17}
\]
one has \(\|B_N(z)-I\|\le K_N\|z\|\) and \(\|DB_N(z)\|\le K_N\). The principal matrix-square-root series therefore gives the analytic map

\[
 \Psi_N(z)=B_N(z)^{1/2}z
\tag{18}
\]

with dimension-independent bounds

\[
 \|\Psi_N(z)-z\|\le CK_N\|z\|^2,
 \qquad
 \|D\Psi_N(z)-I\|\le CK_N\|z\|.
\tag{19}
\]

Choose a sufficiently small positive stage constant \(\rho_M\), and put

\[
\boxed{\rho_N=\rho_MN^{-5/2}L^{-4}.}
\tag{20}
\]

On the complex ball \(\|z\|<4\rho_N\), equations (9), (14), and (17) ensure

\[
 4\|T_N\|\rho_N<\frac{b_M}{NL},
 \qquad
 \|D\Psi_N-I\|\le\frac{C_M}{NL}<\frac14.
\tag{21}
\]

The map is injective there. For \(\|y\|<2\rho_N\), the equation \(z=y-[\Psi_N(z)-z]\) is a contraction in the ball \(\|z\|<3\rho_N\). It defines a holomorphic inverse \(G_N\), satisfying

\[
 G_N(0)=0,\quad DG_N(0)=I,\qquad
 \|G_N(y)-y\|\le CK_N\|y\|^2,\qquad
 \|DG_N(y)-I\|\le\frac{C_M}{NL}.
\tag{22}
\]

Because \(B_N^{1/2}\) is symmetric, the resulting chart

\[
 \mathfrak m_N(y)=r_*+ET_NG_N(y)
\tag{23}
\]

has the exact identity

\[
\boxed{
 A_N(\mathfrak m_N(y))
 =A_N(r_*)-\frac12\sum_{a=1}^d y_a^2.
}
\tag{24}
\]

This is an explicit construction, so the dimension dependence of the Morse lemma is not hidden in an unspecified chart radius. Its image has outer physical radius \(C_MN^{-3}L^{-4}\), and contains a trace ball of radius \(c_MN^{-7/2}L^{-5}\). Both scales are polynomial.

## Actual local relative cycle

Define

\[
 D_{M,N}=
 \{\mathfrak m_N(y):y\in\mathbb R^d,\ \|y\|\le\rho_N\},
\tag{25}
\]

oriented by the ordered real coordinates \(y_1,\ldots,y_d\). It is an embedded real \(d\)-disk in the actual complex trace space. Its multiplicative image \(z_i=p^{r_i}\) is injective on this protected neighborhood. No divisor is crossed.

On the entire disk the imaginary action is constant, and its real action decreases exactly radially:

\[
 \operatorname{Im}A_N=\operatorname{Im}A_N(r_*),
 \qquad
 \operatorname{Re}A_N=\operatorname{Re}A_N(r_*)-\|y\|^2/2.
\tag{26}
\]

The boundary lies on the level
\(\operatorname{Re}A_N=\operatorname{Re}A_N(r_*)-\rho_N^2/2\).
Thus (25) is an admissible local relative cycle for that sublevel boundary. It is the exact local descending disk in the flat metric of the Morse coordinates, pulled back to the physical chart. No assertion that it is the trajectory disk for a preassigned global Euclidean metric is needed.

The determinant phase is controlled despite the growing dimension. Since \(d=N-1\), the principal logarithm of the near-identity matrix in (22) gives

\[
 |\log\det DG_N(y)|
 \le 2d\|DG_N(y)-I\|
 \le\frac{C_M}{L}.
\tag{27}
\]

Consequently
\(\det DG_N(y)=1+O_M(L^{-1})\)
uniformly on the real disk. The chosen radius is larger than the \(N^{-7/2}L^{-3}\) normalized radius in the earlier conditional Morse construction: the sufficient requirement here is \(dK_N\rho_N\to0\), not \(d^2K_N\rho_N=O(1)\).

## Nonzero signed integral

Let

\[
 Z_d(\rho)=\int_{\|y\|\le\rho}e^{-\|y\|^2/2}\,d^dy>0.
\tag{28}
\]

Pulling the exact form (7) back by (23) gives

\[
\boxed{
 \mathcal I_{M,N}^{\mathrm{loc}}
 =\int_{D_{M,N}}\Omega_N
 =\mu_Ne^{A_N(r_*)}\det T_N\,Z_d(\rho_N)
       [1+\epsilon_{M,N}],
 \qquad
 |\epsilon_{M,N}|\le\frac{C_M}{L}.
}
\tag{29}
\]

For every fixed stage this signed integral is nonzero at every sufficiently large integer rank. Indeed, after removal of the single constant phase \(\mu_Ne^{A_N(r_*)}\det T_N\), the integrand has uniformly small relative complex error against a strictly positive weight. No estimate of an absolute-value integral is substituted for the signed integral.

Both the Takagi determinant and the orientation remain explicit. Reversing the orientation changes the sign in (29); it does not affect nonvanishing or the modulus rate. The phase is

\[
 \arg\mathcal I_{M,N}^{\mathrm{loc}}
 =\operatorname{Im}A_N(r_*)
   +d\arg[\tau I_1(\delta_N)]
   +\arg\det T_N+O_M(L^{-1})
 \pmod{2\pi}.
\tag{30}
\]

## Determinant and volume entropy

The finite Gaussian volume obeys

\[
 e^{-\rho^2/2}
 \frac{\pi^{d/2}\rho^d}{\Gamma(d/2+1)}
 \le Z_d(\rho)\le
 \frac{\pi^{d/2}\rho^d}{\Gamma(d/2+1)}.
\tag{31}
\]

Combining (8), (12), (14), (20), and Stirling's formula gives the fixed-stage expansion

\[
\boxed{
 \log|\mathcal I_{M,N}^{\mathrm{loc}}|
 -\operatorname{Re}A_N(r_*)
 =-5N\log N-4N\log(1+\log N)+O_M(N).
}
\tag{32}
\]

The three \(N\log N\) costs are the Weyl factor, the full Hessian determinant, and the chosen small disk volume. Formula (32) includes all \(N-1\) physical trace modes; no seam factor or growing-dimensional volume has been suppressed. In particular

\[
 \log|\mathcal I_{M,N}^{\mathrm{loc}}|
 =\operatorname{Re}A_N(r_*)+O_M(N\log N).
\tag{33}
\]

The coefficient \(-5\) belongs to the explicit truncation radius (20). It is not the normalization of a complete Gaussian thimble. Only the subquadratic cost is needed for (1).

## All-integer stage diagonal

Collect the finitely many fixed-stage constants used in (9)–(33), the reciprocal positive constants, and \(|\log\rho_M|\) into \(A_M^{\mathrm{bd}}\ge2\). Enlarge the stage thresholds already used for the critical-array and action limits so that

\[
 \log N_M\ge M A_M^{\mathrm{bd}}.
\tag{34}
\]

Choose the thresholds increasingly, and let \(M(N)\) be the active stage. Then \(M(N)\to\infty\) at every sufficiently large integer rank, all fixed-stage constructions apply, and

\[
 \frac{A_{M(N)}^{\mathrm{bd}}}{1+\log N}\longrightarrow0,
 \qquad
 \epsilon_{M(N),N}\longrightarrow0.
\tag{35}
\]

The chart radii retain fixed polynomial exponents up to \(N^{o(1)}\) factors. The error \(O_M(N)\) in (32) becomes \(o(N\log N)\), hence certainly \(o(N^2)\). The action theorem gives, on its fixed physical sheet,

\[
 \frac{A_N(r_*)+d\log[\tau I_1(\delta_N)]}{N^2}
 \longrightarrow S_0.
\tag{36}
\]

For a precise complex logarithm of (29), use that sheet in (36), the positive real logarithms of \(N!\), \(\sqrt N\), and \(Z_d\), any representative of \(\log\det T_N\) with imaginary part in \((-\pi,\pi]\), and the small logarithm of \(1+\epsilon_{M,N}\). Its exponential is exactly the actual signed integral, and all terms beyond (36) are \(o(N^2)\). This proves (1).

## Remaining global question

The result supplies exact nondegenerate critical arrays, their complete critical-action limit, a quantitatively protected descending disk, and a nonzero local signed period with subquadratic normalization loss. The missing step for the original index is global: one must determine an invariant incidence with a completed ascending chain and control the actual complementary signed integral.

Inserting a disk into a homologous representative by a local isotopy does not by itself settle that step. Its moving boundary produces a complementary current, as recorded in [the physical patch construction](finite-beta-physical-morse-patch-44.md). Nothing in (29) bounds that complementary period or prevents cancellation at the same \(N^2\) rate.
