# Complete order-three packet with exact source parity

Date: 2026-10-28. Thirteenth analytic batch. Status: a new complete local coupled-residue bound when the only soft characters are one order-three inverse pair, awaiting independent review. No numerical scan or unchanged-proof review was used. Original global incidence is not assigned.

The [order-three factorization](coupled-elliptic-jet.md) leaves a genuine continuous branch, so a nonzero cubic norm alone cannot control a surrounding soft cycle. An exact involution of the full logarithmic Bethe map supplies additional information: on a suitable equal-target slice, both the scalar branch factor and the full reduced residue source are even. The complete three-root residue group is then uniformly bounded through its collision with the continuous branch, independently of the small eigenvalue.

Together with a direct inverse bound when that eigenvalue is larger, this controls a specified local packet for every compact label whose **only** soft characters are $\chi,\chi^{-1}$ with $\operatorname{ord}\chi=3$. The statement does not apply when another soft character remains.

## Quantitative statement

Let $H$ be a standard subgroup of order $N$, with compact reduced quotient shape in $K$. Let the flavor be a torsion section of order dividing $T$, with its prime part excluding the low torsion divisors and giving the normalized clearance $c_K/T$. The original regulator has $T=144Q$; the argument also permits a modified regulator with $T=O(Q^2)$, provided its physical numerator and noncollision hypotheses have been established separately.

Assume the actual hard-spectrum theorem leaves exactly the inverse pair $\chi,\chi^{-1}$, of order three. Put

\[
E_N=C_K\{T^2+T\log(NT+e)\},\qquad
\rho_h=c_KT^{-2}N^{-3/2}e^{-E_N},
\]
\[
\boxed{r=c_K\min\{T^{-70},\ T^{-6}\rho_h\}.}
\tag{1}
\]

The constants may be chosen once on $K$. There is a local logarithmic target family, with hard target zero and two equal soft targets $\eta$, for which the following alternative holds.

* If the scalar branch factor at the standard point is not too small relative to $r^2$, the standard grouped residue itself is bounded by

    \[
    C_KN^{-1}T^{24}r^{-4}|\mathcal Z_H|e^{NE_N}.
    \]

* Otherwise, a complete group of three isolated roots for generic small $\eta\ne0$ lies inside the hard-elimination patch. Its full-source sum has a holomorphic limit at $\eta=0$ and satisfies the same bound, uniformly through the standard/continuous-branch collision.

Thus the resulting specified local packet $\mathcal P_H$ satisfies

\[
\boxed{
|\mathcal P_H|
\le C_KN^{-1}T^{24}r^{-4}
|\mathcal Z_H|e^{NE_N}.}
\tag{2}
\]

For polylogarithmic $T$, its additional logarithmic cost is $o(N^2)$. With the existing all-nonbasic numerator theorem, the sum of the absolute values of these packets over this class of compact labels has zero upper added-one quadratic pressure. The physical zero-target limit in the second alternative is a completed local cluster, not the isolated standard residue alone.

## Period carry and exact involution

The full gamma source is quasiperiodic, so raw inversion parity cannot be assumed in a standard torus lift. Choose representatives $h_h$ of $H$ in one period parallelogram. Common center translations do not affect any pair factor; they can be restored afterward to impose the SU sum. Record the exact period carries

\[
h_h+h_{-h}=n_h+\ell_h\tau,
\qquad n_h,\ell_h\in\mathbb Z,\qquad
\ell_h=\ell_{-h}.
\]

The carries are bounded, including at fixed two-torsion labels. On displacements define

\[
\mathcal Sx_h=-x_{-h}.
\tag{3}
\]

The reciprocal identity $R(-u)=R(u)^{-1}$ and ellipticity of the multiplier give exact equivariance of the local logarithmic map, $G(\mathcal Sx)=\mathcal SG(x)$. Its branches are normalized to vanish at the standard point. The induced involution on the two character amplitudes is

