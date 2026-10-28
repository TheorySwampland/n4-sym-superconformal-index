# Complete saddle equation at the unstable quarter root

Date: 2026-10-28. Ninth analytic batch. Status: exact full-source pair and saddle equations, an evaluated complete-bath perturbation budget, and a precise remaining contour estimate. No signed large-rank amplitude or subgravity full-index cap is proved on the unstable family below. The derivation awaits independent review.

The native saddle problem has a four-shift interaction even before the regular higher bath is added. It is not the ordinary complex Gross--Witten--Wadia model. The complete equal-flavor pair weight is an exact multiplicative coboundary, and its four factors telescope at the boundary root. Its regular higher bath has the explicit bound

\[
\boxed{
\sum_{m\ge2}\frac{|g_m|}{m}
<\frac15+\frac43\delta,
\qquad x=i e^{-\delta},\quad 0<t\le\frac14.
}
\tag{1}
\]

Thus a contour argument can now be assigned a concrete bath budget. The estimate is a bounded positive constant on the \(N^2\) scale, not a vanishing error. A native scalar-plus-first-mode steepest-descent estimate strong enough to absorb it has not been obtained.

The full unit entry and eighth-batch report were reread. The physical source, original Gaussian normalization, and prior stable domain are those of [nonreal-root-amplitude.md](../work/nonreal-root-amplitude.md). The Markdown style skill was applied. A few evaluations at the two specified fugacity values were used for orientation; the results recorded below are exact identities and analytic inequalities. No parameter scan, subagent, report edit, commit, or independent review was performed.

## Physical family

Retain

\[
x=ir,\qquad r=e^{-\delta}\in(0,1),\qquad
u=v=it,\qquad
p=t e^{-i\pi/4},\qquad q=rp,
\qquad t\in\left\{\frac14,\frac29\right\}.
\tag{2}
\]

Then \(pq=xuv\) exactly. The full letter is

\[
f_m=1-(1-x^m)K_m,
\qquad
K_m=\frac{(1-u^m)^2}{(1-p^m)(1-q^m)},
\qquad
g_m=f_m-x^m=(1-x^m)(1-K_m).
\tag{3}
\]

At the boundary \(r=1\), its first real mode is strictly unstable. Direct multiplication gives

\[
\operatorname{Re}(f_1-1)
=\frac{(1-t^2)\,[2(1+\sqrt2)t-1-t^2]}
{(1-\sqrt2t+t^2)^2}.
\tag{4}
\]

At the two requested radii this is respectively

\[
\frac{15(8\sqrt2-9)}{(17-4\sqrt2)^2}>0,
\qquad
\frac{77(36\sqrt2-49)}{(85-18\sqrt2)^2}>0.
\tag{5}
\]

No stability-domain theorem is being applied across this strict sign change.

The scalar modes remain \(x^m\), including \(m=4k\). They are neither deleted nor approximated by a finite set. In particular, replacing the complete model by one whose only coefficient is \(f_1\) changes a nondecaying scalar sequence as \(r\uparrow1\).

## Exact meromorphic pair weight

Write the double product

\[
(z;p,q)_\infty=\prod_{j,k\ge0}(1-zp^jq^k)
\]

and define

\[
\mathcal F(z)=
\frac{(z;p,q)_\infty(u^2z;p,q)_\infty}
{(uz;p,q)_\infty^2}.
\tag{6}
\]

In its initial disk of absolute logarithmic convergence,

\[
\log\mathcal F(z)
=-\sum_{m\ge1}\frac{K_m}{m}z^m.
\]

Consequently the **complete** one-direction Haar-times-letter pair factor is

\[
\boxed{
\mathcal W_x(z)
=(1-z)\exp\left(\sum_{m\ge1}\frac{f_m}{m}z^m\right)
=\frac{\mathcal F(z)}{\mathcal F(xz)}.
}
\tag{7}
\]

The equality continues meromorphically. With \(P_m=\sum_jz_j^m\), the original index is exactly

\[
\boxed{
I_N=
\frac{\exp[(N-1)\sum_mf_m/m]}{N!}
\oint_{\mathbb T^N}
\prod_{j\ne k}\mathcal W_x(z_j/z_k)
\prod_{j=1}^N\frac{dz_j}{2\pi iz_j}.
}
\tag{8}
\]

