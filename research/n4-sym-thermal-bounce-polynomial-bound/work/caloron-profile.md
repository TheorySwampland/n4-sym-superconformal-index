# Thermal caloron scalar profile

## Result

The embedding-mode scalar profile can be summed exactly at arbitrary real Euclidean insertion distance, including separations of order $\beta$. It retains the thermal images and has a simpler form than a termwise BPST approximation. Together with the far-center propagator, it determines the complete leading static infrared tail of the normalized minimal-Yukawa cubic pair.

For canonical scalar components, define $O_+=\kappa_Nd^{abc}Z^aZ^bZ^c$, $O_-=\kappa_Nd^{abc}\bar Z^a\bar Z^b\bar Z^c$, and $C=G_\beta(x-y)$, where $G_\beta$ is the free periodic scalar propagator. The leading $r=2$ and $r=3$ Wick terms at a distant caloron center $a$ combine to

\[
\boxed{
72\pi^2\kappa_N^2\rho^2\frac{N^2-4}{N}
C^2G_\beta(x-a)G_\beta(a-y)
\left[
\frac{2(N-2)}{u_\rho}-(2N-1)
\right],
\qquad
u_\rho=1+\frac{2\pi^2\rho^2}{\beta^2}.
}
\tag{1}
\]

The bracket is at most $-3$ for real $\rho$, so the static tail does not cancel. It produces a linear large-center-distance divergence in the **bare, unresummed one-caloron Gaussian calculation**, before the necessary thermal screening treatment. The screened mass-insertion convolution and its prescribed endpoint continuation are evaluated below. Equation (1) is a computed component of that approximation, not a divergence of the exact thermal correlator or a counterexample to the bounce bound.

The averages in this note are divided by the nonzero core and embedding Grassmann integrals at fixed $\rho>0$. Bosonic measures, nonzero-mode determinants, and the anti-caloron contribution are separate factors. The action and orientation conventions are those of [caloron-lifting.md](caloron-lifting.md) and [caloron-orientation.md](caloron-orientation.md).

## Exact image sum

Write the insertion relative to the caloron center as $(\tau,\mathbf r)$ and set $r=|\mathbf r|$, $q_n=(\tau-n\beta)^2+r^2$. Define

\[
\begin{aligned}
S(\tau,r)&=\sum_{n\in\mathbb Z}\frac1{q_n}
=\frac{\pi\sinh(2\pi r/\beta)}
{\beta r[\cosh(2\pi r/\beta)-\cos(2\pi\tau/\beta)]},\\
S_a(\tau,r)&=\sum_{n\in\mathbb Z}\frac{(-1)^n}{q_n},
\qquad
\frac{S_a}{S}=\frac{\cos(\pi\tau/\beta)}{\cosh(\pi r/\beta)},\\
\Pi&=1+\rho^2S,
\qquad
A(r)=\frac{\pi}{\beta r}\tanh\frac{\pi r}{\beta}.
\end{aligned}
\tag{2}
\]

For the aligned ADHM inverse $f_{ij}=\delta_{ij}/q_i-\rho^2/(\Pi q_iq_j)$ and $s_i=(-1)^i$, the exact scalar coefficient is

\[
\boxed{
t(\tau,r)=s^Tfs
=S-\frac{\rho^2S_a^2}{\Pi}
=\frac{S(1+\rho^2A(r))}{\Pi}.
}
\tag{3}
\]

The equality follows from $S-S_a^2/S=A(r)$, so all time images have already been summed.

Let $m=N-2$ and use the embedding bilinears

\[
F^{AB}=\frac1{2\sqrt2}
\sum_{u=1}^{m}(\bar\nu_u^A\nu_u^B-\bar\nu_u^B\nu_u^A),
\quad
Y^{AB}_{uv}=\frac1{2\sqrt2}
(\nu_u^B\bar\nu_v^A-\nu_u^A\bar\nu_v^B).
\tag{4}
\]

