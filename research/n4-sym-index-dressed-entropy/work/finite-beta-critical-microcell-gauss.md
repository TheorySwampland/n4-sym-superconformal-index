# Critical root-lattice sum and complete microcell reduction

Date: 2026-10-22. This note gives a finite-sum formulation of the complete Gaussian–vector cube that retains the collective center and every endpoint population. It also proves a positive-sector theorem for its \(K=2\) microcell integrand and an explicit all-population reduction: nonnegativity of the corresponding rotated integrand on the whole microcell would imply a complete-strip lower bound \(\tfrac12(32K)^{-K}\).

The global nonnegativity condition is false: a certified finite-sum evaluation gives a strictly negative real part at a rational microcell point for \(K=9\). More strongly, three certified values at \(K=11\) have the origin strictly inside their convex hull, excluding every common half-plane for that entire microcell, regardless of phase rotation. The critical finite Fourier identity is exact on the root grid, but does not identify the continuous cube integral with its discrete quadrature or preserve its positive sector throughout the microcell. These deductions and the reproducible certificates await independent review.

## Root cocycle

Put

$$
\begin{aligned}
S(u)&=\sum_i u_i,&
q_K(u)&=K\sum_i u_i^2-S(u)^2,\\
G_K(u)&=e^{i\pi q_K(u)},&
\mathcal V_K(u)&=\prod_{i<j}(2\sin\pi(u_i-u_j))^2,\\
\mathcal Z_K&=\frac1{K!}\int_{[-1,1]^K}G_K(u)\mathcal V_K(u)\,d^Ku.
\end{aligned}
\tag{1}
$$

For \(\ell\in\mathbb Z^K\), \(m=\sum_i\ell_i\), the exact integer-shift cocycle is

$$
\boxed{
\frac{G_K(u+\ell)}{G_K(u)}
=(-1)^{m(K-m)}
\exp\!\left[2\pi i\left(K\ell\cdot u-mS(u)\right)\right].
}
\tag{2}
$$

Here \(\sum_i\ell_i^2\equiv m\pmod2\). For a root-lattice shift \(\ell\in Q=\{\ell\in\mathbb Z^K:\sum_i\ell_i=0\}\), this reduces to

$$
G_K(u+\ell)=G_K(u)e^{2\pi iK\ell\cdot u}.
\tag{3}
$$

The quadratic integer phase disappears because \(Q\) is even. The remaining multiplier is nonconstant on the continuous contour. Therefore (3) is a cocycle, not periodicity of the bare Gaussian.

If \(r_1,\ldots,r_K\) are a permutation of \(0,\ldots,K-1\), then

$$
q_K(r/K)=\frac{K^2-1}{12}.
$$

At this root grid, the center part of (2) cancels its parity sign for every integer lift:

$$
\boxed{
G_K(r/K+\ell)=\tau_K,
\qquad
\tau_K=e^{\pi i(K^2-1)/12},
\qquad
\mathcal V_K(r/K+\ell)=K^K.
}
\tag{4}
$$

The center cancellation in (4) would be lost by retaining only \(e^{i\pi K\sum u_i^2}\).

## Critical finite Fourier space

Let

$$
P=\left\{\lambda\in\mathbb R^K:
\sum_i\lambda_i=0,\ \lambda_i-\lambda_j\in\mathbb Z\right\},
\qquad
\rho_j=\frac{K+1}{2}-j.
$$

The nondegenerate level-\(K\) finite Fourier space is

$$
\mathcal A_K=P/KQ,\qquad |\mathcal A_K|=K^K,
$$

with pairing \(e^{-2\pi i\lambda\cdot\mu/K}\). The quadratic multiplier \(e^{\pi i\|\lambda\|^2/K}\) is well-defined on this quotient. The smaller quotient \(Q/KQ\) has a \(K\)-element radical \(KP/KQ\), so it cannot be substituted without retaining the missing discriminant sector.

Define the alternating orbit vector

$$
\psi_\rho(\lambda)=
\begin{cases}
\operatorname{sgn}(w),&\lambda\equiv w\rho\pmod{KQ},\\
0,&\text{otherwise}.
\end{cases}
$$

There is only one regular affine Weyl orbit at this critical level. Indeed, if \(\mu\in P\) has no difference \(\mu_i-\mu_j\) divisible by \(K\), its \(K\) residues are all distinct. Their zero-sum constraint forces their common fractional part to equal that of \(\rho\), and hence \(\mu=w\rho+Kq\) for some \(w\in S_K\), \(q\in Q\).