The prefactor in (8) is the full original adjoint subtraction, including the diagonal pair terms. The ratio dependence again makes normalized \(U(N)\) and \(SU(N)\) integration equivalent.

At \(x=i\), the same \(\mathcal F\), evaluated with \(q=p\), gives the exact meromorphic identity

\[
\boxed{\prod_{a=0}^{3}\mathcal W_i(i^a z)=1.}
\tag{9}
\]

This cancellation retains the entire regular bath. It is not a replacement of its higher coefficients by zero. The radial regulator cannot be dropped from (8): at the boundary the scalar pair poles meet the original integration cycle, and (9) alone does not give the regulated canonical coefficient.

The function \(\mathcal F(z)/(1-z)\) is analytic and nonzero in \(|z|<1/t\). Hence inside this disk the only zero of \(\mathcal F\) is \(z=1\). The near-unit pair divisor of (7) is therefore exactly

\[
z_j/z_k=x^{-1}.
\tag{10}
\]

Every other zero or pole introduced by the transverse source has modulus at least \(1/t\). This separates the scalar clock divisors that a contour deformation must track from the analytic regular interaction. It does not authorize crossing (10) without its residues.

## Scalar-retaining saddle equation

For a relative eigenangle \(\phi\), the exact scalar pair factor is

\[
S_x(e^{i\phi})=
\frac{(1-e^{i\phi})(1-e^{-i\phi})}
{(1-xe^{i\phi})(1-xe^{-i\phi})}.
\]

Its logarithmic derivative gives the complete interaction force

\[
\boxed{
\mathcal K_x(\phi)
=\cot\frac\phi2
-\frac{2x\sin\phi}{1-2x\cos\phi+x^2}
-2\sum_{m\ge1}g_m\sin(m\phi).
}
\tag{11}
\]

For every fixed regulator this is the exact finite-rank saddle equation
\(\sum_{k\ne j}\mathcal K_x(\theta_j-\theta_k)=0\), in logarithmic eigenvalue coordinates. The regular sum converges normally on any fixed ratio annulus strictly inside \(1/t\). At the boundary root, its scalar part is

\[
\mathcal K_i^{\rm sc}(\phi)
=\cot(\phi/2)+\tan\phi.
\tag{12}
\]

The extra poles at relative angle \(\pm\pi/2\) are therefore present even in the scalar-plus-first-mode reference. Ordinary GWW retains only the first term of (12).

For a candidate limiting measure \(d\rho(w)\), define

\[
R(z)=\int\frac{z+w}{z-w}\,d\rho(w),
\qquad \rho_m=\int w^m\,d\rho(w),
\qquad R(\infty)=1,\quad R(0)=-1.
\tag{13}
\]

On a regular support arc separated from its scalar translates, the leading saddle condition is

\[
\boxed{
R_+(z)+R_-(z)-R(xz)-R(z/x)
+2\sum_{m\ge1}g_m
\left(z^m\rho_{-m}-z^{-m}\rho_m\right)=0.
}
\tag{14}
\]

This follows directly from (11), using
\(\cot((\theta-\phi)/2)=i(z+w)/(z-w)\) and summing the scalar geometric series before continuation. The jump determines the measure: if \(d\rho=\sigma(z)dz\), then
\(R_+-R_-=-4\pi iz\sigma(z)\), with the positive side on the left of the oriented support. At intersecting translated cuts the appropriate additional boundary values must be retained; (14) is not a license to ignore those intersections.

The radial prescriptions in (14) survive the root limit. Before a gauge deformation, \(R(xz)=R(irz)\) approaches the value at \(iz\) from the inner radial sheet, whereas \(R(z/x)=R(-ir^{-1}z)\) approaches the value at \(-iz\) from the outer radial sheet. Thus the root shorthand means

\[
R_++R_--R_{\rm in}(iz)-R_{\rm out}(-iz)
+2\sum_mg_m(z^m\rho_{-m}-z^{-m}\rho_m)=0.
\tag{14a}
\]

After contour deformation these values must be continued from those prescribed domains. At contact with a rotated support they cannot be replaced by arbitrary values on the same branch. In particular, odd parts must not be canceled merely by a formal \(z\mapsto-z\) rotation.

