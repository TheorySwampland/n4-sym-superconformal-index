# A discrete optical defect at a logarithmic seam

Date: 2026-10-25. The canonical acoustic jet has an explicit fixed-row quadratic profile on the actual joined array. It contains the continuum signed \(1/\log^2\) term, the shifted-lattice defect \(H_\nu\), and a nondecaying microscopic color word. Consequently a scalar annular \(Y_2\) seminorm applied directly to individual cotangent-force rows is not uniformly bounded.

A second construction gives a stronger obstruction for the complete physical force after exact seam elimination. A single exterior optical perturbation, continued through a fixed exact seam block, has vanishing relative strain. Its reduced quadratic force nevertheless has scalar \(Y_2\) seminorm growing like \(\log N\). Its cumulative-force norm is instead \(O(1/\log N)\). Thus this is evidence for retaining a separate microscopic inner-force channel, rather than an obstruction to the [cumulative-force approach](finite-beta-discrete-primitive-newton-norm-41.md).

The work is analytic. No numerical scan or new finite-rank computation is used. All physical source modes and the original regulator are retained. The new deductions await separate independent review.

## Actual fixed-row scale

Fix a stage \(M\) and one seam of the exact coarse contour. A microscopic parameter detour supported away from the endpoint is allowed. Use the [maximum-force endpoint construction](finite-beta-all-rank-max-force-matching-36.md), optionally followed by an exact seam solve of fixed radius \(R\). The complete force tends to zero at each fixed signed endpoint label; a compact bulk optical mismatch does not affect this assertion.

Let
\[
\rho(z)=\gamma_N\log z+\beta_N+o(1),
\qquad \gamma_N\longrightarrow\gamma\ne0,
\tag{1}
\]
on the reflected endpoint branches. Choose a local scale \(\mu_N\) with
\[
s_N=\mu_N/N,\qquad
\rho(s_N)=\mu_N^{-1},
\qquad
\mu_N\sim-\frac1{\gamma\log N}.
\tag{2}
\]
An asymptotically equivalent reference scale gives the same limits below. Logarithmic \(\log\log N\) corrections are included in \(\mu_N\).

The signed mass labels belong to \(\mathbb Z+\nu\), with \(\nu\) in the fixed finite phase catalog. At each fixed label,
\[
z_a/s_N\longrightarrow a,
\qquad
\rho(z_a)-\mu_N^{-1}\longrightarrow\gamma\log|a|.
\tag{3}
\]
These are statements about the actual folded coordinates, including the optical join and acoustic correction. Their displacement from the quantile is \(O_M(\log(2+|a|)/(N L_a^2))\). The optional supported exact correction has size \(O_M(Rg_0/(N\log^2N))\). Both are \(o(s_N)\) at every fixed label, also when the permitted slow radius is used.

Let
\[
B(z)=z/\rho(z),\qquad A(z)=DB(z)
\tag{4}
\]
in a symmetric endpoint patch, with a fixed symmetric transition outside it. The constant \(D\ne0\) is fixed. Formula (3) gives
\[
A(z_a)
=D\mu_N z_a-D\gamma\mu_N^2s_N g(a)
+o_M(\mu_N^2s_N),
\qquad
g(a)=a\log|a|.
\tag{5}
\]
The first term in (5) must retain the actual coordinate \(z_a\). Replacing it by its ideal quantile value would discard the optical contribution to the result.

## Quadratic cotangent profile

