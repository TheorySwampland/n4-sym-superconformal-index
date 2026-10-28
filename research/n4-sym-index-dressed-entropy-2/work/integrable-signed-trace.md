# Integrable scalar reduction with the complete signed bath

Date: 2026-10-28. Status: a new coefficient-sector deletion and an exact obstruction to importing the scalar Toda equation; no large-rank signed amplitude is evaluated. The derivation has not been independently reviewed.

The full higher-mode bath can be replaced, on the existing fixed fifth-root phase box, by a finite polynomial of weighted bath degree at most \(4N^2\). The discarded original coefficient contribution has upper rate

\[
 6\beta+\frac{11361}{10000}
 =6.003034411168334\ldots
 <\frac{\pi\sqrt{15}}2,
 \qquad \beta=\frac{\pi}{\sqrt{15}}.
 \tag{1}
\]

This deletion is valid after any bounded gauge restriction on that same phase box. It therefore overlaps legitimately with the low- and high-first-trace deletion in [unstable-mode-trace.md](unstable-mode-trace.md). Its radius is the balanced fifth-root radius, rather than the radius \(1/2\) used in the separate retained-phase construction.

The remaining unrestricted conditional integral is a finite array of derivatives of a scalar Cauchy determinant, followed by the exact first-mode Laplace integral. The array still has quadratic degree. The complete bath does not satisfy the scalar cylindrical Toda equation: an exact rank-two residual is nonzero at the actual physical parameters. A Gaussian contraction product gives the corrected bilinear identity. It retains all higher source derivatives and consequently is not a finite five-function closure.

## Source

The root repository guide, the unit [entry](../ENTRY.md), both input files, and the current report were read. The adopted read-only analytic input is [the complete stable remainder](../../n4-sym-index-dressed-entropy/work/finite-beta-stable-remainder.md), pinned by the unit input at commit \(\texttt{fa83ee2}\). Its original all-mode certificate is not rerun here.

Use the conjugate of the orientation in the current first-trace note:

\[
 \zeta=e^{2\pi i/5},\quad
 p_*=e^{-\beta-i\pi/5},\quad
 t_\delta=\zeta e^{-\delta},\quad
 v_\delta=p_*\zeta^2e^{\delta/2},\quad
 \delta_N=\frac{\beta}{N^2}.
 \tag{2}
\]

The physical center is \((x,u,v,p)=(t_\delta,v_\delta,v_\delta,p_*)\), with \(q=xuv/p=p_*\). At general nearby physical phases retain

\[
 f_m=x^m+g_m,\qquad
 g_m=(1-x^m)
 \left[1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}\right],
 \qquad c_m=\frac{g_m}{m}.
 \tag{3}
\]

Put \(P_m=\operatorname{Tr}U^m\). The complete special-unitary factor is kept outside every new marker:

\[
 I_N=e^{-\sum_m f_m/m}
 \int_{U(N)}
 e^{\sum_m x^m|P_m|^2/m+g_1|P_1|^2}
 e^{\sum_{m\ge2}c_m|P_m|^2}\,dU.
 \tag{4}
\]

In particular, the marker below is on \(|P_m|^2\), including its diagonal term. It is not on the physical fugacities, and the dependent fugacity \(q=xuv/p\) remains physical throughout.

An inserted \(I_N[\chi_N]\) below uses the \(U(N)\) integral in (4). Its identification with the original \(SU(N)\) restricted integral requires \(\chi_N\) to be invariant under common scalar multiplication of the eigenvalues. The first-trace sectors used here satisfy that condition. The absolute bound itself holds for any measurable \(|\chi_N|\le1\).

## Finite bath degree

For a finite multiindex \(\mathbf k=(k_m)_{m\ge2}\), define

\[
 B(\mathbf k)=\sum_{m\ge2}(m-1)k_m,
 \qquad
 \mathcal P_K(U)
 =\sum_{B(\mathbf k)\le K}
   \prod_{m\ge2}\frac{(c_m|P_m|^2)^{k_m}}{k_m!}.
 \tag{5}
\]

This is the degree-\(K\) Taylor section of
\(\exp[\sum_{m\ge2}c_m z^{m-1}|P_m|^2]\) at \(z=0\), evaluated at \(z=1\). It has finitely many terms and uses only modes \(m\le K+1\). The first regular mode in (4) remains exact.

