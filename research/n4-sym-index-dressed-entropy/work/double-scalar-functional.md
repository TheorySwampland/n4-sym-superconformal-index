# Signed two-scalar functional

Date: 2026-10-18. The complex two-scalar reference functional has a uniform bound on symmetric holomorphic insertions. Its scalar singularity cost is only linear in rank; the remaining cost is \(O(N^2\log(1/a))\) for a gauge annulus of width \(a\). Applied to the exact physical source with \(a\asymp\beta\), this proves a whole-index chemical-phase exterior gap at a temperature threshold independent of both positive scalar decays. It does not estimate a holonomy-cell restriction, and therefore does not by itself supply the diffuse estimate or the sharp central asymptotic. These deductions have a complete argument below and await independent review.

The reference measure, exact letter splitting, regular-energy estimate, and total-variation obstruction are recorded in [double-scalar-exterior.md](double-scalar-exterior.md). The geometric two-scalar face is treated in [double-scalar-geometry.md](double-scalar-geometry.md).

## Functional estimate

For \(|x|,|y|<1\), define

\[
J_N(F;x,y)=\int_{U(N)}F(U)
\exp\left[\sum_{m\ge1}\frac{x^m+y^m-(xy)^m}{m}
p_m(U)p_{-m}(U)\right]dU.
\tag{1}
\]

The Haar measure has total mass one. Set \(r=|x|\), \(s=|y|\), and

\[
Z_N(r,s)=J_N(1;r,s)
=\sum_{k=0}^N\frac{s^k}{(s;s)_k(r;r)_{N-k}},
\qquad (r;r)_k=\prod_{j=1}^k(1-r^j).
\tag{2}
\]

For \(0<a\le1\), let \(F(z_1,\ldots,z_N)\) be symmetric and holomorphic on a neighborhood of the closed polyannulus

\[
\mathcal A_a=\{e^{-a}\le |z_i|\le e^a:\ 1\le i\le N\},
\qquad M_a(F)=\sup_{\mathcal A_a}|F|.
\tag{3}
\]

Then

\[
\boxed{\quad
|J_N(F;x,y)|\le Z_N(r,s)\,C_N(a)\,M_a(F),
\quad}
\tag{4}
\]

where an explicit admissible constant is

\[
C_N(a)=2^{N(N-1)/2}
\prod_{k=1}^{N-1}
\left[\frac{1+e^{-ak/N}}{(1-e^{-ak/N})^2}\right]^{N-k}.
\tag{5}
\]

In particular, with an absolute constant \(C\),

\[
\log C_N(a)\le CN^2+N(N-1)\log\frac1a,
\qquad
Z_N(r,s)\le
\left[\frac{1-rs}{(1-r)(1-s)}\right]^N.
\tag{6}
\]

The estimate is uniform over both scalar phases. It bounds the unnormalized signed functional; it never divides by the potentially vanishing complex number \(J_N(1;x,y)\).

## Hall–Littlewood expansion

Write \(P_\lambda(z;x)\) for the Hall–Littlewood polynomial in \(N\) variables, with zeros appended to a partition \(\lambda\) of length at most \(N\). Let \(m_j=m_j(\lambda)\), including \(m_0=N-\ell(\lambda)\), and put

\[
b_\lambda(x)=\prod_{j\ge1}(x;x)_{m_j},
\qquad
v_\lambda(x)=\frac{\prod_{j\ge0}(x;x)_{m_j}}{(1-x)^N}
=\frac{b_\lambda(x)(x;x)_{N-\ell(\lambda)}}{(1-x)^N}.
\tag{7}
\]

The finite Hall–Littlewood bilinear form uses no complex conjugation:

\[
\langle A,B\rangle_x
=\frac1{N!}\operatorname{CT}\left[
A(z)B(z^{-1})
\prod_{i\ne j}\frac{1-z_i/z_j}{1-xz_i/z_j}
\right].
\tag{8}
\]

Define \(D_\lambda(F)=v_\lambda(x)\langle FP_\lambda,P_\lambda\rangle_x\). Hall–Littlewood Cauchy expansion gives the exact identity

