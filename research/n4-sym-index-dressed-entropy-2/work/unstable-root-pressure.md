# Complete source at the unstable quarter root

Date: 2026-10-28. Ninth analytic batch. Status: exact native saddle and canonical-return reductions with evaluated full-source allowances; the original unstable-family amplitude and pressure remain unevaluated. The new derivations await separately commissioned review.

The full entry and eighth-batch report were reread. This batch does not extend a stable-domain theorem and call it an unstable result. It retains the specified physical family, every scalar and regular mode, the original \(SU(N)\) subtraction, and the complete canonical-before-Gaussian operation. No report edit, commit, parameter scan, or independent review was performed.

The two new complete inputs are an explicit regular domain for the odd-source Gaussian tilt and a quantified contour budget for every higher regular mode. Neither is an estimate of the remaining canonical return or its signed saddle sum. In particular, no nonzero physical amplitude, zero upper pressure, positive signed lower pressure, or subgravity cap has been proved at the requested unstable point.

## Original physical target

Fix

\[
x=ir_N,
\qquad u=v=it,
\qquad p=t e^{-i\pi/4},
\qquad q=r_Nt e^{-i\pi/4},
\qquad t\in\{1/4,2/9\},
\tag{1}
\]

with \(0<r_N<1\), \(r_N\to1\). The physical constraint \(pq=xuv\) is exact. Put

\[
f_m=1-(1-x^m)K_m,
\qquad K_m=\frac{(1-u^m)^2}{(1-p^m)(1-q^m)},
\qquad h_m=1-K_m,
\qquad g_m=(1-x^m)h_m,
\]
\[
G=\sum_mg_m/m,
\qquad D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{2}
\]

At \(r=1\), the first original real energy is

\[
\operatorname{Re}(f_1-1)
=\frac{(1-t^2)[2(1+\sqrt2)t-1-t^2]}
{(1-\sqrt2t+t^2)^2}>0
\tag{3}
\]

at both stated radii. The complete nonreal stable-domain theorem therefore does not apply. The higher nonresonant real modes remain stable, but the scalar sequence \(x^m\) itself is not small as the regulator tends to zero. In particular, deleting all but the first letter is not a controlled full-bath approximation.

The usual stable candidate
\(e^{-G}\prod_m(1-h_m)^{-1}\) is uniformly regular on this family. Its regularity does not assert that the physical index has that amplitude. This distinction is retained throughout the calculations below.

## Native pair interaction

The [full saddle calculation](../tmp/unstable-root-saddle.md) introduces

\[
\mathcal F(z)=
\frac{(z;p,q)_\infty(u^2z;p,q)_\infty}
{(uz;p,q)_\infty^2}.
\]

The complete one-direction pair factor is exactly

\[
\boxed{
\mathcal W_x(z)
=(1-z)\exp\left(\sum_m\frac{f_m}{m}z^m\right)
=\frac{\mathcal F(z)}{\mathcal F(xz)}.}
\tag{4}
\]

This identity initially follows from the absolutely convergent logarithmic product and then continues meromorphically. The full original integral is

\[
I_N=
\frac{e^{(N-1)\sum_m f_m/m}}{N!}
\oint_{\mathbb T^N}
\prod_{j\ne k}\mathcal W_x(z_j/z_k)
\prod_j\frac{dz_j}{2\pi iz_j}.
\tag{5}
\]

The prefactor includes the original diagonal terms and singlet subtraction. The product (4) telescopes through the full scalar clock:

\[
\prod_{a=0}^3\mathcal W_x(x^az)
=\frac{\mathcal F(z)}{\mathcal F(x^4z)},
\qquad
\prod_{a=0}^3\mathcal W_i(i^az)=1.
\tag{6}
\]

The second identity is at the boundary root with its actual physical nomes. It does not identify the inward regulated integral with its root value.

The function \(\mathcal F(z)/(1-z)\) is analytic and nonzero for \(|z|<1/t\). Thus the only near-unit pair pole is

\[
z_j/z_k=x^{-1}.
\tag{7}
\]

The transverse pair divisors begin at modulus at least \(1/t\). A contour crossing (7) must still retain its residue; the regular bath's larger domain does not remove this scalar contact.

For a candidate density, let

\[
R(z)=\int\frac{z+w}{z-w}\,d\rho(w),
\qquad \rho_m=\int w^m,d\rho(w).
\]

The exact scalar-retaining saddle equation on separated regular support arcs is