At the center, use the imported weighted bath estimate with

\[
 \eta=\frac25,\qquad
 \Lambda_m=e^{\eta(m-1)},\qquad
 d_m=1-\cos(2\pi m/5).
\]

For \(0<\delta\le\delta_0=\beta/100\), it states

\[
 \Lambda_m|g_m|
 \le\frac{89}{100}e^{-m\delta}d_m
 \quad(m\ge2,\ 5\nmid m),
 \qquad
 \sum_{5\mid m}\frac{\Lambda_m|g_m|}{m}
 \le\frac{611}{1000}\delta^2.
 \tag{6}
\]

The exact absolute Taylor tail has the pointwise bound

\[
 \left|e^{\sum_{m\ge2}c_m|P_m|^2}-\mathcal P_K(U)\right|
 \le e^{-\eta(K+1)}
       e^{\sum_{m\ge2}\Lambda_m|c_m||P_m|^2}.
 \tag{7}
\]

Thus it is a coefficient-norm deletion, rather than an inference from small pointwise relative errors in a signed integrand. At the exact center, the Weyl estimate and (6) immediately give

\[
 \limsup_N\frac1{N^2}\log\left(1+|I_N-I_N^{\le4N^2}|\right)
 \le a-\frac85<\frac{142}{125},
 \quad
 a=\operatorname{Re}(f_1(0)-1).
 \tag{8}
\]

Here \(a<342/125\) is the already certified first-mode bound. The next argument gives the fixed-box version needed for an actual coefficient contribution.

## Uniform phase box

Give each of the four independent phases in (2) an offset of modulus at most
\(\epsilon_0=10^{-8}\), keeping the moduli fixed. The induced offset of \(q\) has modulus at most \(4\epsilon_0\). For \(N\ge10\), every transverse modulus is less than \(T=1/2\).

Along the straight interpolation of these phases, write

\[
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\]

For \(m\ge2\), the elementary quotient derivative gives

\[
 |h_m|\le\frac{6T^m}{(1-T^m)^2},
\]
\[
 |\Delta h_m|
 \le m\epsilon_0T^m
 \left[
 \frac{2(1+T^m)}{(1-T^m)^2}
 +\frac{5(1+T^m)^2}{(1-T^m)^3}
 \right]
 <23m\epsilon_0T^m.
 \tag{9}
\]

The coefficient five in the second term accounts for the independent \(p\) phase and the dependent \(q\) phase. Since \(|1-x^m|\le2\), \(|\Delta x^m|\le m\epsilon_0\), and \(T^m\le1/4\), equation (9) implies

\[
 |\Delta g_m|<57m\epsilon_0\,2^{-m}.
 \tag{10}
\]

With \(e^{2/5}/2<3/4\), this bounds the entire weighted phase change:

\[
 \sum_{m\ge2}\frac{\Lambda_m|\Delta g_m|}{m}
 <57\epsilon_0\sum_{m\ge2}(3/4)^m
 <129\epsilon_0.
 \tag{11}
\]

For every nonresonant \(2\le m\le100\), the center coefficient after Weyl smoothing has unused negative margin at least

\[
 \frac{11}{100}e^{-m\delta}d_m>
 \frac{11}{450}.
 \tag{12}
\]

Indeed \(\beta<1\), \(e^{-m\delta}>1/3\), and \(d_m>2/3\) on this finite range. The change of its scalar real part is at most \(m\epsilon_0\), and (11) bounds the weighted regular change by \(129m\epsilon_0\). Their sum is at most \(13000\epsilon_0=0.00013\), smaller than (12). Every such coefficient therefore remains nonpositive.

For \(m>100\), discard the nonpositive scalar coefficient \(\operatorname{Re}x^m-|x|^m\). The complete generic physical source obeys

\[
 |g_m|\le\frac{12T^m}{(1-T^m)^2}
 \le\frac{64}{3}T^m,
\]
\[
 \sum_{m>100}\frac{\Lambda_m|g_m|}{m}
 <\frac{256}{303}(3/4)^{101}<10^{-12}.
 \tag{13}
\]