\[
S(A,B)=(-B,-A).
\tag{4}
\]

The required source correction is explicit. Put

\[
V(z)=\frac{\Gamma(a^2z;p,p)\Gamma(pz/a;p,p)^2}{\Gamma(z;p,p)},
\qquad P(z)=V(z)V(z^{-1}).
\]

The gamma shift relation gives $P(pz)/P(z)=R(z)$ exactly. Thus

\[
\mathcal Z(u+\tau k)=\mathcal Z(u)\exp\!\left(\sum_h k_hG_h(u)\right).
\]

Inversion and permutation preserve the unshifted pair product. Applying the recorded period carries then gives

\[
\mathcal Z(\mathcal Sx)=\mathcal Z(x)e^{-\mathcal L(G(x))},
\qquad \mathcal L(G)=\sum_h\ell_hG_h,
\qquad \mathcal L(G(\mathcal Sx))=-\mathcal L(G(x)).
\]

Therefore the canonical, target-independent source

\[
\boxed{\mathcal Z_{\rm can}(x)=
\mathcal Z(x)e^{-\mathcal L(G(x))/2}}
\tag{4a}
\]

is exactly invariant under $\mathcal S$. This retains the full gamma product and includes its actual quasiperiod unit; it does not replace the source by an elliptic approximation.

The hard subspace is preserved. Its unique graph is equivariant, and its derivative satisfies

\[
J_h(Ss)=S_hJ_h(s)S_h^{-1}.
\tag{5}
\]

Thus the canonical hard density $\mathcal A_H^{\rm can}$, consisting of (4a) divided by the hard logarithmic determinant with the fixed SU normalization, is $S$-invariant. The unit in (4a) is bounded by $e^{o(1)}$ on the patch (1), since $|\mathcal L(G)|\le C_KNT\rho_h$ there.

For the present two-character soft space, an even stronger fact holds. Moving the three $\ker\chi$ cosets together is an invariant subspace of the complete Bethe map. Every hard equation vanishes identically on it, so the unique hard graph is exactly zero. The two retained equations are the actual rank-three equations on $E_0=E_\tau/\ker\chi$, with all other characters retained in $J_h$ and in the source.

## Exact factor and parity

Use the intermediate curve $E_0$ and the notation from [the coupled jet proof](coupled-elliptic-jet.md):