\[
\boxed{
R_+(z)+R_-(z)-R(xz)-R(z/x)
+2\sum_{m\ge1}g_m
(z^m\rho_{-m}-z^{-m}\rho_m)=0.}
\tag{8}
\]

Its root limit inherits \(R_{\rm in}(iz)\) and \(R_{\rm out}(-iz)\) from the inward regulator. Rotated odd parts cannot be canceled by assigning both values to an arbitrary common sheet. The scalar force at the root is
\(\cot(\phi/2)+\tan\phi\); the poles at relative angle \(\pm\pi/2\) remain even if the higher regular source is removed. This is the native four-shift problem, rather than the ordinary GWW quadratic curve.

The particular family also has the exact discrete relation

\[
u/p=e^{3\pi i/4},\qquad u^8=p^8,
\qquad x=i q/p.
\tag{9}
\]

These identities are available in the completed kernel. No trace factorization or contour incidence is inferred from the discrete relation alone.

## Complete bath allowance

The same helper evaluates every higher regular mode, including the regulated resonant modes:

\[
\boxed{
\sum_{m\ge2}\frac{|g_m|}{m}
<\frac{3061}{15360}+\frac43\delta
<\frac15+\frac43\delta,
\qquad r=e^{-\delta}.}
\tag{10}
\]

For a genuinely complex gauge contour in \(R^{-1}\le|z_j|\le R\), the relevant budget is

\[
B_R=\sum_{m\ge2}\frac{|g_m|}{m}R^{2m}.
\]

It has the fully evaluated fixed-annulus bound

\[
\boxed{B_{17/16}<\frac{13}{50}+\frac95\delta.}
\tag{11}
\]

Let \(\Phi_N^{(1)}\) be the exact integrand retaining the complete scalar sequence \(x^m\), the actual first regular source \(g_1\), and its corresponding singlet factor. On the same contour the full integrand is

\[
\Phi_N=\Phi_N^{(1)}
\exp\left[\sum_{m\ge2}\frac{g_m}{m}
(P_mP_{-m}-1)\right].
\]

Consequently every specified contour piece obeys

\[
\boxed{
\int_{\Gamma_N}|\Phi_N|
\le e^{(N^2+1)B_R}
\int_{\Gamma_N}|\Phi_N^{(1)}|.}
\tag{12}
\]

Thus a native scalar-plus-first-source contour estimate with an action gap greater than (11) would control the full regular bath on that annulus. All contour components, scalar-pole residues, and endpoint terms must already be included in such a reference estimate. The number in (11) is a positive quadratic allowance, not an error tending to zero. It cannot be combined with an ordinary one-mode GWW action that has also discarded the scalar sequence.

## Actual canonical return

The [odd-return calculation](../tmp/unstable-clock-return.md) keeps the exact marker

\[
h_m^{(\lambda)}=
\begin{cases}h_m,&m\text{ even},\\\lambda h_m,&m\text{ odd},\end{cases}
\qquad
f_m^{(\lambda)}=x^m+(1-x^m)h_m^{(\lambda)}.
\tag{13}
\]

Only the odd pair-source occurrences are marked; the full original singlet subtraction stays unmarked. The resulting \(I_N^{(\lambda)}\) is entire in \(\lambda\) at every fixed rank, and \(I_N^{(1)}\) is exactly the physical index.

For \(r\ge99/100\), the explicit rectangle

\[
\mathcal R=\{0\le\operatorname{Re}\lambda\le3/2,
\ |\operatorname{Im}\lambda|\le1/2\}
\tag{14}
\]

has the complete uniform source estimates

\[
\boxed{
\operatorname{Re}(1-h_m^{(\lambda)})\ge1/10,
\qquad \sum_m|h_m^{(\lambda)}|\le72/25.}
\tag{15}
\]

Hence \(Z_\lambda=\prod_m(1-h_m^{(\lambda)})^{-1}\) is holomorphic and nonzero on a neighborhood of the rectangle, and its normalized complex Gaussian tilt has total variation at most \(e^{792/25}\). This is a full-mode, all-field statement.

The exact quantity to estimate is

\[
H_N(\lambda)=
\frac{e^GD_N(x)I_N^{(\lambda)}}{Z_\lambda}
=\int\mathscr K_{N,\lambda}\,d\nu_{\lambda,N},
\tag{16}
\]

where \(\mathscr K_{N,\lambda}\) contains the single canonical coefficient divided by its one-copy stable Gaussian factor. The coefficient is extracted before the Gaussian integral. The total-variation bound of the measure does not bound this remaining function.