This retains the entire mode tail. The resonant modes through 100 are bounded by (6) and (11), because their actual scalar coefficient is also nonpositive. Consequently, throughout the phase box,

\[
 \sum_{m\ge2}
 \frac{[\operatorname{Re}x^m+\Lambda_m|g_m|-r_N^m]_+}{m}
 \le\frac{611}{1000}\delta_N^2+129\epsilon_0+10^{-12},
 \quad r_N=e^{-\delta_N}.
 \tag{14}
\]

The same box already has \(\operatorname{Re}f_1-r_N\le342/125\) for all sufficiently large ranks, by [the first-trace certificate](unstable-fock.md). Combining (7), (14), and the finite-rank Weyl prefactor gives, uniformly for every measurable gauge insertion \(|\chi_N|\le1\),

\[
 \boxed{
 \limsup_N\sup_{\rm box}\frac1{N^2}
 \log\left(1+|I_N[\chi_N]-I_N^{\le4N^2}[\chi_N]|\right)
 \le\frac{142}{125}+129\cdot10^{-8}+10^{-12}
 <\frac{11361}{10000}.}
 \tag{15}
\]

The Weyl logarithmic prefactor is
\(-\log N!-N\log(1-r_N)+\delta_N\binom N2=O(N\log(N+1))\).
The full singlet factor in (4) is uniformly bounded on this box. No source term from that factor is truncated.

Let \(d_N^{\rm bath}(a)\) be the original four-charge Cauchy contribution of this discarded bath tail, restricted to the phase box and any such gauge insertion. The balanced inverse monomial weight is exactly

\[
 \exp\left[
 \beta(a_2+a_3+a_4)
 +\frac{\beta}{N^2}
       \left(a_1-\frac{a_2+a_3}{2}\right)
 \right].
 \tag{16}
\]

A quadratic charge window contains only polynomially many points. Equations (15)–(16) prove (1) for the entire local coefficient array at \(\alpha_*=(5,3,3,0)\). This cap is strictly below gravity already from \(\beta>4/5\), since \(3\beta/2>6/5>11361/10000\).

There is also a complete Gaussian estimate. The same coefficient bound holds for every \(a\in\mathbb Z^4\), including charges outside the physical support of the original index. Completing the square in the four-dimensional lattice sum gives

\[
 \limsup_N\frac1{2N^2}\log\left(
 1+\sum_{a\in\mathbb Z^4}|d_N^{\rm bath}(a)|^2
 e^{-2\kappa|a-N^2\alpha_*|_2^2/N^2}
 \right)
 \le6\beta+\frac{11361}{10000}+\frac{3\beta^2}{4\kappa}.
 \tag{16a}
\]

The limiting Cauchy covector is \((0,\beta,\beta,\beta)\); the lattice Gaussian contributes only a polynomial prefactor. For every \(\kappa\ge7\), the right side of (16a) is strictly below gravity. For example, \(3\beta^2/4<1/2\), \(P_*>1.21\), and \(11361/10000+1/14<1.21\) suffice. Thus this estimate includes the complete Gaussian charge tail without identifying a fixed-strength norm with the local entropy.

The added-one triangle inequalities give the usual decision equivalence: both original local rates equal the comparison if and only if both rates after subtracting \(d_N^{\rm bath}\) do. This assertion assumes no prior lower bound. It also applies when \(\chi_N\) is the actual intermediate first-trace sector, because (15) was proved with that insertion present. It does not identify a contour with sharp gauge boundaries as a scalar Fredholm determinant.

## Scalar Toda equation and its Gaussian deformation

For unrestricted gauge integration, introduce independent higher linear fields \(\mathbf u=(u_m)_{m\ge2}\), \(\mathbf v=(v_m)_{m\ge2}\), initially of finite support, and set

\[
 H_n^0(A,B;\mathbf u,\mathbf v;t)
 =\int_{U(n)}e^{\sum_{m\ge1}t^m|P_m|^2/m}
 e^{AP_1+BP_{-1}+\sum_{m\ge2}(u_mP_m+v_mP_{-m})}\,dU,
\]
\[
 \tau^0(s;A,B,\mathbf u,\mathbf v)
 =\sum_{n\ge0}s^nt^{n(n-1)/2}H_n^0(A,B;\mathbf u,\mathbf v;t).
 \tag{17}
\]