\[
e=\wp(t),\quad Y_t=\wp'(t),\quad 3t=0,
\]
\[
s_\beta=\frac{\wp''(\beta)}{\wp'(\beta)},\quad
b_\beta=\wp'(\beta)-s_\beta\wp(\beta),\quad
B_t=s_\beta e+b_\beta,\quad D=Y_t^2-B_t^2.
\tag{6}
\]

The three difference points have a common chord $Y=mX+n$. Its scalar factor

\[
C=s_\beta n-b_\beta m
\tag{7}
\]

is symmetric in the unordered triple of difference points. The involution (3) permutes that triple, so $C(S(A,B))=C(A,B)$ exactly. No averaging of an unknown unit is required.

In the wave parametrization $v_j=A\zeta^j+B\zeta^{-j}$, $\zeta^3=1$, the exact logarithmic Fourier map factors as

\[
\boxed{G_0(A,B)=C(A,B)\,L(A,B),}
\tag{8}
\]

where $L$ is holomorphic and locally invertible. Since the wave difference quadratic is $9AB$, the exact leading terms are

\[
C(A,B)=\mu-18Y_tB_t AB+O((|A|+|B|)^3),
\qquad
\mu=-\frac{D K(t)}{2Y_t},
\tag{9}
\]
\[
\boxed{DL(0)=q_0 I,\qquad q_0=-\frac{6Y_t}{D}.}
\tag{10}
\]

Here $K=\partial_u\log R_\beta$ and $G_0$ uses the additive logarithm convention; the fixed $2\pi i$ conversion to the parent eigenvalue is retained below. Equation (10) follows from $DG_0(0)=3K(t)I$ and the exact relation (9), and extends analytically through $K(t)=0$.

Equivariance of $G_0$ and invariance of $C$ give $L(Sv)=SL(v)$. Use the actual coordinates

\[
(x,y)=L(A,B).
\tag{11}
\]

The retained map is exactly

\[
(x,y)\longmapsto \widetilde C(x,y)(x,y),
\qquad \widetilde C=C\circ L^{-1}.
\tag{12}
\]

On its diagonal put $c(t)=\widetilde C(t,t)$. Since $S(t,t)=(-t,-t)$,

\[
\boxed{c(-t)=c(t),\qquad
c(t)=\mu+c_2t^2+O(t^4),\qquad
c_2=-\frac{B_tD^2}{2Y_t}.}
\tag{13}
\]

## Polynomial coefficient and chart bound

All constants in this section are uniform on the compact intermediate family. The torsion clearance and the normalized first-or-third row-jet anchor give

\[
|s_\beta|\le C_KT,\qquad |b_\beta|\le C_KT^3,
\qquad\max(|s_\beta|,|b_\beta|)\ge c_K.
\tag{14}
\]

The exact scalar $D(\beta)$ has a fixed divisor. Its poles are zero of order six and the three nonzero half-periods of order two. Its zeros are $\beta=\pm t$, each of order three, and the six other points solving $2\beta=\pm t$, each of order one. This follows either from the tangent-line expression for $R_\beta(t)$ or from its theta factors. These twelve zero multiplicities exhaust the pole degree. The leading pole coefficient at $\beta=0$ is $-1$.

All distinct points of this divisor are fixed-order torsion and remain uniformly separated on the compact family. The periodic Green factorization therefore has a uniformly bounded nonzero prefactor. At most one zero can be close to $\beta$, and its multiplicity is at most three. Thus torsion clearance proves

\[
\boxed{c_KT^{-3}\le|D|\le C_KT^6.}
\tag{15}
\]

The exact identity

\[
(6e^2-g_2/2)B_t-s_\beta Y_t^2=DK(t)/2
\]

and (14) imply $|B_t|\ge c_K$ whenever $|K(t)|\le c_KT^{-6}$. The intrinsic soft threshold is much smaller than this for sufficiently large $N$. Hence all labels considered here satisfy

\[
\boxed{
c_KT^{-6}\le|q_0|\le C_KT^3,
\qquad
c_KT^{-6}\le|c_2|\le C_KT^{15}.}
\tag{16}
\]

For clarity, the following deliberately coarse chart powers suffice. Each factor $Y_t\pm B_t$ has modulus at least $c_KT^{-6}$, by (15) and its $O(T^3)$ upper bound. Its derivative in a nearby difference coordinate is $O_K(T)$. Therefore the explicit divided equations in the coupled jet proof are analytic on a wave bidisc of radius $r_0=c_KT^{-7}$ and have size at most $C_KT^{12}$ times that radius. To justify the logarithmic units, use the sharper actual pair estimate $|\partial_u\log R_\beta(u)|\le C_KT$ near the order-three differences. Each physical row then satisfies $|\log A_i|\le C_KT r_0=O_K(T^{-6})$. Thus $F_i=1-A_i$ is small and $-\log(1-F_i)/F_i$ is a uniformly bounded analytic unit on this disc, independently of the coarser bound on the divided equations. Cauchy's estimate gives

\[
\|D^2L\|\le C_KT^{19}.
\]

Together with the lower bound for $q_0$ in (16), the quantitative inverse-function theorem gives a biholomorphic $L$ chart on an output bidisc of radius $c_KT^{-31}$, with

\[
\boxed{\|DL^{-1}\|\le C_KT^6.}
\tag{17}
\]

On this chart $|\widetilde C|\le C_KT^3$. Its diagonal is even, so a further Cauchy estimate yields the sufficient bound

\[
|c(t)-\mu-c_2t^2|\le C_KT^{127}|t|^4.
\tag{18}
\]

The choice $r\le c_KT^{-70}$ in (1) makes the remainder at most $|c_2|r^2/16$ on $|t|=r$. The other condition in (1), together with (17), places the entire coordinate circle inside the actual hard-elimination patch. No analytic prefactor is left unspecified in this chart estimate.

## Full transformed source

Let $\omega_0$ be the intermediate period scale, so $|\omega_0|\asymp_KN^{-1/2}$. In unnormalized three-wave coordinates, the full unitary soft coordinates and equations are

\[
s_\chi=\sqrt N\,\omega_0 A,\qquad
s_{\chi^{-1}}=\sqrt N\,\omega_0 B,
\qquad G_{N,s}=\sqrt N\,G_0,
\tag{19}
\]

in the common additive logarithm convention. Therefore the soft coordinate and equation rescalings contribute exactly $\omega_0^2$ to the residue density. In the $L$ coordinates, the full density is

\[
\boxed{
h(x,y)=\omega_0^2\,
\mathcal A_H^{\rm can}\bigl(s(L^{-1}(x,y))\bigr)
\det DL^{-1}(x,y).}
\tag{20}
\]

The fixed logarithmic and SU constants are those of the parent hard-density construction, calibrated so that the isolated standard residue is exactly $(-1)^{N-1}\mathcal Z_H/\mathscr D_H$. No center, Cartan, or rank factor is absorbed into $\mathcal Z_H$.

Equation (5), the exact carry-corrected source invariance (4a), and $DL(Sv)=S DL(v)S^{-1}$ give

\[
\boxed{h(S(x,y))=h(x,y),\qquad h(t,t)=h(-t,-t).}
\tag{21}
\]

The parent hard-density estimate, the bounded canonical unit, and (17) give

\[
\boxed{
\sup|h|\le C_KN^{-1}T^{12}
|\mathcal Z_H|e^{NE_N}.}
\tag{22}
\]

This retains the full gamma numerator and every hard mode. It is not a constant-numerator approximation.

The use of logarithmic targets causes no new target-dependent source. On a complete isolated target fiber, $1-\exp(G_i-\eta_i)$ equals $-(G_i-\eta_i)$ times a holomorphic unit equal to one modulo the full target ideal. The residue transformation law therefore replaces these factors by the logarithmic equations with only the fixed sign. The subsequent Fourier equation change is linear with its known constant determinant.

## Complete equal-target group

Take both logarithmic soft targets equal to $\eta\ne0$, while retaining every hard equation at target zero. In the chart (12), the equations are

\[
\widetilde C(x,y)x=\eta,\qquad
\widetilde C(x,y)y=\eta.
\tag{23}
\]

Every root has $x=y=t$, and the complete root equation is

\[
P(t)=t c(t)-\eta=0.
\tag{24}
\]

Assume

\[
|\mu|\le |c_2|r^2/8,\qquad
|\eta|\le |c_2|r^3/8.
\tag{25}
\]

Equations (18) and (25) imply, on $|t|=r$,

\[
|c(t)|\ge c|c_2|r^2,
\qquad |P(t)|\ge c|c_2|r^3.
\tag{26}
\]

Rouché's theorem shows that $P$ has exactly three zeros inside, counted with multiplicity. They give the complete group of full Bethe roots in the corresponding soft bidisc and hard graph. Generic $\eta$ makes them simple; the grouped expression continues through their collisions.

At a diagonal root the two-dimensional Jacobian is

\[
\det D(\widetilde Cx,\widetilde Cy)=c(t)\,[c(t)+tc'(t)]=c(t)P'(t).
\]

The complete full-source residue group is consequently

\[
\mathcal R_H(\eta)
=\sum_{P(t)=0}\frac{h(t,t)}{c(t)P'(t)}
=\frac1\eta\frac1{2\pi i}\oint_{|t|=r}
\frac{t h(t,t)}{P(t)}\,dt.
\tag{27}
\]

Both $h(t,t)$ and $c(t)$ are even. Hence the complete contour integral $\oint h(t,t)/c(t)\,dt$ vanishes, including all enclosed poles of $1/c$. Subtracting this exact zero from (27) gives

\[
\boxed{
\mathcal R_H(\eta)=\frac1{2\pi i}\oint_{|t|=r}
\frac{h(t,t)}{c(t)[t c(t)-\eta]}\,dt.}
\tag{28}
\]

This is the parity cancellation that removes the explicit $1/\eta$ loss. The right side is holomorphic in $\eta$ through zero and remains uniform as $\mu\to0$ under (25). Equations (16), (22), and (26) prove

\[
|\mathcal R_H(\eta)|
\le C|c_2|^{-2}r^{-4}\sup|h|
\le C_KN^{-1}T^{24}r^{-4}|\mathcal Z_H|e^{NE_N}.
\tag{29}
\]

All three roots remain in this group; none is replaced by a formal limiting eigenvalue or omitted as a neighboring twisted solution. The [transported-triple companion](transported-soft-triple.md) states the corresponding local contour identity without assigning original global incidence.

At $\mu=0$, write $c(t)=c_2t^2+c_4t^4+c_6t^6+\cdots$ and $h(t,t)=h_0+h_2t^2+h_4t^4+\cdots$. The exact zero-target limit is

\[
\boxed{
\mathcal R_H(0)=\frac1{c_2^2}
\left[h_4-2\frac{c_4}{c_2}h_2+
\left(3\frac{c_4^2}{c_2^2}-2\frac{c_6}{c_2}\right)h_0\right].}
\tag{30}
\]

Thus the isolated standard contribution's quadratic inverse singularity is canceled by the two transported branch roots in the complete group. The remaining value need not vanish.

## Complementary eigenvalue regime

If the first inequality in (25) fails, the relation $\mu=-D\omega_0(2\pi i\Lambda_\chi)/(6Y_t)$, together with (15)–(16), gives

\[
\frac{|\Lambda_\chi|}{\sqrt N}
\ge c_KT^{-12}r^2.
\tag{31}
\]

The two soft inverse factors then cost only $O_K(\log(1/r)+\log T)$. Combining this with the complete hard determinant bound proves (2) directly for the isolated standard grouped residue. This is the first alternative of the theorem; it does not require a three-root completion.

The two regimes cover the entire sole-order-three-soft-pair class. Since $\log(1/r)=O_K(E_N+\log N+\log T)$ and $T$ is polylogarithmic, the right side of (2) has the same upper quadratic pressure as the gamma numerator.

## Actual source restoration and scope

On the full logarithmic target fiber, hard targets vanish and the two soft Fourier targets are equal. Consequently

\[
\mathcal L(G)=\beta_H\eta,\qquad |\beta_H|\le C N.
\]

Every root in the complete group therefore has the same source-restoration factor, modulo the full target ideal:

\[
\boxed{
\mathcal R_H^{\rm physical}(\eta)
=e^{\beta_H\eta/2}\mathcal R_H^{\rm can}(\eta).}
\tag{32}
\]

The factor tends to one at the physical zero target and is uniformly bounded at (25), because $N|\eta|\le C_KNT^{15}r^3=o(1)$. Thus (29) also bounds the actual full-source group after a harmless change of its constant, and the zero-target limit is exactly the same. This resolves the period-carry issue without assuming off-shell parity of the raw gamma numerator.

The theorem controls a specified full-source local packet and its target-removal limit. It does not establish that the original global index assigns this complete packet with a particular incidence, does not discard an exterior continuous branch or a proper-face term, and does not treat any label with additional soft modes. Those are separate current obligations. It also does not change the prescribed all-rank four-charge coefficient problem.