The exact parity block from the eighth batch remains inside (16). Its two diagonal symbols are
\(E_\lambda=e^{V_{\rm even}}\cosh V_{\rm odd,\lambda}\), and its off-diagonal return uses
\(zO_\lambda=e^{V_{\rm even}}\sinh V_{\rm odd,\lambda}\).
The identity
\(T(wO_\lambda)=ST(O_\lambda)+|0\rangle\langle b_{O_\lambda}|\)
retains the rank-one Hardy correction. The diagonal and return factors are parts of one canonical coefficient; none has been averaged or extracted separately.

## Evaluated edge and the remaining threshold

On \(\delta_N=1/\log(N+e)\), the whole left edge of (14) lies in a genuinely controlled Gaussian domain. The completed canonical estimate gives

\[
|H_N(ib)-1|\le e^{-N\delta_N/100},
\qquad |b|\le1/2,
\tag{17}
\]

for all sufficiently large ranks. This keeps every Gaussian field and the same marked physical source.

Put

\[
b_N=\log\max\{1,\sup_{\lambda\in\mathcal R}|H_N(\lambda)-1|\},
\qquad
\omega_0=\frac1{1+2\cosh\pi}>1/25.
\]

The explicit rectangle harmonic barrier proves

\[
\boxed{
\log|H_N(1)-1|
\le(1-\omega_0)b_N-\omega_0N\delta_N/100.}
\tag{18}
\]

For a pressure estimate, the required canonical input is weaker than convergence to the stable amplitude. Since the prefactor \(e^{-G}Z_1/D_N(x)\) has logarithmic size \(O_t(1/\delta_N)\), equation (18) gives

\[
\log(1+|I_N|)
\le\left[(1-\omega_0)b_N-\omega_0N\delta_N/100\right]_+
+O_t(1/\delta_N+1).
\tag{18a}
\]

Consequently, if \(B=\limsup_N b_N/N^2<\infty\), then

\[
\boxed{
\limsup_N\frac1{N^2}\log(1+|I_N|)
\le(1-\omega_0)B.}
\tag{18b}
\]

In particular, **any** bound \(b_N=o(N^2)\) would prove zero added-one quadratic pressure on this physical slice, even if it does not imply \(H_N(1)\to1\). A desired positive pressure cap \(P\) only needs \(B<P/(1-\omega_0)\). The same conclusion holds uniformly on a phase family if its rectangle bounds are uniform there; a slice estimate alone is not a complete coefficient certificate. No such bound on \(B\) or \(b_N\) is claimed here.

For the stronger nonzero-amplitude conclusion, a genuinely new canonical estimate

\[
b_N\le\frac{N}{5000\log(N+e)}
\tag{19}
\]

would imply the complete nonzero physical amplitude

\[
D_NI_N=e^{-G}\prod_m(1-h_m)^{-1}
\left[1+O\left(e^{-N/[5000\log(N+e)]}\right)\right].
\tag{20}
\]

Equation (19) is not proved in this batch. A polynomial or fixed polylogarithmic-exponential bound on the full averaged return would suffice for the amplitude, while subquadratic logarithmic growth already suffices for zero pressure by (18b). The available original-contour modulus estimate remains quadratic in rank. The rectangle has no source pole or Gaussian-precision obstruction; its unknown canonical growth is the remaining issue.

## Scope of the asymptotic comparison

The phenomenon of delayed deconfinement in [Copetti–Grassi–Komargodski–Tizzano](https://arxiv.org/abs/2008.04950) makes a confined answer plausible despite (3). Their one-mode model and perturbative higher-mode discussion do not estimate the full scalar-resonant bath in (5). The available one-body GWW Riemann–Hilbert theorems likewise do not contain the approaching scalar pair divisor (7). The helper records their precise parameter scope.

A constant rotation of the first Gaussian radial contour is also insufficient. Its optimized absolute quadratic condition is exactly \(\operatorname{Re}g_1<1\), which fails on (1). The full clock return or a signed gauge contour must participate in any successful continuation.

The ninth-batch result is therefore a concrete full-source problem with quantified allowances: either estimate the native four-shift contour strongly enough to absorb (11), or bound the complete averaged canonical return at a pressure scale sufficient for (18b). The stronger scale (19) would additionally give the stable amplitude (20). That amplitude, an unstable signed contribution of positive quadratic rate, and a subgravity upper certificate are all still open on this physical phase slice. No conclusion for the complete original four-charge entropy follows from these reductions.
