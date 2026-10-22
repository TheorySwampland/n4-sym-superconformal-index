# Compact core with finitely many radial colors

Date: 2026-10-22. A conditional large core on at most four parallel radial colors has a fixed-cutoff Fourier estimate independent of the original-root fraction. The Fourier variable is conjugate to the actual conditional mean of this whole core. After the weighted radial mean is subtracted, the initial color phases cancel. Same-endpoint vector zeros remain within each color, so the endpoint degree is still quadratic in the retained core rank.

The low-Fourier matrix has one common analytic bulk, a common \(O(f)\) clearing-row space, and separate full-rank endpoint corrections. Those endpoint corrections are exponentially small in rank on the actual long compact interval; they are retained rather than identified with zero. This result requires the first-layer Cauchy exposure before applying a fixed-width Fourier deformation.

The whole-circle restoration and conditional mean cover are separate exact inputs. This note does not replace a fixed original-root arc by a full circle or transfer the original sparse trace to auxiliaries. It estimates the conditional full-core operator after that actual restoration and cover have been made. The deduction awaits independent review.

The relevant inputs are [bounded whole correction](double-scalar-bounded-base-scalar-transport.md), [migrated common-circle core](double-scalar-migrated-circle-core.md), [mixed signed source](double-scalar-mixed-core-source.md), [compact light core](squashed-geronimus.md), and [cleared contour core](double-scalar-cleared-contour-core.md).

## Actual colored interval

Let a conditional core initially have \(m_0\asymp N\) coordinates on \(S\) colors, where \(1\le S\le4\). Its angular domain is the full conditional section of one interval
\[
I=[-R_-,R_+],\qquad
R_{\min}\gg1,\qquad R_{\max}\le C_I R_{\min}.
\tag{1}
\]
This is the interval supplied by the actual mean-margin cover, including its genuine asymmetric endpoints. In physical scaling \(R_{\min}\asymp b_0/\beta\).

Use \(x=\zeta u\), \(\zeta=e^{-i\theta}\), with \(\theta\) in a fixed compact subinterval of \((0,\pi/2)\). The original path of color \(c\) is
\[
A_c=\{\zeta(u-i a_c):u\in I\},
\qquad a_c\in\mathbb R,\qquad |a_c|\le a_*.
\tag{2}
\]
Here \(a_*=O(\delta/\beta)\) is bounded by one fixed small constant. Subtracting the weighted radial mean gives
\[
\sum_{c=1}^{S}m_{0,c}a_c=0.
\tag{3}
\]
The conditional mean constraint is on the original real angular parameters. In particular, at real Fourier parameter \(\ell\),
\[
\prod_{c,j}e^{-\pi i\ell(u_{c,j}-i a_c)}
=e^{-\pi i\ell\sum_{c,j}u_{c,j}}.
\tag{4}
\]
The equality uses (3), not an independent reassignment of a trace mark.

The exact conditional physical factorization supplies the one-body Gaussian \(e^{-\pi iM\sum x_j^2}\), with \(M\asymp N\), together with its original external scalar and affine trace. A total-trace square is evaluated on that actual affine section or retained in the supplied external scalar; it is not deleted from an unrelated mixed marked Gaussian. This is the point at which the full-core mean differs from the sparse-original-mark problem.

## First-layer exposure before the Fourier estimate

An uncleared light pole may initially have scaled normal distance only \(O(\delta/\beta)\). That distance does not justify the fixed Fourier strip used below.

Apply the established opposite-period first-layer Cauchy reduction first. For \(f\) genuine external providers it exposes at most \(Cf\) actual core coordinates and leaves a retained rank
\[
m\ge m_0-Cf,\qquad m\asymp M,\qquad |m-M|=O(f).
\tag{5}
\]
Each exposed coordinate retains its actual color and real angular parameter. The raw determinants, vector zeros, original factorials, and complete source remain in the exact expansion. The remaining light factors have a fixed positive normal pole margin on every retained colored interval and on a fixed damping strip around it. This margin is independent of \(\delta\).

The raw first-layer scalar allowance on the guarded bounded-level geometry is
\[
C f^2\log(C/\delta)+C f\log(N/\beta).
\tag{6}
\]
There is no \(Nf\log(C/\delta)\) factor from applying this bound to every large-core variable. The raw angular FI characters have modulus one.