Define the quadratic coefficient, without a displacement-amplitude parameter, by
\[
\mathcal Q_N^{\rm cot}[A]_i
=\frac1{2N}\sum_{j\ne i}
F_{\rm cot}''(r_i-r_j)(A_i-A_j)^2,
\qquad F_{\rm cot}(s)=2\pi\cot\pi s.
\tag{6}
\]
Its local singular part is
\[
\frac2N\sum_{j\ne i}\frac{(A_i-A_j)^2}{d_{ij}^3}.
\tag{7}
\]
Write \(f_{N,a}^{\rm cot}\) for the actual base cotangent force. Then, for every fixed finite set of signed labels,
\[
\boxed{
\mu_N^{-2}\mathcal Q_N^{\rm cot}[A]_a
=D^2\left[
f_{N,a}^{\rm cot}-4\gamma_N S_\nu(a)
\right]+o_M(1),
}
\tag{8}
\]
where
\[
S_\nu(a)=
\sum_{\substack{b\in\mathbb Z+\nu\\b\ne a}}
\frac{g(a)-g(b)}{(a-b)^2}
=H_\nu(a)-\frac{\pi^2}{2}\operatorname{sgn}(a).
\tag{9}
\]
The paired sum and \(H_\nu\) are those of the [phase-dependent endpoint correction](finite-beta-phase-seam-max-correction-36.md).

For the normalization and sign, substitute (5) in (7). The square of the affine term is \(D^2\mu_N^2 f_{N,a}^{\rm cot}\), up to the separated analytic term tending to zero at the reflected endpoint. The cross term is
\[
\frac{4D\mu_N}{N}
\sum_b
\frac{-D\gamma_N\mu_N^2s_N[g(a)-g(b)]}
{s_N^2(a-b)^2}
=-4D^2\gamma_N\mu_N^2S_\nu(a),
\tag{10}
\]
because \(Ns_N=\mu_N\). The remaining square is smaller by one power of \(\mu_N\) after the paired summation.

The extension of this finite-label calculation to the full sum retains the cancellation from [paired jet control](finite-beta-paired-logarithmic-seam-jet-40.md). One useful refined bound for \(b\) farther from the seam than a fixed evaluation label is
\[
\left|\rho(z_b)^{-1}-B'(z_a)\right|
\le
C_{M,a}\frac{1+\log(2+|b|)}{L_b\,\log N}.
\tag{11}
\]
After the affine term in (8) is removed, pair the two mass-grid tails. The derivative of their scaled kernel is bounded, for \(|b|\le N^{1/2}\), by
\[
C_{M,a}\frac{\log^2(2+|b|)}{b^2}.
\tag{12}
\]
The part with \(|b|\ge N^{1/2}\) is \(o(1)\) after scaling by \(\mu_N^{-2}\), by its extra inverse-square tail. Thus the tail beyond a fixed label \(T\) has limit superior at most
\[
C_{M,a}\frac{\log^2(2+T)}T.
\tag{13}
\]
Finite phase offsets are bounded shifts in this paired estimate. The actual joined-placement error in the desingularized kernel has an additional factor \(O_M(1/\log N)\) on every fixed or square-root-rank inner range, multiplied by a summable \(\log^2(2+|b|)/b^2\) sequence. Its only order-one contribution is already retained in the actual affine-force term \(f_{N,a}^{\rm cot}\). This proves (8), uniformly over the finite phase and remainder catalog.

No weighted convergence over every growing annulus is claimed in (8). Fixed-row convergence is sufficient for the obstruction below.

## Continuum, lattice, and color terms

Let
\[
\Omega=2\pi i\,\mathfrak a(z_j)\ne0,
\qquad
c_a=x_p-e_a
\tag{14}
\]
be the actual smooth optical coefficient and lift-color word on the corresponding side. The exact coarse density is reflected, so its cotangent force has one-sided limits
\[
f_{\rm coarse}^{\rm cot}(0^\pm)=\mp\pi^2\gamma.
\]
Complete endpoint matching therefore gives
\[
f_{N,a}^{\rm cot}\longrightarrow
-\pi^2\gamma\operatorname{sgn}(a)-\Omega c_a.
\tag{15}
\]
This uses the full smooth force; the optical coefficient is not replaced by its bare value.

Equations (8)–(15) yield the actual fixed-row profile
\[
\boxed{
\mu_N^{-2}\mathcal Q_N^{\rm cot}[A]_a
\longrightarrow
D^2\left[
\pi^2\gamma\operatorname{sgn}(a)
-4\gamma H_\nu(a)-\Omega c_a
\right].
}
\tag{16}
\]

