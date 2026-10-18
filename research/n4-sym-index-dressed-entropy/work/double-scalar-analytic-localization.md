# Analytic two-scalar localization

Date: 2026-10-18. A polynomial in the collective first Fourier mode gives an exact analytic central–diffuse decomposition of the two-scalar index. The diffuse term has a fixed quadratic-rank action gap, uniformly as both positive scalar decays tend to zero. Its proof retains the signed reference functional and uses no hard gauge restriction. The remaining central term is an explicit closed gauge integral with an analytic insertion; identifying it with a local saddle remains a separate problem. The argument below awaits independent review.

The signed functional estimate is [double-scalar-functional.md](double-scalar-functional.md), and the required regular-source coercivity is [double-scalar-exterior.md](double-scalar-exterior.md), equation (11).

## Collective statistic

For nonzero gauge variables, define the symmetric Laurent polynomial

\[
Q_N(z)=1-\frac{p_1(z)p_{-1}(z)}{N^2},
\qquad p_{\pm1}(z)=\sum_{i=1}^Nz_i^{\pm1}.
\tag{1}
\]

On the unit gauge torus, writing \(z_i=e^{2\pi i u_i}\),

\[
\begin{aligned}
0\le Q_N(z)&=1-\left|\frac1N\sum_i e^{2\pi i u_i}\right|^2\le1,\\
Q_N(z)&=\frac1{N^2}\sum_{i,j}
\bigl[1-\cos 2\pi(u_i-u_j)\bigr]\\
&\le\frac{2\pi^2}{N^2}\sum_{i,j}d_{\mathbb T}(u_i-u_j)^2.
\end{aligned}
\tag{2}
\]

The statistic is invariant under a simultaneous gauge rotation. Let
\(\mathcal A_a=\{e^{-a}\le|z_i|\le e^a\}\), and let \(z^0_i=z_i/|z_i|\). Then

\[
|Q_N(z)-Q_N(z^0)|\le e^{2a}-1=:\varepsilon(a).
\tag{3}
\]

Indeed, every ratio \(z_i/z_j\) changes by at most \(e^{2a}-1\). The averaging in (1) removes any rank factor. This is why a polynomial of degree \(K\) in \(Q_N\) has an annulus cost of order \(aK\), rather than \(aKN\).

## Polynomial partition

Fix constants

\[
0<q_0<\tau<q_1<1.
\tag{4}
\]

They do not depend on rank, temperature, or scalar decay. For any integer \(K\ge1\), set \(k=\lceil K\tau\rceil\) and

\[
\begin{aligned}
D_K(q)&=\sum_{j=k}^K\binom Kj q^j(1-q)^{K-j},\\
C_K(q)&=\sum_{j=0}^{k-1}\binom Kj q^j(1-q)^{K-j}.
\end{aligned}
\tag{5}
\]

These are polynomials, with the exact identity

\[
C_K(q)+D_K(q)=1\qquad(q\in\mathbb C).
\tag{6}
\]

On \([0,1]\) they lie in \([0,1]\). Put

\[
\begin{aligned}
c_j&=d(\tau\Vert q_j)
=\tau\log\frac\tau{q_j}
 +(1-\tau)\log\frac{1-\tau}{1-q_j}>0,\\
A_j&=\frac\tau{q_j}+\frac{1-\tau}{1-q_j},
\qquad j=0,1.
\end{aligned}
\tag{7}
\]

For real \(q\in[0,1]\),

\[
D_K(q)\le e^{-c_0K}\quad(q\le q_0),
\qquad
C_K(q)\le e^{-c_1K}\quad(q\ge q_1).
\tag{8}
\]

The following complex versions retain this localization. If \(|w-q|\le\eta\), where \(q\in[0,1]\), then

\[
\begin{aligned}
|C_K(w)|,\ |D_K(w)|&\le e^{2\eta K},\\
|D_K(w)|&\le e^{-c_0K+A_0\eta K}
&&\text{if }q\le q_0,\\
|C_K(w)|&\le e^{-c_1K+A_1\eta K}
&&\text{if }q\ge q_1.
\end{aligned}
\tag{9}
\]

To prove the first inequality, bound the sum of the absolute values of all binomial terms by
\((|w|+|1-w|)^K\le(1+2\eta)^K\).
For the second, use

\[
\lambda_0=\log\frac{\tau(1-q_0)}{q_0(1-\tau)}>0,
\qquad B_0=1-q_0+e^{\lambda_0}q_0.
\]