After exposure, define the retained offset sum
\[
A=\sum_c m_c a_c
=-\sum_{\mathrm{raw}}a_c,
\qquad |A|\le C f\delta/\beta.
\tag{7}
\]
For the retained physical Fourier current \(U_{\mathbf m}^{\ell}\), use the compensated current
\[
\widetilde U_{\mathbf m}^{\ell}=e^{\pi\ell A}U_{\mathbf m}^{\ell}.
\tag{8}
\]
Its phase on the original colored intervals is exactly the real angular phase. The opposite compensation is carried by the exposed raw physical character, so (8) changes no complete Fourier integrand. In low Fourier estimates it is also permissible to retain the explicit factor \(e^{\pi\ell A}\); Gaussian completion costs \(CA^2\).

The remaining proof uses the fixed-margin shifted light weight. It does not deform the raw first-layer poles through an unproved strip.

## Common clearing and actual endpoint correction

At fixed real \(\ell\), set \(L=\zeta^{-1}\ell\), \(\rho_j=(m+1-2j)/2\), and let
\[
\mathsf X_{c,jk}(L)=
\int_{A_c}
e^{-\pi iMx^2-\pi iLx}
W(x)V(x)e^{g(e^{2\pi bx})+k(e^{2\pi x/b})}
e^{2\pi(b\rho_j+b^{-1}\rho_k)x}\,dx.
\tag{9}
\]
The one-body data are common to every color in a fixed conditional term. The original full-\(N\) source has been decoupled before making this matrix. External and exposed values retain their original fields, diagonal scalar, and physical arguments.

Choose one pair of clearing polynomials for the common light weight, large enough for all \(S\) strips and the fixed enlarged saddle box. Their degrees are \(d_+,d_-\), with
\[
d=d_++d_-=O(f).
\tag{10}
\]
The triangular matrices \(T_+,T_-\) have determinant one. On every color,
\[
T_-T_+\mathsf X_c=\mathsf Y_c+\mathsf E_c.
\tag{11}
\]
All \(\mathsf E_c\) are supported in the same first \(d_+\) and last \(d_-\) rows. Adding colors does not add a population-sized row space. The entries of \(\mathsf E_c\) retain the actual uncleared colored interval.

Let \(A_*= \zeta I\). Complete \(A_c\) to a path \(\gamma_c\) with the endpoints of \(A_*\): join the left endpoint of \(A_*\) to that of \(A_c\), traverse \(A_c\), and join its right endpoint back to that of \(A_*\). Let \(\chi_c=\gamma_c-A_c\) be the sum of the two oriented connectors. The pole-cleared integrand is holomorphic in this finite strip. Thus
\[
\mathsf Y_{\gamma_c}=\mathsf Y_*,
\qquad
\mathsf D_c=-\mathsf Y_{\chi_c},
\qquad
\boxed{T_-T_+\mathsf X_c=\mathsf Y_*+\mathsf E_c+\mathsf D_c.}
\tag{12}
\]
Here \(\mathsf D_c\) is the exact cleared endpoint-connector matrix. It is generally full rank. Formula (12) is not the assertion \(\mathsf X_c=\mathsf X_*\).

The same local Gaussian reduction of the common \(\mathsf Y_*\) gives
\[
\mathsf Y_*=\mathsf Y_{\mathrm{sym}}+\mathsf R_*,
\tag{13}
\]
where \(\mathsf R_*\) contains the true finite Gaussian truncation and its local deformation connectors. This common error is retained as well.

## Endpoint norm at a fixed cutoff

Fix \(\Lambda\) independently of \(m_c/m\), then consider \(|\ell|\le\Lambda M\). Let \(B\) be the inherited deterministic light and numerator allowance, and let \(X=F+G\) be the original common field norm. On each actual endpoint connector, the physical Gaussian, extended indices, shifted light factors and Fourier factor give a bound of the form
\[
e^{B+X}
\exp\!\left[
-cM R_{\min}^2+CM R_{\max}
+CM(1+a_*^2+\Lambda^2)
\right].
\tag{14}
\]
The fixed clearing fraction absorbs the \(Cf|x|^2\) part of the light asymptotics into the negative Gaussian. Stripping the usual low-Fourier scalar and row/column factors only changes the last fixed constant in (14). Polynomial matrix-size factors are absorbed by a fixed reduction of the negative exponent.

Consequently, after the standard normalization,
\[
\|\widehat{\mathsf D}_c\|
\le e^{B+CX-\Omega_{\rm end}M},
\quad
\Omega_{\rm end}
=cR_{\min}^2-CR_{\max}
-C(1+a_*^2+\Lambda^2).
\tag{15}
\]
The local Gaussian and source truncation error satisfies
\[
\|\widehat{\mathsf R}_*\|
\le e^{B+CX-\Omega_*M}.
\tag{16}
\]
Choose the usual fixed local radius and source-width reserve, and then the temperature, so that
\(\Omega=\min(\Omega_{\rm end},\Omega_*)\) is larger than the required fixed constant. Because \(\Lambda\), \(S\), and \(a_*\) are fixed, this order contains no condition involving the original-root fraction.