The regular moments are also unknowns of the same equation. Thus even a one-arc ansatz produces a coupled four-shift problem, with normalization, filling fractions, and contour incidence still to be imposed. The ordinary one-cut GWW square root does not solve this equation without a nonzero residual interaction.

For a complete saddle theorem one must determine the admissible support and its moments, establish the sign inequalities for the associated complex effective potential, and retain every contributing contour component. A solution of (14) by itself supplies neither the coefficients of those components nor a bound on their signed sum.

## Evaluated higher regular bath

Put

\[
B_{\ge2}(r,t)=\sum_{m\ge2}\frac{|g_m(r,t)|}{m}.
\tag{15}
\]

The following bound uses the physical phases in (2), not independent mode replacements. At \(r=1\), with \(s=t^2\),

\[
\frac{|g_2|}{2}=|h_2|
=\frac{2s\sqrt{1+(1+s)^2}}{1+s^2}
\le\frac{\sqrt{545}}{128}<\frac{187}{1024}.
\tag{16}
\]

The last inequality is certified by \((187/8)^2>545\). For the third mode use the exact factorization

\[
h_m=\frac{(u^m-p^m)(2-u^m-p^m)}{(1-p^m)^2}
\qquad(r=1).
\tag{17}
\]

Here \(|u^3-p^3|=2t^3\sin(\pi/8)\) and \(|1-i^3|=\sqrt2\). Since \(4\sqrt2\sin(\pi/8)<11/5\),

\[
\frac{|g_3|}{3}
\le\frac{11}{15}\frac{t^3(1+t^3)}{(1-t^3)^2}
\le\frac{715}{59535}<\frac1{80}.
\tag{18}
\]

The fourth regular coefficient vanishes exactly at the boundary. The universal physical estimate \(|g_m|\le16t^m\) then controls the entire remaining tail:

\[
\sum_{m\ge5}\frac{|g_m|}{m}
\le\frac{16t^5}{5(1-t)}\le\frac1{240}.
\]

Therefore

\[
\boxed{
B_{\ge2}(1,t)
<\frac{187}{1024}+\frac1{80}+\frac1{240}
=\frac{3061}{15360}<\frac15.
}
\tag{19}
\]

For the complete regulator dependence, let \(z=x^m\) while the physical \(q^m=z(uv/p)^m\) varies with it. The estimates

\[
|h_m|\le8t^m,
\qquad
\left|\frac{\partial h_m}{\partial z}\right|
\le\frac{t^m(1+t^m)^2}{(1-t^m)^3}
\le\frac{100}{27}t^m
\]

give
\(|\partial_zg_m|\le(416/27)t^m<16t^m\). Along \(x=ir\),

\[
|g_m(r,t)-g_m(1,t)|\le16m t^m\delta.
\]

Summation proves the stronger version of (1),

\[
\boxed{
B_{\ge2}(r,t)
<\frac{3061}{15360}+\frac{16t^2}{1-t}\delta
\le\frac{3061}{15360}+\frac43\delta.
}
\tag{20}
\]

Every resonant regulated coefficient is included in this estimate.

## Precise contour perturbation budget

For a gauge contour lying in \(R^{-1}\le|z_j|\le R\), where \(1\le R<2\), define

\[
B_R(r,t)=\sum_{m\ge2}\frac{|g_m(r,t)|}{m}R^{2m}.
\tag{21}
\]

The same calculation, including the complete tail, gives

\[
\boxed{
B_R(r,t)
<\frac{187}{1024}R^4+\frac1{80}R^6
+\frac{16(tR^2)^5}{5(1-tR^2)}
+\frac{16(tR^2)^2}{1-tR^2}\delta.
}
\tag{22}
\]

This is the appropriate budget if the gauge contour is genuinely complex; using \(B_1\) there would generally be invalid. The restriction \(tR^2<1\) also keeps the regular bath holomorphic on every pair ratio in the contour annulus. The separate scalar divisors (10) still require their own incidence analysis.

For an evaluated fixed annulus, take \(R=17/16\). At the largest transverse radius \(t=1/4\), equation (22) gives the rational certificate

