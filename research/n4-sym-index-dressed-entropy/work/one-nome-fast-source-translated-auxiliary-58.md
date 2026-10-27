# Fast-source translation over the complete vector reference

Date: 2026-10-27. Batch 58. The exploration entry and [the strict-modulus canonical criterion](strict-modulus-canonical-equivalence-57.md) were read in full. This note gives an exact auxiliary representation adapted to a nonzero full-source saddle. The slow \(p\)-vector family remains in one complete product; only the faster remainder is Gaussian-linearized. Its translation class reaches every strict matter-pole tube. A radial quotient removes the rotational zero mode, and a conditional fluctuation criterion identifies what would prove an actual signed lower pressure. No saddle dominance, pure-first-mode replacement, numerical run, or full-index lower bound is asserted.

## Exact vector reference

Use the complete source at the fixed strict modulus
\[
 |p|=P=e^{-1/17},\quad |x_j|=X=e^{-1},\quad
 q=x_1x_2x_3/p,\quad |q|=Q=P^{50},\qquad
 f_m=1-\frac{\prod_{j=1}^3(1-x_j^m)}
 {(1-p^m)(1-q^m)}.
 \tag{1}
\]
All four original phases are independent. The exact decomposition is
\[
 f_m=-\frac{p^m}{1-p^m}+g_m,\qquad
 g_m=-\frac{q^m}{1-q^m}
 +\frac{\sum_jx_j^m-\sum_{j<k}(x_jx_k)^m}
 {(1-p^m)(1-q^m)},\qquad
 G=\sum_{m\ge1}\frac{g_m}{m}.
 \tag{2}
\]
The normalized finite Whittaker functional is
\[
 \mathcal T_{N,p}(F)=
 \frac{(p;p)_\infty^{N-1}}{N!}
 \operatorname{CT}_{z_1,\ldots,z_N}
 \left[F(z)\prod_{i\ne j}(z_i/z_j;p)_\infty\right],
 \qquad \mathcal T_{N,p}(1)=1.
 \tag{3}
\]
This is [the native Gram normalization](ward-native-gram-compression.md), equation (2); its affine-denominator equations (5)–(6) prove the vacuum identity. In particular the unnormalized constant term is \(N!/(p;p)_\infty^{N-1}\).

Relative to probability Haar measure, its signed density is
\[
 \mu_{N,p}(U)=
 \exp\left[-\sum_{m\ge1}\frac{p^m}{m(1-p^m)}
                         (P_mP_{-m}-1)\right].
 \tag{4}
\]
Thus the physical and trace-form quantities satisfy
\[
 \boxed{
 \mathcal I_N=e^{-G}\mathcal T_{N,p}
       e^{\sum_{m\ge1}g_mP_mP_{-m}/m},\qquad
 Z_N=(p;p)_\infty\mathcal T_{N,p}
       e^{\sum_{m\ge1}g_mP_mP_{-m}/m}.
 }
 \tag{5}
\]
Indeed the original Cartan factor is \(\mathcal C=(p;p)_\infty e^G\). This is the general independent-phase version of [the complete Whittaker trace](one-nome-whittaker-trace-31.md), equation (2); no scalar phase is discarded.

The complete vector reference has bounded variation independently of rank:
\[
 \boxed{
 \|\mathcal T_{N,p}\|_{\mathrm{TV}}
 \le\|\mu_{N,p}\|_{L^2(\mu_N)}
 \le C_p:=(P^2;P^2)_\infty^{-1/2}.
 }
 \tag{6}
\]
The exact stronger norm is equation (7) of [the core-partition kernel](global-core-reference-kernel-32.md). Alternatively,
\(\operatorname{Re}[-p^m/(1-p^m)]\le P^m/(1+P^m)<1/2\)
and the Haar moment bound give a rank-uniform norm. This does not assert positivity of the coherent reference.

## Fast decay and the larger tube