The expensive rows have the usual bound
\[
\|\widehat{\mathsf E}_{c,j\bullet}\|_2
\le e^{B+CM+CX}
\tag{17}
\]
on their common \(d\)-row support. The initial color FI constant costs at most \(C\Lambda Ma_*\) in such a row, already included in \(CM\). It is not charged on every bulk row.

## Exact color coefficient and signed low Fourier

For fixed occupancies \(\mathbf m=(m_1,\ldots,m_S)\), the actual normalization is \(1/\prod_c m_c!\). Andréief gives the exact coefficient identity
\[
U_{\mathbf m}^{L}
=[z_1^{m_1}\cdots z_S^{m_S}]
\det\!\left(\sum_{c=1}^{S}z_c\mathsf X_c(L)\right).
\tag{18}
\]
After (12),
\[
T_-T_+\sum_c z_c\mathsf X_c
=\left(\sum_cz_c\right)\mathsf Y_*
+\sum_cz_c\mathsf E_c+\sum_cz_c\mathsf D_c.
\tag{19}
\]
The common cyclic source matrices are factored from this whole pencil before extracting its coefficient. The same source corner estimate therefore applies. There is no relative FI parameter between colors.

For a coefficient bound, take \(|z_c|=1\). The factor \(S^m\) is at most \(e^{Cm}\), because \(S\le4\). No division by \(\sum_c z_c\) is needed: expand exterior powers directly, retaining the scalar powers of that sum. The expensive correction still occupies at most \(d\) rows. The remaining full-rank correction has norm \(e^{B+CX-\Omega M}\), up to a fixed color factor.

The same exterior estimate and full-rank-error summation as in the compact theorem give
\[
\begin{aligned}
\frac{|U_{\mathbf m}^{\zeta^{-1}\ell}|}{|Z_{U,M,b}^{\infty}|}
\le{}&
e^{-c(m/M)\ell^2}\\
&\times
\exp\!\left[
Cm+mB+CMd+C\delta_bM|m-M|+C|m-M|
+C(1+F^2+G^2)+CdX
\right].
\end{aligned}
\tag{20}
\]
The field contribution of the small full-rank errors is controlled by
\(m\log(1+e^{CX-\Omega M})\le C(1+X^2)\). It does not produce \(mX\). The constant in (20) is independent of all color fractions.

Multiplying by the actual compensation (8), and by the real affine-trace Fourier character, changes the absolute Gaussian integral by at most
\[
e^{CA^2}\le \exp[C f^2\delta^2/\beta^2].
\tag{21}
\]
The original coarea normalization is that of this conditional rank-\(m\) deviation section, supplied by the exact mean cover. It has no \(r^{-1}\) factor from the old original-root split.

At a common matrix frame, a purely analytic bulk with no exterior rows is the same \(\mathsf Y_*\) for every color. Any polynomial subtraction whose color coefficients both sum to one has identical bulk polynomials. Its true \(\mathsf D_c\) terms remain. Even without using bulk cancellation, (20) only costs \(O(m)\) when \(f=0\), apart from the original quadratic field allowance. An exact zero of the whole endpoint-corrected current is not asserted.

## Direct colored curtain tail

For \(\ell>0\), shift each retained colored interval downward by the same fixed height \(a>0\), relative to itself. For \(\ell<0\), shift upward. The fixed-margin hypothesis after the Cauchy exposure permits this deformation. Every resulting left and right endpoint curtain remains.

For a point of color \(c\) on a curtain, write
\[
x=\zeta(\pm R_\pm-i a_c-i\sigma t),
\qquad 0\le t\le a,\quad \sigma=\operatorname{sgn}\ell.
\tag{22}
\]
The FI modulus is its initial color constant times \(e^{-\pi|\ell|t}\). The compensation (8) removes the product of all initial color constants exactly. Every roof variable consequently supplies \(e^{-\pi a|\ell|}\).

Two variables on the same endpoint curtain and of the same color retain
\[
\left|2\sinh[\pi b(x_i-x_j)]
\,2\sinh[\pi(x_i-x_j)/b]\right|
\le C|t_i-t_j|^2.
\tag{23}
\]
For different colors the constant offset need not vanish, so those pair factors are kept in the ordinary amplitude bound. There are at most \(2S\) zero-bearing endpoint groups.