The Weyl denominator now proves the finite Fourier eigenvector identity directly:

$$
\boxed{
\frac1{K^{K/2}}
\sum_{\lambda\in\mathcal A_K}
e^{-2\pi i\lambda\cdot\mu/K}\psi_\rho(\lambda)
=(-i)^{K(K-1)/2}\psi_\rho(\mu).
}
\tag{5}
$$

The alternating sum vanishes on the nonregular classes. At \(\mu=\rho\), its product form is

$$
\prod_{i<j}\left[-2i\sin\frac{\pi(j-i)}K\right]
=(-i)^{K(K-1)/2}K^{K/2}.
$$

The quadratic multiplier acts on the same vector by the scalar

$$
e^{\pi i\|\rho\|^2/K}
=e^{\pi i(K^2-1)/12}=\tau_K.
\tag{6}
$$

This is the critical one-dimensional alternating finite Fourier closure. Its use for a clipped continuous cube still requires the window weights. In particular, the projection of a finite integer cube to \(P/KQ\) need not have uniform multiplicity.

## Complete microcell identity

For \(a=(a_1,\ldots,a_K)\in[0,1/K]^K\), define

$$
\boxed{
\mathcal Q_K(a)=
\frac1{K!\,K^K}
\sum_{r_1,\ldots,r_K=-K}^{K-1}
G_K(r/K+a)\mathcal V_K(r/K+a).
}
\tag{7}
$$

Partitioning every original interval into its \(2K\) subintervals gives the exact full-cube formula

$$
\boxed{
\mathcal Z_K=K^K\int_{[0,1/K]^K}\mathcal Q_K(a)\,d^Ka.
}
\tag{8}
$$

The common translation remains a symmetry:
\(\mathcal Q_K(a+t\mathbf1)=\mathcal Q_K(a)\).
At \(a=0\), only assignments with distinct residues \(r_i\bmod K\) survive the vector factor. There are \(K!\) permutations and \(2^K\) integer lifts, all with the phase in (4). Therefore

$$
\boxed{\mathcal Q_K(0)=2^K\tau_K.}
\tag{9}
$$

Equation (9) evaluates a finite quadrature. The continuous integral (8) averages all unequal offsets, so it is not set equal to (9).

## Exact finite center sum

Write \(A=\sum_i a_i\), \(\epsilon=K\bmod2\), and

$$
\xi_p=\frac{p+\epsilon/2}{K}-A,
\qquad 0\le p<K^2.
$$

For every \(S=R/K+A\), \(R\in\mathbb Z\), there is an exact finite replacement of the center Gaussian:

$$
\boxed{
e^{-i\pi S^2}
=\frac{e^{-i\pi/4}}K
\sum_{p=0}^{K^2-1}
e^{i\pi\xi_p^2+2\pi i\xi_p S}.
}
\tag{10}
$$

For completeness, put \(N=K^2\), \(x_p=p+\epsilon/2\). The chirp \(e^{i\pi x_p^2/N}\) is periodic under \(p\mapsto p+N\). Completing the square in the finite sum reduces (10) to

$$
\sum_{p=0}^{K^2-1}e^{i\pi(p+\epsilon/2)^2/K^2}
=K e^{i\pi/4}.
$$

This last identity has an elementary square-modulus proof. Set \(p=bK+c\), \(0\le b,c<K\). The sum over \(b\) is
\(\sum_b e^{2\pi ib(c+\epsilon/2+K/2)/K}\), which vanishes except for the unique \(c\) with \(c+\epsilon/2=K/2\). The surviving term is \(Ke^{i\pi/4}\).

For each color \(i\), form a \(K\times K\) matrix

$$
M_i(\xi)_{jk}
=\frac1K\sum_{r=-K}^{K-1}
e^{i\pi K(r/K+a_i)^2+2\pi i\xi(r/K+a_i)}
e^{2\pi i(j-k)(r/K+a_i)}.
\tag{11}
$$

Define the normalized mixed discriminant by

$$
\operatorname{MD}(B_1,\ldots,B_K)
=\frac1{K!}[t_1\cdots t_K]\,
\det\!\left(\sum_i t_i B_i\right).
$$

The colored form of Andréief's identity and (10) give