\[
\boxed{
B_{17/16}(r,t)
<\frac{65332983369889}{252544077004800}
+\frac{83521}{47040}\delta
<\frac{13}{50}+\frac95\delta.
}
\tag{22a}
\]

Indeed the differences from \(13/50\) and \(9/5\) are respectively
\(328476651359/252544077004800\) and \(1151/47040\), both positive. This controls the entire regular bath on the actual complex eigenvalue annulus
\(16/17\le|z_j|\le17/16\), including all regulated resonant modes. It imposes no approximation to the scalar pair denominator.

Let \(\Phi_N^{(1)}\) denote the exact reference integrand that retains every scalar coefficient \(x^m\) and the physical first regular coefficient \(g_1\), including its singlet factor. The full integrand on the same cycle is exactly

\[
\Phi_N=\Phi_N^{(1)}
\exp\left[\sum_{m\ge2}\frac{g_m}{m}
(P_mP_{-m}-1)\right].
\tag{23}
\]

Since \(|P_mP_{-m}|\le N^2R^{2m}\), any actual contour piece \(\Gamma_N\) satisfies

\[
\boxed{
\int_{\Gamma_N}|\Phi_N|
\le e^{(N^2+1)B_R}
\int_{\Gamma_N}|\Phi_N^{(1)}|.
}
\tag{24}
\]

Thus an established scalar-retaining reference estimate

\[
\int_{\Gamma_N}|\Phi_N^{(1)}|
\le\exp[-\sigma N^2+o(N^2)]
\]

would make the full physical contribution exponentially negligible if
\(\limsup B_R<\sigma\). If \(\Gamma_N\) arises from a contour deformation, it must be homologous to the required piece with every scalar-pole residue and boundary term already included. A hard Gaussian radial mask cannot simply be carried through a holomorphic contour deformation.

Equation (24) is a conditional transfer with an evaluated complete-source allowance. It is not a proof that the required reference cycle or action gap exists. The published one-mode GWW action uses a different reference and does not establish the displayed hypothesis. In particular, a negative value of that one-mode action must not be combined with (20) as though all omitted scalar modes were covered by the regular-bath budget.

## Primary asymptotic literature and its scope

[Copetti--Grassi--Komargodski--Tizzano, *Delayed Deconfinement and the Hawking--Page Transition*](https://arxiv.org/html/2008.04950v2#S3.SS2) analyze the complex single-double-trace model through the GWW auxiliary field. Its gapped stationary action is \(\tfrac12(\gamma-1-\log\gamma)\), with \(\gamma=a+\sqrt{a^2-a}\). The paper's [higher-coupling discussion](https://arxiv.org/html/2008.04950v2#S4) explicitly treats the corrections perturbatively without a parameter suppressing the entire remaining bath. That analysis is useful motivation for delayed confinement; it is not a relative-error theorem for (8) or (14).

[Chen--Xu--Zhao, *Asymptotics of the partition function of the perturbed Gross--Witten--Wadia unitary matrix model*](https://arxiv.org/html/2505.16739#S1) prove Riemann--Hilbert asymptotics for a one-body weight \(\exp[\frac{t}{2}(z+z^{-1})+\nu\log z]\), with positive real \(t\) and complex logarithmic parameter \(\nu\). Their Toeplitz problem does not contain the Cauchy pair denominator in (11). Neither the complex scalar translate nor its approaching pair poles can be represented by the fixed logarithmic insertion in that theorem.

[Novak, *On the Complex Asymptotics of the HCIZ and BGW Integrals*](https://arxiv.org/html/2006.04304#S1.SS1) proves uniform complete expansions for sufficiently small complex coupling and bounded external fields. This supports a small-field analytic regime for a single-trace Haar integral. It does not control the required macroscopic auxiliary fields with the complete scalar Cauchy interaction. No theorem from these references is imported beyond its displayed parameter domain.

The needed new input is therefore concrete: a scalar-retaining canonical or contour theorem for (11)--(14), with a global signed-cycle decomposition and enough uniform action margin or resolvent control to absorb (22), or a direct integrated estimate that avoids the perturbative comparison. The current note provides the exact physical equation, pole location, full clock cancellation, and explicit bath budget for that task. It does not yet evaluate the unstable family's signed amplitude.