Since \(j\ge k\ge K\tau\) on the summation range,

\[
\begin{aligned}
|D_K(w)|
&\le e^{-\lambda_0K\tau}
\bigl(|1-w|+e^{\lambda_0}|w|\bigr)^K\\
&\le e^{-\lambda_0K\tau}
\bigl[B_0+(1+e^{\lambda_0})\eta\bigr]^K\\
&\le e^{-c_0K+A_0\eta K}.
\end{aligned}
\tag{10}
\]

Here \(-\lambda_0\tau+\log B_0=-c_0\) and \((1+e^{\lambda_0})/B_0=A_0\). The third inequality follows with the same calculation at \(q_1\), where \(\lambda_1<0\); the condition \(j\le k-1<K\tau\) gives the required reversed exponential inequality. Thus rounding introduces no extra factor.

Applying (9) with \(w=Q_N(z)\), \(q=Q_N(z^0)\), and \(\eta=\varepsilon(a)\) proves all the required annulus bounds. The insertion has Laurent degree at most \(2K\), introduces no gauge poles, and remains holomorphic after any substitution into nonzero gauge variables.

## Signed diffuse estimate

Use the exact splitting from double-scalar-functional.md,

\[
\begin{aligned}
J_N(F;x,y)&=\int_{U(N)}F(U)
\exp\left[\sum_{m\ge1}\frac{x^m+y^m-(xy)^m}{m}
p_m(U)p_{-m}(U)\right]dU,\\
R_N(z)&=\sum_{m\ge1}\frac{g_m}{m}p_m(z)p_{-m}(z),
\qquad I_N^U=J_N(e^{R_N};x,y).
\end{aligned}
\tag{11}
\]

The first two scalar radii satisfy \(r=|x|<1\), \(s=|y|<1\). The other decays stay in their prescribed positive compact set. The source is holomorphic on \(\mathcal A_a\) for \(a\le c_*\beta\), with

\[
|R_N(z)-R_N(z^0)|\le\frac{C aN^2}{\beta^2}.
\tag{12}
\]

Suppose a real baseline \(P\) obeys the following torus bound in a dominant chemical phase box:

\[
\Re R_N(z^0)
\le N^2P-\frac{\kappa N^2}{\beta^2}Q_N(z^0)
+\frac{B N^2}{\beta},
\qquad \kappa>0.
\tag{13}
\]

The constants are uniform in both positive scalar decays. The established source estimate supplies (13): combine double-scalar-exterior.md (11) with (2), first using \(P=\Re F_0\). One may instead use the global formal central pressure \(P(\beta t)\), because on the fixed chemical boxes \(\Re F_0\le P(\beta t)+O(\beta^{-1})\); the formal cubic differs from its leading central value by that order uniformly on the compact scaled parameters. Absorb this change into \(B\).

Let

\[
g=\kappa q_0,
\qquad
K=\left\lceil\frac{\Lambda N^2}{\beta^2}\right\rceil,
\qquad
\Lambda\ge\frac g{c_0},
\qquad a=c_*'\beta,
\tag{14}
\]