The bounds \(P<19/20\), \(Q<1/16<X\), and \(X^2<X\) imply
\[
 \boxed{
 |g_m|\le
 \left[\frac6{(1-P)(1-Q)}+\frac1{1-Q}\right]X^m
 <130e^{-m},\qquad m\ge1.
 }
 \tag{7}
\]
On a compact common holonomy contour \(z=e^{i\theta}\) with
\[
 |\operatorname{Im}\theta|<a<\frac12,
 \tag{8}
\]
one has \(|P_{\pm m}|\le Ne^{am}\). Put \(r=e^{-1+2a}<1\). The complete fast logarithm has the explicit tail
\[
 \frac1{N^2}\left|
 \sum_{m>M}\frac{g_m}{m}P_mP_{-m}\right|
 \le\frac{130r^{M+1}}{(M+1)(1-r)}.
 \tag{9}
\]
Its \(k\)-th angular derivative, per normalized pair interaction, is bounded by \(130\sum_{m>M}m^{k-1}r^m\). The slow vector product is never expanded.

The product in (3) is holomorphic on \((\mathbb C^*)^N\). Its translated vector divisors are zeros, so they do not obstruct the product integral's holomorphic transport. A logarithmic force chart must still track them. The fast exponential is normally convergent throughout (8), matching the nearest matter-pole restriction \(2a<1\). This is an analytic-domain statement, not a saddle or dominance assertion.

## Exact all-mode Gaussian translation

For absolutely summable coefficients define
\[
 W_{N,p}(\boldsymbol a,\boldsymbol b)=
 \mathcal T_{N,p}
 e^{\sum_{m\ge1}(a_mP_m+b_mP_{-m})},
 \qquad \kappa_m^2=\frac{g_m}{m}.
 \tag{10}
\]
Either square-root choice is allowed; take \(\kappa_m=0\) if \(g_m=0\). This coherent function is entire on its coefficient space and
\[
 |W_{N,p}(\boldsymbol a,\boldsymbol b)|
 \le C_p\exp\left[N\sum_m(|a_m|+|b_m|)\right].
 \tag{11}
\]
For independent standard circular complex Gaussians \(\eta_m\),
\[
 \boxed{
 \mathcal I_N=e^{-G}\mathbb E_\gamma
 W_{N,p}(\kappa\eta,\kappa\bar\eta).
 }
 \tag{12}
\]
At finite cutoff this is the ordinary identity
\(\mathbb E e^{\kappa(\eta A+\bar\eta B)}=e^{\kappa^2AB}\),
which does not require \(B=\bar A\). For the infinite limit,
\(\sum_m|\kappa_m|e^{am}<\infty\) on (8). Its random analytic norm has exponential moments of every linear order, so (6) and (11) justify Fubini and cutoff removal at each fixed rank. The same proof works on a compact deformed contour in (8), using its finite reference variation.

Choose arbitrary independent complex sequences \(A,B\in\ell^2(\mathbb N)\). Complexify each Gaussian plane, initially \(u_m=\eta_m,v_m=\bar\eta_m\), and translate it by \(u_m=\eta_m+NA_m,\ v_m=\bar\eta_m+NB_m\). Then
\[
 \boxed{
 \begin{aligned}
 \mathcal I_N={}&e^{-G-N^2\sum_mA_mB_m}\\
 &\times\mathbb E_\gamma\left[
 e^{-N\sum_m(A_m\bar\eta_m+B_m\eta_m)}
 W_{N,p}(N\kappa A+\kappa\eta,\,
         N\kappa B+\kappa\bar\eta)\right].
 \end{aligned}}
 \tag{13}
\]
At finite cutoff the integrand is entire, and Gaussian decay dominates the linear growth on all closing faces. The translation therefore preserves the complete integration cycle. In the infinite limit, \(\sum A_mB_m\) converges absolutely; the Gaussian linear functional converges in \(L^2(\gamma)\), with uniform exponential moments. Cauchy–Schwarz also gives convergence of \(\sum|\kappa_mA_m|e^{am}\) and its \(B\) counterpart. These estimates and Hölder's inequality supply common fixed-rank integrability, proving (13). No infinite-dimensional complex Gaussian measure is assumed.