The first term is precisely the signed continuum coefficient in [the logarithmic force modulus](finite-beta-logarithmic-force-modulus-40.md), converted from \(1/\log^2N\) to the scale \(\mu_N^2\). The second is a scalar inner-lattice correction. The third is a genuine optical term on the actual array.

The scalar profile is quantitatively controlled:
\[
|H_\nu(a)|\le\frac{C_M}{1+|a|},
\qquad
|H_\nu(a+1)-H_\nu(a)|\le\frac{C_M}{(1+|a|)^2}.
\tag{17}
\]
The second assertion follows from the established expansion
\(H_\nu(a)=1/(2a)+O_M(a^{-2})\), and telescoping gives the corresponding two-point bound. Thus, for every \(0<\alpha<1\),
\[
\sup_{A\ge1}
(1+A)\left[
\sup_{A\le|a|\le2A}|H_\nu(a)|
+A^\alpha
\sup_{\substack{a,b\text{ in one signed annulus}\\a\ne b}}
\frac{|H_\nu(a)-H_\nu(b)|}{|a-b|^\alpha}
\right]<\infty.
\tag{18}
\]
Also \(H_\nu\in\ell^2\). Its absolute partial sums are \(O_M(\log(2+A))\); absolute summability is not asserted.

Each periodic color tail has zero mean over its complete cell and is nonconstant. Its primitive is bounded. Cell averaging therefore removes the last term in (16), except for the finite exceptional join pattern. This identifies the decomposition that a mixed acoustic/optical force norm must retain.

## Failure of a naive scalar annular seminorm

For a sampled force define its particlewise scalar annular seminorm by
\[
\mathfrak A_N^\alpha(f)
=\sup_{\sigma=\pm,\;r}
L_r^2 r^\alpha
\sup_{\substack{a,b:\ \sigma a,\sigma b>0\\
r\le|z_a|,|z_b|\le2r\\a\ne b}}
\frac{|f_a-f_b|}{|z_a-z_b|^\alpha}.
\tag{19}
\]
This is the two-point part of the naive discrete scalar \(Y_2\) norm. Subtracting any one-sided scalar constant does not change it.

Choose arbitrarily large adjacent positive labels \(a,a+1\) at a color transition in one periodic tail. Such transitions occur in every bounded number of labels, since both colors occur. By (17), for all sufficiently large such \(a\),
\[
\left|
-\Omega(c_{a+1}-c_a)
-4\gamma[H_\nu(a+1)-H_\nu(a)]
\right|\ge|\Omega|/2.
\tag{20}
\]
At fixed \(a\), \(r/|z_{a+1}-z_a|\to a\) for an annulus containing this pair, and
\(L_r^2|\mu_N|^2\to|\gamma|^{-2}\).
Consequently (16) implies
\[
\liminf_{N\to\infty}
\mathfrak A_N^\alpha(\mathcal Q_N^{\rm cot}[A])
\ge c_M|D|^2a^\alpha.
\tag{21}
\]
Since \(a\) can be arbitrarily large while remaining fixed before the rank limit,
\[
\boxed{
\mathfrak A_N^\alpha(\mathcal Q_N^{\rm cot}[A])
\longrightarrow\infty.
}
\tag{22}
\]
The same is true after subtracting the sampled scalar continuum response. Taking the offending annulus beyond a fixed exact seam block leaves this conclusion unchanged.

Equation (22) concerns the retained singular cotangent component. The complete smooth quadratic source is kept as its own analytic-in-folded-position, affine-in-lift channel. It is not truncated or assumed to cancel the color term. The next construction gives an obstruction directly for the complete reduced physical force, without any such separation.

## A complete-force obstruction after exact seam elimination

Keep a fixed exact seam block \(I\) and translate its primary seam labels to a finite subset of \(\mathbb Z+\nu\). Choose a positive exterior label \(b\) much larger than its fixed radius. Let the exterior displacement be the optical spike
\[
h_{N,E}=\frac{\mu_N^2}{N}\,\mathbf1_{\{b\}},
\qquad
h_{N,I}=H_Nh_{N,E},
\qquad H_N=-J_{II}^{-1}J_{IE}.
\tag{23}
\]
All other exterior coordinates vanish. A common trace translation is immaterial.