Let \(s_c\) be the roof population and \(j_{c,-},j_{c,+}\) the two curtain populations of color \(c\). Put
\[
s=\sum_cs_c,\qquad
j=\sum_{c,\pm}j_{c,\pm}=m-s,\qquad
E=\sum_{c,\pm}j_{c,\pm}^2.
\tag{24}
\]
The original \(1/\prod_c m_c!\) cancels the contour-assignment multinomials color by color. Applying the exact Vandermonde-Laplace integral in every endpoint group gives
\[
\begin{aligned}
\frac{|\widetilde U_{\mathbf m}^{\ell}|}{|Z_{U,M,b}^{\infty}|}
\le{}&
e^{mB+mX+CM^2}
\sum_{\{s_c,j_{c,\pm}\}}
\prod_c\frac{C^{s_c}}{s_c!}\,
e^{-\pi a|\ell|s}\\
&\qquad\times
\prod_{c,\pm}
\frac{\prod_{\nu=0}^{j_{c,\pm}-1}(\nu!)^2}
{(\pi|\ell|)^{j_{c,\pm}^2}}.
\end{aligned}
\tag{25}
\]
The Gaussian controls the long tangential intervals exactly as in the physical quadratic-tail argument. The fixed color offsets only change its fixed \(CM^2\) allowance. In particular, neither interval length nor \(1/\delta\) sets the Fourier cutoff.

Define
\[
K_{m,S}
=\min_{\substack{k_1+\cdots+k_{2S}=m\\k_\alpha\ge0}}
\sum_{\alpha=1}^{2S}k_\alpha^2.
\tag{26}
\]
If \(m=2S a_0+b_0\), \(0\le b_0<2S\), then
\[
K_{m,S}=(2S-b_0)a_0^2+b_0(a_0+1)^2
\ge \frac{m^2}{2S}.
\tag{27}
\]
For the populations in (24), \(E\ge K_{m-s,S}\). Moreover
\(K_{m,S}-K_{m-s,S}\le ms\) and
\(\prod_{\nu<j}(\nu!)^2\le m^{j^2}\). The roof exponential supplies the missing powers for a fixed threshold \(|\ell|/M\ge C\). Since \(S\) is bounded, the finite population sum changes only the fixed constant. Therefore
\[
\boxed{
\frac{|\widetilde U_{\mathbf m}^{\ell}|}{|Z_{U,M,b}^{\infty}|}
\le
\exp[mB+mX+CM^2]
\left(\frac{CM}{|\ell|}\right)^{K_{m,S}},
\qquad |\ell|\ge CM.
}
\tag{28}
\]
This retains the all-curtain term. It is an estimate for the actual compensated colored product, paired with the exposed real angular phases; no growing raw physical phase is silently removed.

Because \(m\asymp M\) and \(S\le4\), \(K_{m,S}\ge cM^2\). After the original Gaussian field expectation, choosing one fixed sufficiently large \(\Lambda\) gives
\[
\int_{|\ell|\ge\Lambda M}
\frac{|\widetilde U_{\mathbf m}^{\ell}|}{|Z_{U,M,b}^{\infty}|}\,d\ell
\le e^{mB-c'M^2},
\tag{29}
\]
with the harmless normalization factors included. The raw allowance (6) and every other inherited deterministic allowance remain explicit outside (29). They are not used to choose \(\Lambda\).

## Full source and scope

The low-Fourier field coefficient is \(O(f)\): the common clearing rows contribute \(O(f)X\), and the \(O(f)\) external and exposed slots contribute their actual field values. Gaussian source integration therefore has the original \(C(1+\epsilon_\beta f^2)\) allowance, together with (21). The temporary \(mX\) in (28) is absorbed only in the quadratically suppressed high-Fourier part.

The original collective filter remains an all-\(N\) insertion. Its established common-field probe argument applies in low Fourier, and its pointwise complex plateau bound applies on the same colored tubes in (25). No rank-\(m\) replacement or polynomial coefficient norm of that filter is introduced.

Combining (6), (20), (21), and (29) supplies an actual finite-color compact-core estimate with
\[
Cm+mB+CMf+C\delta_bM|m-M|+C|m-M|
+C f^2\delta^2/\beta^2
+C f^2\log(C/\delta)+C f\log(N/\beta)
\tag{30}
\]
as its displayed deterministic and coefficient allowances, plus the original quadratic source allowance. There is no inverse original-root fraction in its cutoff, saddle box, or source reserve.

The conclusion is conditional on the actual full-circle restoration, the full-core mean-margin cover, and the stated first-layer shifted-mass guards. It does not extend a hard original-root arc by fiat. Within those inputs, every colored interval endpoint, clearing row, finite Gaussian remainder and raw FI factor has been retained.