$$
\boxed{
\mathcal Q_K(a)=
\frac{e^{-i\pi/4}}K
\sum_{p=0}^{K^2-1}e^{i\pi\xi_p^2}
\operatorname{MD}\bigl(M_1(\xi_p),\ldots,M_K(\xi_p)\bigr).
}
\tag{12}
$$

Every center term is present in this finite sum. Distinct offsets give distinct matrices, so replacing the mixed discriminant by a single ordinary determinant is not justified.

There is nevertheless an exact unitary structure in each individual matrix. Let

$$
\begin{aligned}
F_{jr}&=K^{-1/2}e^{2\pi ijr/K},\\
D_i&=\operatorname{diag}_{j}(e^{2\pi ija_i}),\\
c_i(\xi)&=(-1)^K e^{-2\pi i(Ka_i+\xi)},\\
w_{i,r}(\xi)&=
e^{i\pi K(r/K+a_i)^2+2\pi i\xi(r/K+a_i)},
\qquad 0\le r<K.
\end{aligned}
$$

Folding \(r-K\) onto \(r\) in (11) gives

$$
\boxed{
M_i(\xi)=
[1+c_i(\xi)]\,
D_i F\,\operatorname{diag}_{r}(w_{i,r}(\xi))F^\dagger D_i^\dagger.
}
\tag{13}
$$

For real \(a_i,\xi\), the matrix after the scalar factor is unitary. Equation (13) retains the full two-endpoint factor \(1+c_i\). Neither mixed discriminants of different unitaries nor the center sum in (12) are automatically positive.

## Discrete vector normalization

The vector weight in (7) has an exact normalization for every offset vector, including unequal offsets:

$$
\boxed{
\frac1{K!K^K}
\sum_{r_i=-K}^{K-1}
\mathcal V_K(r/K+a)=2^K.
}
\tag{14}
$$

To see this, expand the two Vandermonde determinants. The sum in coordinate \(r_i\) vanishes unless their two integer frequencies agree, since their difference has absolute value less than \(K\). All surviving offset phases then cancel. In particular,

$$
\boxed{|\mathcal Q_K(a)|\le2^K}
\tag{15}
$$

throughout the microcell.

A derivative estimate has the same exact normalization. Use the centered determinant

$$
\Delta_c(u)=\det[e^{2\pi i\rho_j u_i}],
\qquad |\Delta_c(u)|^2=\mathcal V_K(u).
$$

The same discrete orthogonality proves

$$
\frac{\sum_r|\partial_{a_i}\Delta_c(r/K+a)|^2}
{\sum_r|\Delta_c(r/K+a)|^2}
=(2\pi)^2\frac{K^2-1}{12}.
$$

Cauchy–Schwarz and
\(\partial_{a_i}|\Delta_c|^2=2\operatorname{Re}[(\partial_{a_i}\Delta_c)\overline{\Delta_c}]\)
therefore give

$$
\frac1{K!K^K}\sum_r
|\partial_{a_i}\mathcal V_K(r/K+a)|
\le\frac{2\pi}{\sqrt3}\sqrt{K^2-1}\,2^K.
$$

Every \(u_i=r_i/K+a_i\) lies in \([-1,1]\), and
\(|\partial_{u_i}q_K|=2|Ku_i-S|\le4(K-1)\).
Combining the phase and vector derivatives yields

$$
\boxed{
|\partial_{a_i}\mathcal Q_K(a)|
\le
\left[
4\pi(K-1)+\frac{2\pi}{\sqrt3}\sqrt{K^2-1}
\right]2^K.
}
\tag{16}
$$

This estimate avoids an exponential-in-\(K^2\) pointwise bound on the Vandermonde.

## A precise sufficient global condition

Let
\(\delta_K=(64K^2)^{-1}\).
Equations (9) and (16) imply throughout \(0\le a_i\le\delta_K\) that

$$
|\mathcal Q_K(a)-2^K\tau_K|
\le
\frac{4\pi+2\pi/\sqrt3}{64}\,2^K
<2^{K-1}.
$$

Hence the complete diagonal neighborhood has a strictly positive projection:

$$
\operatorname{Re}[\tau_K^{-1}\mathcal Q_K(a)]
\ge2^{K-1}.
\tag{17}
$$

Suppose the following global microcell condition could be proved:

$$
\boxed{
\operatorname{Re}[\tau_K^{-1}\mathcal Q_K(a)]\ge0
\quad\text{for all }a\in[0,1/K]^K.
}
\tag{18}
$$