At this scale the complete local Jacobian has the limit
\[
J_N=-\frac{2N}{\mu_N^2}\mathcal L+o_M(N/|\mu_N|^2),
\qquad
(\mathcal Lv)_a=\sum_{c\ne a}\frac{v_a-v_c}{(a-c)^2},
\tag{24}
\]
on every fixed set of labels. The full Gaussian and smooth-source derivatives are lower order. Interactions with the other seams also disappear from this finite local limit.

Thus \(Nh_N/\mu_N^2\) converges on the primary block to the finite-support vector
\[
v_E=\mathbf1_{\{b\}},
\qquad
v_I=-\mathcal L_{II}^{-1}\mathcal L_{IE}\mathbf1_{\{b\}}.
\tag{25}
\]
The principal matrix \(\mathcal L_{II}\) includes all exterior diagonal weights. It is a positive definite real Dirichlet matrix, and
\[
\|v_I\|_\infty\le C_Rb^{-2}.
\tag{26}
\]

Let the exterior spike in (23) be followed by the exact nonlinear seam retraction, and denote the quadratic coefficient of its reduced exterior force by \(q_{N,E}^{\rm red}\). The exact second-order Schur identity is
\[
q_{N,E}^{\rm red}
=\mathcal Q_{N,E}[h_N]
-T_N\mathcal Q_{N,I}[h_N],
\qquad T_N=J_{EI}J_{II}^{-1}.
\tag{27}
\]
Its complete-force scaling limit is
\[
\boxed{
\mu_N^{-1}q_{N,E}^{\rm red}\longrightarrow q_E^{\rm red},
\quad
q_a=2\sum_{c\ne a}\frac{(v_a-v_c)^2}{(a-c)^3},
\quad
q_E^{\rm red}=q_E-\mathcal L_{EI}\mathcal L_{II}^{-1}q_I.
}
\tag{28}
\]

Indeed, the singular quadratic coefficient is
\[
\frac2N
\frac{(\mu_N^2/N)^2}{(\mu_N/N)^3}
=2\mu_N.
\]
The defining sums in (28) converge absolutely. The complete analytic source and nonnearest cotangent images have total absolute quadratic force
\[
O_M\!\left(N\|h_N\|_\infty^2\right)
=O_M(|\mu_N|^4/N)=o_M(|\mu_N|).
\tag{29}
\]
Their contribution after the seam transfer remains \(o_M(|\mu_N|)\), since \(\|T_N\|_{1\to1}\le2\). Thus no physical mode is omitted from (28).

At the two exterior rows \(b+1,b+2\), equations (25)–(26) give
\[
q_{b+1}=2+O_R(b^{-7}),
\qquad
q_{b+2}=\frac14+O_R(b^{-7}),
\qquad
\|q_I\|_\infty=O_R(b^{-3}).
\tag{30}
\]
The transfer entries at either row are \(O_R(b^{-2})\), so
\[
\boxed{
q_{b+1}^{\rm red}=2+O_R(b^{-5}),
\qquad
q_{b+2}^{\rm red}=\frac14+O_R(b^{-5}).
}
\tag{31}
\]
Choose the fixed \(b\) large enough that their difference has magnitude at least one. Equations (19), (28), and (31) imply
\[
\boxed{
\mathfrak A_N^\alpha(q_N^{\rm red})
\ge c_{M,R,b}\,|\mu_N|\,\log^2N
\asymp_{M,R,b}\log N.
}
\tag{32}
\]

The displacement in (23) has bounded microscopic increment norm \(\mathcal I_N\) from the cumulative-force note, and its relative strain is \(O_M(|\mu_N|)\to0\). The exact nonlinear seam solution exists on a displacement-amplitude disk independent of rank. Hence (32) excludes a uniform quadratic bound into particlewise scalar \(Y_2\) even on that exact seam graph. It does not exclude a norm that separates the optical inner channel.