\[
J_N(F;x,y)
=\sum_{\ell(\lambda)\le N}
\frac{y^{|\lambda|}}{(x;x)_{N-\ell(\lambda)}}D_\lambda(F).
\tag{9}
\]

Indeed, split the kernel into the one-scalar factor and

\[
\prod_{i,j}\frac{1-xy z_i/z_j}{1-yz_i/z_j}
=\sum_{\ell(\lambda)\le N}
y^{|\lambda|}P_\lambda(z;x)b_\lambda(x)P_\lambda(z^{-1};x).
\tag{10}
\]

The diagonal factors of the one-scalar kernel contribute \((1-x)^{-N}\). Equations (7)–(8) then give (9). At fixed \(N\), the Cauchy sum converges normally on the unit torus for \(|y|<1\): the tableau bound used below bounds \(P_\lambda\) by a fixed multiple of \(s_\lambda(1^N)\), which grows at most polynomially in \(|\lambda|\). Thus bounded \(F\) may be inserted before integration.

There is a useful one-sided constant-term formula:

\[
\boxed{\quad
D_\lambda(F)=\operatorname{CT}\bigl[F(z)H_\lambda(z;x)\bigr],
\qquad
H_\lambda(z;x)=\frac{P_\lambda(z;x)}{z^\lambda}
\prod_{i<j}\frac{1-z_j/z_i}{1-xz_j/z_i}.
\quad}
\tag{11}
\]

To check the cancellation, use Weyl symmetrization

\[
P_\lambda(z^{-1};x)
=\frac1{v_\lambda(x)}\sum_{w\in S_N}
w\left[z^{-\lambda}
\prod_{i<j}\frac{1-xz_i/z_j}{1-z_i/z_j}\right].
\tag{12}
\]

The other factors in (8) are symmetric, so all \(N!\) constant terms are equal. One half of the pair product cancels and leaves (11). The geometric expansions of the surviving denominators converge absolutely on the unit torus because \(|x|<1\).

## Uniform root-cone bound

Every monomial of \(P_\lambda/z^\lambda\) lies in the negative positive-root cone. It has the form \(z^{-\nu}\), where

\[
\nu=\sum_{i<j}k_{ij}(e_i-e_j),\qquad k_{ij}\ge0.
\tag{13}
\]