Then (8) and the explicit neighborhood (17) would give the full, center-retaining bound

$$
\boxed{
\operatorname{Re}[\tau_K^{-1}\mathcal Z_K]
\ge K^K\delta_K^K 2^{K-1}
=\frac12(32K)^{-K}.
}
\tag{19}
$$

Together with \(|\mathcal Z_K|\le2^K\), this would prove zero quadratic logarithmic rate for the entire finite strip. The implication (18) \(\Rightarrow\) (19) is proved here, but the certificate below disproves condition (18). Thus (19) is not a lower bound established for the full strip by this argument.

## Exact two-particle positive sector

For \(K=2\), put \(\delta=a_1-a_2\), so \(|\delta|\le\tfrac12\), and \(\tau_2=e^{i\pi/4}\). In the finite sum (7), \(n=r_1-r_2\) ranges from \(-3\) to \(3\) with multiplicity \(4-|n|\). Splitting even and odd \(n\) and using \(\cos(3x)=4\cos^3x-3\cos x\) gives

$$
\boxed{
\frac{\mathcal Q_2(a)}{\tau_2}
=4e^{i\pi\delta^2}
\left[
\cos^5(\pi\delta)
+e^{-i\pi/4}\sin^4(\pi\delta)
\right].
}
\tag{20}
$$

Both coefficients inside the bracket are nonnegative, and they do not vanish simultaneously. Its argument lies in \([-\pi/4,0]\). Since \(0\le\pi\delta^2\le\pi/4\),

$$
\boxed{
\left|\arg\frac{\mathcal Q_2(a)}{\tau_2}\right|
\le\frac\pi4,
\qquad
\operatorname{Re}[\tau_2^{-1}\mathcal Q_2(a)]>0.
}
\tag{21}
$$

This proves the whole-microcell condition for two particles, without dropping a center term or an endpoint lift. It supplies a concrete positive-coefficient mechanism to seek at higher rank, rather than an assumption that every finite Gauss sum is positive.

## Certified failure of the global real-part condition

The mixed discriminant in (12) can be evaluated without a \(K^K\) grid sum. Homogeneity and inclusion–exclusion give

$$
\boxed{
K!\operatorname{MD}(M_1,\ldots,M_K)
=\sum_{S\subseteq\{1,\ldots,K\}}
(-1)^{K-|S|}
\det\!\left(\sum_{i\in S}M_i\right).
}
\tag{22}
$$

The alternating subset sum kills every monomial missing a color. Degree \(K\) then forces each surviving color to appear exactly once.

At the rational ramp
\(a_i=i/K^2\), \(i=0,\ldots,K-1\), put
\(T_p=2p+(K\bmod2)-K+1\) and \(N_{i,r}=Kr+i\).
Every one-body phase in (11) is the exact root of unity

$$
\exp\!\left[
\frac{\pi i}{K^3}
\left(N_{i,r}^2+(2nK+T_p)N_{i,r}\right)
\right],
\qquad n=j-k.
$$

The remaining normalized center phase is
\(\exp\{\pi i[T_p^2/(4K^2)-1/4-(K^2-1)/12]\}\).
Thus (12) and (22) contain only exactly specified rational phase arguments before interval evaluation.

The companion [certificate script](finite-beta-microcell-sector-certificate.py) evaluates these formulas with python-flint complex Arb balls at 256-bit precision. For \(K=9\), it uses 81 center nodes and \(81(2^9-1)=41391\) determinants. The [saved output](finite-beta-microcell-sector-certificate-k9.json) encloses

$$
\begin{aligned}
\operatorname{Re}\frac{\mathcal Q_9(0,1/81,\ldots,8/81)}{\tau_9}
&\in -0.043373905587796708077951595931919890047543802987650
\ \pm 4.60\times10^{-52},\\
\operatorname{Im}\frac{\mathcal Q_9(0,1/81,\ldots,8/81)}{\tau_9}
&\in -0.032645524275863629363678030206946888983231740668348
\ \pm 2.61\times10^{-52}.
\end{aligned}
\tag{23}
$$

The real ball is strictly negative, as checked by the interval comparison in the script. This is a certified counterexample to (18), not a sampling-based nonnegativity assessment. It does not imply that the complete integral \(\mathcal Z_9\) vanishes or has the same phase as this individual microcell value.

## Certified obstruction to every common half-plane