## Cumulative-force compatibility

The limit in (28) has summable tails. Outside its finite support,
\[
q_a=O_{R,b}(|a|^{-3}),
\qquad
(\mathcal L_{EI}\mathcal L_{II}^{-1}q_I)_a
=O_{R,b}(|a|^{-2}).
\tag{33}
\]
Thus \(q_E^{\rm red}\in\ell^1\). Its sum is zero: pair antisymmetry gives \(\sum_aq_a=0\), and the Dirichlet column identity gives
\[
\mathbf1_E^T\mathcal L_{EI}\mathcal L_{II}^{-1}
=-\mathbf1_I^T.
\]

There is also a uniform finite-rank bound, without inferring it merely from fixed-row convergence:
\[
\boxed{
\|q_N^{\rm red}\|_{\mathcal P_N}
\le\|q_N^{\rm red}\|_1
\le C_{M,R,b}|\mu_N|\longrightarrow0.
}
\tag{34}
\]
The raw displacement is supported on the fixed block \(I\cup\{b\}\). The complete inverse-cube guard gives \(\|\mathcal Q_N[h_N]\|_1\le C_{M,R,b}|\mu_N|\), while (29) handles all analytic images and source terms. Apply \(\|T_N\|_{1\to1}\le2\) in (27). The same supported-pair estimate gives
\[
\|F_{N,E}^{\rm red}(\epsilon)-F_{N,E}^{\rm red}(0)
-\epsilon (F_{N,E}^{\rm red})'(0)\|_{\mathcal P_N}
\le C_{M,R,b}|\mu_N|\,|\epsilon|^2
\tag{35}
\]
on a fixed small disk, after the exact nonlinear seam retraction.

The model canonical defect in (16) is compatible with this distinction as well. Its color primitive is bounded, and a truncation of \(H_\nu\) at \(A\) has absolute sum \(O_M(\log(2+A))\). Thus the explicitly modeled inner remainder
\(\mu_N^2[-4\gamma H_\nu-\Omega c]\), with a compensating total-sum correction if needed, has cumulative norm at most
\[
C_M|\mu_N|^2[1+\log(2+A)].
\tag{36}
\]
For \(A\le N\) this is \(O_M(1/\log N)\). Equation (36) is a bound for the explicit profile, not a claim that the full canonical remainder has already been decomposed uniformly over every growing annulus.

The results therefore identify a concrete division of labor. Scalar acoustic cell averages may retain the continuum \(Y_2\) description. Periodic color terms and finite seam-boundary defects require an inner optical channel; the cumulative-force norm controls the explicit defect in (28) even when the scalar annular seminorm diverges. A uniform actual-array inverse and a full canonical decomposition in that combined norm remain open.

## Verified radius for the actual supported solve

The [actual inner inverse](finite-beta-inner-seam-primitive-inverse-41.md) gives an exact supported nonlinear solve whenever
\[
R=o\!\left(\frac{L^2}{(\log L)^3}\right),
\qquad
\frac{S_R\log(2R)}L\longrightarrow0,
\qquad
L=1+\log N,
\qquad
S_R=\sum_{i\in I_R}|f_i(r)|.
\tag{37}
\]
Here \(I_R\) contains the fixed-stage seam intervals of radius \(R\), and the exterior is held fixed. The radius restriction is geometric; the second condition concerns the actual force and must be verified separately.

For every existing matched array whose maximum force is bounded by a fixed-stage constant \(G_M\), one has \(S_R\le C_MRG_M\). Consequently the nonlinear condition is verified throughout
\[
\boxed{
R=o\!\left(\frac L{\log L}\right).
}
\tag{38}
\]
This includes \(R=L^{3/4}\), \(R=L/(\log L)^2\), and the earlier slow radius bounded by \(L^{1/4}\). It uses no rate for convergence of the acoustic endpoint profile. The resulting strain is \(O_M(RG_M/L)=o_M(1)\). The exterior total-force estimate of the inner theorem remains an estimate of size \(O_M(S_R)\); it does not become a vanishing exterior maximum-force or \(Y_2\) estimate when \(S_R\) grows.