This is an exact translation of the full integral, not an assignment of an unknown incidence to a local disk.

## Native saddle and its admissible shift

Write
\[
 V(z)=\sum_{m\ge1}(V_mz^m+V_{-m}z^{-m}),\qquad
 V_m=\kappa_mA_m,\quad V_{-m}=\kappa_mB_m.
 \tag{14}
\]
On a chart where the coherent value is nonzero, set
\[
 F_N(V)=N^{-2}\log W_{N,p}(NV_+,NV_-),\qquad
 \rho_{m,N}=\frac1N
 \frac{\mathcal T_{N,p}[P_m e^{N\sum_jV(z_j)}]}
      {\mathcal T_{N,p}[e^{N\sum_jV(z_j)}]}.
 \tag{15}
\]
The quotient is used only on this chart; (13) itself is entire and has no such denominator. Exact differentiation of
\(\Phi_N=F_N(V)-\sum_mA_mB_m\) gives
\[
 \boxed{
 A_m=\kappa_m\rho_{-m,N},\quad
 B_m=\kappa_m\rho_{m,N},\qquad
 V_m=\frac{g_m}{m}\rho_{-m,N},\quad
 V_{-m}=\frac{g_m}{m}\rho_{m,N}.
 }
 \tag{16}
\]
A zero \(g_m\) forces the corresponding \(V_{\pm m}\) to vanish.

A bounded-variation candidate measure in (8) has
\(|\rho_{\pm m}|\le Ce^{am}\), so its required shifts satisfy
\[
 \sum_m(|A_m|^2+|B_m|^2)
 =\sum_m\frac{|g_m|}{m}
       (|\rho_m|^2+|\rho_{-m}|^2)<\infty.
 \tag{17}
\]
This is also a sufficient criterion for finite-rank saddle data, if their moment-growth constant is bounded. In contrast, the analogous all-\(f_m\) translation has a generic sufficient domain only \(a<1/34\), because its slow decay is \(P^m=e^{-m/17}\). The exact physical product may be analytic much farther than that Fourier-based shift class. Vector resummation removes this artificial restriction.

A genuine nonlinear condition remains. If a proposed coherent branch has the quadratic free energy
\[
 F_p^{\mathrm{quad}}(V)
 =\sum_{m\ge1}m(1-p^m)V_mV_{-m},
 \tag{18}
\]
then (16) forces
\[
 \rho_m=(1-p^m)g_m\rho_m,\qquad
 1-(1-p^m)g_m
 =(1-p^m)(1-f_m)
 =\frac{\prod_j(1-x_j^m)}{1-q^m}\ne0.
 \tag{19}
\]
Its only saddle is therefore zero. Equation (18) is the Gaussian branch associated with the stable Whittaker power-sum norm; it is not asserted as the macroscopic free energy at arbitrary external fields. The implication (19) shows why a nonzero full-source saddle requires the nonquadratic coherent transform. Translating the established Gaussian core alone cannot produce a positive-pressure saddle.

## Exact coherent determinant

For
\[
 \varphi(z)=e^{\sum_{m\ge1}(a_mz^m+b_mz^{-m})},
 \qquad c_\ell=\operatorname{CT}_z[z^\ell\varphi(z)],
\]
define, for \(0\le i,j<N\),
\[
 M_{ij}(y)=\sum_{k\in\mathbb Z}
 y^k p^{\,N\binom{k}{2}+jk}c_{Nk+j-i}.
 \tag{20}
\]
Then
\[
 \boxed{W_{N,p}(\boldsymbol a,\boldsymbol b)
       =\operatorname{CT}_y\det M(y).}
 \tag{21}
\]
Here \(c_\ell\) is the coefficient of \(z^{-\ell}\), not \(z^\ell\), in \(\varphi\). Insert the affine denominator from [the Fourier formula](whittaker-affine-fourier-33.md), equations (3)–(4), fix the finite alternant permutation by symmetry, and use the \(y\) constant term to impose zero total affine winding. This proves (20)–(21). It extends [the canonical coherent determinant](whittaker-coherent-canonical-sector-34.md), equations (6)–(7), to an arbitrary analytic Laurent symbol.