The same script, run with population 11 and its single-offset option, provides a stronger certificate. In addition to the exact anchor
\(z_0=\tau_{11}^{-1}\mathcal Q_{11}(0)=2048\), evaluate

$$
\begin{aligned}
z_s&=\tau_{11}^{-1}\mathcal Q_{11}(0,\ldots,0,1/22),\\
z_r&=\tau_{11}^{-1}\mathcal Q_{11}(0,1/121,\ldots,10/121).
\end{aligned}
$$

The [saved 256-bit output](finite-beta-microcell-sector-certificate-k11.json) gives

$$
\begin{aligned}
z_s&\simeq146.35909841920153487-13.48109524117292323\,i,\\
z_r&\simeq-0.06738289302235618545+0.00607709011249314868\,i,
\end{aligned}
\tag{24}
$$

with rigorous radii below \(5\times10^{-48}\) on all displayed component enclosures in the saved output. More decisively, the interval calculation certifies

$$
\boxed{
\mathfrak d:=
\operatorname{Re}(z_s)\operatorname{Im}(z_r)
-\operatorname{Im}(z_s)\operatorname{Re}(z_r)
\in
-0.018957768583408871574052221603676968205553338075486
\ \pm5.17\times10^{-53}
<0.
}
\tag{25}
$$

Both signs \(\operatorname{Im}z_s<0<\operatorname{Im}z_r\) are certified. Therefore

$$
(\operatorname{Im}z_r)z_s
 +(-\operatorname{Im}z_s)z_r
=\mathfrak d<0.
$$

Adding \((-\mathfrak d/z_0)z_0\) gives zero with all three coefficients strictly positive. The points are noncollinear. Hence the origin lies strictly inside their triangle, and no open or closed half-plane through the origin contains all three values. In particular, no choice of one common phase puts the complete \(K=11\) microcell integrand in a positive half-plane.

For the single-offset evaluation, \(K-1\) colors coincide. The script uses the exact identity

$$
\operatorname{MD}(M_0,\ldots,M_0,M_1)
=\frac{\det M_0}{K}\operatorname{Tr}(M_0^{-1}M_1)
$$

at invertible nodes. For odd \(K>1\), nodes \(p\equiv0\pmod K\) have \(M_0=0\) exactly by (13), so their mixed discriminants vanish and are omitted. The other nodes are evaluated with certified matrix inverses. The ramp value uses the full \(121(2^{11}-1)=247687\) determinants in (22), without replacing the colored coefficient by an ordinary determinant.

This excludes a pointwise global-sector proof for this microcell organization. It does not exclude positivity after an additional signed average or reorganization, and it makes no assertion that the original strip integral is zero.

## Remaining finite signed sum

The binary lift sum can also reduce (7) to \(K^K\) grid terms. With \(s_i=r_i/K+a_i\), \(0\le r_i<K\), and \(R=\sum_i r_i\),

$$
\mathcal Q_K(a)=
\frac1{K!K^K}\sum_{r_i=0}^{K-1}
G_K(s)\mathcal V_K(s)
\prod_{i=1}^K
\left[
1+(-1)^{K-1}
e^{2\pi i(A-Ka_i+R/K)}
\right].
\tag{26}
$$

This uses the exact binary cocycle already established in [the full-strip endpoint construction](finite-beta-full-strip-fresnel-endpoint.md). The last product depends on \(R\bmod K\), has real value on the real microcell, and can have either sign. Its reality alone does not prove (18).

The common small quadratic prefactor obeys \(0\le q_K(a)\le1/4\) on the microcell, since \(q_K(a)=K^2\operatorname{Var}(a)\) and the range of \(a\) is \(1/K\). Its phase alone is therefore bounded by \(\pi/4\). The certificates show that the remaining finite sum can nevertheless create a global half-plane obstruction.

The critical Fourier closure (5), finite center formula (12), unitary color matrices (13), and positive vector normalization (14) give different exact constraints on the same finite sum. Certificate (23) rules out a positive Gram representation with the common phase \(\tau_K\); certificate (25) rules out every pointwise common half-plane at \(K=11\). A successful use of this reduction must instead control the signed average in (8), or perform a further exact reorganization before asserting positivity. The finite Fourier identity on the root grid alone does not supply that control.

All results here concern the bare Gaussian–vector backbone. A full physical \(h,v\) source changes the discrete weights and generally destroys the scalar-times-unitary statement (13). It must be kept explicitly in any extension.