The scalar Cauchy identity identifies (17) with the trace-class determinant
\(\det[I+sD_tT(e^X)]\), where \(X(z)=Az+Bz^{-1}+\sum_{m\ge2}(u_mz^m+v_mz^{-m})\).
With \(d=1-t\), its bilinear Toda identity is

\[
 d^2\left(\tau^0\tau^0_{AB}-\tau^0_A\tau^0_B\right)
 =t\left[\tau^0(st)\tau^0(s/t)-\tau^0(s)^2\right].
 \tag{18}
\]

This is the linear-field scalar equation, not an equation for a Gaussian average. One way to obtain (18) with arbitrary fixed higher fields is to approximate the Cauchy integral by a finite atomic measure. Its determinant is a Cauchy soliton determinant with spectral pairs \((z_j,tz_j)\). The first positive and negative Toda times are scaled by \(d\) and \(d/t\), respectively; the lattice shift multiplies the fugacity by \(t\). The finite determinant Jacobi identity then gives (18). Convergence of the smooth Cauchy kernel at \(|t|<1\) passes this polynomial bilinear identity to (17). This is the same Cauchy-determinant mechanism treated in [Widom's Toda construction](https://arxiv.org/abs/solv-int/9602001). On the first-mode slice it agrees with the pinned [canonical Toda convolution](../../n4-sym-index-dressed-entropy/work/finite-beta-canonical-toda-convolution.md), which was obtained from [Cafasso–Ruzza's cylindrical Toda equation](https://arxiv.org/html/2207.01421v2#S1.SS1).

The actual bath acts by the exact heat operator

\[
 \mathcal D_c=\sum_{m\ge2}c_m\partial_{u_m}\partial_{v_m},
 \qquad \tau^c=e^{\mathcal D_c}\tau^0.
 \tag{19}
\]

At \(\mathbf u=\mathbf v=0\), its rank-\(n\) coefficient is precisely the complete conditional function with the first regular quadratic mode removed. Equation (19) is used coefficientwise in \(s\); no convergence of a Gaussian-averaged grand determinant is presumed. For each fixed rank, \(|P_m|\le n\) and \(\sum_m|c_m|<\infty\) justify the entire heat series and its full mode limit.

Define the contraction product

\[
 F\star_c G
 =\left.
 \exp\left[
 \sum_{m\ge2}c_m
 \left(\partial_{u_m}\partial_{v'_m}
       +\partial_{v_m}\partial_{u'_m}\right)\right]
 F(\mathbf u,\mathbf v)G(\mathbf u',\mathbf v')
 \right|_{\mathbf u'=\mathbf u,\,\mathbf v'=\mathbf v}.
 \tag{20}
\]

The Leibniz rule gives the exact identity

\[
 e^{\mathcal D_c}(FG)
 =(e^{\mathcal D_c}F)\star_c(e^{\mathcal D_c}G).
 \tag{21}
\]

For rank coefficients \(j,k\), the additional contraction series is absolutely bounded by
\(\exp[2jk\sum_m|c_m|]\) times their corresponding integral majorants. Thus (20)–(21) are convergent fixed-rank identities here, rather than only formal manipulations in the bath.

Applying (21) to (18) yields the full-source equation

\[
 \boxed{
 d^2\left(\tau^c\star_c\tau^c_{AB}
          -\tau^c_A\star_c\tau^c_B\right)
 =t\left[\tau^c(st)\star_c\tau^c(s/t)
          -\tau^c(s)\star_c\tau^c(s)\right].}
 \tag{22}
\]

All source modes and their phases remain in the contraction product. Equivalently, its extra cross factor between two gauge replicas is
\(\exp[\sum_{m\ge2}c_m(P_m(U)P_{-m}(V)+P_{-m}(U)P_m(V))]\).
Deleting this factor is a change of the equation.

For the finite retained bath polynomial in (5), only the corresponding finite collection of higher-field derivatives of (17) is required. One exact prescription is

\[
 H_{n,\le K}(A,B)
 =\left.
 \sum_{B(\mathbf k)\le K}
 \prod_{m\ge2}\frac{c_m^{k_m}}{k_m!}
 \partial_{u_m}^{k_m}\partial_{v_m}^{k_m}
 H_n^0(A,B;\mathbf u,\mathbf v;t)
 \right|_{\mathbf u=\mathbf v=0}.
 \tag{23}
\]

Its first-mode quadratic source is restored by the original convergent Laplace integral. The scalar boundary at zero linear fields is explicit,
\(H_n^0(0,0;\mathbf0,\mathbf0;t)=(t;t)_n^{-1}\), and the full linear-field determinant specifies every required jet without choosing a saddle. Nevertheless, (22) restricted only to \(A,B\) is not closed: (20) still asks for the higher-field derivatives in (23). The new finite deletion limits their bath degree to \(4N^2\), not to a rank-independent number.

Every instance of (17)–(23) uses the same \(t\) and \(c_m\) at all canonical ranks \(n\). The physical sequence is obtained afterwards by setting \(t=t_{\delta_N}\), retaining its actual \(c_m(\delta_N)\), and extracting rank \(n=N\).

## Exact ordinary-Toda defect

The distinction between (18) and (22) is nonzero at the actual physical bath. At fixed \(|t|<1\), write

\[
 C=\sum_{m\ge2}c_m,
 \qquad R(z)=\exp\left[\sum_{m\ge2}c_m(z^m+z^{-m})\right],
 \qquad R_j=[z^j]R(z).
 \tag{24}
\]

The coefficients satisfy \(R_{-j}=R_j\). Put
\(a_n(A,B)=[s^n]\tau^c(s;A,B,\mathbf0,\mathbf0)\).
At \(A=B=0\), common gauge rotation gives \(a_{n,A}=a_{n,B}=0\), and

\[
 a_1=a_{1,AB}=\frac{e^C}{1-t}.
 \tag{25}
\]

For rank two, use the relative eigenvalue \(z\) and the exact scalar pair factor

\[
 S_t(z)=\frac{(1-z)(1-z^{-1})}{(1-tz)(1-tz^{-1})},
 \qquad X_1(z)=2+z+z^{-1},
 \qquad \lambda_2=\frac{(1+t)^2}{t}.
\]

The elementary pointwise identity

\[
 S_t(z)\bigl(X_1(z)-\lambda_2\bigr)
 =\frac{z+z^{-1}-2}{t}
 \tag{26}
\]

therefore gives

\[
 a_{2,AB}-\lambda_2a_2
 =\frac{e^{2C}}{(1-t)^2}(R_1-R_0).
 \tag{27}
\]

Combining (25)–(27), the coefficient of \(s^2\), at zero first field, in the ordinary-product Toda residual is exactly

\[
 \boxed{
 [s^2]\left\{
 d^2(\tau^c\tau^c_{AB}-\tau^c_A\tau^c_B)
 -t[\tau^c(st)\tau^c(s/t)-(\tau^c)^2]
 \right\}_{A=B=\mathbf u=\mathbf v=0}
 =e^{2C}\Delta_c,
 \quad \Delta_c=1-R_0+R_1.}
 \tag{28}
\]

For a bath consisting only of \(c_2\), this reduces to
\(\Delta_c=1-I_0(2c_2)=-c_2^2+O(c_2^4)\).
Thus even that stable-mode insertion is not absorbed by changing the scalar Toda boundary values while keeping the same ordinary equation.

At the limiting physical fifth-root center, the complete coefficients in (24) have the certified enclosure

\[
 \Delta_c=-0.0074559\ldots+0.2539195\ldots i,
 \qquad
 \boxed{\frac15<\operatorname{Im}\Delta_c<\frac13.}
 \tag{29}
\]

Every resonant coefficient \(c_{5k}\) is identically zero at this center. The geometric source decay makes (24) uniformly continuous as the regulator tends to zero. Hence the actual finite-regulator bath on the balanced sequence violates the ordinary identity for every sufficiently large reference rank. This rank-two test is a structural obstruction to an exact equation; it does not assert that its defect has a nonzero normalized large-rank pressure, and it does not exclude a different asymptotic closure.

Equation (29) evaluates the limit of the exact residual (28) from positive regulator. It does not prescribe an angular integral through the unregulated scalar poles.

## Unitary Bessel ray

The scalar Bessel conjugator is unitary on the first-field ray
\(A=B=N\ell(1-t)\), with real \(\ell\). The pinned [conditional rotation analysis](../../n4-sym-index-dressed-entropy/work/finite-beta-conditional-rotation.md) correctly distinguishes this ray from the physical complex first-mode ray.

For general linear fields, the corresponding Laurent multiplier contains

\[
 \exp\left[\sum_m
 \left(\frac{u_m}{1-t^m}z^m
       -\frac{v_m}{1-t^m}z^{-m}\right)\right].
 \tag{30}
\]

A samplewise unitary higher-mode realization on the unit circle requires the two displayed rescaled fields to be complex conjugates. To implement their covariance by one convergent circular complex Gaussian on that conjugate plane, the required variance

\[
 \sigma_m=\frac{c_m}{(1-t^m)^2}
 \tag{31}
\]

must satisfy \(\operatorname{Re}(1/\sigma_m)>0\), equivalently \(\operatorname{Re}\sigma_m>0\). This is the convergence condition for the density
\((\pi\sigma_m)^{-1}e^{-|z|^2/\sigma_m}\,d^2z\).

Already the actual second mode violates it:

\[
 \sigma_2=-0.13668046596\ldots+0.03504309546\ldots i,
 \qquad \operatorname{Re}\sigma_2<-\frac{13}{100}.
 \tag{32}
\]

Absorbing the exact unrestricted scalar contraction into the Gaussian measure does not repair the sign. With \(h_m=g_m/(1-t^m)\), the resulting variance is \(\sigma_m/(1-h_m)\), and

\[
 \operatorname{Re}\frac{\sigma_2}{1-h_2}
 =-0.09509597070\ldots<-\frac9{100}.
 \tag{33}
\]

This excludes a direct extension of samplewise scalar Bessel unitarity to the full bath by that convergent Gaussian representation. It does not exclude an oscillatory Gaussian contour, a non-Gaussian signed representation, or a signed estimate after all source integrations.

## Arithmetic record and remaining target

The new [Arb script](../tmp/integrable_toda_defect.py) and [saved enclosure](../tmp/integrable-toda-defect.json) concern only (29), (32), and (33). They use modes through 24 and the exponential through order 24. If \(L_M(z)=\sum_{2\le m\le M}c_m(z^m+z^{-m})\), \(S=\|L_M\|_1\), and \(E=\|L-L_M\|_1\), the complete omitted coefficient error is bounded by

\[
 e^S\frac{S^{K+1}}{(K+1)!}+e^S(e^E-1).
 \tag{34}
\]

Here, with \(R=e^{-\beta}\), the elementary all-mode estimate
\(|g_m|\le(8R^m+4R^{2m})/(1-R^m)^2\) gives

\[
 E\le\frac{2}{(M+1)(1-R^{M+1})^2}
 \left[\frac{8R^{M+1}}{1-R}
       +\frac{4R^{2M+2}}{1-R^2}\right].
 \tag{35}
\]

The saved single-coefficient error is below \(7.023\times10^{-9}\); two such errors are included in (29). This is a bounded arithmetic enclosure for an exact low-rank identity, not finite-rank sampling used to infer an asymptotic.

The old [cyclotomic color obstruction](../../n4-sym-index-dressed-entropy/work/finite-beta-cyclotomic-color-duality-obstruction-30.md) already ruled out a direct finite-theta Frobenius replacement of the complete physical pair weight. The new residual shows a separate failure: Gaussian averaging its scalar determinant does not retain the same ordinary Toda equation. The physical regulator must also remain in any scalar analysis, because the pinned [resonant-block calculation](../../n4-sym-index-dressed-entropy/work/finite-beta-toda-resonant-block.md) exhibits an order-one macroscopic multiplier lost by setting \(t=\zeta\) first.

Equations (15) and (23) now isolate a finite scalar integrable-jet assembly with sub-comparison error on the actual phase box. Its bath degree is still quadratic, and neither its signed sum nor the final first-mode Laplace integral has been evaluated. The corrected equation (22) identifies the missing cross contractions rather than bounding them. No closed finite-dimensional full-source Riemann–Hilbert problem, benchmark lower amplitude, or improved upper bound for the complete coefficient array is established here.