For an annular analytic symbol, its Fourier coefficients decay geometrically while the nome exponent grows quadratically in \(k\); the winding sums converge normally on compact \(y\) annuli. Derivatives of (21) give the complete coherent means and covariances in (15)–(16). Neither the zero-winding determinant nor a pure-first-mode Toeplitz determinant can replace (21) without an additional estimate.

## Radial quotient

The action is invariant under
\[
 A_m\mapsto e^{im\psi}A_m,\qquad B_m\mapsto e^{-im\psi}B_m.
 \tag{22}
\]
Thus a nonzero Cartesian saddle has a rotational zero mode. A nondegenerate Gaussian comparison must remove it first.

Assume \(g_1\ne0\). Radializing the first Gaussian gives, on any ray with \(\operatorname{Re}(s/g_1)>0\),
\[
 \mathcal I_N=\frac{e^{-G}}{g_1}
 \int_0^{\infty e^{i\phi}} e^{-s/g_1}
 \mathbb E_{\gamma,\ m\ge2}
 W_{N,p}\bigl((\sqrt s,\kappa_2\eta_2,\ldots),
              (\sqrt s,\kappa_2\bar\eta_2,\ldots)\bigr)\,ds.
 \tag{23}
\]
Common rotation removes the square-root choice. At each fixed rank the Bessel transform has growth bounded by a fixed-rank constant times
\(\exp(2N|\operatorname{Re}\sqrt s|)\), so the identity and its admissible ray deformations are absolutely convergent. A rank-uniform positive envelope for the fast remainder is not used.

Set \(s=N^2h^2\) and translate only modes \(m\ge2\). Then
\[
 V_{\pm1}=h,\qquad V_m=\kappa_mA_m,\quad
 V_{-m}=\kappa_mB_m\ (m\ge2),\qquad
 \Phi_N(h,A,B)=F_N(V)-\frac{h^2}{g_1}-\sum_{m\ge2}A_mB_m,
 \tag{24}
\]
with radial measure \(2N^2h\,dh/g_1\). The radial equation is
\(\rho_{1,N}+\rho_{-1,N}=2h/g_1\).
The exact rotation Ward identity
\[
 \sum_{m\ge1}m(V_m\rho_{m,N}-V_{-m}\rho_{-m,N})=0
\]
and the higher-mode equations (16) imply, for \(h\ne0\),
\[
 \rho_{1,N}=\rho_{-1,N}=\frac h{g_1}.
 \tag{25}
\]
Both original first-mode directions are retained; only their redundant common angle has been integrated out.

## Quantitative lower-bound criterion

Choose a nonzero candidate \(h_*\), admissible higher shifts \(A,B\), and an actual radial contour through \(h_*\) with the same damped ends as (23). Locally write \(h=h_*+\nu t/N\), \(t\in\mathbb R\), \(|\nu|=1\), and put \(V_*=V(h_*,A,B)\). Define
\[
 \mathcal L(t,\eta)=\nu t(P_1+P_{-1})
 +\sum_{m\ge2}\kappa_m(\eta_mP_m+\bar\eta_mP_{-m}),
\]
\[
 \begin{aligned}
 R_N(t,\eta)={}&
 \frac{\mathcal T_{N,p}
 [e^{N\sum_jV_*(z_j)+\mathcal L(t,\eta)}]}
 {W_{N,p}(NV_{*,+},NV_{*,-})}\\
 &\times\exp\left[-N\left(
 \frac{2h_*\nu t}{g_1}
 +\sum_{m\ge2}(A_m\bar\eta_m+B_m\eta_m)\right)\right].
 \end{aligned}
 \tag{26}
\]
At a saddle the subtracted linear terms are the actual means, by (16) and (25). Exact finite-rank saddle sequences, or approximations with vanishing residual on this fluctuation scale, may be used.