A larger range is already available on an optical joined array with a sufficiently small conditional average force, by summing the known inverse-label quadrature bound instead of estimating every row by its maximum. Let \(r^{\rm opt}\) be the actual array in [the growing optical match](finite-beta-growing-seam-optical-matching-36.md), before adding an acoustic profile correction. Choose its overlap exponent \(B=6\). Its equation (28), together with the [physical uniform quadrature estimate](finite-beta-uniform-seam-quadrature-36.md), gives
\[
|f_a(r^{\rm opt})|
\le \frac{C_M}{1+|a|}
+|\overline f_{{\rm coarse},a}|
+C_M\left[\frac{(\log L)^2}L+\frac{L^8}N\right]
\quad (|a|\le R).
\tag{39}
\]
The finite nondivisor phase catalog bounds the smallest label away from zero, so the inverse-label term sums to \(O_M(\log(2R))\), including every integer rank. Thus, with
\(\tau_{N,R}=\max_{a\in I_R}|\overline f_{{\rm coarse},a}|\),
\[
\boxed{
S_R\le C_M\left[
\log(2R)+R\frac{(\log L)^2}L
+\frac{RL^8}N+R\tau_{N,R}
\right].
}
\tag{40}
\]
If the selected guarded optical construction is based on the exact coarse contour, its conditional average force vanishes and \(\tau_{N,R}=0\). Equations (37) and (40) then verify the actual supported solve for every
\[
\boxed{
R=o\!\left(\frac{L^2}{(\log L)^3}\right),
\quad\text{in particular }R=L^{3/2}.
}
\tag{41}
\]
This statement requires the guarded optical construction on that exact coarse contour. It does not assert that every contour detour used to select a bulk cell path has zero conditional average force. For a detoured array, the additional sufficient condition is
\[
\frac{R\tau_{N,R}\log(2R)}L\longrightarrow0.
\tag{42}
\]
A fixed nonzero detour tolerance supplies only (38) by this argument. All source modes and the original regulator in (39) remain those of the actual construction.

## Missing maximum-force rate

The larger-radius application (41) is an \(\ell^1\) argument. It does not prove the stronger central maximum-force estimate
\[
\max_{|a|\le R}|f_a(r)|
\le C_M\frac{(\log L)^2}L
\tag{43}
\]
for the previously constructed phase-acoustic matched array. The acoustic construction chooses a cutoff \(A_N\to\infty\), \(A_N\le L^{1/4}\), through fixed-radius convergence and a diagonal threshold. Its cutoff error \(O_M(\log^2(2A_N)/A_N)\) has no established rate in \(L\). Choosing \(A=L^2\) requires a new uniform comparison, not merely the fixed-radius endpoint limit.

One precise sufficient missing estimate is the following. In the notation of the [endpoint calculation](finite-beta-endpoint-quadrature-inner-correction-35.md), set
\[
E_{K,a}(s)=K^{-1}R_{K,a}(s/K)+\frac2C J_a(s),
\qquad T=(\log K)^6.
\]
It would suffice to prove
\[
|E_{K,a}(a)|+
\operatorname{TV}_{[-T,T]}E_{K,a}
\le C_M\frac{(\log\log K)^q}{\log K}
\tag{44}
\]
for some fixed \(q\), uniformly for \(c_M\le|a|\le\log K\), together with the corresponding paired tail estimate. Larger target labels are already controlled by the inverse-label bound. The existing total-variation theorem bounds the exact regularized kernel itself; it does not quantify its cancellation with \(-2J_a/C\). For \(a>0\), the identity
\[
J_a(au)=\frac{u-1-u\log|u|}{a(1-u)^2}
\tag{45}
\]
removes all \(\log a\) terms and may simplify a future differentiated endpoint estimate. No claim of (44), or of (43) derived from it, is made here.