where \(c_*'>0\) is a fixed admissible annulus constant. On the portion of \(\mathcal A_a\) with \(Q_N(z^0)\le q_0\), use the second inequality in (9). On its complement, use the action loss in (13) and the first inequality in (9). Together with (12), these give

\[
\begin{aligned}
\log\sup_{\mathcal A_a}|e^{R_N}D_K(Q_N)|
\le{}&N^2P+\frac{B N^2}{\beta}
+\frac{C aN^2}{\beta^2}
+\max\{2,A_0\}\varepsilon(a)K\\
&-\min\left\{c_0K,\frac{gN^2}{\beta^2}\right\}\\
\le{}&N^2P-\frac{gN^2}{\beta^2}
+\frac{C_\Lambda N^2}{\beta}.
\end{aligned}
\tag{15}
\]

The ceiling in (14) contributes only \(O(a)\) to the last annulus term. Every constant in (15) is independent of both scalar gaps.

The analytic-functional theorem states

\[
|J_N(F;x,y)|\le
Z_N(r,s)\,\mathfrak C_N(a)\sup_{\mathcal A_a}|F|,
\qquad
\log\mathfrak C_N(a)\le CN^2+N(N-1)\log\frac1a,
\tag{16}
\]

where

\[
Z_N(r,s)\le\mathcal S(r,s)^N,
\qquad
\mathcal S(r,s)=\frac{1-rs}{(1-r)(1-s)}.
\tag{17}
\]

Apply (16) to the full analytic insertion in (15). For a sufficiently small \(\beta_0>0\), independent of both scalar decays,

\[
\boxed{
\log\bigl|J_N(e^{R_N}D_K(Q_N);x,y)\bigr|
\le N^2P-\frac{gN^2}{2\beta^2}
+N\log\mathcal S(r,s),
\qquad 0<\beta<\beta_0.
}
\tag{18}
\]

This is a signed diffuse estimate for a precisely defined analytic insertion. The error absorbed into the gap is \(O(N^2/\beta)\), including the functional norm. It is not a total-variation estimate.

## Closed central remainder

Define the two actual closed integrals

\[
I_{N,\mathrm{cen}}^U
=J_N(e^{R_N}C_K(Q_N);x,y),
\qquad
I_{N,\mathrm{dif}}^U
=J_N(e^{R_N}D_K(Q_N);x,y).
\tag{19}
\]

Equation (6) gives the exact identity

\[
\boxed{I_N^U=I_{N,\mathrm{cen}}^U+I_{N,\mathrm{dif}}^U.}
\tag{20}
\]

The source and phase dependence in (19) are literal, not optimized inside the integral. For fixed radii and independent phases, take \(x=e^{-\beta t_1+i\theta_1}\), \(y=e^{-\beta t_2+i\theta_2}\), \(p=e^{-\beta t_p+i\theta_p}\), \(q=e^{-\beta t_q+i\theta_q}\), and \(w=pq/(xy)\). Then

\[
g_m=(1-x^m)(1-y^m)
\frac{w^m-p^m-q^m+(pq)^m}{(1-p^m)(1-q^m)}.
\]

Thus \(I_{N,\mathrm{cen}}^U\) depends on all four independent chemical phases through the reference kernel and the complete source. At fixed \(N,\beta\), the chosen integer \(K\) and the polynomial coefficients are fixed; the insertion has no further phase or scalar-gap dependence. Both terms in (19) are holomorphic in fugacities throughout the strict convergence domain, and are closed integrals on the original gauge cycle. Their continuation still requires the original scalar-pole residue bookkeeping.

No division by a complex reference partition function occurs. For \(SU(N)\), divide all three terms by the same nonzero abelian factor

\[
I_1^U=\frac{1-xy}{(1-x)(1-y)}
\exp\left(\sum_{m\ge1}\frac{g_m}{m}\right).
\tag{21}
\]

The decomposition remains exact, and (18), with \(P=P(\beta t)\), implies

\[
\boxed{
\begin{aligned}
\log|I_{N,\mathrm{dif}}^{SU}|
\le{}&(N^2-1)P(\beta t)-\frac{gN^2}{2\beta^2}
+N\log\mathcal S(r,s)\\
&+\log\frac4{1-rs}+\frac C{\beta^2}.
\end{aligned}
}
\tag{22}
\]

The last term includes the change from \(N^2P\) to \((N^2-1)P\). At fixed strict scalar radii, the explicit scalar costs are \(o(N^2)\). The temperature threshold is uniform at the two-scalar face, while the necessary rank threshold may depend on the scalar gaps.

The chemical-phase exterior also admits (18) for both \(C_K\) and \(D_K\), with a possibly smaller positive gap: use the uniform exterior source bound from double-scalar-functional.md (32), together with the first inequality in (9). Its additional annulus cost is again \(O(N^2/\beta)\). Thus the entire chemical-phase torus reduces to the central filtered integral inside the two dominant phase boxes, plus terms with a fixed quadratic-rank gap.

## Geometric meaning and remaining step

For a real gauge configuration with mean \(m=N^{-1}\sum_i e^{2\pi i u_i}\ne0\), let \(u_*=\arg(m)/(2\pi)\) modulo one. For \(0<d\le1/2\),

\[
\frac1N\#\{i:d_{\mathbb T}(u_i-u_*)\ge d\}
\le\frac{1-\sqrt{1-Q_N}}{1-\cos(2\pi d)}
\le\frac{Q_N}{1-\cos(2\pi d)}.
\tag{23}
\]

Hence the region \(Q_N\le q_1\) is concentrated in a physical arc once \(q_1\) is chosen small relative to that arc width and the allowed external fraction. It can still contain a sparse set of external eigenvalues. The polynomial is exponentially close to one on \(Q_N\le q_0\), and exponentially close to zero on \(Q_N\ge q_1\); its transition lies between these sets.

The remaining object is exactly (19), with the explicit insertion (5) and degree (14). Its integrand has the original scalar poles and no new gauge poles. It is therefore available for a contour deformation or a grouped Young-diagram representation without introducing a hard boundary into the gauge cycle.

Equations (8)–(9) do not justify replacing this closed central integral by a hard central-cell restriction. Such a replacement would require control of a nonanalytic insertion against a reference measure whose diffuse total variation has quadratic-rank scalar-gap divergence. Nor does the present result identify the central filtered integral with the local Gaussian or eliminate its sparse configurations. The exact analytic decomposition and its signed diffuse bound resolve the localization step only in the stated analytic sense.

## Compact contour leakage

The cutoff itself is controlled on a compact complex clump without reference to the scalar kernel. Suppose every point of a proposed compact contour has

\[
z_i=z_*e^{\xi_i},\qquad |\xi_i|\le r_*.
\]

Pair the ordered indices in (1). Since the common center cancels,

\[
Q_N(z)=-\frac1{N^2}\sum_{i,j}
\bigl[\cosh(\xi_i-\xi_j)-1\bigr],
\qquad
|Q_N(z)|\le\cosh(2r_*)-1=:q_*.
\tag{24}
\]

Applying (9) with the real comparison point \(q=0\) yields

\[
|C_K(Q_N)-1|=|D_K(Q_N)|
\le e^{-(c_0-A_0q_*)K}.
\tag{25}
\]

In particular, choose the fixed compact clump width so that \(A_0q_*\le c_0/2\). The cutoff then differs from one by at most \(e^{-c_0K/2}\) everywhere on that compact steepest contour. This estimate does not depend on its orientation and introduces no scalar boundary loss.

For any rigorously defined local contour integral with full complex density \(\Omega_N\), let \(V_N=\int|\Omega_N|\) on that contour. Equation (25) gives the exact error allowance

\[
\left|\int\Omega_N C_K(Q_N)-\int\Omega_N\right|
\le e^{-c_0K/2}V_N.
\tag{26}
\]

Relative to an explicit nonzero normalization \(M_N\), a sufficient condition is \(\log(V_N/|M_N|)\le B_\Gamma N^2/\beta^2+o(N^2/\beta^2)\), with \(B_\Gamma\) uniform in the scalar gaps. Increasing the fixed \(\Lambda\) so that \(c_0\Lambda/2>B_\Gamma\) then makes the normalized leakage exponentially small. More generally, the exact requirement is \(e^{-c_0K/2}V_N/|M_N|\to0\). Equation (26) controls removal of the filter on an already justified compact contour. It does not prove that the full closed central integral can be deformed onto that contour, or bound the complementary cycles and residues.

## Analytic error transfer and closure

The same signed functional can control an approximation error directly, provided the error is a global analytic insertion on the specified annulus. For any symmetric holomorphic \(F_N^{\rm app}\), define

\[
E_N=e^{R_N}C_K(Q_N)-F_N^{\rm app}.
\]

Linearity and (16) give

\[
\left|I_{N,\mathrm{cen}}^U-J_N(F_N^{\rm app};x,y)\right|
\le Z_N(r,s)\mathfrak C_N(a)\|E_N\|_{\mathcal A_a}.
\tag{27}
\]

This keeps all scalar cancellations in the reference functional. It also specifies the required strength of a normalized source approximation. If \(\Phi\) is a proposed sharp exponent and

\[
\|e^{-N^2\Phi}E_N\|_{\mathcal A_a}\le e^{-\eta_N},
\]

then

\[
\log\left|e^{-N^2\Phi}
\bigl[I_{N,\mathrm{cen}}^U-J_N(F_N^{\rm app};x,y)\bigr]\right|
\le-\eta_N+N\log\mathcal S(r,s)+\log\mathfrak C_N(a).
\tag{28}
\]

At fixed temperature, the sufficient condition for an exponentially negligible error is \(\eta_N\ge\log\mathfrak C_N(a)+N\log\mathcal S(r,s)+\gamma N^2\) for some \(\gamma>0\). A local Taylor approximation alone does not establish such a global norm estimate. Nor does a small fixed logarithmic source error, or a bound only of order \(e^{-cN}\), automatically survive the quadratic-rank functional norm. The \(O(N^2/\beta)\) allowance used for diffuse suppression cannot be substituted for sharp pressure in this step.

The precise remaining upper-bound target is

\[
\log|I_{N,\mathrm{cen}}^{SU}(\theta)|
\le (N^2-1)P(\beta t)+o(N^2)
\tag{29}
\]

uniformly on the two dominant chemical boxes, at each fixed admissible radius, and on any additional radius neighborhood needed for coefficient extraction. Together with (20), (22), and the chemical-phase exterior bound, this would close the corresponding whole-torus sharp upper estimate. A matching central asymptotic additionally requires a nonzero leading contribution and a relative remainder estimate; neither follows from the analytic cutoff or the functional norm. Possible routes are a deformation of the closed filtered cycle with all residues controlled, or an analytic source model for which both the sharp integral and the quantitative error in (28) are proved.

There is a useful sufficient condition that needs strong approximation only on the central part of the annulus. Put \(L=N^2/\beta^2\), let \(M_N\ne0\) be an explicit proposed normalization, and suppose \(G_N^{\rm app}\) is globally holomorphic on \(\mathcal A_a\). Write \(H_N=e^{R_N}-G_N^{\rm app}\). Assume fixed \(\kappa_*>0\), \(B_*\ge0\) give

\[
\begin{aligned}
|H_N(z)|&\le |M_N|e^{-\kappa_*L}
&&\text{when }Q_N(z^0)<q_1,\\
|H_N(z)|&\le |M_N|e^{B_*L}
&&\text{on all of }\mathcal A_a.
\end{aligned}
\tag{30}
\]

The cutoff bounds then imply

\[
\frac{\|C_K(Q_N)H_N\|_{\mathcal A_a}}{|M_N|}
\le\max\left\{
e^{-\kappa_*L+2\varepsilon(a)K},
e^{B_*L-[c_1-A_1\varepsilon(a)]K}
\right\}.
\tag{31}
\]

Increase the fixed \(\Lambda\), if necessary, so that \(\Lambda>(B_*+\kappa_*)/c_1\). With \(K=\lceil\Lambda L\rceil\) and sufficiently small \(\beta\), the right side is at most \(e^{-\kappa_*L/2}\). Applying (27) with \(F_N^{\rm app}=C_K(Q_N)G_N^{\rm app}\), and then taking rank large at fixed strict scalar radii, gives

\[
\frac{|I_{N,\mathrm{cen}}^U-J_N(C_K(Q_N)G_N^{\rm app};x,y)|}{|M_N|}
\le e^{-\kappa_*N^2/(4\beta^2)}.
\tag{32}
\]

The temperature threshold in this implication is independent of the scalar gaps if the hypotheses in (30) are. This condition separates local accuracy from global analytic growth, and never divides by a possibly vanishing model source. A nonzero limiting value of the normalized model integral would then transfer through (32). Ordinary Taylor control on a smaller compact saddle box does not establish (30): its central annular region includes every configuration with small collective \(Q_N\), including sparse external particles, and the model must have a global holomorphic extension with the stated growth. These are explicit remaining hypotheses, not consequences of the local light-interface theorem.

## Quadratic annulus cost

The preceding estimates can be sharpened for the actual collective statistic. The improvement concerns the cutoff itself; it does not supply the missing holomorphic model in (30). Write

\[
z_j=e^{x_j+i\theta_j},\qquad |x_j|\le a,\qquad
p(z)=1-Q_N(z),\qquad p_0=p(z^0)\in[0,1].
\]

Then the following rank-independent inequalities hold:

\[
\boxed{
|p(z)|+|1-p(z)|\le\cosh(2a),\qquad
|p(z)|\le p_0+E(a),\qquad
|1-p(z)|\le1-p_0+E(a),
\quad E(a)=2\sinh^2a.
}
\tag{33}
\]

For the first inequality, put \(e=N^{-1/2}(1,\ldots,1)^T\), \(D=\operatorname{diag}(e^{x_j})\), and \(w=N^{-1/2}(e^{-i\theta_j})_j\). The rank-one operator

\[
P=(De)(D^{-1}e)^*,\qquad P^2=P,
\qquad w^*Pw=p(z)
\]

is an idempotent with norm \(\kappa=\|De\|\|D^{-1}e\|\). Its numerical range is contained in the ellipse with foci zero and one and major-axis length \(\kappa\). To see this directly, on the span of its two defining vectors its matrix in a suitable orthonormal basis is \(\left(\begin{smallmatrix}1&s\\0&0\end{smallmatrix}\right)\), with \(s^2=\kappa^2-1\). The larger eigenvalue of its Hermitian part in direction \(e^{i\phi}\) is

\[
\frac{\cos\phi+\sqrt{\cos^2\phi+s^2}}2,
\]

which is precisely the support function of that ellipse. The orthogonal complement only adds the value zero. Thus \(|p|+|1-p|\le\kappa\). The limiting orthogonal case is the interval \([0,1]\).

For completeness, the elementary Kantorovich bound gives \(\kappa\le\cosh(2a)\). If \(r_j=e^{2x_j}\in[m,M]\), then \(r_j+mM/r_j\le m+M\). Average this inequality and apply the arithmetic–geometric mean inequality to obtain

\[
\left(\frac1N\sum_jr_j\right)
\left(\frac1N\sum_jr_j^{-1}\right)
\le\frac{(m+M)^2}{4mM}
\le\cosh^2(2a).
\tag{34}
\]

In fact the same proof replaces \(2a\) by the actual logarithmic radial span \(\max_jx_j-\min_jx_j\), because common rescaling leaves \(p\) unchanged.

The two plateau inequalities in (33) follow from an orthogonal-projection estimate. For any orthogonal projection \(P_0\) and any unit vector \(w\), Cauchy–Schwarz and the arithmetic–geometric mean inequality imply

\[
|w^*DP_0D^{-1}w|
\le\frac{\|P_0Dw\|^2+\|P_0D^{-1}w\|^2}{2}
=w^*(CP_0C+SP_0S)w,
\]

where \(C=\operatorname{diag}(\cosh x_j)\) and \(S=\operatorname{diag}(\sinh x_j)\). Moreover,

\[
\|CP_0C-P_0\|
\le(\cosh a-1)(\cosh a+1)=\sinh^2a,
\qquad \|SP_0S\|\le\sinh^2a.
\tag{35}
\]

Apply this estimate first to \(P_0=ee^*\), then to \(I-ee^*\). Their real-torus expectations are \(p_0\) and \(1-p_0\), respectively, proving (33). This argument is uniform even at \(p_0=0\) or one. The complex difference \(p(z)-p_0\) can still be of order \(a\); the improvement is specifically for the moduli used in the binomial estimate.

Consequently the actual filters satisfy

\[
\boxed{
\begin{aligned}
|C_K(Q_N(z))|,\ |D_K(Q_N(z))|
&\le\cosh(2a)^K\le e^{2Ka^2},\\
|D_K(Q_N(z))|&\le e^{-c_0K+A_0E(a)K}
&&\text{if }Q_N(z^0)\le q_0,\\
|C_K(Q_N(z))|&\le e^{-c_1K+A_1E(a)K}
&&\text{if }Q_N(z^0)\ge q_1.
\end{aligned}
}
\tag{36}
\]

The first line follows by summing the full binomial absolute majorant. For the other lines, the proof of (10) uses only the separate upper bounds on \(|Q_N|\) and \(|1-Q_N|\), so (33) replaces \(\varepsilon(a)\) by \(E(a)\) in that proof. The constants \(c_j,A_j\) are unchanged. This also sharpens (31) to

\[
\frac{\|C_K(Q_N)H_N\|_{\mathcal A_a}}{|M_N|}
\le\max\left\{
e^{-\kappa_*L+K\log\cosh(2a)},
e^{B_*L-[c_1-A_1E(a)]K}
\right\}.
\tag{37}
\]

With the original choice \(K=O(N^2/\beta^2)\) and \(a=O(\beta)\), the cutoff's own logarithmic cost is now only \(O(N^2)\). The regular source displacement in (12) still costs \(O(N^2/\beta)\), so the already proved diffuse conclusion (18) is unchanged.

There is also a one-angle version useful for an external block. Put \(p(\theta)=\cos^2(\theta/2)\) and form the binomial threshold polynomial \(\chi_M\) with any threshold strictly between the values of \(p\) on two fixed separated arcs. On the real circle, \(0\le\chi_M\le1\), with error \(e^{-cM}\) on its two plateaus. For complex \(\theta\),

\[
|p(\theta)|+|1-p(\theta)|=\cosh(\operatorname{Im}\theta),
\qquad
|\chi_M(\theta)|,\ |1-\chi_M(\theta)|
\le e^{M(\operatorname{Im}\theta)^2/2}.
\tag{38}
\]

Products of \(\chi_M\) and \(1-\chi_M\) give an exact analytic partition. For \(h\) external variables, degree \(M=O(N/\beta^2)\) per variable and a strip of width \(O(\beta)\) cost only \(O(Nh)\) in the logarithmic norm. Applying that partition to a signed reference functional still requires a whole closed cycle and a holomorphic packet source on the strip. Neither requirement follows from this cutoff construction.