The following quantitative inputs suffice.

* The coherent value at the candidate is nonzero, with \(N^{-2}\log W_{N,p}(NV_{*,+},NV_{*,-})\to F_*\) and any prefactor of logarithmic size \(o(N^2)\). The centered functions (26) converge on bounded fluctuation sets to \(e^{\mathcal Q(t,\eta)/2}\), where \(\mathcal Q\) is the covariance form of the **full** coherent reference.
* The normalized local integrands \(e^{-\nu^2t^2/g_1}R_N(t,\eta)\), on the expanding local chart, have a common integrable majorant with respect to \(dt\,d\gamma(\eta)\). The combined limiting Gaussian form in the real coordinates \(t,\operatorname{Re}\eta_m,\operatorname{Im}\eta_m\) has real part at least \(\epsilon I\) and differs from the identity by a trace-class operator.
* The remainder of the complete translated contour, including every radial end and any excluded large auxiliary field, is \(o\!\left(N|e^{N^2\Phi_N(h_*,A,B)}|\right)\). A fixed exponential gap is sufficient.

The covariance is not the unperturbed Haar covariance. Exact higher-mode Hessian entries are
\[
 \begin{aligned}
 \partial_{A_m}\partial_{A_n}\Phi_N
 &=\kappa_m\kappa_n\operatorname{Cov}_{V_*}(P_m,P_n),\\
 \partial_{A_m}\partial_{B_n}\Phi_N
 &=\kappa_m\kappa_n\operatorname{Cov}_{V_*}(P_m,P_{-n})
   -\delta_{mn}.
 \end{aligned}
 \tag{27}
\]
Radial entries use \(P_1+P_{-1}\), with the additional term \(-2/g_1\). These are derivatives of (21), retaining all correlations with the vector reference. Exponential output-mode bounds, combined with \(\kappa_m=O(e^{-m/2}/\sqrt m)\), can establish the trace-class condition.

Under these inputs, dominated convergence gives
\[
 J=\nu\int_{\mathbb R}\mathbb E_\gamma
 \exp\left[-\frac{\nu^2t^2}{g_1}
                  +\frac12\mathcal Q(t,\eta)\right]dt\ne0.
 \tag{28}
\]
For the accretive complex Gaussian form \(\mathcal A\) in the second item,
\(J=\nu\sqrt\pi\,\det_{\mathrm F}(\mathcal A)^{-1/2}\), on the branch continued from the identity. Accretivity makes this determinant nonzero. Including the complete contour remainder gives
\[
 \boxed{
 \mathcal I_N=e^{-G}\frac{2Nh_*}{g_1}
 e^{N^2\Phi_N(h_*,A,B)}[J+o(1)].
 }
 \tag{29}
\]
Thus the actual logarithmic modulus tends to
\[
 \operatorname{Re}\Phi_*=
 \operatorname{Re}\left[
 F_*-\frac{h_*^2}{g_1}-\sum_{m\ge2}A_mB_m\right].
 \tag{30}
\]
The global remainder input is essential. Placing a local Gaussian patch on a translated cycle does not exclude cancellation by the rest of that cycle.

A proved value in (30) above \(0.306827\) would contradict the necessary canonical upper value in [the strict-modulus theorem](strict-modulus-canonical-equivalence-57.md), equation (19). A value inside its certified interval would not. The present note does not verify these lower-bound inputs at the proposed physical saddle.

Finally, (9) controls a pointwise logarithmic-kernel tail and can support full force and Hessian residuals. It yields relative control of a signed integral only when a whole-contour variation estimate is also available. Fast resummation widens the admissible chart while preserving every source mode; the nonquadratic coherent saddle and its oscillation remain the quantities to establish.