For a horizontal strip \(\eta/\mu\), put \(\vartheta'_j=\eta'_j-\mu'_j\in\{0,1\}\). The Hall–Littlewood tableau factor is

\[
\psi_{\eta/\mu}(x)
=\prod_{\{j\ge1:\,\vartheta'_j=0,\ \vartheta'_{j+1}=1\}}
(1-x^{m_j(\mu)}).
\]

Every indicated \(m_j(\mu)\) is positive: the partition inequality for \(\eta'\) gives \(\mu'_j\ge\mu'_{j+1}+1\). At the step introducing the letter \(k\), the lower partition \(\mu\) has length at most \(k-1\), so the number of factors is at most \(k-1\). A tableau therefore has at most \(D=N(N-1)/2\) factors, independently of \(\lambda\). Its absolute weight is at most \(2^D\). Taking coefficientwise absolute values gives

\[
\left|P_\lambda(z;x)/z^\lambda\right|_{\rm coeff}
\preceq 2^D\,s_\lambda(z)/z^\lambda
\preceq 2^D\prod_{i<j}(1-z_j/z_i)^{-1}.
\tag{14}
\]

For the second inequality, the highest-weight representation of character \(s_\lambda\) is a quotient of its Verma module. The Poincaré–Birkhoff–Witt basis of the latter gives the product on the right, with nonnegative coefficients in the positive roots. This comparison remains valid when distinct products of roots have the same weight.

For a single root variable \(v=z_j/z_i\),

\[
\frac{1-v}{1-xv}
=1+(x-1)\sum_{k\ge1}x^{k-1}v^k,
\qquad
\left|\frac{1-v}{1-xv}\right|_{\rm coeff}
\preceq\frac{1+v}{1-v}.
\tag{15}
\]

Combining (11), (14), and (15) gives a majorant independent of both \(\lambda\) and \(x\):

\[
|H_\lambda|_{\rm coeff}
\preceq 2^D\prod_{i<j}\frac{1+z_j/z_i}{(1-z_j/z_i)^2}.
\tag{16}
\]

Write \(F=\sum_\nu F_\nu z^\nu\). Cauchy's estimate on (3) gives

\[
|F_\nu|\le M_a(F)e^{-a\|\nu\|_1}.
\tag{17}
\]

For \(\nu\) in (13), define \(h(\nu)=-\sum_i i\nu_i\ge0\). Since \(\sum_i\nu_i=0\),

\[
h(\nu)\le\frac{N-1}{2}\|\nu\|_1.
\tag{18}
\]

Evaluate the positive series in (16) at
\(\rho_i=\exp[a(N+1-2i)/(2N)]\). Then \(\rho_j/\rho_i=e^{-a(j-i)/N}\) and

\[
e^{-a\|\nu\|_1}\le e^{-a h(\nu)/N}=\rho^{-\nu}.
\tag{19}
\]

The constant term in (11) pairs only \(F_\nu\) with the coefficient of \(z^{-\nu}\). Equations (16)–(19) prove

\[
|D_\lambda(F)|\le M_a(F)C_N(a)
\tag{20}
\]

uniformly in the partition. The convergence supplied by this same majorant justifies the coefficient pairing. Inserting (20) into (9), and using

\[
|(x;x)_k|\ge(r;r)_k,\qquad
\sum_{\ell(\lambda)=k}s^{|\lambda|}=\frac{s^k}{(s;s)_k},
\]

proves (4). For completeness, \(1-e^{-t}\ge t/2\) on \(0\le t\le1\), while
\(\sum_{k=1}^{N-1}(N-k)\log(N/k)\le CN^2\).
These inequalities prove the first part of (6) without an \(N^2\log N\) loss. The second follows from

\[
\sum_{N\ge0}\nu^N Z_N(r,s)
=\frac1{(1-\nu)(\nu r;r)_\infty(\nu s;s)_\infty}.
\tag{21}
\]

Here \(Z_N\) is the complete homogeneous function of the positive alphabet \((1,r,r^2,\ldots,s,s^2,\ldots)\); its sum is \((1-rs)/[(1-r)(1-s)]\).

## Physical analytic source

Use \(x=x_1\), \(y=x_2\), \(w=x_3\), with \(pq=xyw\). Assume \(r,s<1\) and

\[
|w|,|p|,|q|\le e^{-c\beta},
\tag{22}
\]

with fixed positive \(c\) and the remaining normalized decays in a compact set. The exact letter is

\[
f_m=x^m+y^m-(xy)^m+g_m,\qquad
g_m=(1-x^m)(1-y^m)
\frac{w^m-p^m-q^m+(pq)^m}{(1-p^m)(1-q^m)}.
\tag{23}
\]

Set

\[
R_N(z)=\sum_{m\ge1}\frac{g_m}{m}p_m(z)p_{-m}(z).
\tag{24}
\]

The actual \(U(N)\) index is \(J_N(e^{R_N};x,y)\). Uniformly in both scalar radii and every fugacity phase,

\[
|g_m|\le\frac{Ce^{-c\beta m}}{(1-e^{-c\beta m})^2},
\quad
\sum_{m\ge1}\frac{|g_m|}{m}\le\frac C{\beta^2},
\quad
\sum_{m\ge1}|g_m|e^{2am}\le\frac C{\beta^2}
\tag{25}
\]

whenever \(0<a\le c'\beta\), for a sufficiently small fixed \(c'>0\). In particular, (24) converges normally on a neighborhood of \(\mathcal A_a\).

For \(z_i=e^{t_i+i\theta_i}\), \(|t_i|\le a\), write \(z_i^0=e^{i\theta_i}\). Termwise comparison gives

\[
|p_m(z)p_{-m}(z)-p_m(z^0)p_{-m}(z^0)|
\le N^2(e^{2am}-1).
\tag{26}
\]

Consequently,

\[
|R_N(z)-R_N(z^0)|
\le 2aN^2\sum_{m\ge1}|g_m|e^{2am}
\le\frac{CaN^2}{\beta^2}.
\tag{27}
\]

Choose \(a=c'\beta\). Applying (4) to \(e^{R_N}\), and absorbing \(\log(1/\beta)\) into \(C/\beta\), proves

\[
\boxed{
\log|I_N^U|
\le\max_{U\in U(N)}\Re R_N(U)
+\frac{CN^2}{\beta}
+N\log\frac{1-rs}{(1-r)(1-s)}.
}
\tag{28}
\]

All constants are independent of the positive scalar decays. This is a signed functional estimate with the entire physical source retained.

For \(SU(N)\), divide by

\[
I_1^U=\frac{1-xy}{(1-x)(1-y)}
\exp\left(\sum_{m\ge1}\frac{g_m}{m}\right).
\tag{29}
\]

The ratio-dependent \(U(N)\) integral equals its \(SU(N)\) counterpart before this abelian removal. Therefore (28) becomes

\[
\boxed{
\log|I_N^{SU}|
\le\max_U\Re R_N(U)+\frac{CN^2}{\beta}
+N\log\frac{1-rs}{(1-r)(1-s)}
+\log\frac4{1-rs}+\frac C{\beta^2}.
}
\tag{30}
\]

The scalar terms in (30) remain explicit; they are not absorbed into a constant claimed uniform at the boundary.

## Chemical-phase exterior

Let \(\rho\) be a probability measure on the gauge circle and define

\[
\mathcal E^{\rm reg}_{\beta,t,\theta}(\rho)
=\sum_{m\ge1}\frac{\Re g_m}{m}|\rho_m|^2.
\tag{31}
\]

For an empirical measure, \(\Re R_N=N^2\mathcal E^{\rm reg}\). The uniform regular-energy analysis of double-scalar-exterior.md, equation (13), gives fixed nested neighborhoods of the two dominant chemical-phase configurations and constants \(\gamma>0\), \(\beta_0>0\) such that on their exterior

\[
\sup_\rho\mathcal E^{\rm reg}_{\beta,t,\theta}(\rho)
\le\frac{C_0-\gamma}{\beta^2t_pt_q},
\qquad C_0=\frac{\pi^3}{6\sqrt3}.
\tag{32}
\]

The constants are uniform as both first scalar decay ratios tend to zero, while \(t_p,t_q,t_3\) stay in their prescribed compact set. The analytic formal central maximum has the same uniform leading value

\[
P(\beta t)=\frac{C_0}{\beta^2t_pt_q}+O(\beta^{-1}).
\tag{33}
\]

The compact limiting-phase argument for (33) uses bounded electric ratios and permits two zero electric ratios; the two-scalar face calculation in double-scalar-geometry.md also gives this leading value directly.

Combining (30)–(33), then reducing \(\beta_0\), proves a fixed \(c_0>0\) such that

\[
\boxed{
\begin{aligned}
\log|I_N^{SU}(\theta)|
\le{}&(N^2-1)P(\beta t)-\frac{c_0N^2}{\beta^2}\\
&+N\log\frac{1-rs}{(1-r)(1-s)}
+\log\frac4{1-rs}+\frac C{\beta^2}
\end{aligned}
}
\tag{34}
\]

throughout the chemical-phase exterior. This is an estimate for the actual whole gauge integral. At any fixed strict pair of scalar radii, the explicit scalar costs are \(o(N^2)\), so (34) has a fixed quadratic-rank gap for sufficiently large \(N\). The temperature threshold is independent of the scalar decays; the rank threshold may depend on them. No estimate uniform under an arbitrary \(N\)-dependent approach of both scalar radii to one is asserted.

## Scope

Equation (4) controls analytic insertions before any gauge restriction. A hard indicator of a diffuse holonomy cell is not such an insertion. Therefore (34) resolves the whole-index chemical-phase exterior estimate, while the diffuse holonomy contribution inside the dominant chemical boxes still requires an additional cancellation argument compatible with the physical cover. Inside those boxes, (28) alone has an \(O(N^2/\beta)\) error and does not give the sharp central pressure.

The large total variation exhibited in double-scalar-exterior.md is consistent with (4): those concentrating configurations defeat a bound for arbitrary bounded insertions, whereas (4) uses analyticity and a quantitative annulus norm. Neither replacing the complex reference by its signed total mass nor treating its absolute value as a positive probability measure is used here.