Thus $\operatorname{tr}_mY^{AB}=-F^{AB}$. The part of the unrescaled ADHM scalar quadratic in embedding coordinates is exactly

\[
\boxed{
i\phi_\nu^{AB}(x)
=t(x)
\begin{pmatrix}
\tfrac12F^{AB}\mathbf1_2&0\\
0&Y^{AB}
\end{pmatrix}.
}
\tag{5}
\]

For $N=3$, $Y^{AB}=-F^{AB}$ and this becomes $i\phi_\nu^{AB}=tF^{AB}\operatorname{diag}(1/2,1/2,-1)$.

The spectator block in (5) follows directly from the upper-block term of [Dorey et al., hep-th/9901128v3, equation (2.71)](https://arxiv.org/pdf/hep-th/9901128). The core block can also be evaluated explicitly from the symmetric Toeplitz inverse in the orientation note. With $\mathsf x^2=-r^2\mathbf1_2$ and $V_i=\rho[(\tau-i\beta)\mathbf1_2+\mathsf x]/(q_i\sqrt\Pi)$, the result is

\[
V^\dagger\Omega_\nu^{AB}V
=\frac{S(1+\rho^2A)}{2\Pi}F^{AB}\mathbf1_2
=\frac{t}{2}F^{AB}\mathbf1_2.
\tag{6}
\]

In particular, its equality to half the spectator coefficient is verified by the image sum, rather than assumed from tracelessness.

The same summation gives the core inverse's contribution

\[
V^\dagger\Omega_{\rm core}^{AB}V
=\frac{2\sqrt2\rho^4S}{\Pi r^2}
\left[\frac{\pi^2}{\beta^2}-A(r)\right]
\mathsf x B^{AB}.
\tag{7}
\]

The factor in square brackets is $O(r^2)$ at the origin, so (7) is regular there. Formula (7) is the scalar inverse term, not the complete core scalar; the bilinear $\mathcal M f\bar{\mathcal M}$ term must still be included.

For completeness, the sums behind (6)–(7) reduce to

\[
\sum_j\frac1{q_{j+n}q_j}
=\frac{2S}{(n\beta)^2+4r^2},
\quad
\sum_j\frac{(\tau-(j+n)\beta)(\tau-j\beta)+r^2}{q_{j+n}q_j}
=\frac{4r^2S}{(n\beta)^2+4r^2},
\tag{8}
\]

and $\sum_{n\ne0,\,n\,\mathrm{odd}}[(n\beta)^2+4r^2]^{-1}=\pi\tanh(\pi r/\beta)/(4\beta r)$. Symmetric and antisymmetric Toeplitz coefficients respectively remove the quaternionic and real parts. Direct finite double sums were checked against (6)–(7).

## Cubic block reduction

The exact rank-three scalar can be organized into small color blocks without substituting a local BPST spinor. Put $\widehat Z=i\phi^{12}$ and let $C_0$ denote its traceless core-only $2\times2$ block. Define the projected odd ADHM rows and columns

\[
\ell^A=U_c^\dagger\mathcal M^A_{\rm core},
\qquad
r^A=\bar{\mathcal M}^A_{\rm core}U_c.
\]

Then its mixed blocks are

\[
u=\frac1{2\sqrt2}
\left[(\ell^2fs)\bar\nu^1-(\ell^1fs)\bar\nu^2\right],
\quad
v=\frac1{2\sqrt2}
\left[\nu^2(s^Tfr^1)-\nu^1(s^Tfr^2)\right],
\tag{9}
\]

and

\[
\widehat Z=
\begin{pmatrix}
C_0+\tfrac12tF^{12}\mathbf1_2&u\\
v&-tF^{12}
\end{pmatrix}.
\tag{10}
\]

The complete term of orientation degree two in its cubic trace is therefore

\[
\boxed{
\left.\operatorname{tr}\widehat Z^3\right|_{\nu^2}
=\frac{3t}{2}F^{12}\operatorname{tr}_2C_0^2
+3vC_0u.
}
\tag{11}
\]

This includes the mixed color path that would be lost by retaining only a diagonal $F^{12}\operatorname{tr}C_0^2$ ansatz. Equations (3), (7), (9), and the explicit chain data turn it into a convergent matrix/image expression. Its remaining core Grassmann polynomial at generic $\tau/\beta$ has not been fully multiplied out here. The exact orientation-free one-contraction channel remains proportional to the actual $\operatorname{tr}_2C_0(x)^2\operatorname{tr}_2C_0(y)^2$ as shown in the orientation note.

## Canonical normalization and monopole average

The $12/34$ component of Dorey's scalar kinetic term, equation (3.3), is

\[
\frac{2}{g_{\rm YM}^2}\operatorname{tr}
\partial\phi^{12}\partial\phi^{34}
=\frac1{g_{\rm YM}^2}
\partial\phi^{12,a}\partial\phi^{34,a},
\qquad \operatorname{tr}(T^aT^b)=\frac12\delta^{ab}.
\tag{12}
\]

Thus the canonical component convention used in (1) is $Z=\phi^{12}/g_{\rm YM}$, $\bar Z=\phi^{34}/g_{\rm YM}$, with covariance $\langle Z^a\bar Z^b\rangle_0=\delta^{ab}G_\beta$. The factor $i$ in (5) must be retained when forming the scalar product.

Grassmann reordering gives the exact identity

\[
\epsilon_{ABCD}\operatorname{tr}_m(Y^{AB}Y^{CD})
=\epsilon_{ABCD}F^{AB}F^{CD}=\mathcal E.
\tag{13}
\]

The normalized embedding integral has weight $e^{-a_\nu\mathcal E}$ and partition factor proportional to $a_\nu^{2m}$. Differentiation and $SU(4)_R$ invariance imply

\[
\langle F^{12}F^{34}\rangle_\nu
=\langle\operatorname{tr}_m(Y^{12}Y^{34})\rangle_\nu
=-\frac{m}{12a_\nu},
\qquad
a_\nu=\frac{\pi^2u_\rho}{2g_{\rm YM}^2\rho^2}.
\tag{14}
\]

Consequently the exact orientation-only scalar product is

\[
\boxed{
\left\langle\sum_a Z_\nu^a(x)\bar Z_\nu^a(y)\right\rangle_\nu
=\frac{m\,t(x)t(y)}{4g_{\rm YM}^2a_\nu}.
}
\tag{15}
\]

For a common distant spatial center, $S_x=\pi/(\beta r)+O(e^{-2\pi r/\beta}/r)$ uniformly in its temporal position, and $A(r)$ has the same leading value. Equation (3) then yields $t_x=S_x$ up to exponentially small terms; there is no algebraic correction from $\Pi$ in this monopole coefficient. Since $G_\beta(x-a)=S_x/(4\pi^2)$,

\[
\left\langle\sum_a Z_\nu^a(x)\bar Z_\nu^a(y)\right\rangle_\nu
=\frac{8\pi^2\rho^2(N-2)}{u_\rho}
G_\beta(x-a)G_\beta(a-y)+\text{exponentially small terms}.
\tag{16}
\]

This is also the complete leading $1/r^2$ mean-profile product after the core Grassmann integral. The core scalar's $1/r$ part contains only two superconformal coordinates $t$, and a mixed core–embedding scalar's $1/r$ part contains $t\nu$. Their products have an excess of $t$ over $\xi$. Powers of $\mathcal K$, each with two of each, cannot saturate $\xi^8t^8$ in such terms. The orientation-only contribution (16) is therefore the surviving static competitor to the three-propagator tail.

## Complete leading infrared coefficient

The two-contraction term has Wick coefficient $18$. The identity $d^{abc}d^{a'bc}=(N^2-4)\delta^{aa'}/N$ and (16) give

\[
\mathcal T_{r=2}^{\rm tail}
=144\pi^2\kappa_N^2\rho^2
\frac{(N^2-4)(N-2)}{Nu_\rho}
C^2G_\beta(x-a)G_\beta(a-y).
\tag{17}
\]

The background scalar propagator supplies the other leading contribution. The exact fundamental and triplet propagator formulas in [Korthals Altes–Sastre, 1406.6911v2, equations (25)–(33)](https://arxiv.org/pdf/1406.6911) give, after decomposition under the embedded $SU(2)$,

\[
\delta\operatorname{tr}_{\rm adj}\Delta(x,y)
=-4\pi^2\rho^2(2N-1)
G_\beta(x-a)G_\beta(a-y)
+O_N\!\left(\frac{\rho^4}{\beta^3r^3}\right)
+\text{exponentially small terms}.
\tag{18}
\]

This expansion is uniform for $\rho$ in a fixed compact interval, external Euclidean separation in a compact subset away from contact, and $r\gg\max(\beta,\rho^2/\beta)$. To control the triplet remainder, put $v_j=q_j(x)^{-1}$, $w_j=q_j(y)^{-1}$, and $c_n=(v\star w)_n$. Young's inequality gives $\sum_nc_n^2\leq\|v\|_1^2\|w\|_2^2=O((\beta^3r^5)^{-1})$; the corresponding second-moment bound is $\sum_n(n\beta)^2c_n^2=O((\beta^3r^3)^{-1})$. The antisymmetric numerators in the source's additional triplet term supply $r^2(n-m)^2\beta^2$, canceled by its denominator, leaving at most the remainder shown in (18). Thus this term does not change the leading static coefficient.

The three-propagator color contraction has a factor three from choosing the corrected line, and the full cubic Wick term has a further factor six. After the thermal partition-function subtraction removes its free value, it is

\[
\mathcal T_{r=3}^{\rm tail}
=-72\pi^2\kappa_N^2\rho^2
\frac{(N^2-4)(2N-1)}{N}
C^2G_\beta(x-a)G_\beta(a-y).
\tag{19}
\]

For $N=3$, (17) is $+240\pi^2\kappa_3^2\rho^2C^2G_xG_y/u_\rho$, while (19) is $-600\pi^2\kappa_3^2\rho^2C^2G_xG_y$. The often smaller coefficient $-100$ denotes the corrected color product before its Wick factor six; it cannot be compared directly with (17).

Adding (17) and (19) proves (1). The no-contraction and one-contraction terms contain six and four scalar profiles, respectively, and hence decay at least as $r^{-6}$ and $r^{-4}$. Propagator corrections in the two-contraction term are also subleading. The subsequent [infrared branch-difference calculation](caloron-infrared-difference.md) proves that core Grassmann grading removes the possible $r^{-3}$ profile term, and computes the complete logarithmic contribution from the three-propagator channel. Explicitly,

\[
\int_0^\beta da_0\int_{|\mathbf a|<L}d^3\mathbf a\,
G_\beta(x-a)G_\beta(a-y)
=\frac{L}{4\pi\beta}+O(1).
\tag{20}
\]

The nonzero coefficient in (1) therefore persists in the complete leading static term of the bare minimal-Yukawa sum. A screened thermal treatment is required before the center integral defines an actual correction. The finite-rank physical inputs of the research problem concern that full thermal theory and are not contradicted by this failure of the unresummed approximation.

## Mass-insertion matching coefficient

The same static component can be written in the form of a mass insertion. The free charged cubic correlator is $6\kappa_N^2D_NC^3$, where

\[
D_N=d^{abc}d^{abc}
=\frac{(N^2-4)(N^2-1)}{N}.
\]

A common adjoint scalar mass insertion with coefficient $\alpha$ changes it by $-18\kappa_N^2D_NC^2\alpha\int G_\beta G_\beta$. Comparing with (1) fixes the coefficient per normalized caloron at fixed size:

\[
\boxed{
\alpha_N(\rho)
=\frac{4\pi^2\rho^2}{N^2-1}
\left[(2N-1)-\frac{2(N-2)}{u_\rho}\right]>0.
}
\tag{21}
\]

In particular, $\alpha_N(\rho)=12\pi^2\rho^2/(N^2-1)+O(\rho^4/\beta^2)$ at fixed rank. This is a matching coefficient of length dimension two. The actual mass-squared correction would require integration against the complete caloron density, which has not been carried out. Positivity of (21) alone is not a claim about that unknown full correction.

## Screened convolution and selected branch

Define a specific screened free kernel by replacing only its zero Matsubara denominator $\mathbf p^2$ by $\mathbf p^2+m_S^2$, leaving all nonzero Matsubara modes unchanged. At zero external spatial separation its convolution is exactly

\[
\begin{aligned}
\mathcal C_{m_S}(z)
&=\frac1\beta\sum_{n\in\mathbb Z}e^{2\pi inz}
\int\frac{d^3\mathbf p}{(2\pi)^3}
\frac1{[\mathbf p^2+(2\pi n/\beta)^2
+\delta_{n0}m_S^2]^2}\\
&=\frac1{8\pi\beta m_S}
-\frac{\log[2\sin(\pi z)]}{8\pi^2},
\qquad 0<z<1.
\end{aligned}
\tag{22}
\]

The first term follows from the three-dimensional massive integral. The nonzero modes give $\sum_{n\geq1}\cos(2\pi nz)/n=-\log[2\sin(\pi z)]$. Equation (22) defines this particular matching component; it is not a replacement for all scalar propagators, core profiles, or determinants in the caloron calculation.

The weak-coupling thermal effective theory gives $m_S^2=\lambda T^2$ and $m_E^2=2\lambda T^2$; see [Andersen et al., 2111.12160, section IV.B, equations (44), (47), and Appendix A](https://arxiv.org/pdf/2111.12160). Its scalar mass term is an $SO(6)$ singlet, consistent with the insertion matched in (21).

Continue (22) along the problem's specified upper arc. On $|z|<1$, $\sin(\pi z)/z$ is analytic and nonzero, so its analytic logarithm together with the inherited $\operatorname{Log}z$ fixes the branch. Since $\sin(\pi z_b)=-\cosh(\pi/2)$, the inherited value is

\[
\log[2\sin(\pi z_b)]^\gamma
=\log[2\cosh(\pi/2)]+i\pi.
\]

Consequently

\[
\boxed{
\mathcal C_{m_S}^{\gamma}(z_b)
=\frac1{8\pi\beta m_S}
-\frac{\log[2\cosh(\pi/2)]+i\pi}{8\pi^2}.
}
\tag{23}
\]

At the leading weak-coupling value $\beta m_S=\sqrt\lambda$, its first term is $1/(8\pi\sqrt\lambda)$. This gives a finite, explicitly continued static mass-insertion component, with its monodromy retained. Extending that mass formula or its matching coefficient to $\lambda_N=\sqrt N$, or using (23) as the full resummed caloron correlator, would require additional control. The finite contribution from matching the far-center approximation to the core region also remains separate.

## Complex divisor

Writing $H=\pi\sinh(2\pi r/\beta)/(\beta r)$ and $D=\cosh(2\pi r/\beta)-\cos(2\pi\tau/\beta)$, the exact profile (3) is

\[
t=\frac{H(1+\rho^2A)}{D+\rho^2H}.
\tag{24}
\]

Its bare image divisor $D=0$ cancels; its possible poles lie on the caloron divisor $D+\rho^2H=0$. The core inverse contribution (7) has the same quotient $H/(D+\rho^2H)$. These expressions may be analytically continued in $\tau$; quaternion conjugation flips the spatial quaternion and does not mean complex conjugation of the continued time.

Expanding $\Pi^{-1}$ at small $\rho$ before continuation is not uniform near $D=0$ and can reintroduce a spurious image pole. The exact quotients should be retained when tracking the collective-coordinate contour. The screened convolution (23) resolves the isolated static matching component, but the complete core contribution and the resummed collective-coordinate prescription are still needed to define a full caloron correction at the requested bounce point.
